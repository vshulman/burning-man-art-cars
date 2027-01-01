// The playa: cracked ground, mountains, the Man, the Temple, camps and every light that stands on it.
import * as THREE from 'three';
import {haze,shared} from './sky.js';
import {wetGround} from './mud.js';
import {man,manWood} from './man.js';
import {farShadow,dusty} from './root.js';
import {PIECES} from './art.js';
import {PS} from './size.js';
export const CITY_R=430*PS,NL=22,NC=4,TRK=240;
const TAU=Math.PI*2;let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
export const at=(clock,r)=>{const a=clock/12*TAU;return new THREE.Vector3(Math.sin(a)*r,0,-Math.cos(a)*r)}; // 12:00 is -z
const hues=['#ff2d6f','#ff7a1a','#ffc23a','#27e0a0','#19b8ff','#7a4dff','#ff3df0','#fff0d0'].map(c=>new THREE.Color(c));
// the ground's picture holds six grey panes: shade, slope x, slope y; cracked crust above, loose dust below. The card sorts them into two textures
export function groundTex(){const t=()=>new THREE.WebGLRenderTarget(1024,1024,{depthBuffer:false,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter,magFilter:THREE.LinearFilter,wrapS:THREE.RepeatWrapping,wrapT:THREE.RepeatWrapping,anisotropy:8});return[t(),t()]}
export function groundPack(R,img,rts){const t=new THREE.Texture(img);t.format=THREE.RedFormat;t.flipY=false;t.generateMipmaps=false;t.minFilter=t.magFilter=THREE.NearestFilter;t.unpackAlignment=1;t.needsUpdate=true;
 const m=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{t:{value:t},du:{value:dustMap()},k:{value:0}},vertexShader:'void main(){gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'uniform sampler2D t,du;uniform int k;void main(){ivec2 p=ivec2(gl_FragCoord.xy)+ivec2(0,k*1024);gl_FragColor=vec4(texelFetch(t,p,0).r,texelFetch(t,p+ivec2(1024,0),0).r,texelFetch(t,p+ivec2(2048,0),0).r,k==1?texture2D(du,gl_FragCoord.xy/1024.).r:1.);}'}),q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),m),s=new THREE.Scene(),c=new THREE.Camera(),o=R.getRenderTarget(),ac=R.autoClear,sa=R.shadowMap.autoUpdate;
 q.frustumCulled=false;s.add(q);R.autoClear=false;R.shadowMap.autoUpdate=false;rts.forEach((x,i)=>{m.uniforms.k.value=i;R.setRenderTarget(x);R.render(s,c)});R.setRenderTarget(o);R.autoClear=ac;R.shadowMap.autoUpdate=sa;t.dispose();m.uniforms.du.value.dispose();m.dispose();q.geometry.dispose()}
export const PG={value:new THREE.Vector4(-.8,1,1,1)}; // loose dust (how much), colour difference, slopes, far streaks
// where feet and wheels have ground the crust to dust: one grey value every 12 m, .5 is the plain mix, more is dustier. Loosely tied to the pieces that draw a crowd: uneven, off to one side, never a ring
export const DUSTY={near:.34,far:58,open:-.10,vary:.20,loved:'space-whale pulse-and-bloom tree-of-tenere big-rig-jig believe mariposa raygun-gothic-rocketship serpent-mother uchronia flybrary shrumen-lumen trojan-horse dance-dance-immolation embrace sonic-runway-2 the-orb mazu'.split(' ')}; // added at most, metres it reaches, added in the open, slow changes, the popular ones
function dustMap(){const N=256,W=3072,d=new Uint8Array(N*N),T=at(12,CITY_R),h=(i,j)=>{const q=Math.sin(i*127.1+j*311.7)*43758.5453;return q-Math.floor(q)},e=t=>t*t*(3-2*t),v=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),a=e(x-i),b=e(y-j);return(h(i,j)*(1-a)+h(i+1,j)*a)*(1-b)+(h(i,j+1)*(1-a)+h(i+1,j+1)*a)*b};
 const L=[[0,0,14,1],[T.x,T.z,14,1],...PIECES.map((p,i)=>[p.x,p.z,p.rad,DUSTY.loved.includes(p.id)?.5+.5*h(i,3):.3*h(i,5)])].map(([x,z,r,k],i)=>{const a=h(i,11)*6.283,o=4+10*h(i,17);return[x+Math.cos(a)*o,z+Math.sin(a)*o,r,k]});
 for(let j=0;j<N;j++)for(let i=0;i<N;i++){const x=((i+.5)/N-.5)*W,z=((j+.5)/N-.5)*W,wob=.35+1.3*v(x/27+9,z/27+4),edge=e(Math.min(1,Math.max(0,(1500-Math.hypot(x,z))/200)));let m=1;
  for(const[a,b,rad,k]of L){const q=Math.hypot(x-a,z-b)-rad,R=DUSTY.far*(.6+.4*k)*wob;if(q<R)m*=1-k*e(1-Math.max(0,q)/R)*(.35+.65*v(x/19+1,z/19+8))}
  const o=DUSTY.open+(v((x*.8+z*.6)/190+3+wob*.12,(z*.8-x*.6)/190+7)*.6+v((x*.5-z*.87)/71,(z*.5+x*.87)/71+5)*.4-.5)*2*DUSTY.vary*edge;d[j*N+i]=Math.round(255*Math.min(1,Math.max(0,.5+o*m+DUSTY.near*(1-m))))}
 const t=new THREE.DataTexture(d,N,N,THREE.RedFormat);t.minFilter=t.magFilter=THREE.LinearFilter;t.unpackAlignment=1;t.needsUpdate=true;return t}
