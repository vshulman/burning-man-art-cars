// Sparkle ponies: five more people, dressed in sequins, mirror tiles, foil and fur, with manes and tails that swing.
// They are people of the crowd like everybody else (night.js moves them, people.js draws them). Fetched after everyone else.
import * as THREE from 'three';
import{model,next,bite}from'./load.js';
import{Fans}from'./fans.js';
const{exp,min,max,hypot,sin,cos}=Math,cl=(x,a,b)=>x<a?a:x>b?b:x;
export const PONIES=5;
// ---- how the costumes look. Bits of aE.y: 4 sequins, 8 mirror tiles, 16 foil, 32 mane, 64 tail
export const PV={decl:'attribute vec4 i7;flat varying int vQ;varying float vH;',
 // manes and tails: the free end stays behind, the root follows at once
 pose:`{int q=int(aE.y+.5);vQ=q&28;vH=(q&96)!=0?aE.x/4000.:-1.;if((q&96)!=0){float u=min(aE.x/4000.,1.),k=pow(u,1.35);vec2 s=(q&64)!=0?i7.xy:i7.zw;float w=uTime*5.+position.z*40.+position.y*9.;s+=vec2(sin(w),cos(w*.83))*(.012+.05*min(1.,length(s)));cP+=vec3(s.x,-dot(s,s)*.55,s.y)*k;}}`};
export const PF={decl:`flat varying int vQ;varying float vH;uniform float uUm,uNight,uTime;float fxC;vec2 fxI;float fxL;
vec3 pal(float h){return .5+.5*cos(6.28318*(h+vec3(0.,.33,.67)));}
vec2 h22(vec2 p){vec3 q=fract(p.xyx*vec3(.1031,.1030,.0973));q+=dot(q,q.yzx+33.33);return fract((q.xx+q.yz)*q.zy);}
// small plates on cloth. From afar several become one, so that every glint stays at least a pixel wide
vec3 plates(float size,out float edge){vec2 c=vMapUv*uUm/size;float f=max(length(dFdx(c)),length(dFdy(c))),l=max(0.,log2(f*1.5)),b=floor(l);vec2 o=c/exp2(b+1.);o.x+=.5*mod(floor(o.y),2.);if(h22(floor(o)+7.).x<l-b)b+=1.;c/=exp2(b);c.x+=.5*mod(floor(c.y),2.);vec2 i=floor(c),q=fract(c)-.5;edge=max(abs(q.x),abs(q.y));fxC=length(q);fxI=i;fxL=clamp(f*2.2-.4,0.,1.);return vec3(h22(i),h22(i+31.7).x);}`,
 color:`if(vQ!=0){float e;if(vQ==4){vec3 h=plates(.0085,e);diffuseColor.rgb*=mix(mix(.35,1.25,smoothstep(.56,.40,fxC)),1.,fxL)*(.75+.5*h.z);}
 else if(vQ==8){vec3 h=plates(.019,e);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.78,.79,.82),step(.45,h.z)*.9)*mix(smoothstep(.47,.42,e)*.97+.03,.88,fxL);}
 else if(vQ==16){float a=abs(dot(normalize(vNormal),normalize(vViewPosition)));diffuseColor.rgb=mix(diffuseColor.rgb,pal(a*.95+vMapUv.x*2.+vMapUv.y*1.3)*.75+.15,.42);}}
 if(vH>=0.)diffuseColor.rgb*=.55+.6*smoothstep(0.,.25,vH);`,
 // each plate hangs a little differently and moves a little
 normal:`if(vQ!=0){vec3 T=normalize(cross(normal,vec3(.31,.85,.42))),B=cross(normal,T);float e;if(vQ==16){vec2 p=vMapUv*uUm*26.;vec2 w=vec2(sin(p.x+2.*sin(p.y*.7)),sin(p.y*1.3+2.*sin(p.x*.6)));normal=normalize(normal+(T*w.x+B*w.y)*.10);}
 else{vec3 h=plates(vQ==4?.0085:.019,e);vec2 t=(h.xy-.5)*(vQ==4?.80:.30)+.05*sin(uTime*vec2(2.1,1.7)+h.yx*40.)*(vQ==4?1.:.5);normal=normalize(normal+T*t.x+B*t.y);}}`,
 rough:`if(vQ!=0)roughnessFactor=vQ==8?.10:vQ==4?.24:.20;`,metal:`if(vQ!=0)metalnessFactor=vQ==16?.85:.96;`,
 // at night the lamps of cars and camps all around are caught by one plate after another
 glow:`if(vQ!=0){vec3 r=(vec4(reflect(-normalize(vViewPosition),normal),0.)*viewMatrix).xyz;float s=0.;vec3 hu=vec3(0.);for(int i=0;i<4;i++){float a=float(i)*1.7+.6;vec3 d=normalize(vec3(cos(a),.18+.16*float(i%2),sin(a)));float g=pow(max(0.,dot(r,d)),vQ==16?50.:140.);s+=g;hu+=g*(.45+.75*pal(float(i)*.27+.1));}vec3 b=abs(vF);totalEmissiveRadiance+=hu*uNight*(vQ==16?.5:2.1)*(.6+2.2*(b.r+b.g+b.b))*(.35+diffuseColor.rgb)+diffuseColor.rgb*uNight*.05;}
 // a string of small lights woven into mane and tail
 if(vH>=0.){float q=vH*13.+floor(vMapUv.x*90.)*.37,d=abs(fract(q)-.5),w=max(fwidth(q),.02);totalEmissiveRadiance+=diffuseColor.rgb*uNight*(.16+2.6*(1.-smoothstep(.03,.05+w,d))*min(1.,.10/w)*(.55+.45*sin(uTime*2.3+floor(q)*2.1)));}`};
