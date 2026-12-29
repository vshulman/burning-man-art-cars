// BAAAHS: the light panels, the ram-screen behind the DJ, the pink way in, the tulle sash, and the two searchlights that are its eyes at night.
// Four light programs, each from photos: white tubes with a few turquoise panels (2017-18), white ripples in thousands of dots (2022), silver sparkle with a rainbow patch, blue and violet tubes.
import * as THREE from 'three';
import {beamGeo,beamMat,aim} from './world.js';
export const uBA={value:new THREE.Vector4(0,1,0,0)};
export const BAA_DEFS=`uniform vec4 uBA;float bh(float n){return fract(sin(n*12.9898+4.1)*43758.5453);}vec3 bu(float h){return clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);}
vec3 baa(float k,float id,float d,vec3 p,vec2 g,float t,float nz,float bt,float sp){
 float h=bh(id),ph=t/5.5+h*7.,on=step(.86,bh(id+floor(ph)*3.7))*smoothstep(0.,.12,fract(ph))*smoothstep(1.,.88,fract(ph));
 if(k<.5||k>2.5){ // LED tubes along the frame, shining into the cloth
  float w=.055+1.9*exp(-d*24.)+.30*exp(-d*5.5);vec3 c=k<.5?mix(vec3(.60,.70,1.),vec3(0.,.78,1.),on):mix(vec3(.04,.12,1.),vec3(.34,.05,1.),.5+.5*sin(h*19.+t*.5+p.x*.35));if(k>2.5)c=mix(c,vec3(0.,.8,.9),on);
  return c*w*(.72+.5*nz)*mix(1.,.20,sp)*(1.+bt*step(.6,bh(id+floor(t*2.)))*.9);}
 // a pixel every few centimetres; from far away they melt into a glow
 vec2 q=g*21.,c=floor(q);float r1=bh(c.x+c.y*57.),r2=bh(c.x*31.+c.y);vec2 f=fract(q)-.5-.24*(vec2(r1,r2)-.5);float fw=max(fwidth(q.x),fwidth(q.y)),dt=mix(smoothstep(.34,.12,length(f))*3.2,.62,smoothstep(.25,.75,fw))+.16;dt*=smoothstep(.0,.05,d);
 if(k<1.5){float a=sin(length(p.xy-vec2(-1.+2.*sin(t*.13),3.2))*3.6-t*1.5+1.7*sin(p.x*.8+t*.31)+1.3*sin(p.y*1.7-t*.4)),w=smoothstep(-.25,.75,a);return mix(vec3(.80,.70,.95),vec3(0.,.85,.92),on)*max(w,on*.8)*dt*(1.+bt*.5);}
 float s=.5+.5*sin(p.x*2.1+sin(p.y*2.7+t*.7)*1.6+t*.4),tw=.35+.65*pow(.5+.5*sin(t*(1.+3.*r1)+r2*40.),2.);float rb=smoothstep(1.15,.55,abs(p.x-(sin(t*.17)*3.6+p.y*.35-1.)));
 return mix(vec3(.62,.62,.92)*(.35+.65*s),bu(p.x*.33+p.y*.27-t*.12+nz*.35)*1.25,rb)*mix(tw,1.,.35)*dt*(1.+bt*.5);}
`;
const CLOTH=`float d=vEU.x,id=floor((1.-vEU.y)*256.);vec3 an=abs(vON);vec2 g=an.z>.62?vEP.xy:an.y>.6?vEP.xz:vEP.zy;float nz=texture2D(uNz,g*1.7).r*.55+texture2D(uNz,g*vec2(5.1,4.3)).r*.45,nt=smoothstep(0.,.3,emissiveK);`;
export const BAA_GLOW={
 baapanel:CLOTH+`float sp=SPK;diffuseColor.rgb*=(.84+.30*nz)*(1.+.16*smoothstep(.05,.015,d))*mix(1.,.34,nt);vec3 c=baa(uBA.x,id,d,vEP,g,uTime,nz,uBeat,sp);if(uBA.z>0.)c=mix(c,baa(uBA.y,id,d,vEP,g,uTime,nz,uBeat,sp),uBA.z);e=max(mix(vec3(dot(c,vec3(.3,.6,.1))),c,1.15),0.)*emissiveK*smoothstep(.0,.03,d)*(gl_FrontFacing?1.:1.5);`,
 // face, ears and feet are dark see-through mesh. Only the face has lamps in it: amber or turquoise
 baamesh:CLOTH+`vec2 w=abs(fract(g*70.)-.5);float fw=max(fwidth(g.x),fwidth(g.y))*70.;diffuseColor.rgb*=mix(.72+.75*smoothstep(.28,.46,max(w.x,w.y)),1.06,smoothstep(.4,1.2,fw))*(.85+.3*nz);float fc=smoothstep(4.22,4.32,vEP.x)*step(3.4,vEP.y);
  vec4 z=vec4(1.,.42,.05,1.);vec3 A=uBA.x<.5?vec3(1.,.46,.07):uBA.x>2.5?vec3(0.,.62,.66):vec3(.05,.07,.08),B=uBA.y<.5?vec3(1.,.46,.07):uBA.y>2.5?vec3(0.,.62,.66):vec3(.05,.07,.08);float r=length(vEP-vec3(4.75,4.75,0.));e=mix(A,B,uBA.z)*fc*emissiveK*(.14+1.05*exp(-r*r*.9))*(.7+.5*nz)*smoothstep(.0,.05,d);diffuseColor.rgb*=mix(1.,.6,nt);`,
 baasign:`vec2 q=vEU;float nt=smoothstep(0.,.3,emissiveK);diffuseColor.rgb*=(.78+.30*smoothstep(.2,.5,abs(fract(q.y*22.)-.5)))*mix(1.,.2,nt);vec2 u=q*vec2(64.,28.),c=floor(u)/vec2(64.,28.),f=fract(u)-.5;float fw=max(fwidth(u.x),fwidth(u.y)),px=mix(smoothstep(.5,.3,max(abs(f.x),abs(f.y)))*1.5,1.,smoothstep(.3,.8,fw)),t=uTime;
  float a=sin(c.x*7.+t*.9+2.*sin(c.y*4.-t*.6))+sin(c.y*9.-t*1.3+c.x*3.);vec3 k=mix(vec3(1.,.10,.52),vec3(1.,.72,.95),smoothstep(-.4,1.3,a));k=mix(k,bu(c.x*1.3-t*.10+c.y*.4),smoothstep(.55,.75,.5+.5*sin(t*.19)));e=k*k*px*emissiveK*(1.+uBeat*.7);`,
 baaglow:`e=vec3(1.,.11,.13)*emissiveK*(.55+.45*smoothstep(-6.2,-5.0,-vEP.x-10.));`,
 // gathered netting: open weave, thicker along the folds
 baatulle:`e=vec3(0.);float s=texture2D(uNz,vec2(vEU.x*.55,vEU.y*.07)).r*.6+texture2D(uNz,vec2(vEU.x*2.3,vEU.y*.21)).r*.4;diffuseColor.a=clamp(1.75*s-.12,0.,.92)*smoothstep(0.,.16,vEU.x)*smoothstep(1.,.84,vEU.x);diffuseColor.rgb*=.6+1.5*s;`};
