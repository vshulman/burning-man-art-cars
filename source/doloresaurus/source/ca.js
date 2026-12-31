(()=>{const A=__app,S=A.S,d=A.dino;const c=Math.cos(S.h),s=-Math.sin(S.h),X=(f,q)=>[S.pos.x+c*f-s*q,S.pos.z+s*f+c*q];
let a=X(26,12);d.put(a[0],a[1],S.h+1.4);d.goal=X(70,-6);d.cool=99;let k=0;window.step=n=>k=n;
window.dcam=cam=>{const p=d.pos,u=k/200,t=.55+u*1.5+d.h;cam.position.set(p.x+Math.cos(t)*6.6,1.55,p.z-Math.sin(t)*6.6);cam.fov=36;cam.lookAt(p.x,1.2,p.z)};return 0})()
