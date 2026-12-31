(()=>{const A=__app,S=A.S,d=A.dino;const c=Math.cos(S.h),s=-Math.sin(S.h),X=(f,q)=>[S.pos.x+c*f-s*q,S.pos.z+s*f+c*q];
let a=X(13,7);d.put(a[0],a[1],S.h+1.2);d.goal=X(8,-1);d.cool=0;
window.dcam=cam=>{const p=d.pos,t=.62+d.h;cam.position.set(p.x+Math.cos(t)*6,1.6,p.z-Math.sin(t)*6);cam.fov=42;cam.lookAt(p.x,1.3,p.z)};return 0})()
