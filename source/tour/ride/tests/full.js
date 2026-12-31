// whole frames without the final drawing: errors, bad numbers, the car standing still for no reason
module.exports=async({pg,log})=>{await pg.waitForFunction("__app.world.places.filter(p=>p.k=='art'&&p.d).length>=18");
 log(await pg.evaluate(`(async()=>{const A=__app;A.setMode('show');A.tick(.03);A.nodraw=1;window.__er=[];addEventListener('unhandledrejection',e=>__er.push('rej '+(e.reason&&e.reason.stack||e.reason)));A.setTour(true,false,[]);const T=A.tour,w=document.querySelector('#dip'),Z=m=>new Promise(r=>setTimeout(r,m)),D=${process.env.DT||.033};let out=[],t=0,k=0,still=0,ms=0,worst=0,car=A.state.sel;const t0=performance.now();
  while(performance.now()-t0<${process.env.MS||75000}){const q=performance.now();try{A.tick(D)}catch(e){out.push('ERROR at '+t.toFixed(1)+' '+T.stop?.n+' '+e.stack.slice(0,500));if(out.length>6)break}const d=performance.now()-q;if(d>worst)worst=d;t+=D;
   const S=A.S,c=A.cam.position;if(![S.pos.x,S.pos.y,S.pos.z,S.v,S.h,c.x,c.y,c.z,A.cam.fov].every(isFinite)){out.push('BAD NUMBER at '+t.toFixed(1)+JSON.stringify([S.pos,S.v,S.h,c,A.cam.fov]));break}
   if(Math.abs(S.v)<.05&&!T.parked)still+=D;else{if(still>4)out.push('stood '+still.toFixed(1)+' s at '+t.toFixed(0)+' '+T.stop?.n);still=0}
   if(A.state.sel!=car){car=A.state.sel;out.push([Math.round(t),A.rig.c.id])}if(++k%10==0||w.classList.contains('on'))await Z(w.classList.contains('on')?25:0)}
  return{t:Math.round(t),out,er:__er,worst:Math.round(worst)}})()`))}
