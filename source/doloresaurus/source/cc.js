(()=>{__app.snd.on=false;const A=__app,S=A.S,d=A.dino;let u=d.update;d.update=function(dt,e){window.EE=e;return u.call(this,dt,e)};A.tick(.03);
const m=EE.cars.filter(c=>c.music).sort((a,b)=>b.hit-a.hit)[0];console.error('music',JSON.stringify(EE.cars.map(c=>[c.music,c.v,c.hit])));
const q=m||{x:S.pos.x+20,z:S.pos.z,hit:5};window.Q=q;d.put(q.x+q.hit+9,q.z+3,3);d.cool=99;
window.dcam=cam=>{const p=d.pos,t=-1.15+Math.atan2(-(q.z-p.z),q.x-p.x);cam.position.set(p.x+Math.cos(t)*6.5,1.7,p.z-Math.sin(t)*6.5);cam.fov=42;cam.lookAt(p.x,1.4,p.z)};return 0})()
