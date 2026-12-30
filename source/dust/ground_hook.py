# ground_hook.py <site folder> [a|b|c|d]: dust behind the other cars, made by the same simulation as your own. Replaces others_hook.py, with or without others_off.py. Checks everything before writing
#  a: only within 26 m of you   b: a patch of dust follows the nearest moving car   c: the nearest three, one on phones   d: like c, low wisps
import sys
V=sys.argv[2] if len(sys.argv)>2 else 'd'
F={n:open(sys.argv[1]+'/'+n).read() for n in('app.js','kickup.js','fx.js')}
def rp(n,a,b,k=1):
    assert F[n].count(a)==k,(n,F[n].count(a),a[:90]);F[n]=F[n].replace(a,b)
A,K='app.js','kickup.js'
a=F[A].index("// the other cars trail a little dust too.");b=F[A].index("function wheelDust(dt){");assert a<b
F[A]=F[A][:a]+"""// The other cars trail dust too, from the same simulation as yours: a smaller patch of it follows each of the nearest moving cars.
// OV: how many cars at once (0: none of their own, only what drives through your patch), and the style
const OV={n:%s,st:%d},OD={};function othersDust(dt){if(mud.dry<.02||dt<=0||state.mode=='row'){for(const k of kd.more)k.live=0;return}const L=[];cam.getWorldDirection(tmp);
 for(const q of traffic.cars){if(q.me||CARS[q.i].walk)continue;const o=OD[q.i]||(OD[q.i]={x:q.x,z:q.z,w:null}),dx=q.x-o.x,dz=q.z-o.z,m=Math.hypot(dx,dz);o.x=q.x;o.z=q.z;const v=m/dt;o.v=m<3?Math.min(v,12):0;if(o.v<.8){o.w=null;continue}
  const ex=q.x-cam.position.x,ez=q.z-cam.position.z,d=Math.hypot(ex,ez),mine=kd.more.some(k=>k.car==q.i);
  // a car behind the camera counts as farther away, and one that already has dust keeps it unless another is clearly closer
  L.push({q,o,d,dx,dz,r:(ex*tmp.x+ez*tmp.z<-8?d*2+30:d)*(mine?.7:1)})}
 L.sort((a,b)=>a.r-b.r);if(!OV.n){for(const e of L.slice(0,2)){const c=CARS[e.q.i],s=Math.hypot(e.q.x-S.pos.x,e.q.z-S.pos.z),n=clamp((26-s)/7,0,1);if(n>0)roll4(kd,e,n,dt,c,1)}return}
 const top=L.slice(0,OV.n).filter(e=>e.d<115);
 for(const k of kd.more){const e=top.find(e=>e.q.i==k.car);if(e)e.k=k;else k.car=k.live>0&&k.car!=null?-1:null}
 for(const e of top)if(!e.k){const k=kd.more.find(k=>k.car==null);if(k){e.k=k;k.car=e.q.i;k.at=null;e.o.w=null}}
 for(const e of top)if(e.k){const m=Math.hypot(e.dx,e.dz)||1,x=e.q.x-e.dx/m*9,z=e.q.z-e.dz/m*9,p=e.k.at||(e.k.at=[x,z]),f=1-Math.exp(-dt*1.5);p[0]+=(x-p[0])*f+e.dx*(1-f);p[1]+=(z-p[1])*f+e.dz*(1-f);roll4(e.k,e,ss(e.d,115,85)*(1+.7*ss(e.d,20,60)),dt,CARS[e.q.i])}
 for(const k of kd.more)if(k.live>0&&k.at)k.update(dt,k.at[0],k.at[1],state.wind*.75+state.dust*3,state.wind*.25+state.dust)}
// four wheels, as under your own car
function roll4(k,e,n,dt,c,other){const{q,o,dx,dz}=e,cs=Math.cos(q.h),sn=Math.sin(q.h),w=c.box[2]*.72,W=[[1,1],[1,-1],[-1,1],[-1,-1]].map(([f,s])=>{const u=f*c.wb*.5,t=s*w;return[q.x+cs*u+sn*t,q.z-sn*u+cs*t]}),a=clamp((o.v-.8)/3.5,0,1)*(OV.st==2?.85:.30)*n*mud.dry;
 if(o.w&&a>0)W.forEach((p,i)=>{const b=o.w[i];if(Math.hypot(p[0]-b[0],p[1]-b[1])<2)k.wheel(b[0],b[1],p[0],p[1],dx/dt,dz/dt,a*(i>1?1:.55),c.k,dt,other)});o.w=W}
"""%dict(a=(0,4),b=(1,4),c=('low?1:3',4),d=('low?1:3',2))[V]+F[A][b:]
if "wheelDust(dt);othersDust(dt);kd.update(" not in F[A]: rp(A,"wheelDust(dt);kd.update(","wheelDust(dt);othersDust(dt);kd.update(")
rp(A,"ugC:u.uGlC});scene.add(kd.grain)","ugC:u.uGlC});scene.add(kd.grain);for(let i=0;i<OV.n;i++){const k=new KickUp(R,{low,lite:40,noise:n3t,noise2:nzT,amb:u.uAmb,keyC:u.uKey,gl:u.uGL,gc:u.uGC,ug:u.uGl,ugC:u.uGlC});k.set(OV.st);kd.more.push(k)}")
rp('fx.js',"     if(vB.z>8.)col*=2.1;\n","")
# the size of a patch is a setting now, so every patch shares one set of shaders
rp(K,"constructor(R,{low=false,noise,","constructor(R,{low=false,lite=0,noise,")
rp(K,"const N=this.N=low?120:168,","this.more=[];this.lite=lite;const uG={value:this.G=lite||G},N=this.N=lite?(low?80:112):low?120:168,uE={value:1/N},")
rp(K,"toneMapped:false,uniforms:{t0:{value:null},t1:{value:null},uC:{","toneMapped:false,uniforms:{uG,uE,t0:{value:null},t1:{value:null},uC:{",2)
rp(K,"const float G=${G}.,E=1./${N}.;","uniform float uG,uE;\n#define G uG\n#define E uE\n")
rp(K,"const float G=${G}.;const int N=","uniform float uG,uE;\n#define G uG\nconst int N=")
rp(K,"/${(G/N).toFixed(3)})","/(uG*uE))")
rp(K,"const M=this.M=low?1500:5000;","const M=this.M=lite?1:low?1500:5000;")
rp(K,"if(D.g&&v>.5){let n","if(D.g&&v>.5&&!this.lite){let n")
rp(K,"const c=G/this.N,u=this.sim","const c=this.G/this.N,u=this.sim")
a=F[K].index("if(this.w.transparent!=!!under)");b=F[K].index("const u=this.w.uniforms;u.t0.value=this.a.textures[0];u.t1.value=this.a.textures[1];u.tDepth.value=depth;{");assert a<b
F[K]=F[K][:a]+"""const L=[this,...this.more].filter(k=>k.on);if(!L.length)return!!under;for(const k of L)k.far=k==this?0:Math.hypot(k.C.x-cam.position.x,k.C.y-cam.position.z);
  // farthest first, each laid over what is behind it
  L.sort((a,b)=>b.far-a.far).forEach((k,i)=>k._ray(cam,depth,key,lamp,this.out,!!under||i>0));return true}
 _ray(cam,depth,key,lamp,out,over){const w=this.w;w.transparent=over;w.blending=over?THREE.CustomBlending:THREE.NoBlending;w.blendSrc=THREE.OneFactor;w.blendDst=THREE.OneMinusSrcAlphaFactor;"""+F[K][b:]
rp(K,"this._draw(this.w,this.out);c.matrixWorld.identity();return true}","this._draw(this.w,out);c.matrixWorld.identity()}")
for n in F:open(sys.argv[1]+'/'+n,'w').write(F[n])
