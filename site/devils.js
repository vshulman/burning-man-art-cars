// Dust devils: thin columns of dust that spin up out of nothing on a warm day, wander off with the wind and fall apart again.
// Each one is walked through at low resolution with the scene's depth, only inside its own small rectangle of the picture, so it costs next to nothing far away and nothing at all when none is in view.
// Shares the picture and the smooth upscaling of the wheel dust.
import * as THREE from 'three';
import {shared,FOG} from './sky.js';
import {prebuild} from './load.js';
import {bankG} from './bank.js';
const W=[.9404,.3401],V4=THREE.Vector4,cl=(x,a,b)=>x<a?a:x>b?b:x,ss=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)},R_=(a,b)=>a+(b-a)*Math.random();
// after photos: a thin rope that leans over, a wide billowing one, a narrow one that stands in its own skirt of dust. h: height, r: radius at the foot, g: how many times wider at the top, l: how far the top leans, o: how thick, sk: skirt, w: turns, f: 1 for a firm column that stays together
export const KINDS=[{h:[62,92],r:[1.0,1.5],g:[2.6,3.6],l:[.20,.42],o:1.5,sk:1.1,w:3.2},{h:[36,50],r:[1.6,2.2],g:[1.6,2.3],l:[.10,.24],o:1.5,sk:1.6,w:2.6,f:.5},{h:[28,46],r:[1.1,1.7],g:[1.9,2.8],l:[.04,.16],o:1.35,sk:1.5,w:3.}];
// everybody on foot or on a bike
const folk=()=>{const l=window.__app&&window.__app.life;return l&&!l.off&&l.a||[]};
export class Devils{
 constructor(D,noise3,tDi,low){this.low=low;this.a=[];this.t=0;this.next=R_(90,180);shared.devils=this.a;this.v=new THREE.Vector3();this.ndc=new V4();
  this.m=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,transparent:true,blending:THREE.CustomBlending,blendSrc:THREE.OneMinusDstAlphaFactor,blendDst:THREE.OneFactor,uniforms:{...D.u,uN:{value:noise3},tDi:{value:tDi},tDepth:{value:null},uInv:{value:new THREE.Matrix4()},uCamW:{value:new THREE.Matrix4()},uP:{value:new V4()},uQ:{value:new V4()},uL:{value:new V4()},uT:{value:0},uF:{value:0},uNr:{value:0},uV:{value:new THREE.Vector2()}},
   vertexShader:'varying vec2 vU;void main(){vU=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}',
   fragmentShader:`precision highp sampler3D;${FOG}varying vec2 vU;uniform sampler2D tDepth,tDi;uniform sampler3D uN;uniform mat4 uInv,uCamW;uniform float uStorm,uT,uF,uNr;uniform vec3 uAmb,uKey,uSunDir;
   uniform vec4 uP,uQ,uL;uniform vec2 uV;// foot x, z, height, radius | how much wider, thickness, dust along the ground, turns | lean x, z, seed, how much is there || the way it goes
   const int N=${low?14:26},M=${low?6:10};
   vec2 mid(float y){float u=y/uP.z,k=min(u*3.,1.);return uP.xy+uL.xy*u*mix(u,1.,.35)*uP.z+k*uP.w*(vec2(sin(y*.085-uT*.62+uL.z),cos(y*.071-uT*.53+uL.z*2.))*(.35+.95*u)+.45*vec2(sin(y*.23-uT*1.3+uL.z*3.),cos(y*.21-uT*1.1)));}
   // after films of real ones: narrow where it stands, opens like a bowl within its own width, then goes up
   float wide(float y){float u=y/uP.z;return uP.w*(mix(.74,.66,uF)+mix(.45,.95,uF)*(1.-exp(-y/(uP.w*1.5)))+uQ.x*pow(u,mix(.8,1.25,uF)));}
   float dens(vec3 p,float ds,float lo,out float li){li=.5;float y=max(p.y,0.),u=y/uP.z;if(u>1.)return 0.;float R=wide(y);vec2 q=p.xz-mid(y);float r=length(q)/R;if(r>1.5)return 0.;
    // folds that go round and climb, wound up tighter at the foot
    float a=uT*uQ.w+sign(uQ.w)*(.55*log(1.+y/uP.w)+y*.06),c=cos(a),n=sin(a),k=1./(.55*R+.9),k0=1./(.9*uP.w+.9);vec2 g=mat2(c,n,-n,c)*q;
    // climbs at one speed all the way, or the folds would smear out
    vec3 h=vec3(g.x*k,(y-uT*4.2)*.40*k0,g.y*k);vec2 A=texture(uN,h*.20+uL.z).rg,B=texture(uN,h*.55+A.r*.06+.37).rg;float f=A.r*.42+B.r*.26+texture(uN,vec3(g.x*k,(y-uT*3.4)*1.05*k0,g.y*k)*.47+.21).g*.34;
    if(uNr>0.)f+=uNr*.34*(texture(uN,vec3(g.x*1.5*k,(y-uT*5.)*.34*k0,g.y*1.5*k)+A.r*.1).r-.5);
    f=.5+(f-.5)*mix(1.55,.7,smoothstep(R*.25,R*1.1,ds));
    float e=r+(.5-f)*mix(1.+.5*u,.60,lo),w=smoothstep(mix(1.10,1.02,uF),mix(.05,.55,uF),e)*mix(.42,1.,max(uF,lo*.8));
    w*=mix(1.,.5+.5*smoothstep(.15,.8,r),.75-.5*u);
    w*=mix(1.,smoothstep(.34+.20*u,.62+.12*u,f)*1.5,(.35+.65*smoothstep(.0,.75,u))*(1.-.85*lo)*mix(1.,.7,uF))*smoothstep(1.,.62,u+(f-.5)*.5);
    li=clamp(.5+(f-.5)*mix(1.5,2.1,uNr)*(1.-.55*lo)+.52*dot(q/R,normalize(uSunDir.xz))*min(r,1.)/max(r,.2),0.,1.3);
    return uL.w*uQ.y*w*mix(mix(2.1,3.,uF),.46,smoothstep(.0,.7,sqrt(u)))/R*(1.+3.6*lo)*mix(1.,mix(.72,.5,smoothstep(.0,.12,u)),uNr*(1.-lo));}
   // what the wind tears off the ground: thin sheets that run in along curved lines, low and streaky, a long tail behind, and a ragged rim that leaps up round the foot
   float sheet(vec3 p,out float li){vec2 q=p.xz-uP.xy;float l=length(q)+.001,rr=l/uP.w,lr=log(rr+.2),a=uT*uQ.w*.55-sign(uQ.w)*1.25*lr,c=cos(a),n=sin(a);vec2 g=mat2(c,n,-n,c)*q/l;
    vec2 A=texture(uN,vec3(g*.55,lr*.42+uT*.50+uL.z)).rg,B=texture(uN,vec3(g*1.7,lr*.60+uT*.95)).rg;float f=A.r*.50+B.r*.50,in_=exp(-max(rr-.8,0.)*1.1),tail=smoothstep(-.1,.95,-dot(q/l,uV));
    float H=.16+.10*tail+uP.w*.85*in_*(.10+1.7*A.g*A.g+.5*B.g),v=smoothstep(.47,.64,f+.34*in_+.14*tail-.030*rr)*smoothstep(mix(4.6,8.,tail),1.2,rr);
    li=clamp(.86+(f-.5)*1.6,0.,1.3);return uL.w*uQ.z*v*exp(-pow(max(p.y,0.)/H,1.3))*(.55+1.9*in_)*smoothstep(.15,.5,rr);}
   void main(){gl_FragColor=vec4(0.);vec4 v=uInv*vec4(vU*2.-1.,textureLod(tDepth,vU,0.).r*2.-1.,1.);v.xyz/=v.w;float L=length(v.xyz);vec3 rd=mat3(uCamW)*(v.xyz/L),ro=cameraPosition;
    float j=texelFetch(tDi,ivec2(gl_FragCoord.xy)&63,0).r+.002,tr=1.,zd=0.,zw=0.,lt=0.,fb=0.,li;
    // upright first: the ray as it looks from a column that does not lean
    {vec2 o=ro.xz-uP.xy-uL.xy*ro.y,d=rd.xz-uL.xy*rd.y;float dd=max(dot(d,d),1e-6),tc=-dot(o,d)/dd,y=clamp(ro.y+rd.y*max(tc,0.),0.,uP.z),u=y/uP.z,B=wide(y)*1.4+uP.w*(.3+1.4*u)+length(uL.xy)*uP.z*.17*step(.02,u),h2=B*B-dot(o+d*tc,o+d*tc);
     if(h2>0.){float hc=sqrt(h2/dd),a=max(.5,tc-hc),b=min(L,tc+hc);bool ok=true;if(abs(rd.y)>1e-4){float g=-ro.y/rd.y,t=(uP.z-ro.y)/rd.y;a=max(a,min(g,t));b=min(b,max(g,t));}else if(ro.y>uP.z)ok=false;
      if(ok&&b>a){float ds=(b-a)/float(N);for(int i=0;i<N;i++){float t=a+(float(i)+j)*ds;vec3 p=ro+rd*t;float lo=exp(-max(p.y,0.)/(uP.w*1.35)),s=dens(p,ds,lo,li);if(s<1e-5)continue;float k=tr*(1.-exp(-s*ds));zd+=k*t;zw+=k;lt+=k*li;fb+=k*lo;tr-=k;if(tr<.02)break;}}}}
    // its shadow on whatever is there
    float sh=0.,dy=smoothstep(.10,.50,uSunDir.y);vec3 P=ro+rd*L;if(P.y<4.&&L<400.&&uSunDir.y>.12){vec3 S=uSunDir/uSunDir.y;vec2 o=P.xz-uP.xy-uL.xy*P.y,d=S.xz-uL.xy*.35;float t=-dot(o,d)/max(dot(d,d),.02),y=P.y+max(t,0.);if(y<uP.z){vec2 q=P.xz+S.xz*max(t,0.)-mid(y);float r=length(q)/wide(y);sh=smoothstep(1.25,.15,r)*exp(-y/mix(13.,28.,uF))*mix(.72,1.,uF)*uL.w*dy*(1.-uStorm);}}
    // along the ground. Steps get shorter towards it
    float Hm=.4+uP.w*1.1;
    if(tr>.02){vec2 o=ro.xz-uP.xy,d=rd.xz;float R=uP.w*8.,dd=max(dot(d,d),1e-6),tc=-dot(o,d)/dd,h2=R*R-dot(o+d*tc,o+d*tc);if(h2>0.){float hc=sqrt(h2/dd),a=max(.5,tc-hc),b=min(L,tc+hc);if(rd.y<-1e-4)a=max(a,(Hm-ro.y)/rd.y);else if(ro.y<Hm)b=min(b,(Hm-ro.y)/max(rd.y,1e-4));else b=a;
     if(b>a)for(int i=0;i<M;i++){float x=1.-(float(i)+j)/float(M),t=b-(b-a)*x*x,s=sheet(ro+rd*t,li);if(s<1e-5)continue;float k=tr*(1.-exp(-s*2.*x/float(M)*(b-a)));zd+=k*t;zw+=k;lt+=k*li*(1.-.75*sh);fb+=k*.25;tr-=k;if(tr<.02)break;}}}
    if(zw<.002&&sh<.004)return;float op=(1.-tr)*.97;vec3 c=vec3(0.);
    if(zw>=.002){lt/=zw;fb/=zw;vec3 fv=rd*(zd/zw);float sd=dot(rd,uSunDir),ph=pow(max(0.,sd),4.),nr=max(uNr,fb);
     vec3 al=mix(mix(vec3(1.02,.97,.88),vec3(1.10,1.02,.84),dy),vec3(.93,.80,.61),.75*uNr+.18)*mix(vec3(1.),vec3(.80,.72,.62),fb);
     c=1.2*al*((uAmb*1.35+skyAt(vec3(.2,.8,.2))*.40)*mix(1.,.30+1.0*lt,nr)+uKey*(.16+.92*lt)*(.70+.34*(.5+.5*sd)+1.5*ph)*mix(.5,1.,smoothstep(.0,.45,uSunDir.y)));
     c=mix(c,fogCol(fv),fogAmt(fv)*.5)*op;}
    gl_FragColor=vec4(c,op+(1.-op)*sh*.80);}`})}
 get on(){return this.a.some(d=>d.k>.01&&d.see)}
 // at: [x,z] to put one there by hand (tests and films)
 spawn(cam,kind=Math.floor(Math.random()*3),at,age=0,to=0){const K=KINDS[kind];let x,z;if(at)[x,z]=at;else{// mostly somewhere ahead, so that it can be seen, but never on top of somebody, the Man or the city
   cam.getWorldDirection(this.v);const h=Math.atan2(this.v.z,this.v.x);for(let i=0;;i++){if(i>14)return null;const a=h+R_(-1,1)*(i<9?.62:3.1),r=to?R_(90,150):R_(130,430);x=cam.position.x+Math.cos(a)*r;z=cam.position.z+Math.sin(a)*r;if(Math.hypot(x,z)>150&&z<60&&!this.a.some(d=>Math.hypot(d.x-x,d.z-z)<120)&&(i>11||!folk().some(p=>!p.hid&&Math.hypot(p.x-x,p.z-z)<34)))break}}
  const l=R_(...K.l),la=Math.atan2(W[1],W[0])+R_(-.5,.5),d={x,z,h:R_(...K.h),r:R_(...K.r),g:R_(...K.g),lx:Math.cos(la)*l,lz:Math.sin(la)*l,o:K.o,sk:K.sk,f:K.f||0,w:K.w*(Math.random()<.5?-1:1),seed:R_(0,9),age,to,life:R_(55,95),s:R_(2.2,4.4),c:R_(0,9),k:0,see:true};this.a.push(d);return d}
 // want: 0 to 1, how much the weather allows. keep: metres it stays away from the camera (art tour)
 update(dt,cam,want,keep,kd){if(!(dt>0))return;this.t+=dt;want*=ss(.10,.26,shared.uSunDir.value.y);this.want=want;
  if(want>.5&&(this.next-=dt)<9&&!this.asked&&kd&&!this.low!==null){this.asked=1;const q=new THREE.Mesh(kd.quad.geometry,this.m);q.frustumCulled=false;prebuild(kd.R,kd.sc,[kd.cam,kd.out],q).then(()=>this.ready=1,()=>this.ready=1)}
  // the first after one and a half to three minutes, then one every three to five, never two at once
  if(want>.5&&this.next<0&&this.ready){this.next=R_(180,300);if(!this.a.length){const to=keep<1&&Math.random()<.5?1:0;this.spawn(cam,undefined,undefined,0,to)}}
  for(let i=this.a.length;i--;){const d=this.a[i];d.age+=dt*(want<.5?4:1);if(want<.5&&d.age<d.life-9)d.age=d.life-9;const b=this.t*.11+d.c,ca=Math.cos(Math.atan2(W[1],W[0])+.9*Math.sin(b)+.5*Math.sin(b*2.7)),sa=Math.sin(Math.atan2(W[1],W[0])+.9*Math.sin(b)+.5*Math.sin(b*2.7)),v=d.s*(.75+.5*Math.sin(b*3.3+1));let vx=ca*v,vz=sa*v;
   // every second one wanders over to you and right past, then goes its own way
   if(d.to){const x=cam.position.x-d.x,z=cam.position.z-d.z,l=Math.hypot(x,z)||1,q=Math.min(4.2,1.8+l*.04);vx=vx*.35+x/l*q;vz=vz*.35+z/l*q;d.vx=vx;d.vz=vz;if(l<9||d.age>d.life-14)d.to=0}else if(d.vx!==undefined){const k=Math.exp(-dt/9);d.vx=vx+(d.vx-vx)*k;d.vz=vz+(d.vz-vz)*k;vx=d.vx;vz=d.vz}
   // it bends round people, who get out of its way themselves (night.js)
   {let px=0,pz=0,nr=99;const w=Math.hypot(vx,vz)||1;for(const p of folk()){if(p.hid)continue;const x=d.x-p.x,z=d.z-p.z,l=Math.hypot(x,z);if(l<36&&l>.1){const k=(1-l/36)**2;if(-(x*vx+z*vz)/w>l*.1)nr=Math.min(nr,l);px+=x/l*k;pz+=z/l*k}}const l=Math.hypot(px,pz),k=l>1e-3?Math.min(1,l*1.6)*4.5/l:0,e=Math.min(1,dt*1.5);d.px=(d.px||0)+(px*k-(d.px||0))*e;d.pz=(d.pz||0)+(pz*k-(d.pz||0))*e;d.sl=(d.sl??1)+((.42+.58*ss(12,26,nr))-(d.sl??1))*Math.min(1,dt*2);vx=vx*d.sl+d.px;vz=vz*d.sl+d.pz;const v=Math.hypot(vx,vz);if(v>5){vx*=5/v;vz*=5/v}
    // never moves closer to anyone it is already near, also not to those who stand still
    for(const p of folk()){if(p.hid)continue;const x=d.x-p.x,z=d.z-p.z,l=Math.hypot(x,z);if(l>16||l<.1)continue;const q=(vx*x+vz*z)/l,m=(16-l)*.3;if(q<m){vx+=x/l*(m-q);vz+=z/l*(m-q)}}
    const v2=Math.hypot(vx,vz);if(v2>5){vx*=5/v2;vz*=5/v2}}
   d.x+=vx*dt;d.z+=vz*dt;{const l=Math.hypot(vx,vz)||1;d.hx=vx/l;d.hz=vz/l}
   if(keep>1){const x=d.x-cam.position.x,z=d.z-cam.position.z,l=Math.hypot(x,z)||1;if(l<keep){d.x+=x/l*(keep-l)*Math.min(1,dt*2);d.z+=z/l*(keep-l)*Math.min(1,dt*2)}}
   // it grows from the ground up and, at the end, lets go of the ground last
   d.k=ss(0,7,d.age)*(1-ss(d.life-9,d.life,d.age));d.up=.35+.65*ss(0,11,d.age);if(d.age>d.life)this.a.splice(i,1)}}
 // its rectangle in the picture. false: out of view
 _rect(d,cam,w,h){const H=d.h*d.up,M=this._m||(this._m=new THREE.Matrix4());M.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);let x0=1,x1=-1,y0=1,y1=-1,near=false;const P=this.ndc,r0=d.r*8,S=shared.uSunDir.value,sx=-S.x/Math.max(.2,S.y)*22,sz=-S.z/Math.max(.2,S.y)*22,r1=d.r*(1+d.g)*1.45+d.r*2+Math.hypot(d.lx,d.lz)*H*.2;
  for(const[y,r,a=0,b=0]of[[0,r0],[H*.5,r1],[H,r1],[0,d.r*2.5,sx,sz]])for(let i=0;i<4;i++){P.set(d.x+a+d.lx*y+(i&1?r:-r),y,d.z+b+d.lz*y+(i&2?r:-r),1).applyMatrix4(M);if(P.w<.5){near=true;continue}const X=P.x/P.w,Y=P.y/P.w;x0=Math.min(x0,X);x1=Math.max(x1,X);y0=Math.min(y0,Y);y1=Math.max(y1,Y)}
  const D=Math.hypot(d.x-cam.position.x,d.z-cam.position.z);d.D=D;if(near&&D<r1+r0+8)return[0,0,w,h];if(x1<-1||x0>1||y1<-1||y0>1||x1<=x0)return null;x0=Math.max(-1,x0);x1=Math.min(1,x1);y0=Math.max(-1,y0);y1=Math.min(1,y1);const a=Math.floor((x0*.5+.5)*w),b=Math.floor((y0*.5+.5)*h);return[a,b,Math.ceil((x1*.5+.5)*w)-a,Math.ceil((y1*.5+.5)*h)-b]}
 // draws behind whatever dust is in the picture already. on: is there any. Returns whether there is something to show
 render(kd,cam,depth,on){if(this.gl){bankG.value=this.gl=0}if(!this.a.length)return on;const o=kd.out,L=[];for(const d of this.a){d.see=false;if(d.k<.01)continue;const r=this._rect(d,cam,o.width,o.height);if(r&&r[2]>0&&r[3]>0){d.see=true;L.push([d,r])}}if(!L.length)return on;if(bankG.value<.01)bankG.value=this.gl=Math.max(...L.map(q=>q[0].k));/* the glow of the sky doesn't shine through */L.sort((a,b)=>a[0].D-b[0].D);
  const R=kd.R,u=this.m.uniforms,c=kd.cam;if(!on){const q=R.getRenderTarget(),al=R.getClearAlpha();R.getClearColor(this.cc||(this.cc=new THREE.Color()));R.setRenderTarget(o);R.setClearColor(0,0);R.clear(true,false,false);R.setClearColor(this.cc,al);R.setRenderTarget(q)}
  u.tDepth.value=depth;u.uInv.value.copy(cam.projectionMatrixInverse);u.uCamW.value.copy(cam.matrixWorld);u.uT.value=this.t%3600;c.matrixWorld.copy(cam.matrixWorld);o.scissorTest=true;
  for(const[d,r]of L){const H=d.h*d.up;o.scissor.set(...r);u.uP.value.set(d.x,d.z,H,d.r*(.7+.3*d.k));u.uQ.value.set(d.g,d.o,d.sk,d.w);u.uF.value=d.f;u.uV.value.set(d.hx||0,d.hz||0);u.uNr.value=ss(70,18,d.D);u.uL.value.set(d.lx,d.lz,d.seed,d.k);kd._draw(this.m,o)}
  o.scissorTest=false;o.scissor.set(0,0,o.width,o.height);c.matrixWorld.identity();return true}
}
