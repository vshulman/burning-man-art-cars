# python throw.py <site>: flames that are thrown along a direction and then rise, for cars with `throw:<degrees above level>` in cars.js.
# Every other flame keeps the axis (0,1,0), for which each added line is a no-op.
import sys
S=sys.argv[1].rstrip('/')+'/'; f=open(S+'flame.js').read(); a=open(S+'app.js').read()
if 'attribute vec3 ix' in f: print('throw: already in'); sys.exit()
def r(s,x,y,n=1):
    assert s.count(x)==n,(s.count(x),x); return s.replace(x,y)
BS="const vec3 FAT=vec3(2.1,.72,2.1);\nmat3 bas(vec3 a){float k=1./(1.+a.y);return mat3(1.-a.x*a.x*k,-a.x,-a.x*a.z*k,a,-a.x*a.z*k,-a.z,1.-a.z*a.z*k);}\n"
f=r(f,"const VERT=`attribute vec4 ia,ib,ic;varying vec3 vP;","const VERT=`attribute vec4 ia,ib,ic;attribute vec3 ix;varying vec3 vX;varying vec3 vP;")
f=r(f,"varying vec4 vA,vB,vC;\nvoid main(){vA=ia;","varying vec4 vA,vB,vC;\n"+BS+"void main(){vX=ix;vA=ia;")
f=r(f,"vP=ia.xyz+p*ia.w;","vP=ia.xyz+bas(ix)*(ix.y<.98?p*FAT:p)*ia.w;")
f=r(f,"varying vec3 vP;varying vec4 vA,vB,vC;\nconst mat3 TW","varying vec3 vP,vX;varying vec4 vA,vB,vC;\n"+BS+"const mat3 TW")
f=r(f,"rd=normalize(vP-cameraPosition);vec2 ln=vC.xy;","rd=normalize(vP-cameraPosition);{mat3 b=bas(normalize(vX));ro=ro*b;rd=rd*b;if(vX.y<.98){ro/=FAT;rd/=FAT;}}vec2 ln=vC.xy;")
f=r(f,"this.C=at('ic');","this.C=at('ic');this.X=new THREE.InstancedBufferAttribute(new Float32Array(this.n*3),3);this.X.setUsage(THREE.DynamicDrawUsage);g.setAttribute('ix',this.X);")
f=r(f,"p.live=1;p.x=o.x;","p.live=1;p.ax=o.ax||UP;p.x=o.x;")
f=r(f,"export class Flames{","""const UP=[0,1,0];
// from the flame's own frame, where it runs along y, to the world. For a flame that stands upright the two are the same
const turn=(a,x,y,z)=>{if(a!==UP){x*=2.1;y*=.72;z*=2.1}const k=1/(1+a[1]);return[(1-a[0]*a[0]*k)*x+a[0]*y-a[0]*a[2]*k*z,-a[0]*x+a[1]*y-a[2]*z,-a[0]*a[2]*k*x+a[2]*y+(1-a[2]*a[2]*k)*z]};
export class Flames{""")
old_l="p.lx+=(p.tx+(wind[0]-p.vx)*.045/Math.sqrt(p.s)-p.lx)*k;p.lz+=(p.tz+(wind[1]-p.vz)*.045/Math.sqrt(p.s)-p.lz)*k;"
f=r(f,old_l,"let wx=(wind[0]-p.vx)*.045/Math.sqrt(p.s),wz=(wind[1]-p.vz)*.045/Math.sqrt(p.s);if(p.ax!==UP){const a=p.ax,q=1/(1+a[1]),x=wx,z=wz;wx=(1-a[0]*a[0]*q)*x-a[0]*a[2]*q*z;wz=-a[0]*a[2]*q*x+(1-a[2]*a[2]*q)*z}\n   p.lx+=(p.tx+wx-p.lx)*k;p.lz+=(p.tz+wz-p.lz)*k;")
f=r(f,"P.x+=(p.x+p.lx*2*p.s)*p.l;P.y+=(p.y+p.h*.5*H*p.s)*p.l;P.z+=(p.z+p.lz*2*p.s)*p.l;","const m=turn(p.ax,p.lx*2*p.s,p.h*.5*H*p.s,p.lz*2*p.s);P.x+=(p.x+m[0])*p.l;P.y+=(p.y+m[1])*p.l;P.z+=(p.z+m[2])*p.l;")
f=r(f,"this.C.setXYZW(i,p.lx,p.lz,p.c,p.q)});","this.C.setXYZW(i,p.lx,p.lz,p.c,p.q);this.X.setXYZ(i,...p.ax)});this.X.needsUpdate=true;")
# the glow on the cars thinks of a flame as upright: for a thrown one, stand it where the middle of the fire is
f=r(f,"const p=F[n];pos[n].set(p.x,p.y,p.z,p.s);","const p=F[n],g=p.ax===UP?0:p.h*H*p.s*.5;pos[n].set(p.x+p.ax[0]*g,Math.max(.1,p.y+p.ax[1]*g-g*.8),p.z+p.ax[2]*g,p.s);")
f=r(f,"p.set(f.x+(i&1?r:-r)+f.lx*l,f.y+t,f.z+(i&2?r:-r)+f.lz*l,1).applyMatrix4(m);","const v=turn(f.ax,(i&1?r:-r)+f.lx*l,t,(i&2?r:-r)+f.lz*l);p.set(f.x+v[0],f.y+v[1],f.z+v[2],1).applyMatrix4(m);")
# a thrown flame is stretched sideways and squeezed along its way: undo that in the noise, or its curls stand across the stream
f=r(f,"vec3 nq=vec3(q.xy,(y-uTime*4.8/sqrt(vA.w))*.62)*.72+vB.z;","float fx=mix(1.,1.8,th),fy=mix(1.,.75,th);vec3 nq=vec3(q.xy*fx,(y*fy-uTime*4.8/sqrt(vA.w))*.62)*.72+vB.z;")
f=r(f,"vec3 fq=vec3(mat2(.8,.6,-.6,.8)*q.xy*3.6,(y-uTime*5.6/sqrt(vA.w))*.95)","vec3 fq=vec3(mat2(.8,.6,-.6,.8)*q.xy*3.6*fx,(y*fy-uTime*5.6/sqrt(vA.w))*.95)")
# a burst, not a torch: dense, burnt out to yellow-white inside, orange at the rim, and strong enough for daylight
f=r(f,"float hot=smoothstep(.15,.36,h),root=1.-smoothstep(.10,.55,y+nn*.5);","float hot=smoothstep(.15,.36,h),root=1.-smoothstep(.10,.55,y+nn*.5),r_=0.;root*=1.-.82*th;")
f=r(f,"*mix(1.,.5,root)*ds*k_);","*mix(1.,.5,root)*ds*k_*(1.+2.6*th));")
f=r(f,"vec3 c=mix(vec3(1.,.12,.01)*.55,vec3(1.,.47,.13)*uHot,hot*hot);","vec3 c=mix(mix(vec3(1.,.12,.01)*.55,vec3(1.,.20,.012)*1.5,th),mix(vec3(1.,.47,.13)*uHot,vec3(1.,.60,.11)*uHot*mix(2.4,1.05,uNight),th),hot*hot);")
# and it is on fire from the lips on: a ragged cone joins the mouth to the billow, which the upright jet starts half a metre further out
f=r(f,"float off=vB.y,","float th=step(vX.y,.98);float off=vB.y,")
f=r(f,"c.z)).r<.5){t+=","c.z)).r<.5&&(th<.5||y>1.9)){t+=")
f=r(f,"if(h<.004&&y>.75)continue;","if(h<.004&&y>mix(.75,1.9,th))continue;")
f=r(f,"stem=(1.-smoothstep(.03,.055+.16*yb,length(q.xy)))*smoothstep(0.,.03,yb)*(1.-smoothstep(.25,.75,yb))*step(y,vB.w);h=max(h,stem*.34);","stem=(1.-smoothstep(.03,.055+.16*yb,length(q.xy)))*smoothstep(0.,.03,yb)*(1.-smoothstep(.25,.75,yb))*step(y,vB.w);h=max(h,stem*.34);if(th>.5&&y<1.9)h=max(h,(1.-smoothstep(.0,.045+.17*yb,length(wq.xy+(wq.xy-q.xy)*2.)))*smoothstep(-.02,.02,yb)*(1.-smoothstep(.7,1.8,yb))*step(y,vB.w)*.52);")
a=r(a,"tx=Math.cos(S.h)*q;tz=-Math.sin(S.h)*q}","tx=Math.cos(S.h)*q;tz=-Math.sin(S.h)*q}let ax;if(C.throw!=null&&rig.fire[j].name!='fire_T'){const e=C.throw*Math.PI/180,c=Math.cos(e);ax=[Math.cos(S.h)*c,Math.sin(e),-Math.sin(S.h)*c];tx=-ax[0]*.13;tz=-ax[2]*.13}")
# how much of the air around the fire lights up; a car can ask for less with `haze`
f=r(f,"q.uH.value=this.halo*.16;","q.uH.value=this.halo*.16*(this.hz??1);")
a=r(a,"fl.pass.enabled=grade.needsSwap=fl.mesh.visible;","fl.pass.hz=C.haze??1;fl.pass.enabled=grade.needsSwap=fl.mesh.visible;")
a=r(a,"s:(many?.98:.52)*C.fk,tx,tz,","s:(many?.98:.52)*C.fk,tx,tz,ax,")
open(S+'flame.js','w').write(f); open(S+'app.js','w').write(a); print('throw: added')
