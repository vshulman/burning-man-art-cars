#!/usr/bin/env python3
# python3 more.py <site folder>   once, on a folder that already has crowd.py (crowds that build up). Before the size patch.
# Cheaper people: the same look and behaviour for less processor and graphics time, so that several times as many fit in a frame.
import sys,os,re
S=sys.argv[1].rstrip('/')+'/';H=os.path.dirname(os.path.abspath(__file__))+'/'
def R(f):return open(S+f,encoding='utf-8').read()
def W(f,t):open(S+f,'w',encoding='utf-8').write(t)
n=R('night.js');k=R('kin.js');p=R('people.js');a=R('app.js')
if 'prep(e,dt)' in n:sys.exit('already in')
def one(t,o,w,c=1):
    if t.count(o)!=c:sys.exit('not found %d: %s'%(t.count(o),o[:110]))
    return t.replace(o,w)
def part(t,a_,b_):
    i=t.index(a_);j=t.index(b_,i);return i,j

PREP=r""" // once a frame: every car's turn as two numbers, people sorted into cells, things in the way sorted into cells (again when more arrive), and the cars that move
 prep(e,dt){for(const c of e.cars){c.ch=Math.cos(c.h);c.sh=Math.sin(c.h)}
  const G=this.pg||(this.pg=new Map());if((this.pgn=(this.pgn||0)+1)%900==0)G.clear();else for(const l of G.values())l.length=0;for(const a of this.a){if(a.hid)continue;const k=(Math.floor(a.x/PC)+4096)*8192+Math.floor(a.z/PC)+4096;let l=G.get(k);if(!l)G.set(k,l=[]);l.push(a)}
  const S=this.o.solid;if(this.sn!==S.length||this.pgn%240==0){this.sn=S.length;const M=this.sg=new Map();for(const s of S){const r=s[2]+SR,x1=Math.floor((s[0]+r)/SC),z1=Math.floor((s[1]+r)/SC);for(let x=Math.floor((s[0]-r)/SC);x<=x1;x++)for(let z=Math.floor((s[1]-r)/SC);z<=z1;z++){const k=(x+4096)*8192+z+4096;let l=M.get(k);if(!l)M.set(k,l=[]);l.push(s)}}}
  const M=this.mc||(this.mc=[]);M.length=0;for(const c of e.cars)if(c.sp>.25)M.push(c);this.calm=!this.away&&e.mode!='row'}
 // nobody drives near this place
 quiet(x,z){if(!this.calm)return false;for(const c of this.mc)if((c.x-x)**2+(c.z-z)**2<1600)return false;return true}
 near_(x,z){return this.sg.get((Math.floor(x/SC)+4096)*8192+Math.floor(z/SC)+4096)||NONE}
 // gap() without a new array: the distance is returned, the way out is in G3[1], G3[2]
 gap_(x,z,c){const dx=x-c.x,dz=z-c.z,ch=c.ch,sh=c.sh,lx=dx*ch-dz*sh-c.box[0],lz=dx*sh+dz*ch,qx=Math.abs(lx)-c.box[1],qz=Math.abs(lz)-c.box[2];let nx,nz,d;if(qx>0||qz>0){const a=Math.max(qx,0),b=Math.max(qz,0);d=Math.hypot(a,b);nx=a/d*Math.sign(lx);nz=b/d*Math.sign(lz)}else if(qx>qz){d=qx;nx=Math.sign(lx)||1;nz=0}else{d=qz;nx=0;nz=Math.sign(lz)||1}G3[1]=nx*ch+nz*sh;G3[2]=-nx*sh+nz*ch;return d}
"""
# ---- 1. steer(): obstacles and other people are looked up in a grid instead of going through all of them
i,j=part(n," steer(a,e,want,wx,wz,dt,cars,still){"," // ---- the realistic bodies (people.js)")
s=n[i:j]
# things in the way: only those in this person's cell
# (a later package, next-wave/room-for-more/solids.py, already looks obstacles up by place with nearby(): then its lookup stays and ours is left out)
OWN=('nearby(this.o.solid,a.x,a.z)' not in s)
if OWN:
    s=one(s,"if(!rd&&!still){let hit=null,hd=2.2;for(const s of this.o.solid){","if(!rd&&!still){let hit=null,hd=2.2;for(const s of this.near_(a.x,a.z)){")
    s=one(s,"if(rd)for(const s of this.o.solid){","if(rd)for(const s of this.near_(a.x,a.z)){")
