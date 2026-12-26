// Approximate channel transforms for screening, never a certification.
const matrices = {
  Original: null,
  Grayscale: [.213,.715,.072,.213,.715,.072,.213,.715,.072],
  Protanopia: [.152,1.053,-.205,.115,.786,.099,-.004,-.048,1.052],
  Deuteranopia: [.367,.861,-.228,.28,.673,.047,-.012,.043,.969],
  Tritanopia: [1.256,-.077,-.179,-.078,.931,.147,.005,.691,.304]
};
function luminance(rgb) {
  return rgb.reduce((sum,v,i) => {
    const x=v/255;
    return sum+[.2126,.7152,.0722][i]*(x<=.04045?x/12.92:((x+.055)/1.055)**2.4);
  },0);
}
function setup(viewer) {
  const images=[...viewer.querySelectorAll('img')];
  images.forEach(img=>{img.loading='eager';img.hidden=true;img.style.display='none'});
  const panel=document.createElement('div');
  panel.innerHTML='<div class="tools"><select aria-label="Version"></select><select aria-label="Vision"></select>'+
    '<select aria-label="Tool"><option>Ruler</option><option>Contrast</option><option>HUD</option></select>'+
    '<label>Grid px <input type="number" min="0" value="0"></label>'+
    '<label>Safe inset % <input type="number" min="0" max="45" value="5"></label>'+
    '<select aria-label="Viewport"><option value="0">Fit</option><option>360</option><option>720</option><option>1280</option><option>1920</option></select>'+
    '<button>Reset marks</button></div><canvas aria-label="Inspect game screenshot"></canvas>'+
    '<output aria-live="polite"></output><small>Drag to measure or mark HUD rectangles. For contrast, tap two opaque pixels. Vision modes are approximations. Width preview scales the capture without reflow.</small>';
  viewer.append(panel);
  const [version,vision,tool,width]=panel.querySelectorAll('select');
  const [grid,safe]=panel.querySelectorAll('input');
  images.forEach(img=>version.add(new Option(img.alt)));
  Object.keys(matrices).forEach(k=>vision.add(new Option(k)));
  const canvas=panel.querySelector('canvas'), ctx=canvas.getContext('2d');
  const base=document.createElement('canvas'), src=base.getContext('2d',{willReadFrequently:true});
  const out=panel.querySelector('output');
  let start, marks=[], samples=[], message='';
  function reset(){marks=[];samples=[];start=null;message='';draw()}
  function load(){
    const img=images[version.selectedIndex];
    if(!img.naturalWidth){out.textContent='Waiting for valid image';return}
    base.width=canvas.width=img.naturalWidth;
    base.height=canvas.height=img.naturalHeight;
    src.drawImage(img,0,0);
    const m=matrices[vision.value];
    if(m){
      const pixels=src.getImageData(0,0,base.width,base.height), d=pixels.data;
      for(let i=0;i<d.length;i+=4){
        const r=d[i],g=d[i+1],b=d[i+2];
        for(let j=0;j<3;j++)d[i+j]=r*m[j*3]+g*m[j*3+1]+b*m[j*3+2];
      }
      src.putImageData(pixels,0,0);
    }
    reset();
  }
  function draw(end){
    const w=canvas.width,h=canvas.height;
    canvas.style.width=+width.value?width.value+'px':'100%';
    ctx.clearRect(0,0,w,h);ctx.drawImage(base,0,0);
    const step=Math.floor(+grid.value);
    if(step>0){
      ctx.fillStyle='#00ffff66';
      for(let x=0;x<w;x+=step)ctx.fillRect(x,0,1,h);
      for(let y=0;y<h;y+=step)ctx.fillRect(0,y,w,1);
    }
    const f=Math.max(0,Math.min(45,+safe.value))/100;
    ctx.strokeStyle='#ffad10';ctx.lineWidth=Math.max(1,w/600);
    if(f)ctx.strokeRect(w*f,h*f,w*(1-2*f),h*(1-2*f));
    ctx.fillStyle='#0ae4ff55';ctx.strokeStyle='#00dfff';
    marks.forEach(rect=>ctx.fillRect(...rect));
    if(start && end){
      const dx=end[0]-start[0],dy=end[1]-start[1];
      ctx.strokeRect(...start,dx,dy);
      message=Math.abs(dx)+' × '+Math.abs(dy)+' px · '+Math.hypot(dx,dy).toFixed(1)+' px diagonal';
    }
    out.textContent=w+' × '+h+' · '+message;
  }
  function point(e){
    const r=canvas.getBoundingClientRect();
    return [Math.max(0,Math.min(canvas.width-1,Math.floor((e.clientX-r.left)*canvas.width/r.width))),
            Math.max(0,Math.min(canvas.height-1,Math.floor((e.clientY-r.top)*canvas.height/r.height)))];
  }
  canvas.onpointerdown=e=>{
    start=point(e);canvas.setPointerCapture(e.pointerId);
    if(tool.value==='Contrast'){
      const rgba=src.getImageData(...start,1,1).data;
      if(samples.length===2 || rgba[3]!==255)samples=[];
      if(rgba[3]===255)samples.push([...rgba.slice(0,3)]);
      message=samples.map(rgb=>'#'+rgb.map(n=>n.toString(16).padStart(2,'0')).join('')).join(' / ')||'Use opaque pixels';
      if(samples.length===2){
        const pair=samples.map(luminance);
        message+=' · '+((Math.max(...pair)+.05)/(Math.min(...pair)+.05)).toFixed(2)+':1';
      }
      start=null;draw();
    }
  };
  canvas.onpointermove=e=>{if(start)draw(point(e))};
  canvas.onpointercancel=()=>{start=null;draw()};
  canvas.onpointerup=e=>{
    if(!start)return;
    const end=point(e);
    if(tool.value==='HUD'){
      marks.push([...start,end[0]-start[0],end[1]-start[1]]);
      const mask=document.createElement('canvas');
      mask.width=canvas.width;mask.height=canvas.height;
      const c=mask.getContext('2d');
      marks.forEach(rect=>c.fillRect(...rect));
      const data=c.getImageData(0,0,mask.width,mask.height).data;
      let count=0;
      for(let i=3;i<data.length;i+=4)if(data[i])count++;
      message='HUD bounds · '+(400*count/data.length).toFixed(2)+'%';
      start=null;
    }
    draw(end);start=null;
  };
  version.onchange=vision.onchange=load;
  width.onchange=grid.oninput=safe.oninput=()=>draw();
  tool.onchange=panel.querySelector('button').onclick=reset;
  images.forEach(img=>{img.onload=()=>{if(img===images[version.selectedIndex])load()}});
  load();
}
const observer=new IntersectionObserver(entries=>{
  for(const entry of entries)if(entry.isIntersecting){
    observer.unobserve(entry.target);
    setup(entry.target);
  }
},{rootMargin:'300px'});
document.querySelectorAll('.viewer').forEach(viewer=>observer.observe(viewer));
