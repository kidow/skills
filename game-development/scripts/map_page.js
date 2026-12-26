for (const viewer of document.querySelectorAll('.viewer')) {
  const svg=viewer.querySelector('svg'), group=svg.firstElementChild;
  const box=svg.viewBox.baseVal, w=box.width, h=box.height;
  let zoom=1, x=0, y=0, drag;
  function refresh(){
    svg.setAttribute('viewBox',[x+(w-w/zoom)/2,y+(h-h/zoom)/2,w/zoom,h/zoom].join(' '));
  }
  const [less,more,reset]=viewer.querySelectorAll('button');
  less.onclick=()=>{zoom=Math.max(1,zoom/1.5);refresh()};
  more.onclick=()=>{zoom=Math.min(32,zoom*1.5);refresh()};
  reset.onclick=()=>{x=y=0;zoom=1;refresh()};
  viewer.querySelectorAll('input').forEach((field,i)=>{
    field.onchange=()=>group.children[i].style.display=field.checked?'':'none';
  });
  svg.onpointerdown=e=>{
    svg.setPointerCapture(e.pointerId);
    drag=[e.clientX,e.clientY,x,y,svg.getScreenCTM().a];
  };
  svg.onpointermove=e=>{
    if(!drag)return;
    x=drag[2]-(e.clientX-drag[0])/drag[4];
    y=drag[3]-(e.clientY-drag[1])/drag[4];
    refresh();
  };
  svg.onlostpointercapture=()=>drag=null;
}