else:
    if s.count('nearby(this.o.solid,a.x,a.z)')!=2:sys.exit('steer: nearby() found %d times, expected 2'%s.count('nearby(this.o.solid,a.x,a.z)'))
    L=[l for l in PREP.split('\n') if l.startswith('  const S=this.o.solid;if(this.sn!==S.length')]
    if len(L)!=1:sys.exit('own obstacle grid not found in PREP')
    PREP=PREP.replace(L[0]+'\n','').replace(" near_(x,z){return this.sg.get((Math.floor(x/SC)+4096)*8192+Math.floor(z/SC)+4096)||NONE}\n","")
# cars: no new array for every distance
s=one(s,"const[d,nx,nz]=this.gap(a.x,a.z,c),m=gy+(rd?3.5:1);","const d=this.gap_(a.x,a.z,c),nx=G3[1],nz=G3[2],m=gy+(rd?3.5:1);")
s=one(s,"const[d,nx,nz]=this.gap(a.x,a.z,c);if(d<gy*.8)","const d=this.gap_(a.x,a.z,c),nx=G3[1],nz=G3[2];if(d<gy*.8)")
# room for each other: the people in the cells around
o="for(let k=a.i+1;k<this.a.length;k++){const b=this.a[k];if(b.hid)continue;"
w="{const G=this.pg,cx=Math.floor(a.x/PC),cz=Math.floor(a.z/PC);for(let gi=-1;gi<2;gi++)for(let gj=-1;gj<2;gj++){const l=G.get((cx+gi+4096)*8192+cz+gj+4096);if(l)for(let k=0;k<l.length;k++){const b=l[k];if(b.i<=a.i||b.hid)continue;"
s=one(s,o,w)
s=one(s,"a.x+=ox/d*u;a.z+=oz/d*u;b.x-=ox/d*u;b.z-=oz/d*u}}}","a.x+=ox/d*u;a.z+=oz/d*u;b.x-=ox/d*u;b.z-=oz/d*u}}}}}")
n=n[:i]+PREP+s+n[j:]
n=one(n,"const TAU=Math.PI*2,","const PC=2.4,SC=10,SR=6.5,NONE=[],G3=[0,0,0],TAU=Math.PI*2,")

# ---- 2. update(): the grids once a frame; a dancer who has reached a place in a crowd that nobody disturbs is only looked at a few times a second
n=one(n,"this.e_=e;this.track(e,dt);const sp","this.e_=e;this.track(e,dt);this.prep(e,dt);const sp")
o="let want=0,wx=a.tx,wz=a.tz,dn=0,run=(a.cr||1.1)*(wet?.72:1);a.dance=0;"
i=n.index(o);j=n.index("this.steer(a,e,want,wx,wz,dt,cars,dn);",i)+len("this.steer(a,e,want,wx,wz,dt,cars,dn);")
b=n[i+len(o):j]
b=re.sub(r'\bdt\b','da',b)
n=n[:i]+"let da=dt+(a.zt||0);a.zt=0;if(a.cw&&a.at&&a.k=='dance'&&!a.an&&!a.out&&a.v<.05&&a.fade>=1&&!a.wear&&(a.R=Math.hypot(a.x-e.cam.x,a.z-e.cam.z))>9&&this.quiet(a.x,a.z)){if(da<(a.zn||.12)){a.zt=da;this.nz++;continue}a.zn=.1+rnd()*.06}"+o+b+n[j:]
n=one(n,"this.sp=sp;this.np=0;","this.sp=sp;this.np=0;this.nz=0;")