// ---- fetching
export async function loadPonies(F){const b=await model('models/ponies.json'),dv=new DataView(b),n=dv.getUint32(0,true),H=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n))),D=4+n,at=F.H.people.length,out=[];
 for(const[i,p]of H.people.entries()){p.pony=i+1;p._b=b;p._D=D;const pi=at+i;F.leg[pi]=p.rest[10][1]-p.rest[12][1];F.gr||(F.gr=Fans.grips(F));F.gr[pi]=Fans.grips({b,D,H:{people:[p]}})[0];await F.play(p,pi);
  const T=await Promise.all(['c','n'].map(k=>F.pic(p.id+'_'+k)));T[0].colorSpace=THREE.SRGBColorSpace;const m=[];for(let l=0;l<3;l++){m[l]=F.make(p,pi,l,T);await next()}out.push({p,m})}
 return new Ponies(F,out)}
export class Ponies{
 constructor(F,list){this.F=F;this.list=list;this.meshes=list.flatMap(o=>o.m);this.at=F.H.people.length}
 // everything is on the card: now they count as people
 enter(){const F=this.F;for(const o of this.list){F.H.people.push(o.p);F.mesh.push(o.m);for(const m of o.m){m._n=0;F.group.add(m)}}F.ponies=this}
 // where the hips and the neck are, and how far mane and tail stay behind
 swing(a,dt){const F=this.F,p=F.H.people[a.pi],S=a.sg_||(a.sg_={o:[0,0,0,0],t:null});dt=min(dt,.05);const C=cos(a.h+(a.wh||0)),N=sin(a.h+(a.wh||0)),rd=a.k=='ride';
  for(let k=0;k<2;k++){const j=k?5:0,r=p.rest[j],M=F.mat,q=a.pi*F.fr+a.lr,x0=(q%F.tw)*60+j*3,y=Math.floor(q/F.tw),o=(y*1020+x0)*4,X=[r[0]-(k?.05:.12),r[1]-(k?.05:.05),r[2]],P=[0,1,2].map(i=>M[o+i*4]*X[0]+M[o+i*4+1]*X[1]+M[o+i*4+2]*X[2]+M[o+i*4+3]);
   const wx=a.x+(P[0]*C+P[2]*N)*a.s,wz=a.z+(-P[0]*N+P[2]*C)*a.s,s=S[k]||(S[k]={x:wx,z:wz,vx:0,vz:0});if(hypot(s.x-wx,s.z-wz)>1.5){s.x=wx;s.z=wz;s.vx=s.vz=0}
   const w=k?10:7.5,z=k?.30:.22,n=max(1,Math.ceil(dt/.012)),h=dt/n;for(let i=0;i<n;i++){s.vx+=(w*w*(wx-s.x)-2*z*w*s.vx)*h;s.vz+=(w*w*(wz-s.z)-2*z*w*s.vz)*h;s.x+=s.vx*h;s.z+=s.vz*h}
   let dx=(s.x-wx)*1.5,dz=(s.z-wz)*1.5;if(rd){dx-=Math.cos(a.h)*a.v*.045;dz+=Math.sin(a.h)*a.v*.045}let fx=dx*C-dz*N,fz=dx*N+dz*C;if(fx>0)fx*=.25;const m=k?.34:.46,l=hypot(fx,fz),g=l>1e-4?m*Math.tanh(l/m)/l:1;S.o[k*2]=fx*g;S.o[k*2+1]=fz*g}
  return S.o}}
