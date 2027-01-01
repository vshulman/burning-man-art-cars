// Banks of portable toilets, two rows back to back, scenery. The places are our own, picked to be clear of the art, the lamps and the start.
// One bank is one mesh: a detailed one close by, a light one farther off, each drawn for all banks at once.
import * as THREE from 'three';
import {haze,shared,enter} from './sky.js';
import {dusty} from './root.js';
import {again,prebuild,next} from './load.js';
// x, z: place on the playa as it is now (not the old size), r: how the row is turned, n: toilets in a row, c: main colour, o: colour of the odd ones
const GREEN='#02373a',BLUE='#0b3d80',GREY='#4b4e50',SAND='#a2753a';
export const BANKS=[
 {id:'man',x:64,z:32,r:2.84,n:16,c:GREEN,o:BLUE},
 {id:'inner-1',x:245,z:156,r:0.8,n:16,c:BLUE,o:GREEN},
 {id:'inner-2',x:-249,z:119,r:2.31,n:16,c:GREEN,o:BLUE},
 {id:'inner-3',x:-179,z:-215,r:0.69,n:12,c:GREY,o:BLUE},
 {id:'temple',x:-126,z:-579,r:2.51,n:16,c:BLUE,o:SAND},
 {id:'deep-1',x:579,z:-670,r:1.19,n:12,c:GREEN,o:GREY},
 {id:'deep-2',x:-227,z:-939,r:1.36,n:12,c:GREY,o:GREEN}];