# ---- 3. pose(): the old stick skeleton is only worked out for who still needs it
n=one(n,"this.B.a[o+24]=a.st||0}\n  const cl=Math.cos(ln)","this.B.a[o+24]=a.st||0}\n  if(this.folk&&!a.wear&&a.k!='kite'&&(a.k!='spin'||a.fan))return;\n  const cl=Math.cos(ln)")
# ---- 4. far from the camera, or out of the picture: riders and walkers think 20 times a second and roll on in between
n=one(n,"if(da<(a.zn||.12)){a.zt=da;this.nz++;continue}a.zn=.1+rnd()*.06}","if(da<(a.zn||.12)){a.zt=da;this.nz++;continue}a.zn=.1+rnd()*.06}else if(!a.cw&&!a.fol&&a.fade>=1&&!a.wear&&!a.scare&&a.k=='ride'&&a.R>(a.sn?60:28)){if(da<.048){a.zt=da;this.nc++;a.h+=(a.tr||0)*dt;a.x+=Math.cos(a.h)*a.v*dt;a.z-=Math.sin(a.h)*a.v*dt;a.R=Math.hypot(a.x-e.cam.x,a.z-e.cam.z);continue}this.mdt=dt}")
n=one(n,"this.sp=sp;this.np=0;this.nz=0;","this.sp=sp;this.np=0;this.nz=0;this.nc=0;")
i_,j_=part(n," steer(a,e,want,wx,wz,dt,cars,still){"," // ---- the realistic bodies (people.js)")
s_=n[i_:j_]
s_=one(s_,"steer(a,e,want,wx,wz,dt,cars,still){const rd=a.k=='ride',","steer(a,e,want,wx,wz,dt,cars,still){const mt=this.mdt||dt;this.mdt=0;const rd=a.k=='ride',")
s_=one(s_,"a.h+=a.tr*dt;","a.h+=a.tr*mt;")
s_=one(s_,"a.x+=Math.cos(a.h)*a.v*dt;a.z-=Math.sin(a.h)*a.v*dt;","a.x+=Math.cos(a.h)*a.v*mt;a.z-=Math.sin(a.h)*a.v*mt;")
s_=one(s_,"const q=Math.hypot(a.x-ox_,a.z-oz_)/dt;","const q=Math.hypot(a.x-ox_,a.z-oz_)/mt;")
n=n[:i_]+s_+n[j_:]
# who is in the picture: remembered for the next frame
n=one(n,"if(!seen(a.x,a.z,1)&&a.k!='spin'&&a.k!='kite')continue;this.pose(a,dt,e);","if(!(a.sn=seen(a.x,a.z,1))&&a.k!='spin'&&a.k!='kite')continue;this.pose(a,dt,e);")

# ---- 5. small things in the draw lists: no new arrays for every bike's light, and whether a car covers a loose bike is asked twice a second
n=one(n,"const c=[0,1,2].map(i=>k.g1[i]*.6+k.g2[i]*.4);this.puddle(k.x,","const c=BC;c[0]=k.g1[0]*.6+k.g2[0]*.4;c[1]=k.g1[1]*.6+k.g2[1]*.4;c[2]=k.g1[2]*.6+k.g2[2]*.4;this.puddle(k.x,")
n=one(n,"const PC=2.4,","const BC=[0,0,0],PC=2.4,")
n=one(n,"if(p.ex&&!this.free(p.x,p.z,e.cars,-1.5)){p.off=1;continue}","if(p.ex&&((this.pgn+p.r)&31)==0&&!this.free(p.x,p.z,e.cars,-1.5)){p.off=1;continue}")
# ---- 6. every person gets the same set of fields from the start, in the same order. Before, each had its own mix of them,
# and the browser could not take the short way to any of them (145 different layouts among 181 people)
K=set()
for f in['night.js','kin.js','people.js','fans.js','costumes.js','rides.js','bounce.js']:
    t=n if f=='night.js' else R(f)
    K|=set(re.findall(r'(?<![\w$.])a\.([A-Za-z_$][\w$]*)',t))