export function ground(texC,texN,noise){
 noise.wrapS=noise.wrapT=THREE.RepeatWrapping;noise.anisotropy=2;
 const u={uPG:PG,uWv:{value:new THREE.Vector4(.5,.5,2,0)},uC:{value:texC},uN:{value:texN},uNz:{value:noise},uLp:{value:Array.from({length:NL},()=>new THREE.Vector4())},uLc:{value:Array.from({length:NL},()=>new THREE.Vector3())},uCar:{value:Array.from({length:NC},()=>new THREE.Vector4(0,9e3,1,0))},uUnder:{value:Array.from({length:NC},()=>new THREE.Vector3())},uWh:{value:Array.from({length:NC},()=>new THREE.Vector2(1.2,.7))},uBox:{value:Array.from({length:NC},()=>new THREE.Vector4(-.35,1.55,.52,0))},uTrk:{value:null},uTk:{value:new THREE.Vector4(.42,1.5,0,.6)},uTrkC:{value:new THREE.Vector3(0,0,1/4096)},uFoot:{value:null},uFt:{value:new THREE.Vector4(0,0,1/30,0)},uFe:{value:1/2048},uWind:shared.uWind,uGL:{value:null},uGC:{value:new THREE.Vector4(0,0,1/150,1)},uMir:{value:null},uMirM:{value:new THREE.Matrix4()},uMirK:{value:0},uMirL:{value:0},uLn:{value:NL}};
 const m=new THREE.MeshStandardMaterial({color:0xffffff,roughness:.93,metalness:0});
 let ex=s=>{Object.assign(s.uniforms,u,{uNight:shared.uNight,uSunDir:shared.uSunDir});
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vW;').replace('#include <begin_vertex>','#include <begin_vertex>\nvW=(modelMatrix*vec4(position,1.)).xyz;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
varying vec3 vW;uniform sampler2D uC,uN,uNz,uTrk;uniform vec3 uTrkC;uniform sampler2D uFoot;uniform vec4 uFt;uniform float uFe;uniform vec4 uTk;uniform vec3 uWind;uniform vec4 uLp[${NL}];uniform vec3 uLc[${NL}];uniform vec4 uCar[${NC}];uniform vec3 uUnder[${NC}];uniform vec2 uWh[${NC}];uniform vec4 uBox[${NC}];uniform float uNight,uMirK,uMirL,uWet;uniform int uLn;uniform sampler2D uGL,uMir;uniform vec4 uGC;uniform mat4 uMirM;uniform vec4 uWv,uPG;vec2 gSl;float gTrk,gWear,gBare,gPile;vec2 gRut;`)
  .replace('#include <map_fragment>',`
 vec2 p=vW.xz;float dist=length(vFogDir);
 float n1=texture2D(uNz,vec2(p.x*.83+p.y*.56,p.y*.83-p.x*.56)*.0043).r,n2=texture2D(uNz,p*.031+.37).r,n3=texture2D(uNz,p*.0011+.7).r;
 // how much loose dust lies here: patches, long streaks along the wind, and it fills the cracks before it covers the plates
 float lo=texture2D(uNz,p*.055+.13).r*.55+texture2D(uNz,p*.27+.6).r*.45,sk=texture2D(uNz,vec2(dot(p,vec2(.94,.34))*.0085+n1*.08,dot(p,vec2(-.34,.94))*.052+n3*.8+n1*.30)).r;
 vec2 pw=p+n3*vec2(9.,-7.);vec4 k1=texture2D(uC,pw*.24),k2=texture2D(uC,vec2(pw.x*.799+pw.y*.602,pw.y*.799-pw.x*.602)*.31+.31),d1=texture2D(uN,pw*.20+.4),d2=texture2D(uN,vec2(pw.x*.454-pw.y*.891,pw.y*.454+pw.x*.891)*.043);
 float kx=smoothstep(.46,.54,n2*.6+lo*.4),kr=mix(k1.r,k2.r,kx)*1.4375;kr=mix(kr,1.,.55*uWet);vec2 ks=mix(k1.gb*2.-1.,mat2(.799,-.602,.602,.799)*(k2.gb*2.-1.),kx);
 float cv=lo*.20+sk*.72*uPG.w+n1*.44+(1.-uPG.w)*.36+d2.r*.25-.395,fw=.10+.14*smoothstep(25.,140.,dist),cb=(cv-.5)*1.8-.10+.16*uPG.x+textureLod(uN,p*(1./3072.)+.5,0.).a-.502,du=smoothstep(-fw,fw,cb+(1.-min(kr,1.1))*.50);
 vec3 c0=mix(vec3(.272,.209,.138)*mix(1.,kr*mix(1.,kr,.5),1.),vec3(.56,.431,.284)*pow(d1.r*1.4375,1.7)*(.3+.7*d2.r*1.4375)*mix(min(1.,.08+.92*kr*kr*sqrt(kr)),1.,smoothstep(-fw*.3,fw*1.3,cb)),du);c0=mix(vec3(.410,.320,.212)*dot(c0,vec3(.82,1.,1.38))*.999,c0,uPG.y);
 {float nf=1.-smoothstep(15.,130.,dist),nb=1.-smoothstep(60.,300.,dist),ls=1.;
#if NUM_DIR_LIGHTS > 0
 ls=clamp(dot(directionalLights[0].direction,(viewMatrix*vec4(0.,1.,0.,0.)).xyz)*3.2,.14,1.);
#endif
 gSl=-(mix(ks*.95*mix(.15,1.,smoothstep(.45,1.,kr)),(d1.gb*2.-1.)*.85*ls,du)*nf+mat2(.454,.891,-.891,.454)*(d2.gb*2.-1.)*(.05+.17*du)*mix(1.,ls,du)*nb)*uPG.z*(1.-.45*uWet);}
 c0=mix(c0,vec3(.427,.334,.222)*mix(.66,1.2,du),smoothstep(30.,260.,dist)*.45);
 c0*=.87+.20*n1+.10*(n2-.5)+.10*(n3-.5);c0=mix(c0,c0*vec3(1.05,.99,.90),n3);
 // tyre tracks: a height map drawn by the wheels. Low is the rut, high the ridge of dust pushed up beside it
 {vec2 q=abs(p-uTrkC.xy)*${(1/TRK).toFixed(7)};float m=(1.-smoothstep(.40,.49,max(q.x,q.y)))*.5;vec2 tuv=p*${(1/TRK).toFixed(7)};float e=uTrkC.z;vec2 hw=texture2D(uTrk,tuv).rg;float h=hw.r;gWear=min(1.,hw.g*1.25)*m*2.*(1.-uWet);gRut=vec2(texture2D(uTrk,tuv+vec2(e,0.)).r-texture2D(uTrk,tuv-vec2(e,0.)).r,texture2D(uTrk,tuv+vec2(0.,e)).r-texture2D(uTrk,tuv-vec2(0.,e)).r)*m;gTrk=(h-.502)*2.*m;}
 // dry ground only takes a mark where loose dust lies on the crust; after rain it takes the whole rut
 vec4 tk=mix(uTk,vec4(.42,1.5,0.,.6),uWet);{float s=lo;float pk=mix(1.,smoothstep(.36,.58,s),tk.z);pk=mix(pk,1.,gWear);gTrk*=pk;float gn=texture2D(uNz,p*.19+.21).r*.5+s*.5;gWear*=smoothstep(gn*.45-.12,gn*.45+.25,gWear);gRut*=pk*(1.+gWear*uWv.z);}
 // the Walking Pod's feet: a finer map of the ground around it, one pressed print for every foot that lands
 if(uFt.w>0.){vec2 fu=(p-uFt.xy)*uFt.z,fx=dFdx(fu),fy=dFdy(fu);float fm=max(abs(fu.x),abs(fu.y));if(fm<.495){fu+=.5;fm=1.-smoothstep(.45,.49,fm);
  #define FT(o) textureGrad(uFoot,fu+o,fx,fy).r
  float f0=FT(0.),fh=(f0-.502)*2.*fm;gTrk=fh<0.?min(gTrk,fh):max(gTrk*(1.-fh),fh);gRut+=(vec2(FT(vec2(uFe*1.5,0.)),FT(vec2(0.,uFe*1.5)))-f0)*fm*mix(2.9,3.5,uWet);}}
 gBare=gWear*smoothstep(.0,.22,-gTrk)*uWv.x;gPile=gWear*smoothstep(.0,.20,gTrk)*uWv.y;if(gWear>.004){float cr=min(kr,1.15);c0*=mix(vec3(1.),vec3(.74,.70,.65)*pow(cr,1.6),gBare);c0=mix(c0,vec3(.55,.43,.305)*(.84+.32*n2),gPile*.78);}
 float bk=0.;{vec2 q=p*mat2(.96,.28,-.28,.96);float l=abs(fract(q.x*.05+.35*texture2D(uNz,q*.004).r*3.)-.5);bk=smoothstep(.018,.0,l)*n2*.5;}
 c0*=1.+(gTrk<0.?tk.x*gTrk:.38*tk.x*gTrk)-.13*bk*smoothstep(120.,20.,dist);
 // wind-blown sand snaking over the ground
 if(uWind.z>.01){vec2 wd=vec2(.94,.34);float al=dot(p,wd),ac=dot(p,vec2(-wd.y,wd.x));float w1=texture2D(uNz,vec2(al*.0065-uWind.x*.055,ac*.045+.12*n1)).r,w2=texture2D(uNz,vec2(al*.021-uWind.x*.13,ac*.15+.3)).r;c0=mix(c0,vec3(.52,.42,.31),smoothstep(.50,.86,w1*.62+w2*.46)*uWind.z*.42*smoothstep(220.,60.,dist));}
 float occ=0.,woc=1.;vec3 under=vec3(0.);for(int i=0;i<${NC};i++){vec2 q=p-uCar[i].xy;if(dot(q,q)>420.+uBox[i].w*500.)continue;vec2 cp=vec2(dot(q,vec2(uCar[i].z,-uCar[i].w)),dot(q,vec2(uCar[i].w,uCar[i].z)));vec2 bx=max(abs(cp-vec2(uBox[i].x,0.))-uBox[i].yz,0.);float bb=dot(bx,bx),bh=1.+uBox[i].w*uBox[i].w*.9;occ=max(occ,exp(-bb*5.5/bh)/(1.+.35*uBox[i].w));vec2 wq=(abs(cp)-uWh[i])*vec2(1.,1.7);woc*=1.-.9*exp(-dot(wq,wq)*16.);under+=uUnder[i]*exp(-bb*2.2/bh)*(.55+(uBox[i].w>0.?.0:.45)*sin(cp.x*2.+1.));}
 diffuseColor.rgb=c0*vec3(.93,1.10,1.43)*.98;`)
  .replace('#include <normal_fragment_maps>',`{vec2 g=gSl*vec2(1.,-1.)*(1.-tk.w*clamp(-gTrk,0.,1.)*(1.-gWear)+1.1*gBare-.72*gPile)+(vec2(n1,n2)-.5)*.04-gRut*vec2(1.,-1.)*tk.y;normal=normalize((viewMatrix*vec4(normalize(vec3(g.x,1.,-g.y)),0.)).xyz);}`)
  .replace('#include <aomap_fragment>',`
 float k=1.-.82*occ;reflectedLight.indirectDiffuse*=k;reflectedLight.indirectSpecular*=k*.6;reflectedLight.directDiffuse*=1.-.25*occ;
 vec3 wn=normalize((vec4(normal,0.)*viewMatrix).xyz);
 for(int i=0;i<uLn;i++){vec3 L=uLp[i].xyz-vW;float d2=dot(L,L);float r=uLp[i].w;if(d2>=r*r)continue;float w=clamp(1.-d2*d2/(r*r*r*r),0.,1.);vec3 l=L*inversesqrt(d2);float nl=max(dot(wn,l),0.);reflectedLight.directDiffuse+=diffuseColor.rgb*uLc[i]*(nl*w*w/(d2+1.));
  vec3 hv=normalize(l+normalize(-vFogDir));reflectedLight.directSpecular+=uLc[i]*(pow(max(dot(wn,hv),0.),28.)*w*w/(d2+3.)*.10);}
 reflectedLight.directDiffuse+=diffuseColor.rgb*under;
 {vec2 q=(p-uGC.xy)*uGC.z;float e=1.-smoothstep(.36,.5,max(abs(q.x),abs(q.y)));vec3 g=texture2D(uGL,q+.5).rgb;
  // grains tilted towards the light catch more of it
  reflectedLight.directDiffuse+=diffuseColor.rgb*g*e*uGC.w*(.82+.5*(n2-.4)+.9*(wn.x+wn.z)*.5);}
 // sheen: the lit cars and beams smeared down the ground, stronger towards grazing angles
 if(uMirK>.001){vec3 vd=normalize(-vFogDir);float fr=pow(1.-clamp(vd.y,0.,1.),4.);vec4 mp=uMirM*vec4(vW,1.);vec2 q=mp.xy/mp.w;vec3 c=vec3(0.);float W=0.,j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
  for(int i=0;i<7;i++){float o=(float(i)+j)/7.;vec2 d=vec2(wn.x*.05+(fract(o*4.7+j)-.5)*.035,o*.34*(.35+fr)+wn.z*.03);float k=exp(-o*2.4);c+=min(textureLod(uMir,q+d,3.2+o*1.8-uMirL).rgb,vec3(14.))*k;W+=k;}
  reflectedLight.directSpecular+=c/W*uMirK*(.012+.20*fr)*(.75+.5*n2);}
 reflectedLight.directDiffuse*=woc;reflectedLight.indirectDiffuse*=woc;`)};{const o=ex;ex=s=>{o(s);wetGround(s);farShadow(s)}}ex.key='ground';haze(m,ex);
 // the same ground for the mounds of dust: add() gets the finished shader. Slope and shade come from the mound itself
 const make=add=>{const q=new THREE.MeshStandardMaterial({color:0xffffff,roughness:.93,metalness:0}),e=s=>{ex(s);s.fragmentShader=s.fragmentShader.replace('#include <emissivemap_fragment>',`{float e=.03,h=pileAt(vL,vW.xz);vec2 d=vec2(e/uCl.z,0.);vec2 g=vec2(pileAt(vL+d,vW.xz+vec2(uCs.x,-uCs.y)*e)-h,pileAt(vL+d.yx,vW.xz+uCs.yx*e)-h)/e;g=vec2(g.x*uCs.x+g.y*uCs.y,-g.x*uCs.y+g.y*uCs.x);vec3 n0=normalize((vec4(normal,0.)*viewMatrix).xyz);normal=normalize((viewMatrix*vec4(normalize(n0+vec3(-g.x,0.,-g.y)),0.)).xyz);diffuseColor.rgb*=1.+.35*smoothstep(.0,.12,h);}\n#include <emissivemap_fragment>`).replace('vec3 totalDiffuse =',`{vec3 a_=texture2D(uAO,cu(vL)).rgb;float o_=clamp(1.-pow(max(0.,1.-a_.r*uAK),1.5)*(1.-.68*min(1.,a_.g*2.6)),0.,1.);vec3 k_=mix(vec3(1.),vec3(.07,.075,.09),o_);reflectedLight.directDiffuse*=k_;reflectedLight.indirectDiffuse*=k_;reflectedLight.indirectSpecular*=k_;}\nvec3 totalDiffuse =`);add(s)};e.key='mound';return haze(q,e)};
 const g=new THREE.CircleGeometry(15000,96);g.rotateX(-Math.PI/2);const o=new THREE.Mesh(g,m);o.receiveShadow=true;return{mesh:o,u,make};
}
export function mountains(){ // ridged noise terrain around the basin
 const P=new Uint8Array(512);for(let i=0;i<256;i++)P[i]=rnd()*256;for(let i=0;i<256;i++)P[i+256]=P[i];
 const v=(x,y)=>{const i=Math.floor(x),j=Math.floor(y);let f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);const h=(a,b)=>P[(P[a&255]+b)&255]/255;return(h(i,j)*(1-f)+h(i+1,j)*f)*(1-g)+(h(i,j+1)*(1-f)+h(i+1,j+1)*f)*g};
 const fb=(x,y)=>{let s=0,a=.5,w=1;for(let o=0;o<7;o++){let n=1-Math.abs(2*v(x,y)-1);n*=n;s+=n*a*w;w=Math.min(1,n*1.6);x=x*2.03+5.1;y=y*2.03+1.7;a*=.5}return s};
 const A=900,R=46,pos=[],col=[],idx=[],c=new THREE.Color();
 for(let j=0;j<=R;j++)for(let i=0;i<=A;i++){const a=i/A*TAU,t=j/R,r=4300+6200*Math.pow(t,1.15),x=Math.cos(a)*r,z=Math.sin(a)*r;
  const am=.35+.65*Math.pow(.5+.5*Math.sin(a*1.0+2.2),1.2)+.25*Math.sin(a*3.1+.6);const env=Math.pow(Math.sin(Math.min(1,t*1.25)*Math.PI*.5),1.5)*(t>.8?1-(t-.8)*2.2:1);
  const aa=(i%A)/A*TAU,xx=Math.cos(aa)*r,zz=Math.sin(aa)*r;const h=fb(xx*.00042+9,zz*.00042+9);const y=-30+env*Math.max(.18,am)*1150*Math.pow(h,1.15)+env*70*fb(xx*.003,zz*.003);
  pos.push(x,y,z);const q=fb(xx*.0016+3,zz*.0016+y*.002);c.setRGB(.33+.12*q,.245+.085*q,.175+.055*q).multiplyScalar(.62+.55*q);col.push(c.r,c.g,c.b)}
 for(let j=0;j<R;j++)for(let i=0;i<A;i++){const a=j*(A+1)+i,b=a+A+1;idx.push(a,a+1,b,a+1,b+1,b)}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.setIndex(idx);g.computeVertexNormals();
 return new THREE.Mesh(g,haze(new THREE.MeshStandardMaterial({vertexColors:true,roughness:1,metalness:0,side:THREE.DoubleSide})));
}
// The new Mayan Warrior's center laser: eight parallel beams (yellow-green, red, blue-violet) that merge into one white column from far away.
// uP: camera distance, how the row of beams is turned to the camera (x, z), size of a pixel at one metre
export const midMat=()=>new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,uniforms:{uC:{value:new THREE.Color(.80,.92,1.)},uNight:{value:0},uP:{value:new THREE.Vector4(20,1,0,.001)},uT:shared.uTime},
 vertexShader:'varying vec2 vU;varying float vW;void main(){vU=uv;vec4 p=modelViewMatrix*vec4(position,1.);vW=length(modelMatrix[0].xyz);gl_Position=projectionMatrix*p;}',
 fragmentShader:`varying vec2 vU;varying float vW;uniform vec3 uC;uniform float uNight,uT;uniform vec4 uP;
 void main(){float x=(vU.x-.5)*vW,y=vU.y*420.,D=length(vec2(uP.x,y)),px=D*uP.w,far=smoothstep(9.,28.,uP.x);vec3 c=vec3(0.);
  for(int i=0;i<8;i++){float f=float(i),o=(f-3.5)*.056,q=mod(f,2.)*.05-.025;vec3 k=i==3?vec3(.20,.03,1.5):i==1||i==4||i==6?vec3(.70,.0,.03):vec3(.46,.85,.0);float r0=i==3?.021:.013,r=max(r0,px*.75),t=(x-(o*uP.y+q*uP.z))/r;c+=k*exp(-t*t)*r0/r*(.86+.14*sin(y*31.+f*9.-uT*23.)*sin(y*7.3-uT*11.+f));}
  c*=mix(.62,.35,far);float w=max(.085,px*1.1),h=x/w;c+=uC*(exp(-h*h)*far*2.6+exp(-abs(x)*5.5)*mix(.012,.034,far)*(1.-smoothstep(vW*.32,vW*.5,abs(x))));
  gl_FragColor=vec4(c*uNight*pow(clamp(1.-vU.y,1e-4,1.),.9)*smoothstep(0.,.004,vU.y),1.);}`});