const PITCH=1.185,NEAR=48,half=n=>n*PITCH/2,poles=n=>[[-half(n)-.45,.95],[half(n)+.45,-.95]],TOP=6.35;
const put=(b,x,z)=>{const c=Math.cos(b.r),s=Math.sin(b.r);return[b.x+x*c+z*s,b.z-x*s+z*c]};
// bikes left in front of the doors, for world.js
let sd=11;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
export const bikes=BANKS.flatMap(b=>Array.from({length:b.n>12?7:4},()=>{const[x,z]=put(b,(rnd()-.5)*half(b.n)*1.9,(rnd()<.5?-1:1)*(3.6+rnd()*2.4));return{p:new THREE.Vector3(x,0,z),r:rnd()*6.283,k:new THREE.Color().setHSL(rnd(),.15+rnd()*.5,.25+rnd()*.35)}}));
// height of the front's upper edge, across the unit: round, peaked, narrow round
const EDGE=[x=>2.215-.150*(x/.55)**2,x=>2.225-.165*Math.max(0,(Math.abs(x)-.09)/.46),x=>2.195-.120*(x/.55)**2];
function bank(n,fine){sd=n*97+5;const P=[],N=[],U=[],C=[],I=[],A=new THREE.Vector3(),B=new THREE.Vector3(),M=new THREE.Matrix4(),E=new THREE.Euler();let col=[1,1,1],mix=0,sdv=0;
 const v=(p,nn,u,ao,em)=>{A.set(...p).applyMatrix4(M);P.push(A.x,A.y,A.z);B.copy(nn).transformDirection(M);N.push(B.x,B.y,B.z);U.push(u[0],u[1]);C.push(...col);I.push(mix,ao,em,sdv)};
 // a flat piece with four corners in order; out: which way it looks. nn: normals of its own
 const quad=(q,out,uv,ao=1,em=0,nn)=>{const a=new THREE.Vector3(...q[0]),e=new THREE.Vector3(...q[1]).sub(a),f=new THREE.Vector3(...q[2]).sub(a),g=new THREE.Vector3().crossVectors(e,f);if(g.lengthSq()<1e-12)g.crossVectors(f,new THREE.Vector3(...q[3]).sub(a));g.normalize();const flip=g.dot(out)<0;if(flip)g.negate();const o=flip?[0,2,1,0,3,2]:[0,1,2,0,2,3];uv=uv||[[.5,.97],[.5,.97],[.5,.97],[.5,.97]];for(const i of o)v(q[i],nn?nn[i]:g,uv[i],Array.isArray(ao)?ao[i]:ao,em)};
 const X=new THREE.Vector3(1,0,0),Y=new THREE.Vector3(0,1,0),Z=new THREE.Vector3(0,0,1),neg=a=>a.clone().negate();
 const box=(x0,x1,y0,y1,z0,z1,ao=1,em=0,floor)=>{quad([[x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1]],Z,null,ao,em);quad([[x0,y0,z0],[x1,y0,z0],[x1,y1,z0],[x0,y1,z0]],neg(Z),null,ao,em);quad([[x1,y0,z0],[x1,y0,z1],[x1,y1,z1],[x1,y1,z0]],X,null,ao,em);quad([[x0,y0,z0],[x0,y0,z1],[x0,y1,z1],[x0,y1,z0]],neg(X),null,ao,em);if(!floor)quad([[x0,y1,z0],[x1,y1,z0],[x1,y1,z1],[x0,y1,z1]],Y,null,ao,em)};
 const tube=(x,z,y0,y1,r,k,ao=1,em=0,cap=1)=>{for(let i=0;i<k;i++){const a=i/k*6.2832,b=(i+1)/k*6.2832,p=[Math.cos(a),Math.sin(a)],q=[Math.cos(b),Math.sin(b)],na=new THREE.Vector3(p[0],0,p[1]),nb=new THREE.Vector3(q[0],0,q[1]);quad([[x+p[0]*r,y0,z+p[1]*r],[x+q[0]*r,y0,z+q[1]*r],[x+q[0]*r,y1,z+q[1]*r],[x+p[0]*r,y1,z+p[1]*r]],na,null,ao,em,[na,nb,nb,na]);if(cap)quad([[x,y1,z],[x+p[0]*r,y1,z+p[1]*r],[x+q[0]*r,y1,z+q[1]*r],[x,y1,z]],Y,null,ao,em)}};
 const own=(c,m=1)=>{col=c;mix=m},D=.575;
 // what kinds stand next to each other: mostly runs of the same one, as they come off the truck. Everything by chance is settled first, so that both versions of a bank show the same
 const R2=(a,b)=>a+rnd()*(b-a),units=[];for(const row of[0,1]){let kind=Math.floor(rnd()*3),run=0;const gape=row?Math.floor(R2(4,n-4)):0;for(let i=0;i<n;i++){if(run--<=0){kind=Math.floor(rnd()*3);run=1+Math.floor(rnd()*5)}
   const u={row,i,kind,odd:rnd()<.09||row==0&&i==0,lean:[(rnd()-.5)*.012,(rnd()-.5)*.022,(rnd()-.5)*.014],x:(rnd()-.5)*.03,z:(rnd()-.5)*.07,seed:rnd(),gape:i==gape?(row?R2(.35,.6):1.95):0,s:[]};
   // signs, stickers, scribbles: [square in the picture, x, y, width, height, turn]
   const mid=kind==1?.19:.24,put=(c,y,w,g=w,x=(rnd()-.5)*.10,t=(rnd()-.5)*.09)=>u.s.push([c,x,y,w,g,t]);let q=rnd();
   if(q<.50)put(0,R2(1.56,1.74),R2(.22,.27));else if(q<.66)put(1,R2(1.50,1.72),R2(.22,.27));else if(q<.78)put(2,R2(1.52,1.72),R2(.22,.27));else if(q<.86)put(5,R2(1.50,1.68),.27,.27,0,(rnd()-.5)*.5);
   if(rnd()<.24)put(rnd()<.5?8:9,R2(.72,.98),.40,.72,(rnd()-.5)*.08,(rnd()-.5)*.25);
   if(rnd()<.52)put([3,7,4,3][Math.floor(rnd()*4)],R2(1.22,1.42),R2(.13,.19));if(rnd()<.30)put([6,14,15,5][Math.floor(rnd()*4)],R2(.86,1.30),R2(.11,.20),undefined,(rnd()-.5)*.28,(rnd()-.5)*.9);
   if(rnd()<.16)put(rnd()<.5?12:13,R2(1.02,1.40),R2(.22,.34),undefined,(rnd()-.5)*.14,(rnd()-.5)*.5);if(rnd()<.22)put(14,R2(.60,1.6),R2(.10,.18),undefined,(rnd()-.5)*.3,rnd()*3);units.push(u)}}
 for(const{row,i,kind,odd,lean,x:ux,z:uz,seed,gape,s:stuck}of units){sdv=seed;const end0=i==0,end1=i==n-1;E.set(...lean);M.makeRotationFromEuler(E);const T=new THREE.Matrix4().makeTranslation(-half(n)+(i+.5)*PITCH+ux,0,D+.13+uz);M.premultiply(T);if(row)M.premultiply(new THREE.Matrix4().makeRotationY(Math.PI));
  const h=EDGE[kind],K=fine?10:kind==1?4:4,xs=[];for(let k=0;k<=K;k++)xs.push(-.55+1.1*k/K);
   const uv=(x,y)=>[(kind*512+Math.min(510,Math.max(2,(x/1.1+.5)*512)))/2048,Math.min(.998,y*440/1024)],us=(z,y)=>[(1536+3+(z/(2*D)+.5)*250)/2048,Math.min(.99,y*440/1024)];
   own([.5,.5,.5],odd?.5:0); // .5: takes the bank's second colour
   for(let k=0;k<K;k++){const a=xs[k],b=xs[k+1];quad([[a,.09,D],[b,.09,D],[b,h(b),D],[a,h(a),D]],Z,[uv(a,.09),uv(b,.09),uv(b,h(b)),uv(a,h(a))])}
   const e0=row?end1:end0,ys=2.07;for(const s of[-1,1]){const open=s<0?end0:end1;if(!fine&&!open)continue;quad([[s*.55,.09,-D],[s*.55,.09,D],[s*.55,ys,D],[s*.55,ys,-D]],s<0?neg(X):X,[us(-D,.09),us(D,.09),us(D,ys),us(-D,ys)],open?1:[.05,.30,.34,.06])}
   if(fine)quad([[-.55,.09,-D],[.55,.09,-D],[.55,ys,-D],[-.55,ys,-D]],neg(Z),[us(-D,.09),us(D,.09),us(D,ys),us(-D,ys)],.12);
   // the roof: a pale shell with a thick rim, higher in the middle
   own([.60,.59,.54]);const W=.565,rim=fine?.075:.09,st=fine?[[D+.035,0],[D-.02,.030],[D-.25,.055],[-D+.25,.055],[-D+.02,.030],[-D-.035,0]]:[[D+.035,0],[0,.055],[-D-.035,0]],y=(x,q)=>h(x*.55/W)+.035+q*(1-.75*(x/W)**2),rx=xs.map(x=>x*W/.55),nr=(x,j)=>{const e=.02,a=(y(Math.min(W,x+e),st[j][1])-y(Math.max(-W,x-e),st[j][1]))/(Math.min(W,x+e)-Math.max(-W,x-e)),s=j==0?.5:j==st.length-1?-.5:0;return new THREE.Vector3(-a,1,s).normalize()};
   for(let j=0;j<st.length-1;j++)for(let k=0;k<K;k++){const a=rx[k],b=rx[k+1],[z0,q0]=st[j],[z1,q1]=st[j+1];quad([[a,y(a,q0),z0],[b,y(b,q0),z0],[b,y(b,q1),z1],[a,y(a,q1),z1]],Y,null,1,0,[nr(a,j),nr(b,j),nr(b,j+1),nr(a,j+1)])}
   for(let k=0;k<K;k++){const a=rx[k],b=rx[k+1],z=D+.035;quad([[a,y(a,0)-rim,z],[b,y(b,0)-rim,z],[b,y(b,0),z],[a,y(a,0),z]],Z);if(fine)quad([[a,y(a,0)-rim,z],[b,y(b,0)-rim,z],[b,y(b,0)-rim,D-.01],[a,y(a,0)-rim,D-.01]],neg(Y),null,.35)}
   for(const s of[-1,1])if(fine||(s<0?end0:end1))quad([[s*W,y(W,0)-rim,-D-.03],[s*W,y(W,0)-rim,D+.035],[s*W,y(W,0)+.004,D+.035],[s*W,y(W,0)+.004,-D-.03]],s<0?neg(X):X,null,(s<0?end0:end1)?1:.4);
   if(fine){own([.045,.047,.048]);for(const s of[-1,1])box(s*.43-.06,s*.43+.06,0,.10,-D+.02,D+.02,.75,0,1);
    own([.16,.165,.165]);tube(.40,-.42,2.05,2.40,.045,8);tube(.40,-.42,2.40,2.43,.065,8);
    if(!gape){own([.02,.02,.02]);box(.305,.335,1.00,1.13,D+.012,D+.040)}
   }
   const own0=()=>own([.5,.5,.5],odd?.5:0),dec=(c,m=4)=>{const x=1792+(c%2)*128+m,y=Math.floor(c/2)*128+m,t=c==8||c==9?2:1;return[[x/2048,1-(y+128*t-2*m)/1024],[(x+128-2*m)/2048,1-y/1024]]};
   own0();if(!gape)stuck.forEach(([c,x,y,w,g,t],q)=>{if(!fine&&(q>2||w*g<.03))return;const[a,b]=dec(c),z=D+(fine?.005+q*.0025:.018+q*.004),cc=Math.cos(t),ss=Math.sin(t),pt=(k,l)=>[x+k*w/2*cc-l*g/2*ss,y+k*w/2*ss+l*g/2*cc,z];quad([pt(-1,-1),pt(1,-1),pt(1,1),pt(-1,1)],Z,[a,[b[0],a[1]],b,[a[0],b[1]]])});
   for(const s of[-1,1])if(s<0?end0:end1){const[a,b]=dec(seed<.5?0:1),x=s*(fine?.558:.57),y=1.2+seed*.3,z=(seed-.5)*.5,w=.14,q=s<0?w:-w;quad([[x,y-w,z-q],[x,y-w,z+q],[x,y+w,z+q],[x,y+w,z-q]],s<0?neg(X):X,[a,[b[0],a[1]],b,[a[0],b[1]]])}
   // a door left open: the dark inside, and the leaf turned on its hinges
   if(gape){const a=-.385,w=.77,K2=fine?6:2,tp=x=>Math.min(h(x)-.10,2.03-.09*(x/.385)**2),co=Math.cos(gape),si=Math.sin(gape),z=D+(fine?.006:.02);
    for(let k=0;k<K2;k++){const x0=a+w*k/K2,x1=a+w*(k+1)/K2;own([.0002,.004,.005]);quad([[x0,.125,z],[x1,.125,z],[x1,tp(x1),z],[x0,tp(x0),z]],Z,null,[1,1,.35,.35]);
     const L=(x,y,o)=>[a+(x-a)*co+si*o,y,z+.004+(x-a)*si-co*o],q=o=>[L(x0,.125,o),L(x1,.125,o),L(x1,tp(x1),o),L(x0,tp(x0),o)],N2=new THREE.Vector3(-si,0,co);own0();quad(q(0),N2,[uv(x0,.125),uv(x1,.125),uv(x1,tp(x1)),uv(x0,tp(x0))]);quad(q(.03),neg(N2),[[.9,.999],[.9,.999],[.9,.999],[.9,.999]].map(()=>[(1792+8)/2048,1-(13.5*128/2+4)/1024]),.7)}}
   // the dark under the floor between the skids, set back a little, and the dust that has gathered against the foot
   own([.055,.046,.036]);const f0=.50,b0=-D;quad([[-.56,-.02,D-.05],[.56,-.02,D-.05],[.56,.10,D-.05],[-.56,.10,D-.05]],Z,null,[.10,.10,.5,.5]);for(const s of[-1,1])if(s<0?end0:end1)quad([[s*f0,-.02,b0],[s*f0,-.02,D-.05],[s*f0,.10,D-.05],[s*f0,.10,b0]],s<0?neg(X):X,null,[.10,.10,.5,.5]);
   if(fine){const r=k=>{const q=Math.sin((seed*9+k)*43.7+row*3.1)*.5+.5;return q*q};own([.40,.335,.255]);const Kd=6,hh=[],oo=[];for(let k=0;k<=Kd;k++){const e=k==0||k==Kd?0:k;hh.push(e?.012+.055*r(e):.012);oo.push(e?.05+.10*r(e+9):.06)}for(let k=0;k<Kd;k++){const x0=-.592+1.184*k/Kd,x1=-.592+1.184*(k+1)/Kd,nu=new THREE.Vector3(0,1,.35).normalize(),n0=new THREE.Vector3(0,1,.02).normalize();quad([[x0,-.004,D+oo[k]],[x1,-.004,D+oo[k+1]],[x1,hh[k+1],D-.03],[x0,hh[k],D-.03]],Y,null,[1,1,.55,.55],0,[n0,n0,nu,nu])}}
   sdv=0}
 // the two light poles: a wooden post, a thin steel pipe on top, a small solar panel, the battery boxes, the lamp
 M.identity();for(const[x,z]of poles(n)){own([.42,.31,.185]);box(x-.05,x+.05,0,3.95,z-.05,z+.05);own([.40,.41,.41]);tube(x+.065,z,3.5,TOP-.1,.017,fine?6:3,1,0,0);
  if(fine){own([.62,.62,.60]);box(x-.07,x+.07,1.55,1.86,z+.05,z+.13);box(x+.05,x+.13,1.22,1.46,z-.06,z+.06);own([.30,.31,.31]);const s=[[x-.24,3.0,z+.34],[x+.24,3.0,z+.34],[x+.24,3.24,z+.05],[x-.24,3.24,z+.05]];quad(s,new THREE.Vector3(0,1,1));quad(s,new THREE.Vector3(0,-1,-1),null,.4);own([.010,.014,.035]);quad(s.map(([a,b,c])=>[x+(a-x)*.93,b+.006+(3.12-b)*.07,c+(z+.195-c)*.07+.004]),new THREE.Vector3(0,1,1));own([.05,.05,.05]);tube(x+.065,z,TOP-.12,TOP-.03,.045,8)}
  own([.10,.16,.30]);tube(x+.065,z,TOP-.03,TOP+.07,.05,fine?8:4,1,1)}
 const g=new THREE.BufferGeometry(),f=(k,a,s)=>g.setAttribute(k,new THREE.BufferAttribute(a,s,true));g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));f('normal',new Int8Array(N.map(x=>Math.round(x*127))),3);g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));f('aC',new Uint8Array(C.map(x=>Math.round(Math.sqrt(x)*255))),3);f('aI',new Uint8Array(I.map(x=>Math.round(x*255))),4);g.computeBoundingSphere();return g}
