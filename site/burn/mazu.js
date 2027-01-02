// The temple of Mazu (2015). After two photographs of its burn: sparklers on the tip of every petal and a curtain of white sparks along the eaves, the hall
// lit from inside; then the fire breaks out under the lotus while the roof still stands. In the end a steel column with the frame of the lotus is left.
import * as THREE from 'three';import {feed,par} from './fire.js';
const ss=(a,b,t)=>{const k=Math.min(1,Math.max(0,(t-a)/(b-a)));return k*k*(3-2*k)};
const TR=[80.6,81.1,78.6,76.9,75.6,76.2,78.2,80.2],HIT=1.15;   // when each side of the roof comes down (build_mazu.py)
const skin=(x,y,z)=>{const r=Math.hypot(x,z),f=.5+.5*z/Math.max(r,1);return y>4.3?33+(r-1)*2.6+6*f:24+r*.9+2.5*f-(y-1.2)*.6};
const CA=k=>(-90+22.5+45*k)*Math.PI/180;
export class Temple{
 constructor(bn,mesh){const g=mesh.geometry,P=g.attributes.position,N=g.attributes.normal,I=g.index.array,n=P.count,s=mesh.scale.x,o=mesh.position,par_=new Int32Array(n).map((_,i)=>i),f=i=>{while(par_[i]!=i){par_[i]=par_[par_[i]];i=par_[i]}return i};for(let i=0;i<I.length;i+=3){const a=f(I[i]),b=f(I[i+1]),c=f(I[i+2]);par_[b]=a;par_[f(c)]=a}
  const C=new Map(),X=i=>[P.getX(i)*s+o.x,P.getY(i)*s+o.y,P.getZ(i)*s+o.z];for(let i=0;i<n;i++){const r=f(i);let c=C.get(r);if(!c)C.set(r,c={n:0,x:0,y:0,z:0,u:0,v:0,w:0,lo:[9e9,9e9,9e9],hi:[-9e9,-9e9,-9e9]});const p=X(i);c.n++;c.x+=p[0];c.y+=p[1];c.z+=p[2];c.u+=N.getX(i);c.v+=N.getY(i);c.w+=N.getZ(i);for(let k=0;k<3;k++){c.lo[k]=Math.min(c.lo[k],p[k]);c.hi[k]=Math.max(c.hi[k],p[k])}}
  let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},list=[],cnt={};
  // 0 stays, 1 a shingle or a loose board: falls in, 2 eaten where it is, 3 not there any more on the day of the burn, 4 cloth of a petal, eaten from its foot up, 5 a dragon, 6 blackens and stays
  for(const c of C.values()){c.x/=c.n;c.y/=c.n;c.z/=c.n;const l=Math.hypot(c.u,c.v,c.w)||1;c.u/=l;c.v/=l;c.w/=l;c.d=Math.hypot(c.hi[0]-c.lo[0],c.hi[1]-c.lo[1],c.hi[2]-c.lo[2]);c.q=rnd();const r=Math.hypot(c.x,c.z),a=Math.atan2(-c.z,c.x),ax=Math.abs(c.x),top=4.41+(6.85-r)*.417;let k=2,T=skin(c.x,c.y,c.z);
   const gate=ax<5.3&&c.z>16.6&&c.z<20.4;
   if(r>7.35&&!(c.y>4.9&&r<11)){k=gate&&!(c.d<.55&&c.y>3.2&&c.y<4.36&&c.z<18)?0:ax<2.3&&c.z<10.4&&c.hi[1]<1.35?6:3;if(c.d>7)k=3}
   else if(c.z>6.2&&c.y>3.1&&c.y<4.75&&ax<2.4&&c.d<.8&&c.n>5)k=3;
   else if(c.y>7.0&&r<4.6&&c.lo[1]>6.6&&!(c.y<top+2.1&&r>3.6&&c.n<300&&c.d<.5)){k=4;const el=Math.atan2(c.hi[1]-7.02,Math.hypot(Math.max(Math.abs(c.lo[0]),Math.abs(c.hi[0])),Math.max(Math.abs(c.lo[2]),Math.abs(c.hi[2]))))*57.3;const R=c.hi[1]<8.6?0:c.hi[1]<10.3?1:2;T=[48,66,88][R]+5*rnd()+2*Math.sin(a*1.0+1)}
   else if(c.y>4.5&&c.hi[1]>top+.3&&r>2){k=5;const i=Math.round(((a*180/Math.PI+90-22.5)%360+360)/45)%8;c.da=CA(i);T=Math.max(TR[i],TR[(i+1)%8])}
   else if(c.y>4.35){k=c.d<1.3?1:2}
   else if(c.hi[1]<1.45)k=6;
   else if(r<1.15)T=38+3*rnd();
   else if(c.d<1.&&c.y<3.4&&rnd()<.3)k=1;
   c.k=k;c.t=T;cnt[k]=(cnt[k]||0)+1;if(k==1||k==2&&c.d<3||k==4)list.push(c)}
  this.dbg=[cnt,[...C.values()].filter(c=>c.k==5).map(c=>[c.n,+c.x.toFixed(1),+c.y.toFixed(1),+c.z.toFixed(1)]).slice(0,8)];
  const A=new Float32Array(n*4),B=new Float32Array(n*4),E=new Float32Array(n*2);for(let i=0;i<n;i++){const c=C.get(f(i));A.set([c.x,c.y,c.z,c.q],i*4);B.set([c.u,c.v,c.w,c.k],i*4);E.set([c.t,c.k==5?c.da:0],i*2)}
  g.setAttribute('aC',new THREE.BufferAttribute(A,4));g.setAttribute('aN',new THREE.BufferAttribute(B,4));g.setAttribute('aE',new THREE.BufferAttribute(E,2));
  const bu=bn.b.U,U=this.U={uN:bu.uN,uBt2:bu.uT,uSc:{value:s},uOf:{value:o.clone()},fL:bu.fL,fC:bu.fC,uFx:bu.uFx,uFxC:bu.uFxC,uLed:{value:1},uPt:{value:0},uHl:{value:0}};const nl={value:1};this.nl=nl;
  const VH=`precision highp sampler3D;uniform sampler3D uN;attribute vec4 aC,aN;attribute vec2 aE;uniform float uBt2,uSc;uniform vec3 uOf;varying vec4 vBu;varying vec3 vBp,vBn,vBq;vec3 rt(vec3 v,vec3 a,float t){float c=cos(t);return v*c+cross(a,v)*sin(t)+a*dot(a,v)*(1.-c);}
  void board(inout vec3 p,inout vec3 m){vec3 c=aC.xyz;float r=aC.w,k=aN.w,r2=fract(r*71.3),r3=fract(r*313.7),r4=fract(r*1117.1),a=uBt2-aE.x;vBu=vec4(a,k,r,0.);vBp=p;
   if(k>2.5&&k<3.5){p=vec3(0.,-50.,0.);return;}
   if(k<.5)vBu.x=-9.;
   else if(k>5.5)vBu.x=uBt2-26.-2.*length(p.xz)*.5;
   else if(k>4.5){// dragons cut out of sheet, as they stood there on that night; they go down with the roof
    float w=aE.y;vec3 t=vec3(sin(w),0.,cos(w));float q=dot(p,t);p-=t*q*.96;m=normalize(m*.2+t*sign(dot(m,t)+.01));vBu.x=min(a+20.,0.)*.0-1.;float s=uBt2-aE.x-.15*r;if(s>0.){vec3 e=vec3(cos(w),0.,-sin(w));float fl=min(s*s*4.6,p.y-c.y*.0-1.45-.5*fract(w*7.));p.y-=max(0.,min(fl,s*s*4.6));p-=e*min(s*1.6,1.8);}vBq=p;vBn=m;return;}
   else if(k>3.5){vBu.x=a-1.35*length(p-vec3(0.,7.02,0.));vBp=p;}
   else if(k>1.5)vBu.x=a+(length(c)-length(p))*.4;
   else{float R=3.5+5.*r2*r2+(r3>.9?7.*r4:0.),s_=a-R;if(s_>0.){vec3 d=p-c,x=normalize(vec3(r2-.5,(r3-.5)*.4,r4-.5)+1e-3);float in_=step(length(c.xz),6.1),g=(in_>.5?1.27:.05)+.5*r4*r4*step(length(c.xz),4.),v=4.4,y=max(g,c.y-4.6*s_*s_),w=clamp((c.y-y)/max(.1,c.y-g),0.,1.);vBu.w=2.+w;d=rt(d,x,(1.5+4.*r2)*min(s_,.95));m=rt(m,x,(1.5+4.*r2)*min(s_,.95));d.y*=mix(1.,.3,smoothstep(.85,1.,w));p=vec3(c.x*(1.-.12*w),y,c.z*(1.-.12*w))+d;}}
   vBq=p;vBn=m;}
`;
  const FH=`precision highp sampler3D;uniform sampler3D uN;uniform float uBt2,uLed,uPt,uHl;uniform vec4 fL[6],uFx;uniform vec3 fC[6],uFxC;varying vec4 vBu;varying vec3 vBp,vBn,vBq;
  float eaten(out float hole){hole=0.;float k=vBu.y;if(k<.5||k>4.5)return -9.;float f=texture(uN,vBp*.85+vBu.z).g,g=texture(uN,vBp*.23+vBu.z*5.).r,st=vBu.w>2.9?step(.5,fract(vBu.z*57.3)):0.;float e=k>3.5?vBu.x-(f-.5)*2.2-(g-.5)*7.:vBu.x-(k>1.5?9.+9.*fract(vBu.z*17.7):7.5+9.*fract(vBu.z*17.7)+st*900.)-(f-.5)*2.6-(g-.5)*9.;hole=smoothstep(k>3.5?-.55:-1.,0.,e);return e;}
  // the light of the fire, and of the sparks, on everything that is still there. Cloth lets it through
  vec3 lit(vec3 al){vec3 N=normalize(vBn),c=vec3(0.);float pe=step(3.5,vBu.y)*step(vBu.y,4.5),th=mix(.18,.75,pe);for(int i=0;i<6;i++){vec3 d=fL[i].xyz-vBq;float q=dot(d,d),w=dot(N,d)/sqrt(q);w=mix(max(0.,w*.75+.25)+th*max(0.,-w),.75+.45*abs(w),pe);/* thin cloth with fire all around it */c+=fC[i]*fL[i].w*w/(q+4.);}vec3 d=uFx.xyz-vBq;float q=dot(d,d),w=dot(N,d)/sqrt(q);w=max(0.,w*.7+.3)+th*max(0.,-w);c+=uFxC*uFx.w*mix(w,1.1+.5*abs(w),pe)*.9/(q+20.);if(pe>.5){/* light from flames that lick up around it: never even, never still */vec3 u=vBq*vec3(.34,.20,.34);float a=texture(uN,u*.5-vec3(.03*uBt2,.21*uBt2,0.)).r,b=texture(uN,u*1.15-vec3(0.,.37*uBt2,.05*uBt2)).g,lk=smoothstep(.34,.72,a*.62+b*.38);c*=vec3(.86,.52,.24)*(.22+1.75*lk*lk);}/* the sparklers on the tips light the petals and the roof under them */{float r=length(vBq.xz);c+=vec3(1.15,.80,.42)*uPt*(pe>.5?.062*(.45+.55*smoothstep(7.,12.,vBq.y)+.25*N.y):step(4.3,vBq.y)*.16*max(0.,N.y)+step(vBq.y,4.3)*step(r,6.7)*uHl*(.35+.25*abs(N.x+N.z)));}return al*c*(1.+1.6*pe);}
`;
  const V=s_=>{s_.vertexShader=VH+s_.vertexShader.replace('#include <beginnormal_vertex>','#include <beginnormal_vertex>\nvec3 bp_=position*uSc+uOf,bn_=objectNormal;board(bp_,bn_);objectNormal=bn_;').replace('#include <begin_vertex>','#include <begin_vertex>\ntransformed=(bp_-uOf)/uSc;').replace('vAw=(modelMatrix*vec4(position,1.))','vAw=(modelMatrix*vec4(transformed,1.))')};
  const m=this.mat=mesh.material,ob=m.onBeforeCompile,key=m.customProgramCacheKey();
  m.onBeforeCompile=(s_,r)=>{ob.call(m,s_,r);Object.assign(s_.uniforms,U);this.nv=s_.uniforms.uNight;s_.uniforms.uNight=nl;/* the temple's own colored night lights are switched off for the burn */V(s_);s_.fragmentShader=FH+s_.fragmentShader.replace('#include <lights_physical_fragment>',`{float ho,e=eaten(ho);if(e>0.)discard;float k=vBu.y,a=vBu.x+(texture(uN,vBp*.5).b-.5)*(k>5.5?9.:2.),br=k>4.5&&k<5.5?0.:smoothstep(k>3.5&&k<4.5?-5.5:-1.8,.4,a),ch=k>4.5&&k<5.5?0.:smoothstep(k>3.5&&k<4.5?-1.9:.1,k>5.5?16.:k>3.5?-.2:3.4,a);if(k>4.5&&k<5.5)diffuseColor.rgb=vec3(.022,.034,.026);
   if(k>3.5&&k<4.5){/* soot creeps up the cloth from below and in blotches */float n=texture(uN,vBp*.16+.3).r*.6+texture(uN,vBp*.55).g*.4,q=clamp((uBt2-27.)/24.,0.,1.)*1.25-.022*max(0.,length(vBp-vec3(0.,7.,0.))-1.)*6.+.15;float so=smoothstep(-.10,.28,q-n)*smoothstep(25.,29.,uBt2);diffuseColor.rgb*=mix(vec3(1.),vec3(.13,.095,.07),so*.93);}
   diffuseColor.rgb*=mix(vec3(1.),vec3(.55,.40,.27),br);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.012,.011,.010),ch*.96);totalEmissiveRadiance*=uLed;totalEmissiveRadiance+=lit(diffuseColor.rgb);
   if(k>.5&&k<4.5)totalEmissiveRadiance+=(vec3(2.4,.50,.04)*ho*ho*1.3+vec3(1.9,.34,.025)*smoothstep(-.3,.4,a)*(1.-smoothstep(.8,3.5,a))*.4*texture(uN,vBp*1.3).r)*step(-1.,a)*(vBu.w>2.9?.3:1.);if(k<1.5&&k>.5||k>5.5){float em=smoothstep(.5,.72,texture(uN,vBp*.9+vec3(0.,-uBt2*.02,uBt2*.01)).r)*ch*(.6+.4*sin(uBt2*1.3+vBu.z*40.+vBp.x*2.));totalEmissiveRadiance+=vec3(.75,.085,.005)*em*(k>5.5?.35*smoothstep(7.5,4.,length(vBp.xz)):.5);}}
#include <lights_physical_fragment>`)};
  m.customProgramCacheKey=()=>key+'temple';m.needsUpdate=true;
  const d=new THREE.MeshDepthMaterial({side:THREE.DoubleSide});d.onBeforeCompile=s_=>{Object.assign(s_.uniforms,U);s_.vertexShader=VH+s_.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvec3 bp_=position*uSc+uOf,bn_=vec3(0.,1.,0.);board(bp_,bn_);transformed=(bp_-uOf)/uSc;');s_.fragmentShader=FH+s_.fragmentShader.replace('#include <map_fragment>','{float ho;if(eaten(ho)>0.||uBt2>23.4&&vBq.y>2.6)discard;/* the fire burns around the flower and the roof, so they throw no shadow on the playa */}')};d.customProgramCacheKey=()=>'templeD';this.dep=d;this.mesh=mesh;
  // what burns of the page's model feeds the fire
  const F=bn.b.fire;for(let i=list.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[list[i],list[j]]=[list[j],list[i]]}const K=Math.min(3000,list.length),Q=new Float32Array(K*4),W=new Float32Array(K*4);for(let i=0;i<K;i++){const c=list[i],h=c.k==4?.25+rnd()*.7:0;Q.set([c.x+(c.k==4?(c.x)*h*.5:0),c.y+(c.k==4?(h-.5)*(c.hi[1]-c.lo[1])*.8:0),c.z+(c.k==4?c.z*h*.5:0),c.q],i*4);W.set([c.k==4?c.t+2.5*h:c.t,c.k==4?2.4:Math.min(1.6,c.d),c.k,0],i*4)}
  this.f=feed(F,{bq:new THREE.InstancedBufferAttribute(Q,4),bw:new THREE.InstancedBufferAttribute(W,4)},{uT:bu.uT,uTime:bu.uTime,uKs:{value:par('ks',1.1)}},`in vec4 bq,bw;uniform float uT,uTime,uKs;vec3 spot(out vec4 g){float a=uT-bw.x,e=smoothstep(-.3,2.,a)*(1.-smoothstep(8.,17.+5.*bq.w,a))*(.25+.5*bw.y);e*=.35+1.3*fract(bq.w*7.3+sin(uTime*(.6+bq.w)+bq.w*50.)*.35);e*=bw.z>3.5?.6:1.;e*=1.+.35*sin(uTime*1.8+bq.x*.5+bq.y*.3+sin(bq.z*.7+uTime*.5)*1.5);g=vec4(e*3.2,e*.6,e*.08,0.)*uKs*.27/(h*h*h*12.);return bq.xyz+vec3(0.,.12,0.);}`)}
 tick(t){this.nl.value=(this.nv?this.nv.value:1)*(1-ss(5.2,7.2,t));this.U.uLed.value=1-ss(5.2,7.4,t);this.U.uHl.value=1.1*ss(13,14.5,t)*(1-ss(24,29,t));this.U.uPt.value=ss(7,11,t)*(1-ss(23,28,t))*(.9+.06*Math.sin(t*23)+.06*Math.sin(t*37))}
}
// ---- the show before the fire
const WH=[1.9,1.65,1.3],GO=[1.9,1.0,.34],SV=[2.4,2.2,1.9],RE=[1.3,.07,.03];
const TIPS=[];{const P=[[0,2.61,11.37],[.5,3.55,9.96],[0,4.02,8.29]];for(const[ph,r,y]of P)for(let i=0;i<8;i++){const a=(-90+45*(i+ph))*Math.PI/180;TIPS.push([Math.cos(a)*r,y,-Math.sin(a)*r])}}
export function temple(){const L=[];let s=19;const r=()=>{s=(s*16807)%2147483647;return s/2147483647},rr=(a,b)=>a+(b-a)*r();
 // the petals, one after the other round the flower, from the outer ring in
 TIPS.forEach(([x,y,z],i)=>{const t=7+(2-Math.floor(i/8))*1.6+(i%8)*.16+rr(0,.25),h=Math.hypot(x,z);L.push({t,jet:rr(12.5,14.5),p:[x,y,z],v:[x/h*.9-2.3,1.9,z/h*.9+.4],sp:1.7,n:820,life:1.6,trail:.06,col:i%4?[3.2,1.5,.42]:[3,2.3,1.4],drag:1.1,g:2.4,w:.036,tw:1,lum:.05,smoke:0})});
 // white sparks fall from the eaves all around like a curtain of water
 for(let k=0;k<8;k++)for(let j=0;j<17;j++){const a=CA(k-1),b=CA(k),u=(j+.2+.6*r())/17,x=6.75*(Math.cos(a)*(1-u)+Math.cos(b)*u),z=-6.75*(Math.sin(a)*(1-u)+Math.sin(b)*u);L.push({t:12+Math.abs(((k+4)%8)-4)*.22+u*.2+rr(0,.15),jet:13,p:[x,4.25,z],v:[x*.03,-1.6,z*.03],sp:.5,n:190,life:rr(1.15,1.5),trail:.16,col:[1.5,1.12,.68],drag:.3,g:6.5,w:.022,tw:1,lum:.018,smoke:0})}
 // fountains on the floor of the hall: it glows white from inside
 for(let i=0;i<9;i++){const a=i*.785+.39,q=i<8?3.9:1.6;L.push({t:13.2+i*.1,jet:13,p:[Math.cos(a)*q,1.35,Math.sin(a)*q],v:[0,5.4,0],sp:1.5,n:300,life:.9,trail:.10,col:SV,drag:1.1,g:5,w:.045,tw:1,lum:.3,smoke:0})}
 // soft smoke of the sparks drifts off on the lee side
 for(let i=0;i<16;i++){const t=12.5+i*.62,a=rr(1.9,4.4);L.push({t,p:[Math.cos(a)*7.5,rr(.8,4.5),Math.sin(a)*7.5],v:[rr(-3.4,-1.6),rr(.2,.9),rr(-.4,.9)],sp:0,n:0,life:rr(2.6,3.6),trail:.1,col:SV,lum:0,drag:.25,g:-.15,smoke:rr(1.5,2.0)})}
 // the flash inside that sets it all alight
 L.push({t:23.2,p:[0,3,0],v:[0,0,0],sp:0,n:0,glow:240,life:.9,trail:.05,col:[1.6,.95,.34]});for(let i=0;i<26;i++){const a=i/26*6.283;L.push({t:23.2+rr(0,.1),p:[Math.cos(a)*5,2.6,Math.sin(a)*5],v:[Math.cos(a)*rr(7,13),rr(1,5),Math.sin(a)*rr(7,13)],sp:2.5,n:26,life:1.1,trail:.13,col:SV,drag:1.6,g:5,w:.045,tw:1,lum:.06,smoke:0})}
 // sparks burst up where the sides of the roof come down
 TR.forEach((t,k)=>{const a=(-90+45*k)*Math.PI/180;for(let j=0;j<5;j++)L.push({t:t+HIT+j*.08,jet:.9,p:[Math.cos(a)*(2+j*.9),1.5,-Math.sin(a)*(2+j*.9)],v:[Math.cos(a)*2.5,7.5,-Math.sin(a)*2.5],sp:3.4,n:110,life:3,trail:.07,col:[1.7,.62,.10],drag:.9,g:-1.2,w:.030,tw:1,lum:.02,smoke:0})});
 return{shells:L,balls:[]}}
