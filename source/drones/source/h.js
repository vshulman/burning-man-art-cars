window.A=__app;A.orb.autoRotate=false;const P0=Object.getPrototypeOf(Object.getPrototypeOf(A.cam)).lookAt;const la=A.cam.lookAt;
window.look=(px,py,pz,tx,ty,tz,f)=>{A.freecam=[0,1,0,1,f];A.cam.lookAt=function(){this.position.set(px,py,pz);delete this.lookAt;this.lookAt(tx,ty,tz);this.fov=f;window.look(px,py,pz,tx,ty,tz,f)}};
window.free=()=>{A.freecam=null;delete A.cam.lookAt};
window.go=(n,d=.04)=>{for(let i=0;i<n;i++)A.tick(d)};
window.sim=(n)=>{const r=A.comp.render;A.comp.render=()=>{};go(n);A.comp.render=r};
;0