const LAMP=new THREE.Color(.10,.38,2.6);
function skin(n,map,nor){const m=new THREE.MeshStandardMaterial({map,normalMap:nor,roughness:.33,metalness:0}),p=poles(n),uL={value:p.map(q=>new THREE.Vector3(q[0]+.065,TOP,q[1]))},ex=s=>{s.uniforms.uNight=shared.uNight;s.uniforms.uPL=uL;s.uniforms.uPC={value:LAMP};
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec3 aC;attribute vec4 aI;attribute vec3 aT,aO;varying vec3 vPc,vPl,vPn;varying vec4 vPi;').replace('#include <begin_vertex>','#include <begin_vertex>\nvPi=aI;\n#ifdef USE_INSTANCING\nvPi.w+=fract(instanceMatrix[3].x*.137);\n#endif\nvPc=aI.x>.9?aC*aC:aI.x>.3?aO:aT;vPl=position;vPn=normal;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vPc,vPl,vPn;varying vec4 vPi;uniform float uNight;uniform vec3 uPL[2],uPC;float pAo,pRo;')
  .replace('#include <map_fragment>',`{vec4 t=texture2D(map,vMapUv);vec3 pc=vPc;if(vPi.x<.9){float f=fract(vPi.w*7.3+.2);pc=mix(pc*(.75+.5*fract(vPi.w*13.)),vec3(.070,.112,.096),step(.74,f)*.85);}diffuseColor.rgb=mix(t.rgb*.86,t.rgb*pc,vPi.x>.9?1.:t.a);
   float q=.5+.25*sin(vPl.x*5.1+sin(vPl.y*3.3)*1.9)+.25*sin(vPl.x*2.3-vPl.y*6.7+vPl.z*3.),up=smoothstep(.45,1.,vPn.y),w=vPi.w*17.,r1=fract(w*1.7),r2=fract(w*2.9+.3),r3=fract(w*.83),x=vPl.x+vPl.z*.8;
   // each unit has its own height and weight of dust, and runs where it was washed down
   float s=pow(.5+.5*sin(x*31.+w*9.+sin(vPl.y*2.1+w)*.7),9.)*(.4+.6*sin(x*7.3+w*5.)*sin(x*7.3+w*5.))*smoothstep(.15+.9*r2,1.9,vPl.y+.25*sin(x*19.))*smoothstep(2.15,1.7,vPl.y);
   float d=clamp(exp(-vPl.y/(.05+.34*r1*r1+.20*q))*(.28+.62*r2)+up*(.20+.34*q)+.05*q*r3+s*(.10+.30*r3)*(1.-up),0.,1.)*(1.-vPi.z)*(vPi.x>.9&&vPc.r<.0005?.12:1.);
   diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.40,.335,.255),d*.8);pRo=d;}`)
  .replace('#include <normal_fragment_maps>',`{vec3 b=texture2D(normalMap,vNormalMapUv).xyz;pAo=(vPi.x>.9?1.:b.z)*vPi.y*mix(.55,1.,smoothstep(0.,.7,vPl.y));if(vPi.x<.9){vec2 g=b.xy*2.-1.;normal=normalize(tbn*vec3(g,sqrt(max(.05,1.-dot(g,g)))));}}`)
  .replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(roughness,.95,pRo*.8);')
  .replace('#include <aomap_fragment>','reflectedLight.indirectDiffuse*=pAo;reflectedLight.indirectSpecular*=pAo*pAo;reflectedLight.directDiffuse*=mix(1.,pAo,.55);reflectedLight.directSpecular*=pAo;')
  // after dark the bank's own two lamps wash over roofs and doors
  .replace('#include <emissivemap_fragment>',`if(uNight>.01){vec3 l=vec3(0.);for(int i=0;i<2;i++){vec3 v=uPL[i]-vPl;float d=dot(v,v);v*=inversesqrt(d);l+=uPC*(max(0.,dot(normalize(vPn),v))*.85+.15)/(d+2.);}totalEmissiveRadiance+=diffuseColor.rgb*l*uNight*vPi.y*15.;totalEmissiveRadiance+=vPi.z*vec3(.35,1.3,9.)*uNight;}`);dusty(s);s.fragmentShader=s.fragmentShader.replace('if(uBase>.01){','if(uBase>.01&&!(vPi.x>.9&&vPc.r<.0005)){')};ex.key='porto';haze(m,ex);return m}
