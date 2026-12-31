// The parked bikes know about cars: a car that touches one pushes it aside and it falls over. The car itself feels nothing.
// The first ones are drawn by night.js (life.pk), the rest stand in the world as instances. Far away and out of sight they are put back.
import * as THREE from 'three';
const {hypot,cos,sin,abs,min,max,sign,floor}=Math,CELL=16,key=(x,z)=>(floor(x/CELL)+500)*1000+floor(z/CELL)+500,LIE=1.28;
export function makeBikes(world,root){const items=[],grid=new Map(),busy=new Set(),out=new Set(),was=new Map(),near_=[];let life=null,off=false,tb=0;
 const A=new THREE.Matrix4(),B=new THREE.Matrix4(),D=new THREE.Matrix4(),v=new THREE.Vector3(),id=(x,z)=>x.toFixed(3)+','+z.toFixed(3),by={},shade={};
 for(const c of world.casters)if(c.bike)c.p.forEach((q,i)=>(by[id(q[0],q[1])]||=[]).push([c.im,i,q]));for(const s of root.stat)if(s.k&&s.k.id=='bike')shade[id(s.x,s.z)]=s;
 const cell=it=>{const k=key(it.x,it.z);if(k==it.k)return;if(it.k!=null){const a=grid.get(it.k);a.splice(a.indexOf(it),1)}it.k=k;let a=grid.get(k);if(!a)grid.set(k,a=[]);a.push(it)};
 const make=(x,z,h)=>({x,z,h,l:0,hx:x,hz:z,hh:h,vx:0,vz:0,vh:0,vl:0,to:0});
 world.bikes.forEach((e,i)=>{const it=make(e.p.x,e.p.z,e.r||0),k=id(it.x,it.z);it.n=i;it.refs=(by[k]||[]).map(r=>[...r,null]);it.s=shade[k];items.push(it);cell(it)});
 // every bike within reach of a place, for whoever steers
 const near=(x,z)=>{near_.length=0;for(let i=-1;i<2;i++)for(let j=-1;j<2;j++){const a=grid.get(key(x+i*CELL,z+j*CELL));if(a)for(const it of a)if(!it.p||!it.p.off)near_.push(it)}return near_};
 world.near=(x,z)=>wet()?[]:near(x,z);world.allBikes=()=>wet()?[]:items;const wet=()=>!!(world.plain[0]&&world.plain[0].position.y<-.4);
 function show(it){if(it.p){const p=it.p;p.x=it.x;p.z=it.z;p.h=it.h;p.lean=it.l||.16;life.bikeAt(p.r,p.x,p.z,p.h,p.lean,0,p.cr||0,.8*p.wf,p.wf)}
  else if(it.refs.length){A.makeRotationY(it.hh).setPosition(it.hx,0,it.hz).invert();B.makeRotationX(it.l);D.makeRotationY(it.h).setPosition(it.x,0,it.z).multiply(B).multiply(A);for(const r of it.refs){const[im,i,q]=r;if(!r[3]){r[3]=new THREE.Matrix4();im.getMatrixAt(i,r[3]);if(!im.userData.wide){im.userData.wide=1;im.boundingSphere.radius+=12}}im.setMatrixAt(i,B.multiplyMatrices(D,r[3]));im.instanceMatrix.addUpdateRange(i*16,16);im.instanceMatrix.needsUpdate=true;q[0]=it.x;q[1]=it.z}
   if(it.s){it.s.x=it.x;it.s.z=it.z;it.s.r=it.h;root.dirty=true}}}
 // how far a point is outside a car's body, and which way is out
 const gap=(x,z,c)=>{const dx=x-c.x,dz=z-c.z,lx=dx*c.c-dz*c.s-c.box[0],lz=dx*c.s+dz*c.c,qx=abs(lx)-c.box[1],qz=abs(lz)-c.box[2];let nx=0,nz=0,d;if(qx>0||qz>0){const a=max(qx,0),b=max(qz,0);d=hypot(a,b);nx=a/d*sign(lx);nz=b/d*sign(lz)}else if(qx>qz){d=qx;nx=sign(lx)||1}else{d=qz;nz=sign(lz)||1}return[d,nx*c.c+nz*c.s,-nx*c.s+nz*c.c,lz]};
 function touch(it,c){let best=null,pen=0;const a=cos(it.h),b=-sin(it.h);for(const[o,r]of[[0,.35],[.78,.2],[-.78,.2]]){const g=gap(it.x+a*o,it.z+b*o,c);if(r-g[0]>pen){pen=r-g[0];best=g}}if(!best)return;
  const[,nx,nz,lz]=best;it.x+=nx*(pen+.01);it.z+=nz*(pen+.01);busy.add(it);out.add(it);if(c.jump||c.v<.05)return; // a car was put down on top of it: it simply stands beside
  const push=c.vx*nx+c.vz*nz,have=it.vx*nx+it.vz*nz,want=max(0,push)*1.08+.5;if(have<want){it.vx+=nx*(want-have);it.vz+=nz*(want-have)}
  // off to the side, not along in front of the car
  if(push>.5*c.v&&c.v>.5){const sd=lz<0?-1:1,tx=c.s*sd,tz=c.c*sd,h=it.vx*tx+it.vz*tz,w=.45*c.v+1;if(h<w){it.vx+=tx*(w-h);it.vz+=tz*(w-h)}}
  if(!it.to){it.to=(sign(nx*sin(it.h)+nz*cos(it.h))||1)*LIE;it.vl=sign(it.to)*(1+min(3,c.v*.4));it.vh=(lz<0?1:-1)*min(3,.4+c.v*.3)}}
 function home(it){Object.assign(it,{x:it.hx,z:it.hz,h:it.hh,l:0,vx:0,vz:0,vh:0,vl:0,to:0});show(it);cell(it);out.delete(it);busy.delete(it)}
 // cars: {x,z,h,box} each frame, cam: the camera. l: night.js, once it is there
 function step(dt,cars,cam,l){if(l&&l!=life){life=l;l.pk.forEach((p,i)=>{const it=items[i];if(it){it.p=p;if(out.has(it))show(it)}});for(const p of l.ex){const it=make(p.x,p.z,p.h);it.p=p;it.ex=1;it.refs=[];items.push(it);cell(it)}}
  if(life)for(const it of items)if(it.ex&&(it.p.x!=it.x||it.p.z!=it.z)){Object.assign(it,make(it.p.x,it.p.z,it.p.h));it.p.lean=.16;cell(it);out.delete(it);busy.delete(it)}
  if(wet()){for(const it of[...out])if(!it.ex)home(it);return}
  for(const[k,c]of cars){let w=was.get(k);if(!w)was.set(k,w={x:c.x,z:c.z});const dx=c.x-w.x,dz=c.z-w.z;w.x=c.x;w.z=c.z;c.jump=hypot(dx,dz)>4;c.vx=c.jump?0:dx/dt;c.vz=c.jump?0:dz/dt;c.v=hypot(c.vx,c.vz);c.c=cos(c.h);c.s=sin(c.h);if(c.v<.02&&w.ok){continue}w.ok=c.v<.02;const r=c.box[1]+abs(c.box[0])+2;for(const it of near(c.x,c.z))if(abs(it.x-c.x)<r&&abs(it.z-c.z)<r)touch(it,c)}
  for(const it of busy){const s=hypot(it.vx,it.vz);it.x+=it.vx*dt;it.z+=it.vz*dt;const k=s?max(0,s-6.5*dt)/s:0;it.vx*=k;it.vz*=k;it.h+=it.vh*dt;it.vh*=Math.exp(-3*dt);
   if(it.to){const q=sign(it.to);it.vl+=q*(2+8*abs(sin(it.l)))*dt;it.l+=it.vl*dt;if(it.l*q>=LIE){it.l=it.to;it.vl=abs(it.vl)>1?-it.vl*.22:0}}
   for(const o of world.solid){const dx=it.x-o[0],dz=it.z-o[1],m=o[2]+.35;if(abs(dx)<m&&abs(dz)<m){const l=hypot(dx,dz)||1;if(l<m){it.x+=dx/l*(m-l);it.z+=dz/l*(m-l)}}}
   cell(it);show(it);if(s<.02&&abs(it.vh)<.05&&(!it.to||it.l==it.to&&!it.vl)){it.vx=it.vz=it.vh=0;busy.delete(it)}}
  if((tb+=dt)>2){tb=0;cam.getWorldDirection(v);for(const it of[...out]){if(it.ex||busy.has(it))continue;const f=(x,z)=>{const dx=x-cam.position.x,dz=z-cam.position.z,l=hypot(dx,dz);return l>220||l>50&&dx*v.x+dz*v.z<0};if(f(it.x,it.z)&&f(it.hx,it.hz)&&cars.every(([,c])=>hypot(c.x-it.hx,c.z-it.hz)>c.box[1]+4))home(it)}}}
 return{items,near,tick(dt,cars,cam,l){if(off)return;try{step(dt,cars,cam,l)}catch(e){off=true;console.error(e)}}}}