K-={'length','needsUpdate','set','setUsage','array','addUpdateRange','clearUpdateRanges','constructor','count','data','getComponent','isInterleavedBufferAttribute','itemSize','normalized','arr','push','map','filter','forEach','slice','sort','some','every','find','indexOf','x','z','h','v','fade','seed','s','ph','tx','tz','crank','spin','lean','hy','wait','st'}
NUM=['x','z','h','v','fade','seed','s','ph','tx','tz','crank','spin','lean','hy','wait','st']
if len(K)+len(NUM)>240:sys.exit('too many fields: %d'%len(K))
AG="class Ag{constructor(){"+"".join("this.%s=.5;"%k for k in NUM)+"".join("this.%s=void 0;"%k for k in sorted(K))+"}}\n"
o="const a={k,i:id++,x:0,z:0,h:0,v:0,"
i_=n.index(o);j_=n.index("...x};",i_)
n=n[:i_]+"const a=Object.assign(new Ag(),{"+n[i_+len("const a={"):j_]+"...x});"+n[j_+len("...x};"):]
n=one(n,"const BC=[0,0,0],",AG+"const BC=[0,0,0],")
# ---- 7. how big the crowd is follows the picture quality: the people are made once, for the biggest crowd, and those not needed stay away
# CROWD: times today's number of riders and crowd sizes, for the lighter Auto steps, for Medium and Auto, and for High. ?crowd=2 in the address fixes it for a test
CROWD=[1,2,3]
n=one(n,"const a=add('ride',{fx:1,b:bk++,","const a=add('ride',{q:(g*.618034)%1,fx:1,b:bk++,")
n=one(n,"this.all=this.pk.concat(this.ex);this.started=0}","this.all=this.pk.concat(this.ex);this.started=0;this.mx=o.more||1;this.dens=1}\n // m times today's crowd, up to what was made at the start\n crowd(m){this.o.more=Math.max(1,Math.min(m,this.mx));this.dens=this.o.more/this.mx+1e-6}")
n=one(n,"else if(wet&&a.dry){a.fol=a.slot=null;a.out=0;a.fade=Math.max(0,a.fade-dt*.8);if(!a.fade){a.hid=1;continue}}","else if(wet&&a.dry||a.q>=this.dens){a.fol=a.slot=null;a.out=0;a.fade=Math.max(0,a.fade-dt*.8);if(!a.fade){if(a.cw)this.tidy(a);a.hid=1;continue}}")
a=one(a,"const l=new Life({R,low,","const CW=+(new URLSearchParams(location.search).get('crowd')||0),l=new Life({more:low?1:CW||%d,R,low,"%max(CROWD))
a=one(a,"max:low?24:40}","max:low?24:40*(l.mx||1)}")
a=one(a,"life=l;await halfIn(l)","life=l;l.crowd(low?1:CW||%d);await halfIn(l)"%CROWD[1])
a=one(a,"f.capm=m==2?99:low?10:16}","f.capm=m==2?99:low?10:16;life.crowd&&life.crowd(low?1:+(new URLSearchParams(location.search).get('crowd')||0)||%s[m])}"%str(CROWD).replace(' ',''))
k=one(k,"const MAX=640,","const MAX=2048,")
# ---- 8. people.js: the seven numbers-per-person lists of each body become one list, so a frame sends one block per body instead of seven
p=one(p,"const max=this.o.max;g._a=[];for(let i=0;i<7;i++){const a=new THREE.InstancedBufferAttribute(new Float32Array(max*4),4);a.setUsage(THREE.DynamicDrawUsage);g.setAttribute('i'+i,a);g._a.push(a)}g.instanceCount=0;",
 "const max=this.o.max,ib=g._b=new THREE.InstancedInterleavedBuffer(new Float32Array(max*28),28);ib.setUsage(THREE.DynamicDrawUsage);for(let i=0;i<7;i++)g.setAttribute('i'+i,new THREE.InterleavedBufferAttribute(ib,4,i*4));g.instanceCount=0;")