for(const k in BAA_GLOW)BAA_GLOW[k]=BAA_GLOW[k].replace('SPK','(abs(id-38.)<.5||abs(id-40.)<.5||abs(id-46.)<.5||abs(id-48.)<.5||abs(id-50.)<.5)?1.:0.');
export const BAA_EMIT={baapanel:1,baamesh:1,baasign:1,baaglow:1,baatulle:1},BAA_DUST={baapanel:.34,baamesh:.4,baasign:.15,baaglow:.05,baatulle:.16,white:.55,pale:.35,mirror:.10};
export function baaMat(m,nm){m.emissive.set(1,1,1);m.side=THREE.DoubleSide;if(nm=='baasign'||nm=='baaglow')m.userData.noCast=true;if(nm=='baatulle'){m.alphaToCoverage=true;m.alphaTest=0;m.transparent=false;m.forceSinglePass=true}}
// ---- the same colours for the lamps and the glow on the dust
const cl=(x,a,b)=>Math.min(b,Math.max(a,x)),sm=(x,a,b)=>{const t=cl((x-a)/(b-a),0,1);return t*t*(3-2*t)},mx=(a,b,k)=>a.map((x,i)=>x+(b[i]-x)*k);
const SIDE=[[.62,.72,1],[.78,.72,.95],[.66,.66,.92],[.10,.12,1]],FACE=[[1,.5,.12],[.2,.25,.3],[.3,.3,.4],[.05,.7,.75]];
let k=0,m=0,hold=0,was=false;const d=new THREE.Vector3(),p=new THREE.Vector3(),o=new THREE.Vector3(),pan=[0,0],tilt=[.35,.35];
// call once a frame. r: the sheep's rig, me: it is the car on show, press: the action button is down, L: the lamps to colour, E: {scene,cam,night,lights,speed,gl,calm}
export function baaTick(dt,t,r,me,press,L,E){const u=uBA.value;hold+=dt;if(m<=0&&(hold>16||(me&&press&&!was))){m=.0001;hold=0}was=press;if(m>0){m+=dt/(press?.45:1.4);if(m>=1){k=(k+1)%4;m=0}}const q=sm(m,0,1),j=(k+1)%4;u.set(k,j,q,0);
 const s=mx(SIDE[k],SIDE[j],q),f=mx(FACE[k],FACE[j],q);r.und=s.map(x=>x*.40);r.tint=s;r.uKC.value.setRGB(...s);if(me){L.a.color.setRGB(...s);L.b.color.setRGB(...s);L.neck.color.setRGB(...mx(s,[1,1,1],.4));L.d.color.setRGB(1,.35,.32)}
 const nt=E.night>.35;for(const x of'LR'){r.by['eyeday_'+x].visible=!nt;r.by['eyenight_'+x].visible=nt}
 if(!r.shp)r.shp=[0,1].map(()=>{const b=new THREE.Mesh(beamGeo,beamMat(new THREE.Color(.80,.90,1.),'2.6'));b.material.uniforms.uNight={value:0};b.frustumCulled=false;b.layers.set(1);E.scene.add(b);return b});
 const vis=E.night*(me&&!E.lights?0:1)*(r.root.visible?1:0),go=me?sm(Math.abs(E.speed),.6,3):0,w=E.calm?.15:1;
 for(let i=0;i<2;i++){const b=r.shp[i],sd=i?1:-1;b.visible=vis>.25;if(!b.visible)continue;r.by['sharpy_'+'LR'[i]].getWorldPosition(p);
  // parked: they wander the sky together and apart. Driving: both drop to light the way
  const a=sd*(.30+.34*Math.sin(t*.31*w))+.42*Math.sin(t*.23*w+1.),e=.42+.34*Math.sin(t*.37*w+i*1.7)+.10*Math.sin(t*.9*w);pan[i]+=((a+(sd*.07-a)*go)-pan[i])*Math.min(1,dt*2.4);tilt[i]+=((e+(-.27-e)*go)-tilt[i])*Math.min(1,dt*2.4);
  d.set(Math.cos(pan[i])*Math.cos(tilt[i]),Math.sin(tilt[i]),Math.sin(pan[i])*Math.cos(tilt[i])).transformDirection(r.body.matrixWorld);let len=150,hit=0;if(d.y<-.012){len=Math.min(150,p.y/-d.y);hit=len<149?1:0}
  o.copy(p).addScaledVector(d,.05);aim(b,d,o,E.cam.position,.34*(1+E.cam.position.distanceTo(p)*.006),len*(hit?1.35:1));b.material.uniforms.uNight.value=vis*1.1*(1+(E.wind||0)*.35);if(me)E.gl.beam(p,d,len,b.material.uniforms.uC.value,vis*.5,hit)}}

/* The panel shapes in models/baaahs.json come from the crew's own model of BAAAHS, used under this license:

The MIT License

Copyright (c) 2013-2019 BAAAHS

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
THE SOFTWARE.
*/
