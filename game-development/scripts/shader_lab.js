"use strict";
let stopActive = () => {};
for (const lab of document.querySelectorAll('.lab')) {
  const presets = JSON.parse(lab.dataset.presets);
  lab.insertAdjacentHTML('beforeend', `
    <canvas width="640" height="360" hidden></canvas>
    <button>Play</button><button>Pause</button>
    <button aria-label="Step back 1/60 second">−1/60 s</button>
    <button aria-label="Step forward 1/60 second">+1/60 s</button>
    <label>Time <input type="range" min="0" max="60" step="any" value="0"></label>
    <span class="clock">0.000 s</span>
    <label>Preset <select></select></label>
    <label>Color <input type="color"></label>
    <label>Speed <input type="range" min="0" max="4" step=".01"></label>
    <label>Intensity <input type="range" min="0" max="2" step=".01"></label>
    <label>Scale <input type="range" min=".1" max="4" step=".01"></label>
    <label>Resolution <select><option>320×180</option><option selected>640×360</option><option>1280×720</option></select></label>
    <label>Background <input type="color" value="#192339"></label><output aria-live="polite"></output>`);
  const [play,pause,back,next] = lab.querySelectorAll('button');
  const clock = lab.querySelector('.clock');
  const [time,color,speed,intensity,scale,bg] = lab.querySelectorAll('input');
  const extra = [];
  for(const [key,uniform,max] of [['density','uDensity',16],['distortion','uDistortion',1]]) {
    if(!(key in Object.values(presets)[0])) continue;
    const control = document.createElement('input');
    Object.assign(control,{type:'range',min:0,max,step:0.01});
    const label = document.createElement('label');
    label.append(uniform.slice(1)+' ',control);
    scale.parentNode.after(label);
    extra.push({key,uniform,control});
    control.oninput=draw;
  }
  const [preset,res] = lab.querySelectorAll('select');
  const canvas = lab.querySelector('canvas'), out = lab.querySelector('output');
  canvas.style.display='none';
  let gl, program, frame, last, seconds=0;
  function stop() { cancelAnimationFrame(frame); frame=0; }
  function compile(type,source) {
    const shader=gl.createShader(type);
    gl.shaderSource(shader,source);
    gl.compileShader(shader);
    if(!gl.getShaderParameter(shader,gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(shader));
    gl.attachShader(program,shader);
    gl.deleteShader(shader);
  }
  function init() {
    gl=canvas.getContext('webgl2',{premultipliedAlpha:false,preserveDrawingBuffer:true});
    if(!gl) throw Error('WebGL 2 unavailable. Use engine captures.');
    program=gl.createProgram();
    compile(gl.VERTEX_SHADER,`#version 300 es
      void main(){gl_Position=vec4(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.,0.,1.);}`);
    compile(gl.FRAGMENT_SHADER,lab.querySelector('pre').textContent);
    gl.linkProgram(program);
    if(!gl.getProgramParameter(program,gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(program));
    gl.useProgram(program);
    canvas.hidden=false; canvas.style.display='block';
    out.textContent='Local preview · changes are temporary';
  }
  function draw() {
    clock.textContent=seconds.toFixed(3)+' s';
    if(!program)return;
    const u=k=>gl.getUniformLocation(program,k);
    gl.viewport(0,0,canvas.width,canvas.height);
    gl.uniform2f(u('uResolution'),canvas.width,canvas.height);
    gl.uniform1f(u('uTime'),seconds);
    gl.uniform1f(u('uIntensity'),+intensity.value);
    gl.uniform1f(u('uScale'),+scale.value);
    for(const {uniform,control} of extra)gl.uniform1f(u(uniform),+control.value);
    gl.uniform3fv(u('uColor'),color.value.slice(1).match(/../g).map(v=>parseInt(v,16)/255));
    canvas.style.background=bg.value;
    gl.drawArrays(gl.TRIANGLES,0,3);
  }
  function tick(now) {
    seconds=(seconds+Math.min(100,now-last)*.001*speed.value)%60;
    last=now; time.value=seconds; draw(); frame=requestAnimationFrame(tick);
  }
  play.onclick=()=>{
    stopActive();stopActive=stop;
    try { if(!program)init();last=performance.now();tick(last); }
    catch(err){out.textContent=err.message;program=null;stop()}
  };
  pause.onclick=stop;
  document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});
  function seek(value) {
    stop();
    seconds=Math.max(0,Math.min(60,value));
    time.value=seconds;
    draw();
  }
  time.oninput=()=>seek(+time.value);
  back.onclick=()=>seek(seconds-1/60);
  next.onclick=()=>seek(seconds+1/60);
  res.onchange=()=>{[canvas.width,canvas.height]=res.value.split('×').map(Number);draw()};
  for(const key of Object.keys(presets))preset.add(new Option(key,key));
  preset.onchange=()=>{
    const p=presets[preset.value];
    for(const {key,control} of extra)control.value=p[key];
    color.value=p.color; speed.value=p.speed; intensity.value=p.intensity; scale.value=p.scale;draw();
  };
  preset.onchange();
  for(const input of [color,intensity,scale,bg])input.oninput=draw;
}