export const beamGeo=new THREE.PlaneGeometry(1,1).translate(0,.5,0),beamMat=(c,w)=>new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,uniforms:{uC:{value:c},uNight:shared.uNight},vertexShader:'varying vec2 vU;void main(){vU=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec2 vU;uniform vec3 uC;uniform float uNight;void main(){float x=abs(vU.x-.5)*2.;gl_FragColor=vec4(uC*uNight*pow(clamp(1.-x,1e-4,1.),${w})*pow(clamp(1.-vU.y,1e-4,1.),1.4)*smoothstep(0.,.01,vU.y),1.);}`});
const Y_=new THREE.Vector3(),bx=new THREE.Vector3(),bz=new THREE.Vector3(),bM=new THREE.Matrix4();
// turn a flat beam to face the camera
export function aim(m,d,pos,cam,w,l){bz.subVectors(cam,pos);bx.crossVectors(d,bz).normalize();bz.crossVectors(bx,d);bM.makeBasis(bx,d,bz);m.quaternion.setFromRotationMatrix(bM);m.position.copy(pos);m.scale.set(w,l,1)}
export function build(gltf,low,manG,camps={taken:()=>false,bikes:[]}){
 const own={};gltf.scene.traverse(o=>{if(o.isMesh)own[o.material.name]=o.material});manG.scene.updateMatrixWorld(true);if(man.glow)own.manwood=manWood(own.wood);
 const kinds=[],casters=[],G=new THREE.Group(),lights=[],solid=[],mats={},em=[];gltf.scene.updateMatrixWorld(true);
 const fix=(m,bk='')=>{const id=m.name+bk;if(mats[id])return mats[id];if(bk)m=m.clone();m.vertexColors=!/neon|light/.test(m.name);if(m.map)m.map.anisotropy=4;if(/neon|light/.test(m.name)){m.emissive.set(m.name=='neon'?0xffffff:0xffb066);m.color.set(.5,.5,.5);em.push(m);m.vertexColors=false;
   const ex=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vIC;').replace('#include <begin_vertex>','#include <begin_vertex>\n#ifdef USE_INSTANCING_COLOR\nvIC=instanceColor;\n#else\nvIC=vec3(1.);\n#endif');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vIC;').replace('#include <emissivemap_fragment>','totalEmissiveRadiance*=vIC;')};ex.key='em';haze(m,ex)}else{const d=s=>dusty(s);d.key='dy';haze(m,d)}if(m.name=='canvas'||m.name=='cloth')m.side=THREE.DoubleSide;if(bk){const o=m.onBeforeCompile,k=m.customProgramCacheKey();m.onBeforeCompile=(s,r)=>{o(s,r);s.vertexShader=s.vertexShader.replace(/void main\(\)\s*\{/,'attribute float aF;varying float vBf;\nvoid main(){vBf=aF;');s.fragmentShader=s.fragmentShader.replace(/void main\(\)\s*\{/,'varying float vBf;\nvoid main(){if(vBf<.995&&fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))>=vBf)discard;')};m.customProgramCacheKey=()=>k+'bk'}return mats[id]=m};
 // bikes: aF is how much of each one is there (bikes.js)
 const part=(g,n)=>{const b=new THREE.BufferGeometry();b.index=g.index;Object.assign(b.attributes,g.attributes);b.groups=g.groups;b.boundingBox=g.boundingBox;b.boundingSphere=g.boundingSphere;b.setAttribute('aF',new THREE.InstancedBufferAttribute(new Float32Array(n).fill(1),1));return b};
 const inst=(name,list,sectors=1)=>{const root=(name=='man'?manG:gltf).scene.getObjectByName(name);const inv=root.matrixWorld.clone().invert();kinds.push([name,root,list]);const S=Array.from({length:sectors},()=>[]);for(const e of list)S[Math.floor(((Math.atan2(e.p.z,e.p.x)/TAU+1)%1)*sectors)].push(e);
  root.traverse(o=>{if(!o.isMesh)return;const L=inv.clone().multiply(o.matrixWorld),m=name=='man'&&man.glow&&o.material.name=='wood'?own.manwood:fix(own[o.material.name]||o.material,name=='bike'?'~':'');for(const s of S){if(!s.length)continue;const im=new THREE.InstancedMesh(name=='bike'?part(o.geometry,s.length):o.geometry,m,s.length);const M=new THREE.Matrix4(),q=new THREE.Quaternion(),sc=new THREE.Vector3();
   s.forEach((e,i)=>{q.setFromAxisAngle(THREE.Object3D.DEFAULT_UP,e.r||0);M.compose(e.p,q,sc.setScalar(e.s||1)).multiply(L);im.setMatrixAt(i,M);const c=m.name=='neon'?(e.c||hues[0]):m.name=='cloth'?(e.k||hues[7]):null;if(c)im.setColorAt(i,c);else if(m.name=='light')im.setColorAt(i,hues[7])});
   im.computeBoundingSphere();im.castShadow=im.receiveShadow=true;G.add(im);o.geometry.computeBoundingBox();const bb=o.geometry.boundingBox.clone().applyMatrix4(L);casters.push({im,bike:name=='bike',h:bb.max.y*1.25,r:Math.hypot(Math.max(-bb.min.x,bb.max.x),Math.max(-bb.min.z,bb.max.z))*1.25,p:s.map(e=>[e.p.x,e.p.z])})}})};
 // only things whose shadow can land near the cars are drawn into the shadow maps. d: direction to the sun or moon
 const cast=(x,z,d,h)=>{const l=Math.hypot(d.x,d.z)||1,sx=d.x/l,sz=d.z/l,tn=Math.max(.002,d.y/l),R=h*1.45;for(const c of casters)c.im.castShadow=c.p.some(q=>{const a=q[0]-x,b=q[1]-z,u=a*sx+b*sz,v=Math.abs(b*sx-a*sz);return a*a+b*b<(30+c.r)**2||v<R+c.r&&u>-R-c.r&&u<270+c.r&&(u-R-c.r)*tn<c.h})};
 const pick=()=>hues[Math.floor(rnd()*hues.length)],cloth=()=>new THREE.Color().setHSL(rnd(),.15+rnd()*.5,.25+rnd()*.35);
 inst('man',[{p:new THREE.Vector3(),r:0,c:man.neon}]);solid.push([0,0,man.hit]);lights.push(...man.lights);
 const T=at(12,CITY_R);inst('temple',[{p:T}]);const places=[{k:'man',x:0,z:0,n:'The Man'},{k:'temple',x:T.x,z:T.z,n:'The Temple'}];solid.push([T.x,T.z,9.6]);lights.push([T.x,8,T.z,60,new THREE.Color(1.6,.85,.35),230]);
 // lamplighter spires along the promenades
 const lamps=[];for(const[ck,a,b]of[[6,26,112],[12,26,CITY_R-24],[3,26,CITY_R-8],[9,26,CITY_R-8]])for(let r=a;r<b;r+=26)for(const s of[-1,1]){const d=at(ck,1),n=new THREE.Vector3(-d.z,0,d.x);const p=d.clone().multiplyScalar(r).addScaledVector(n,s*7.5);lamps.push({p,r:Math.atan2(-d.z,d.x)+Math.PI/2})}
 inst('lamp',lamps,4);for(const l of lamps){solid.push([l.p.x,l.p.z,.45]);lights.push([l.p.x,2.9,l.p.z,17,new THREE.Color(1.5,.82,.34),17])}
 // bikes leaning around the art, and near the parking spot
 const bikes=[...camps.bikes];for(const p of PIECES){for(let i=0;i<9;i++){const t=rnd()*TAU,r=p.rad+1.4+rnd()*1.7;if(p.m=='sonic-mic')continue;if(p.len){/* beside a gate, clear of the way through */const a=(Math.floor(rnd()*8)-3.5)*9.83+2+rnd()*5,b=(rnd()<.5?-1:1)*(2.7+rnd()*1.3),c=Math.cos(p.r),s=Math.sin(p.r);bikes.push({p:new THREE.Vector3(p.x+b*c+a*s,0,p.z-b*s+a*c),r:rnd()*TAU,k:cloth()});continue}bikes.push({p:new THREE.Vector3(p.x+Math.cos(t)*r,0,p.z+Math.sin(t)*r),r:rnd()*TAU,k:cloth()})}}
 for(let i=0;i<34;i++){const t=rnd()*TAU,r=10+rnd()*7;bikes.push({p:new THREE.Vector3(Math.cos(t)*r,0,Math.sin(t)*r),r:rnd()*TAU,k:cloth()})}if(camps.more)bikes.push(...camps.more);const nb=G.children.length;inst('bike',bikes.slice(low?40:90),4);const plain=G.children.slice(nb);
 // the city: an arc from 2:00 to 10:00, with streets at the half hours
 const mods={camp_shade:[],camp_dome:[],camp_rv:[],camp_front:[],camp_tents:[]},streets=c=>Math.abs(c*2-Math.round(c*2))*r2;let r2=0;
 const rows=low?[0,34,80,150]:[0,30,58,88,124,168,220,290];
 rows.forEach((dr,ri)=>{const r=CITY_R+dr,step=(ri?15:15.5)/(r/12*TAU)*(low&&ri?1.8:1)*(ri>4?1.5:1)*(ri>1?PS:1);for(let c=2.03;c<9.98;c+=step*(.85+.35*rnd())){const g=Math.abs(c*2-Math.round(c*2))/2/12*TAU*r;if(g<7)continue;
   const p=at(c+(rnd()-.5)*step*.2,r+(rnd()-.5)*(ri?12:4)),f=Math.atan2(-p.x,-p.z);let k;const q=rnd();if(!ri)k=q<.34?'camp_front':q<.60?'camp_shade':q<.80?'camp_dome':'camp_shade';else k=q<.40?'camp_rv':q<.62?'camp_shade':q<.84?'camp_tents':'camp_dome';
   const own_=camps.taken(p);const e={p,r:k=='camp_front'?f+Math.PI:k=='camp_shade'?f+(rnd()<.5?0:Math.PI):rnd()<.5?f+Math.PI/2:f+rnd()*.5,s:.85+rnd()*.35,c:pick(),k:cloth()};if(!own_)mods[k].push(e);
   if(!ri&&!own_){const o=at(c,r-6),cc=(k=='camp_shade'?hues[2]:e.c).clone().multiplyScalar(k=='camp_front'?1.5:1);lights.push([o.x,3.4,o.z,26,cc,k=='camp_front'?46:22])}}});
 for(const k in mods)inst(k,mods[k],low?6:10);
 // trash fence at the edge of deep playa
 const pts=[];for(let i=0;i<=5;i++){const a=(i+.5)/5*TAU;pts.push([Math.cos(a)*1150*PS,Math.sin(a)*1150*PS])}const fp=[],fi=[];pts.slice(0,5).forEach((a,i)=>{const b=pts[i+1],o=fp.length/3;fp.push(a[0],0,a[1],b[0],0,b[1],b[0],1.2,b[1],a[0],1.2,a[1]);fi.push(o,o+1,o+2,o,o+2,o+3)});
 const fg=new THREE.BufferGeometry();fg.setAttribute('position',new THREE.Float32BufferAttribute(fp,3));fg.setIndex(fi);fg.computeVertexNormals();G.add(new THREE.Mesh(fg,haze(new THREE.MeshStandardMaterial({color:0xc4551c,side:THREE.DoubleSide,transparent:true,opacity:.5,roughness:.9}))));
 // thousands of distant lights: camps, bikes and people out on the playa
 const N=Math.round((low?2600:5200)*PS),pp=new Float32Array(N*3),pc=new Float32Array(N*3),pm=new Float32Array(N*4);
 for(let i=0;i<N;i++){const mv=i<N*.16;let p,h;if(mv){const a=rnd()*TAU,r=25+Math.sqrt(rnd())*(CITY_R+160);p=new THREE.Vector3(Math.cos(a)*r,0,Math.sin(a)*r);h=.5+rnd()*1.1}else{p=at(2+rnd()*8,CITY_R+4+Math.pow(rnd(),.8)*(low?170:330));h=1+Math.pow(rnd(),4)*13}
  pp.set([p.x,h,p.z],i*3);const c=(rnd()<.45&&!mv?hues[rnd()<.6?2:7]:pick()).clone();const b=mv?.55+rnd()*.7:.5+Math.pow(rnd(),6)*5;pc.set([c.r*b,c.g*b,c.b*b],i*3);const a=rnd()*TAU,v=mv?1.5+rnd()*2.6:0;pm.set([Math.cos(a)*v,Math.sin(a)*v,rnd()*90,rnd()<.3?1:0],i*4)}
 const pg=new THREE.BufferGeometry();pg.setAttribute('position',new THREE.BufferAttribute(pp,3));pg.setAttribute('color',new THREE.BufferAttribute(pc,3));pg.setAttribute('mv',new THREE.BufferAttribute(pm,4));
 const pt=new THREE.Points(pg,new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,toneMapped:false,uniforms:{uNight:shared.uNight,uTime:shared.uTime,uPx:{value:1}},
  vertexShader:`attribute vec3 color;attribute vec4 mv;varying vec3 vC;uniform float uNight,uTime,uPx;void main(){vec3 p=position;float t=fract((uTime+mv.z)/90.)*90.-45.;p.xz+=mv.xy*t;p.y+=length(mv.xy)>0.?.05*sin(uTime*5.+mv.z):0.;vec4 q=viewMatrix*vec4(p,1.);gl_Position=projectionMatrix*q;float d=-q.z;float s=uPx*150./d;gl_PointSize=clamp(s,1.4*uPx,7.*uPx);float bl=mv.w>.5?.45+.55*sin(uTime*(2.+fract(mv.z)*6.)+mv.z):1.;vC=color*uNight*bl*min(1.,s/(1.4*uPx)+.25)*exp(-d*.0006)*(length(mv.xy)>0.?smoothstep(45.,38.,abs(t)):1.);}`,
  fragmentShader:'varying vec3 vC;void main(){float r=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(vC*pow(max(0.,1.-r),1.6)*3.2,1.);}'}));pt.frustumCulled=false;G.add(pt);
 // lasers and searchlights from the sound camps
 const beams=[],bg=beamGeo,bm=beamMat;
 for(let i=0;i<9;i++){const s=i<4,c=[2.35,4.4,7.2,9.6,2.7,3.6,5.6,8.1,9.1][i],o=at(c,CITY_R+10);const col=(s?new THREE.Color(.75,.85,1):[hues[3],hues[4],hues[6]][i%3].clone()).multiplyScalar(s?.028:.30);for(let k=0;k<(s?1:4);k++){const m=new THREE.Mesh(bg,bm(col,s?'1.3':'3.'));m.position.set(o.x,s?2:8,o.z);m.frustumCulled=false;m.userData={s,k,i,w:s?26:.9,l:s?900:700};G.add(m);beams.push(m)}}
 const Y=new THREE.Vector3(0,1,0),d=new THREE.Vector3(),x=new THREE.Vector3(),z=new THREE.Vector3(),M=new THREE.Matrix4();
 const update=(t,cam,night)=>{for(const m of beams){m.visible=night>.02;if(!m.visible)continue;const{s,k,i,w,l}=m.userData;const a=s?t*.07*(i%2?1:-1)+i*2:Math.atan2(-m.position.z,-m.position.x)+Math.sin(t*.4+i*2.1)*.9+(k-1.5)*.13*Math.sin(t*.9+i);const e=s?1.15+.15*Math.sin(t*.11+i):.10+.09*Math.sin(t*.7+i+k*.5);d.set(Math.cos(a)*Math.cos(e),Math.sin(e),Math.sin(a)*Math.cos(e));z.subVectors(cam,m.position);x.crossVectors(d,z).normalize();z.crossVectors(x,d);M.makeBasis(x,d,z);m.quaternion.setFromRotationMatrix(M);m.scale.set(s?w:w*(1+cam.distanceTo(m.position)*.0012),l,1)}
  for(const m of em)m.emissiveIntensity=(m.name=='neon'?3.4:m.name=='lightsoft'?1.5:4.2)*night;};
 return{group:G,kinds,casters,bikes,plain,lights,solid,places,update,cast,points:pt.material.uniforms.uPx};
}
