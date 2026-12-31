#!/usr/bin/env python3
# python3 wheels_hook.py <site folder>   (python3 wheels_hook.py <site folder> undo  puts crowd.js back)
# Turning wheels for the light versions of the cars. Changes crowd.js only; works with or without hook.py, in either order.
# No change to models/crowd.json: at load, the parts of each light car that lie wholly inside one of its wheels are marked,
# wheels that came out lumpy in the light version are swapped for plain round ones in their own colours
# (wheel places come from the table below, read from the detailed models by test/wheels.py), and the shader turns them
# by the distance the car has rolled. The shader text changes before it is first built, so nothing is rebuilt while driving.
import sys,os,shutil
S=sys.argv[1];F=S+'/crowd.js';B=F+'.before-wheels'
if len(sys.argv)>2 and sys.argv[2]=='undo':shutil.copy(B,F);os.remove(B);print('put back');sys.exit(0)
s=open(F).read()
if 'WHEELS' in s:print('already in');sys.exit(1)
E=[
("export class Crowd{",
 """const WHEELS={'la-contessa':[3.0,0.48,-0.95,0.15,0.491,3.0,0.48,0.95,0.15,0.491,-2.6,0.48,-1.05,0.15,0.491,-2.6,0.48,1.05,0.15,0.491],'neverwas-haul':[2.45,0.32,-0.8,0.11,0.331,2.45,0.32,0.8,0.11,0.331,-0.12,0.34,-0.98,0.11,0.351,-0.9,0.34,-0.98,0.11,0.351,-1.62,0.97,-1.42,0.22,0.97,-0.12,0.34,0.98,0.11,0.351,-0.9,0.34,0.98,0.11,0.351,-1.62,0.97,1.42,0.22,0.97],'abraxas':[4.4,0.5,-1.02,0.135,0.51,4.4,0.5,1.02,0.135,0.51,-2.4,0.5,-0.96,0.275,0.512,-2.4,0.5,0.96,0.275,0.512],'golden-mean':[1.2,0.33,-0.68,0.086,0.331,1.2,0.33,0.68,0.086,0.331,-1.2,0.33,-0.64,0.086,0.331,-1.2,0.33,0.64,0.086,0.331],'robot-heart':[2.55,0.5,-1.02,0.15,0.511,2.55,0.5,1.02,0.15,0.511,-2.6,0.5,-1.0,0.15,0.511,-2.6,0.5,1.0,0.15,0.511],'el-pulpo-mecanico':[2.1,0.42,-0.8,0.13,0.431,2.1,0.42,0.8,0.13,0.431,-1.75,0.42,-0.78,0.13,0.431,-1.75,0.42,0.78,0.13,0.431],'mayan-warrior':[3.45,0.53,-1.12,0.17,0.541,3.45,0.53,1.12,0.17,0.541,-3.65,0.53,-1.1,0.17,0.541,-2.25,0.53,-1.1,0.17,0.541,-4.75,0.53,-1.1,0.17,0.541,-3.65,0.53,1.1,0.17,0.541,-2.25,0.53,1.1,0.17,0.541,-4.75,0.53,1.1,0.17,0.541],'mister-fusion':[3.16,0.49,-1.03,0.325,0.495,3.16,0.49,1.03,0.325,0.495,-3.168,0.655,-1.0,0.258,0.662,-3.168,0.655,1.0,0.258,0.662],'walking-pod':[],'baaahs':[1.969,0.505,-1.03,0.135,0.515,1.969,0.505,1.03,0.135,0.515,-1.981,0.505,-1.05,0.135,0.515,-1.981,0.505,-0.73,0.135,0.515,-1.981,0.505,1.05,0.135,0.515,-1.981,0.505,0.73,0.135,0.515],'ghost':[0.92,0.26,-0.885,0.105,0.271,0.92,0.26,0.885,0.105,0.271,-0.92,0.26,-0.885,0.105,0.271,-0.92,0.26,0.885,0.105,0.271],'valyrian-steel':[3.59,0.475,-1.078,0.176,0.478,3.59,0.475,1.078,0.176,0.478,-3.59,0.665,-1.014,0.26,0.668,-3.59,0.665,1.014,0.26,0.668],'axolotl':[2.79,0.5,-1.02,0.14,0.51,2.79,0.5,1.02,0.14,0.51,-2.8,0.5,-0.93,0.28,0.512,-2.8,0.5,0.93,0.28,0.512],'burnstream-lighthouse':[1.5,0.45,-0.93,0.18,0.461,1.5,0.45,0.93,0.18,0.461,-1.7,0.45,-0.93,0.18,0.461,-1.7,0.45,0.93,0.18,0.461],'sepia-lux':[2.5,0.39,-0.84,0.14,0.401,2.5,0.39,0.84,0.14,0.401,-2.9,0.33,-0.82,0.14,0.341,-2.9,0.33,0.82,0.14,0.341],'el-pulpo-magnifico':[1.94,0.385,-0.84,0.12,0.396,1.94,0.385,0.84,0.12,0.396,-1.94,0.385,-0.87,0.11,0.395,-1.94,0.385,-0.6,0.11,0.384,-1.94,0.385,0.87,0.11,0.395,-1.94,0.385,0.6,0.11,0.384],'lucy-escargo':[3.0,0.5,-1.0,0.135,0.51,3.0,0.5,1.0,0.135,0.51,-2.97,0.5,-1.05,0.135,0.51,-2.97,0.5,-0.72,0.135,0.51,-2.97,0.5,1.05,0.135,0.51,-2.97,0.5,0.72,0.135,0.51],'mayan-warrior-galaxyer':[8.0,0.52,-1.12,0.18,0.531,6.65,0.52,-1.12,0.18,0.531,8.0,0.52,1.12,0.18,0.531,6.65,0.52,1.12,0.18,0.531,-6.15,0.52,-1.12,0.18,0.531,-7.55,0.52,-1.12,0.18,0.531,-6.15,0.52,1.12,0.18,0.531,-7.55,0.52,1.12,0.18,0.531],'retroman':[1.18,0.27,-0.66,0.095,0.281,1.18,0.27,0.66,0.095,0.281,-1.15,0.27,-0.62,0.095,0.281,-1.15,0.27,0.62,0.095,0.281],'dont-panic':[2.275,0.405,-0.86,0.12,0.415,2.275,0.405,0.86,0.12,0.415,-2.275,0.405,-0.8,0.27,0.415,-2.275,0.405,0.8,0.27,0.415],'the-bull':[1.57,0.33,-0.765,0.103,0.328,1.57,0.33,0.765,0.103,0.328,-1.57,0.33,-0.765,0.103,0.328,-1.57,0.33,0.765,0.103,0.328],'walter':[2.35,0.7,-1.028,0.247,0.701,2.35,0.7,1.028,0.247,0.701,-2.35,0.7,-1.028,0.247,0.701,-2.35,0.7,1.028,0.247,0.701],'rhino-redemption':[1.67,0.49,-0.92,0.193,0.495,1.67,0.49,0.92,0.193,0.495,-1.67,0.49,-0.92,0.193,0.495,-1.67,0.49,0.92,0.193,0.495],'cupcake-cars':[],'maria-del-camino':[],'serpent-twins':[]};"""+"""
// Wheels of a light car. Marks the pieces of the shape that lie wholly inside a wheel, so the shader can turn them; a wheel that the
// simplifying left lumpy is swapped for a plain round one in its own colours (150 triangles). Per point: axle x, axle height (cm), 4000/height.
// W: five numbers a wheel (axle x, axle height, middle z, half width, radius). keep: wheels with at least this radius are never swapped
function wheels(q,W,keep=9){const A=q.attributes,p=A.position,n=p.count,ix=q.index;if(!ix)return null;const U=new Int32Array(n).map((_,i)=>i),f=i=>{while(U[i]!=i)i=U[i]=U[U[i]];return i};
 for(let i=0;i<ix.count;i+=3){const a=f(ix.getX(i)),b=f(ix.getX(i+1)),c=f(ix.getX(i+2));U[b]=a;U[c]=a}
 const nw=W.length/5,one=new Map();for(let i=0;i<n;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i);let w=-1;for(let k=0;k<nw;k++)if(Math.abs(z-W[k*5+2])<=W[k*5+3]+.03&&Math.hypot(x-W[k*5],y-W[k*5+1])<=W[k*5+4]*1.02+.015){w=k;break}const r=f(i),o=one.get(r);if(o==null)one.set(r,w);else if(o!=w)one.set(r,-2)}
 // how round each wheel still is, and its colours: tyre from the outer points, hub from the inner ones
 const B=12,S=Array.from({length:nw},()=>({n:0,b:new Float32Array(B),t:[0,0,0,0,0,0],h:[0,0,0,0,0,0]})),C=A.color,T=A.uv,of=new Int16Array(n).fill(-1);
 for(let i=0;i<n;i++){const w=one.get(f(i));if(w<0)continue;of[i]=w;const s=S[w],dx=p.getX(i)-W[w*5],dy=p.getY(i)-W[w*5+1],r=Math.hypot(dx,dy)/W[w*5+4],k=Math.floor((Math.atan2(dy,dx)/6.2832+.5)*B)%B;s.n++;s.b[k]=Math.max(s.b[k],r);
  const o=r>.8?s.t:r<.55?s.h:null;if(o){o[5]++;if(C){o[0]+=C.getX(i);o[1]+=C.getY(i);o[2]+=C.getZ(i)}if(T){o[3]+=T.getX(i);o[4]+=T.getY(i)}}}
 const swap=S.map((s,w)=>s.n>0&&W[w*5+4]<keep&&Math.min(...s.b)<.93),N=15,ns=swap.filter(Boolean).length,V=9*N+1,n2=n+ns*V;if(!S.some(s=>s.n))return null;
 const grow=a=>{const src=a.isInterleavedBufferAttribute?a.data.array:a.array,b=new THREE.BufferAttribute(new src.constructor(n2*a.itemSize),a.itemSize,a.normalized);for(let i=0;i<n;i++)for(let k=0;k<a.itemSize;k++)b.setComponent(i,k,a.getComponent(i,k));return b};
 const G={};for(const k in A)G[k]=grow(A[k]);const P=G.position,Nn=G.normal,Cc=G.color,Tt=G.uv,mk=new Int16Array(n2*3),tri=[];
 for(let i=0;i<ix.count;i+=3){const a=ix.getX(i),w=of[a];if(w>=0&&swap[w])continue;tri.push(a,ix.getX(i+1),ix.getX(i+2))}
 for(let i=0;i<n;i++){const w=of[i];if(w<0)continue;mk[i*3]=Math.round(W[w*5]*100);mk[i*3+1]=Math.round(W[w*5+1]*100);mk[i*3+2]=Math.round(Math.min(32000,4000/W[w*5+1]))}
 let v=n;const avg=(o,d)=>o[5]?o.slice(0,5).map(x=>x/o[5]):d;
 swap.forEach((yes,w)=>{if(!yes)return;const cx=W[w*5],cy=W[w*5+1],cz=W[w*5+2],hw=Math.max(.05,W[w*5+3]),r=W[w*5+4],sd=cz<0?-1:1,s=S[w],ty=avg(s.t,[.04,.04,.045,.92,0]),hb=avg(s.h,ty),v0=v;
  const put=(rho,th,zl,nr,nz,c,dk=1)=>{const co=Math.cos(th),si=Math.sin(th);P.setXYZ(v,cx+rho*co,cy+rho*si,cz+sd*zl);const l=Math.hypot(nr,nz)||1;if(Nn)Nn.setXYZ(v,nr/l*co,nr/l*si,sd*nz/l);if(Cc)Cc.setXYZ(v,c[0]*dk,c[1]*dk,c[2]*dk);if(Tt)Tt.setXY(v,c[3],c[4]);mk[v*3]=Math.round(cx*100);mk[v*3+1]=Math.round(cy*100);mk[v*3+2]=Math.round(Math.min(32000,4000/cy));return v++};
  const face=(a,b,c)=>{if(!Nn)return tri.push(a,b,c);const e=(i,j,k)=>(P.getComponent(j,(k+1)%3)-P.getComponent(i,(k+1)%3))*(P.getComponent(c,(k+2)%3)-P.getComponent(i,(k+2)%3))-(P.getComponent(j,(k+2)%3)-P.getComponent(i,(k+2)%3))*(P.getComponent(c,(k+1)%3)-P.getComponent(i,(k+1)%3));let d=0;for(let k=0;k<3;k++)d+=e(a,b,k)*(Nn.getComponent(a,k)+Nn.getComponent(b,k)+Nn.getComponent(c,k));d<0?tri.push(a,c,b):tri.push(a,b,c)};
  const ring=[[.9,-1,.5,-.85],[1,-.6,.9,-.4],[1,.6,.9,.4],[.9,1,.5,.85],[.58,.92,.2,.98]].map(([a,z,nr,nz])=>{const at=v;for(let i=0;i<N;i++)put(r*a,i/N*6.2832,hw*z,nr,nz,ty);return at});
  for(let k=0;k<4;k++)for(let i=0;i<N;i++){const j=(i+1)%N,a=ring[k]+i,b=ring[k]+j,c=ring[k+1]+i,d=ring[k+1]+j;face(a,b,c);face(b,d,c)}
  const cap=v;for(let i=0;i<N;i++)put(r*.9,i/N*6.2832,-hw,0,-1,ty);const cc=put(0,0,-hw,0,-1,ty);for(let i=0;i<N;i++)face(cap+i,cap+(i+1)%N,cc);
  // the hub: a shallow dish with five darker wedges, so that the turning shows
  for(let i=0;i<N;i++){const dk=i%3==0?.5:1,a=put(r*.58,i/N*6.2832,hw*.92,0,1,hb,dk),b=put(r*.58,(i+1)/N*6.2832,hw*.92,0,1,hb,dk),c=put(0,0,hw*.7,0,1,hb,dk);face(a,b,c)}});
 for(const k in G)q.setAttribute(k,G[k]);q.setIndex(new THREE.BufferAttribute(n2>65535?new Uint32Array(tri):new Uint16Array(tri),1));q.setAttribute('aWh',new THREE.BufferAttribute(mk,3));return{swapped:ns,of:nw}}
// wheels that keep their own shape whatever happens (radius from which on)
const OWN={'neverwas-haul':.6};
export class Crowd{"""),
("q.setAttribute('position',plain(q.attributes.position,m.matrixWorld));dress(m,r,seen);",
 "q.setAttribute('position',plain(q.attributes.position,m.matrixWorld));{const W=WHEELS[c.id],a=m.material.name=='far'&&W&&W.length&&wheels(q,W,OWN[c.id]);if(a){r.wheels=a;const b=new THREE.InstancedBufferAttribute(new Float32Array(cap),1);b.setUsage(THREE.DynamicDrawUsage);q.setAttribute('iRoll',b);r.roll=b;r.dist=new Float32Array(cap);r.at=new Float32Array(cap*2).fill(1e9)}}dress(m,r,seen);"),
("for(const s of r.mesh)s.setMatrixAt(r.k,M);",
 "for(const s of r.mesh)s.setMatrixAt(r.k,M);if(r.roll){const k=r.k,dx=x-r.at[k*2],dz=z-r.at[k*2+1];if(dx*dx+dz*dz<9){r.dist[k]+=dx*Math.cos(h)-dz*Math.sin(h);if(Math.abs(r.dist[k])>4e4)r.dist[k]=0}r.at[k*2]=x;r.at[k*2+1]=z;r.roll.array[k]=r.dist[k]}"),
("end(){for(const r of this.rigs)if(r)for(const s of r.mesh){s.count=r.k;s.visible=r.k>0;if(r.k)s.instanceMatrix.needsUpdate=true}}",
 "end(){for(const r of this.rigs)if(r){for(const s of r.mesh){s.count=r.k;s.visible=r.k>0;if(r.k)s.instanceMatrix.needsUpdate=true}if(r.roll&&r.k){r.roll.clearUpdateRanges();r.roll.addUpdateRange(0,r.k);r.roll.needsUpdate=true}}}"),
("export const farVertex=s=>s.replace(",
 """// wheels: marked points turn about their axle by the distance rolled
const spin=s=>s.replace('#include <common>','#include <common>\\nattribute vec3 aWh;attribute float iRoll;').replace('#include <beginnormal_vertex>','#include <beginnormal_vertex>\\nfloat wA_=-iRoll*aWh.z/4000.;mat2 wR_=mat2(cos(wA_),sin(wA_),-sin(wA_),cos(wA_));if(aWh.z>0.)objectNormal.xy=wR_*objectNormal.xy;').replace('#include <begin_vertex>','#include <begin_vertex>\\nif(aWh.z>0.){vec2 wc_=aWh.xy*.01;transformed.xy=wc_+wR_*(transformed.xy-wc_);}');
export const farVertex=s_=>spin(s_).replace("""),
]
for a,b in E:
    if s.count(a)!=1:print('not found, nothing changed:',a[:60]);sys.exit(1)
for a,b in E:s=s.replace(a,b)
shutil.copy(F,B);open(F,'w').write(s);print('wheels in',F,'(+%d bytes)'%(len(s)-os.path.getsize(B)))
