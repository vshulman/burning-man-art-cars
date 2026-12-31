// The parked bikes know about cars: one that a car is about to reach dissolves just before. Nothing falls over. Once nobody looks, it is back.
// The first ones are drawn by night.js (life.pk), the rest stand in the world as instances (aF: how much of one is there).
import * as THREE from 'three';
const {hypot,cos,sin,abs,min,max,sign,floor}=Math,CELL=16,key=(x,z)=>(floor(x/CELL)+500)*1000+floor(z/CELL)+500,FADE=.35;
export function makeBikes(world,root){const items=[],grid=new Map(),busy=new Set(),out=new Set(),was=new Map(),near_=[];let life=null,off=false,tb=0;
 const ZERO=new THREE.Matrix4().makeScale(0,0,0),v=new THREE.Vector3(),id=(x,z)=>x.toFixed(3)+','+z.toFixed(3),by={},shade={};
 for(const c of world.casters)if(c.bike)c.p.forEach((q,i)=>(by[id(q[0],q[1])]||=[]).push([c.im,i,q]));for(const s of root.stat)if(s.k&&s.k.id=='bike')shade[id(s.x,s.z)]=s;
 const cell=it=>{const k=key(it.x,it.z);if(k==it.k)return;if(it.k!=null){const a=grid.get(it.k);a.splice(a.indexOf(it),1)}it.k=k;let a=grid.get(k);if(!a)grid.set(k,a=[]);a.push(it)};
 const make=(x,z,h)=>({x,z,h,f:1,go:0});
 world.bikes.forEach((e,i)=>{const it=make(e.p.x,e.p.z,e.r||0),k=id(it.x,it.z);it.n=i;it.refs=(by[k]||[]).map(r=>[...r,null]);it.s=shade[k];items.push(it);cell(it)});
 // every bike within reach of a place, for whoever steers
 const near=(x,z)=>{near_.length=0;for(let i=-1;i<2;i++)for(let j=-1;j<2;j++){const a=grid.get(key(x+i*CELL,z+j*CELL));if(a)for(const it of a)if(!it.go&&(!it.p||!it.p.off))near_.push(it)}return near_};
 world.near=(x,z)=>wet()?[]:near(x,z);world.allBikes=()=>wet()?[]:items.filter(i=>!i.go);const wet=()=>!!(world.plain[0]&&world.plain[0].position.y<-.4);
 function show(it){const f=it.f;if(it.p){const p=it.p;life.bikeAt(p.r,p.x,p.z,p.h,p.lean,0,p.cr||0,.8*p.wf*f,p.wf*f)}
  else{for(const r of it.refs){const[im,i]=r,a=im.geometry.attributes.aF;if(!r[3]){r[3]=new THREE.Matrix4();im.getMatrixAt(i,r[3])}if(a){a.setX(i,f);a.needsUpdate=true}im.setMatrixAt(i,f>0?r[3]:ZERO);im.instanceMatrix.needsUpdate=true}
   if(it.s&&(f>.5)!=!it.sh){it.sh=f<=.5;it.s.x=f>.5?it.x:9e4;root.dirty=true}}}
 // how far a point is outside a car's body
 const gap=(x,z,c)=>{const dx=x-c.x,dz=z-c.z,qx=abs(dx*c.c-dz*c.s-c.box[0])-c.box[1],qz=abs(dx*c.s+dz*c.c)-c.box[2];return qx>0||qz>0?hypot(max(qx,0),max(qz,0)):max(qx,qz)};
 // on the way of a car: where that stands now, or will in half a second
 function touch(it,c){let g=9;const a=cos(it.h),b=-sin(it.h);for(const o of[0,.78,-.78])for(const t of c.jump?[0]:[0,.25,.5])g=min(g,gap(it.x+a*o-c.vx*t,it.z+b*o-c.vz*t,c)-.25);if(g>.3)return;it.go=1;out.add(it);if(c.jump){it.f=0;show(it);gone(it)}else busy.add(it)}
 const gone=it=>{busy.delete(it);if(it.ex)it.p.off=1};
 function home(it){it.f=1;it.go=0;show(it);out.delete(it);busy.delete(it)}
 // cars: {x,z,h,box} each frame, cam: the camera. l: night.js, once it is there
 function step(dt,cars,cam,l){if(l&&l!=life){life=l;l.pk.forEach((p,i)=>{const it=items[i];if(it){it.p=p;if(out.has(it))show(it)}});for(const p of l.ex){const it=make(p.x,p.z,p.h);it.p=p;it.ex=1;it.refs=[];items.push(it);cell(it)}}
  if(life)for(const it of items)if(it.ex&&(it.p.x!=it.x||it.p.z!=it.z)){Object.assign(it,make(it.p.x,it.p.z,it.p.h));cell(it);out.delete(it);busy.delete(it)}
  if(wet()){for(const it of[...out])if(!it.ex)home(it);return}
  for(const[k,c]of cars){let w=was.get(k);const neu=!w;if(!w)was.set(k,w={x:c.x,z:c.z});const dx=c.x-w.x,dz=c.z-w.z;w.x=c.x;w.z=c.z;c.jump=neu||hypot(dx,dz)>4;c.vx=c.jump?0:dx/dt;c.vz=c.jump?0:dz/dt;c.v=hypot(c.vx,c.vz);c.c=cos(c.h);c.s=sin(c.h);if(!c.jump&&c.v<.02&&w.ok)continue;w.ok=c.v<.02;const r=c.box[1]+abs(c.box[0])+2+c.v*.5;for(const it of near(c.x,c.z))if(abs(it.x-c.x)<r&&abs(it.z-c.z)<r)touch(it,c)}
  for(const it of busy){it.f=max(0,it.f-dt/FADE);show(it);if(!it.f)gone(it)}
  if((tb+=dt)>2){tb=0;cam.getWorldDirection(v);for(const it of[...out]){if(it.ex||busy.has(it))continue;const f=(x,z)=>{const dx=x-cam.position.x,dz=z-cam.position.z,l=hypot(dx,dz);return l>220||l>50&&dx*v.x+dz*v.z<0};if(f(it.x,it.z)&&cars.every(([,c])=>hypot(c.x-it.x,c.z-it.z)>c.box[1]+abs(c.box[0])+6))home(it)}}}
 return{items,near,tick(dt,cars,cam,l){if(off)return;try{step(dt,cars,cam,l)}catch(e){off=true;console.error(e)}}}}