export class Portos{
 // what cars bump into and the light on the ground are there from the start
 constructor(world){this.w=world;this.ready=false;
  // where people on foot like to come by: in front of one row, for night.js (x, z, radius)
  this.spots=BANKS.map(b=>[...put(b,half(b.n)*.2,2.4),2.5]);const px=[],cc=new THREE.Color(.10,.36,1.9);
  for(const b of BANKS){const L=half(b.n),k=Math.ceil(L*2/2.2);for(let i=0;i<k;i++)world.solid.push([...put(b,-L+(i+.5)*2*L/k,0),1.7]);for(const[x,z]of poles(b.n)){const p=put(b,x,z);world.solid.push([...p,.15]);world.lights.push([p[0],TOP,p[1],24,cc,48]);px.push(p[0],TOP+.02,p[1])}}
  // the lamps as seen from across the playa
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(px,3));this.pts=new THREE.Points(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,toneMapped:false,uniforms:{uNight:shared.uNight,uPx:world.points},vertexShader:'uniform float uNight,uPx;varying float vK;varying vec2 vS;void main(){vec4 q=viewMatrix*vec4(position,1.);gl_Position=projectionMatrix*q;float d=-q.z,s=clamp(uPx*1500./d,15.*uPx,64.*uPx);gl_PointSize=s;vS=vec2(s*.5,uPx*clamp(170./d,1.9,3.6));vK=uNight*exp(-d*.0009);}',fragmentShader:'varying float vK;varying vec2 vS;void main(){float r=length(gl_PointCoord-.5)*2.,a=max(0.,1.-r),c=r*vS.x/vS.y;gl_FragColor=vec4((vec3(.03,.16,1.2)*pow(a,2.4)*.7+vec3(.45,1.7,8.)*exp(-c*c))*vK,1.);}'}));this.pts.frustumCulled=false;this.pts.visible=false;this.pts.name='fx'}
 async load(R,scene,views,low,root){const s=low?'_s':'',L=u=>new Promise((ok,no)=>new THREE.TextureLoader().load(u,ok,undefined,no)),[a,b]=await Promise.all(['a','b'].map(k=>again(n=>L('tex/portos_'+k+s+'.webp'+(n?'?again='+n:'')))));a.colorSpace=THREE.SRGBColorSpace;b.colorSpace=THREE.NoColorSpace;for(const t of[a,b])t.anisotropy=low?2:6;
  this.sets=[];const M=new THREE.Matrix4(),jobs=[];for(const n of[16,12]){await next();const list=BANKS.filter(q=>q.n==n),mat=skin(n,a,b),S={list,n};for(const fine of[0,1]){const g=bank(n,fine);await next();const I=(k)=>{const t=new THREE.InstancedBufferAttribute(new Float32Array(list.length*3),3);g.setAttribute(k,t);return t},T=I('aT'),O=I('aO'),m=new THREE.InstancedMesh(g,mat,list.length);m.name='portos';m.castShadow=m.receiveShadow=true;m.count=list.length;list.forEach((q,i)=>this.set(m,T,O,i,q,M));m.computeBoundingSphere();S[fine?'near':'far']=m;jobs.push(m)}
   S.far.castShadow=false;this.sets.push(S);if(root){const G=new THREE.Group();G.add(new THREE.Mesh(S.far.geometry,mat));root.still('portos-'+n,G,list.map(q=>({p:q,r:q.r})));root.caster(S.far)}
   }
  await Promise.all([...jobs,this.pts].flatMap(m=>views().map(v=>prebuild(R,scene,v,m))));for(const S of this.sets){S.near.count=0;scene.add(S.far,S.near);enter(S.far)}scene.add(this.pts);this.ready=true;this.k=''}
 set(m,T,O,i,q,M){m.setMatrixAt(i,M.makeRotationY(q.r).setPosition(q.x,0,q.z));const c=new THREE.Color(q.c),o=new THREE.Color(q.o);T.setXYZ(i,c.r,c.g,c.b);O.setXYZ(i,o.r,o.g,o.b)}
 // the bank you are at is the detailed one
 update(cam,night){if(!this.ready)return;this.pts.visible=night>.02;let b=null,bd=1e9;for(const q of BANKS){const d=Math.hypot(q.x-cam.x,q.z-cam.z)-half(q.n);if(d<bd){bd=d;b=q}}if(bd>NEAR*(this.on==b?1.1:1))b=null;if(b===this.on)return;this.on=b;const M=new THREE.Matrix4();
  for(const S of this.sets){const at=k=>[S[k],S[k].geometry.attributes.aT,S[k].geometry.attributes.aO],fill=(k,l)=>{const[m,T,O]=at(k);l.forEach((q,i)=>this.set(m,T,O,i,q,M));m.count=l.length;m.instanceMatrix.needsUpdate=T.needsUpdate=O.needsUpdate=true;m.visible=l.length>0;if(l.length)m.computeBoundingSphere()};fill('near',S.list.filter(q=>q==b));fill('far',S.list.filter(q=>q!=b))}}
}
