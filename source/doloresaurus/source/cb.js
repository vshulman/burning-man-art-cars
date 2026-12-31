(()=>{const A=__app,S=A.S,d=A.dino;const c=Math.cos(S.h),s=-Math.sin(S.h),X=(f,q)=>[S.pos.x+c*f-s*q,S.pos.z+s*f+c*q];
let a=X(13,5);d.put(a[0],a[1],S.h+1.8);d.goal=X(8,-1);d.cool=0;let q=null;
window.dcam=cam=>{const p=d.pos,dx=p.x-S.pos.x,dz=p.z-S.pos.z,l=Math.hypot(dx,dz),ux=dx/l,uz=dz/l,mx=p.x-ux*2.2,mz=p.z-uz*2.2;cam.position.set(mx-uz*9.5+ux*2,1.7,mz+ux*9.5+uz*2);cam.fov=40;cam.lookAt(mx,1.75,mz)};return 0})()