p=one(p,"const G=m.geometry._a,o=i*4,S=(k,x,y,z,w)=>{const A=G[k].array;A[o]=x;A[o+1]=y;A[o+2]=z;A[o+3]=w};S(0,a.x,a.y||0,a.z,a.h);S(1,a.r0,a.r1,a.w,a.fade);S(2,a.lean||0,a.s,a.seed,a.lit?1:0);S(3,...a.g,a.m1);S(4,...a.g2,a.m2);S(5,...a.tint,a.glow);const J=a.j;if(J)S(6,J.bp||0,J.sag||0,J.nod||0,J.sway||0);else S(6,0,0,0,0);return l}",
 "const A=m.geometry._b.array,o=i*28,g=a.g,g2=a.g2,t=a.tint,J=a.j;A[o]=a.x;A[o+1]=a.y||0;A[o+2]=a.z;A[o+3]=a.h;A[o+4]=a.r0;A[o+5]=a.r1;A[o+6]=a.w;A[o+7]=a.fade;A[o+8]=a.lean||0;A[o+9]=a.s;A[o+10]=a.seed;A[o+11]=a.lit?1:0;A[o+12]=g[0];A[o+13]=g[1];A[o+14]=g[2];A[o+15]=a.m1;A[o+16]=g2[0];A[o+17]=g2[1];A[o+18]=g2[2];A[o+19]=a.m2;A[o+20]=t[0];A[o+21]=t[1];A[o+22]=t[2];A[o+23]=a.glow;if(J){A[o+24]=J.bp||0;A[o+25]=J.sag||0;A[o+26]=J.nod||0;A[o+27]=J.sway||0}else A[o+24]=A[o+25]=A[o+26]=A[o+27]=0;return l}")
p=one(p,"if(k)B.geometry._a.forEach((b,i)=>b.array.set(A.geometry._a[i].array.subarray(0,k*4),B._n*4));","if(k)B.geometry._b.array.set(A.geometry._b.array.subarray(0,k*28),B._n*28);")
p=one(p,"if(n)for(const a of m.geometry._a){a.clearUpdateRanges();a.addUpdateRange(0,n*4);a.needsUpdate=true}","if(n){const a=m.geometry._b;a.clearUpdateRanges();a.addUpdateRange(0,n*28);a.needsUpdate=true}")
# ---- 9. lists that nobody draws this frame are not sent to the graphics card
n=one(n,"this.P.t.needsUpdate=this.B.t.needsUpdate=true;","if(!F||L.pn+L.pf>0)this.P.t.needsUpdate=true;this.B.t.needsUpdate=true;")
n=one(n,"for(const a of[this.dA,this.dB,this.dC])a.needsUpdate=true;","if(nd>0)this.dA.needsUpdate=this.dB.needsUpdate=this.dC.needsUpdate=true;")
n=one(n,"this.pA.needsUpdate=this.pB.needsUpdate=true;","if(this.np>0)this.pA.needsUpdate=this.pB.needsUpdate=true;")
n=one(n,"this.tp.needsUpdate=this.cp.needsUpdate=true}","if(night)this.tp.needsUpdate=this.cp.needsUpdate=true}")
n=one(n,"g.instanceCount=L[k];g.attributes.iI.needsUpdate=true;","g.instanceCount=L[k];if(L[k]>0)g.attributes.iI.needsUpdate=true;")
W('app.js',a);W('kin.js',k);W('people.js',p)
W('night.js',n)
print('people: cheaper update in')