export const MAZU={file:['burn/mazu.json','burn/mazu.bin'],tint:0,Boards:Temple,size:[25,31,25],min:[-12.5,0,-12.5],cell:.26,rear:-99,up:8.5,wind:[-1.35,.25],make:temple,fall:81.8,
 anc:(x,y,z)=>y>6.4?5:y>3.9?4:z>2.5?3:x<-2?2:x>2?1:0,
 look:t=>.62-.47*ss(29,40,t)+.10*ss(82,88,t),
 /* the first is the burst that sets it alight: real gas, thrown out under the eaves */stores:[[0,2.2,0,7.9,23.1,24.6,par('burst',38),.2,.12,1.1],[0,4.6,0,7.2,23.2,24.9,par('burst',38)*.6,.2,.15,1.2],[0,1.5,0,3.0,23,84,2.0,.9],[0,1.5,0,5.6,24,70,2.2,1.2],[0,3.4,0,5.4,26.5,62,1.2,2],[3.1,6.1,1.2,1.1,31,74,.85,3],[-3.1,6.1,1.,1.1,30,74,.85,3],[.6,6.1,-3.2,1.1,32,74,.75,3],[-.5,6.0,3.3,1.0,37,70,.7,3],[2.6,5.2,-2.6,1.6,34,66,1.1,3],[-2.6,5.2,-2.2,1.6,33,66,1.1,3],[0,5.4,3.2,1.5,41,66,.9,3],[0,1.5,0,3.8,78,104,2.3,2],[0,1.4,0,5.4,82,112,1.2,2],[1.8,1.4,-1.2,2.2,90,150,.25,1],[-2.2,1.4,1.5,2.0,90,150,.22,1]],
 whirls:[[49,70,-10.5,3,-.35,.35,15,1.5,1],[55,80,-12,-4,-.45,-.1,18,1.9,1],[64,88,11.5,5,.2,.25,13,1.3,1],[84,104,-9.5,4,-.35,.2,15,1.6,1]],
 cheer:[[7.5,4,.9],[13,4,1.2],[23.2,3,1.5],[35,4,.9],[52,3,.9],[76,7,1.5],[92,3,.9]],ring:{r0:31,dr:20,solid:28,hide:56},folk:520};
