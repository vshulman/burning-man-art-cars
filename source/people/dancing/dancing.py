# livelier dancing at the music cars, on the beat. python3 dancing.py <site folder>, once, on a before-size or finished folder. New: moves.js. Changes people.js, night.js and one line of app.js
import sys,os,shutil
D=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));T={}
def r(f,a,b):
    s=T.get(f) or open(D+'/'+f,encoding='utf8').read();assert s.count(a)==1,(f,s.count(a),a[:90]);T[f]=s.replace(a,b)
# ---- the moves get rows of their own in the picture of all poses
r('people.js',"import{Fans,","import{NAMES,BEATS,pose as dancer}from'./moves.js';\nimport{Fans,")
r('people.js',"this.lie={kind:'lie',n:REST,at:r};r+=REST;","this.lie={kind:'lie',n:REST,at:r};r+=REST;const PB=this.o.low?6:10;this.mv=Object.fromEntries(NAMES.map(k=>{const c={kind:'move',name:k,n:PB*BEATS,pb:PB,at:r};r+=c.n;return[k,c]}));")
r('people.js',"   for(let f=0;f<REST;f++)","   for(const k of NAMES){const c=this.mv[k],w=bite();if(w)await w;for(let f=0;f<c.n;f++){dancer(this,RE,pi,k,f/c.pb,qs,jp,at,L_,R_);this.fk(RE,qs,at,jp);this.write(pi*this.fr+c.at+f,RE,qs,jp)}}\n   for(let f=0;f<REST;f++)")
# ---- the app says where the song is, how fast, and how wild the night is
r('app.js',"life.o.ride||(life.o.ride=","if(e.song){const r=rigs[e.song.id],tk=r==rig?trackNow():others(trackNow(),state.to??state.t),b=tempo(r.c.song,tk);e.bpm=b;e.beat=songAt(M,e.song.id,r.c.song,b,shared.uTime.value,snd.on&&M&&M.c.state=='running')/4;e.song.sf=r.c.sf||0;e.song.loud=subs(r.c.song);e.wild=Math.min(1,subs(r.c.song)*1.05)*(tk=='chill'?.2:1)*(.45+.55*L.night)}else{e.beat=null;e.bpm=112;e.wild=.1}life.o.ride||(life.o.ride=")
# ---- the crowd keeps a smooth beat of its own, and everyone picks moves that fit
r('night.js',"  uPulse.value=Math.exp(-(this.ph%1)*4);","  {const b=e.bpm||112;this.bpm=b;this.bt=(this.bt||0)+dt*b/60;if(e.beat!=null){const d=e.beat-this.bt;if(Math.abs(d)>.6){const j=Math.round(d/16)*16;this.bt+=j;if(Math.abs(d-j)>.6){this.bt=e.beat;this.cut=(this.cut||0)+1}}else this.bt+=d*Math.min(1,dt*4)}}\n  uPulse.value=Math.exp(-(this.ph%1)*4);")
r('night.js'," real(a,dt,put,e){",""" // what this dancer does next. wild: 0 easy, 1 the front of a big sound system at night. Poles and wide sleeves don't go with both arms up
 move(a,e){const F=this.folk,s=this.sp,d=s?Math.max(0,this.gap(a.x,a.z,s)[0]):20,w=(e.wild||0)*(1.06-.045*Math.min(d,16))+(a.seed-.5)*.30;
  const l=w>.62?['jump','pogo','leap','leap','skip','fist','fist','wave','roof','stomp','nod']:w>.36?['fist','wave','roof','step','nod','stomp','nod','','']:['sway','float','step','nod','sway','',''];let k;for(let t=0;t<6;t++){k=pick(l);if(k!=a.mvn&&!((a.totem||F.H.people[a.pi].id=='robe')&&['jump','leap','skip','roof','wave'].includes(k)))break}
  a.mvn=k;a.mvt=Math.ceil(this.bt/4)*4+(['jump','pogo','leap','skip'].includes(k)?8:12)+4*Math.floor(rnd()*4);if(!k){const o=F.of('dance').filter(c=>(w>.36?['120_06','55_02','111_05']:['120_06','55_02']).includes(c.name));a.clip=pick(o);a.cf=rnd()*a.clip.n}else a.clip=F.mv[k];a.mlag=(rnd()-.5)*.20;a.bar=Math.floor(rnd()*4)}
 real(a,dt,put,e){""")
r('night.js',"if(kind!='walk')a.cf=rnd()*a.clip.n}","if(kind!='walk')a.cf=rnd()*a.clip.n;if(kind=='dance'&&a.suit==null){this.move(a,e);a.cutn=this.cut}}else if(kind=='dance'&&a.suit==null&&(this.bt-(a.mlag||0)>=a.mvt||a.cutn!=this.cut||a.mvt-this.bt>40)){a.pr=a.lr;a.ct=.3;if(a.cutn==this.cut||a.mvt-this.bt>40)this.move(a,e);a.cutn=this.cut}")
# recorded dances: the speed that puts their bounce on the beat, a little above the recording instead of below it
r('night.js',"else if(kind=='dance'){const b=1/(this.iv||.5);","else if(c.pb);else if(kind=='dance'&&a.suit==null){const b=this.bpm/60;sp=1.05;let bd=.30;for(const k of[.5,1,2]){const q=b*k/c.bounce,o=Math.abs(Math.log(q/1.08));if(o<bd){bd=o;sp=q}}}else if(kind=='dance'){const b=1/(this.iv||.5);")
r('night.js',"   a.cf=(a.cf+dt*FP*sp)%c.n;","   if(c.pb)a.cf=(((this.bt-a.mlag+a.bar)*c.pb)%c.n+c.n)%c.n;else a.cf=(a.cf+dt*FP*sp)%c.n;")
# closed hands for the two moves with a fist
r('people.js',"if(vFn>=${FAN_MAX})vFn=-1;if(vFn<0)return;","if(vFn>=${FAN_MAX})vFn=-1;int fw=int(i1.x+.5);bool fist=fw<${this.base}&&fw%${this.fr}>=${this.mv.pogo.at}&&fw%${this.fr}<${this.mv.fist.at+this.mv.fist.n};if(vFn<0&&!fist)return;")
# the light someone wears colours the clothes more than the skin
r('people.js',"{vec3 wn=normalize((vec4(normal,0.)*viewMatrix).xyz);totalEmissiveRadiance+=vE","{vec3 vF=vF;${l<2?'if(vF.r>=0.&&vX.y<.5)vF=mix(vF,vec3(dot(vF,vec3(.30,.50,.20)))*vec3(1.05,.97,.88),.9*(1.-nT.w))*(1.-.25*(1.-nT.w));':'vF=vF.r<0.?vF:mix(vF,vec3(dot(vF,vec3(.30,.50,.20))),.5);'}vec3 wn=normalize((vec4(normal,0.)*viewMatrix).xyz);totalEmissiveRadiance+=vE")
# ---- the dance floor: at a big sound system most of the dancers stand close together in front of the speakers
r('night.js'," ringAt(a,s){",""" // places in front of the speakers, in rows, a little uneven. It moves along the car when the camera needs the room
 // look-alikes don't stand next to each other on the floor
 mixFloor(){this.mixed=1;const l=this.a.filter(a=>a.fj!=null).sort((a,b)=>a.fj-b.fj),n={},o=[];for(const a of l)n[a.pi]=(n[a.pi]||0)+1;for(let j=0;l.length;j++){let b=0,best=-1;l.forEach((a,i)=>{let d=9;o.forEach((q,m)=>{if(q.pi==a.pi)d=Math.min(d,Math.hypot(m%6-j%6,Math.floor(m/6)-Math.floor(j/6)))});d+=n[a.pi]*.3;if(d>best){best=d;b=i}});const a=l.splice(b,1)[0];n[a.pi]--;a.fj=j;o.push(a)}}
 floor(sp,e,dt){if(!sp||!(sp.loud>=.9)){this.fl=null;return}if(!this.mixed)this.mixFloor();let f=this.fl;const N=this.a.filter(a=>a.fj!=null).length;if(f&&f.id==sp.id&&(f.t-=dt)>0)return;const wide=e.wild>.3?1:1.3,at=(j,sd,u0)=>{const k=Math.floor(j/6),h=x=>{x=Math.sin(j*12.9898+x*78.233)*43758.5453;return x-Math.floor(x)-.5},u=((j%6)-2.5+(k&1?.5:0))*1.12*wide+u0+h(1)*.45,v=2.5+k*1.12*wide+h(2)*.45,lx=sp.box[0]+u,lz=sd*(sp.box[2]+v),c=Math.cos(sp.h),s=Math.sin(sp.h);return[sp.x+lx*c+lz*s,sp.z-lx*s+lz*c]},bad=p=>p.filter(q=>this.inView(q[0],q[1],e,.5)||!this.open(q[0],q[1],.6)||e.cars.some(c=>c.id!=sp.id&&this.gap(q[0],q[1],c)[0]<1)).length,all=(s,u)=>Array.from({length:N},(_,j)=>at(j,s,u));
  if(f&&f.id==sp.id){f.t=1.5;if(Math.hypot(f.x-sp.x,f.z-sp.z)<1.5&&bad(f.p)<N*.35)return}
  const cs=Math.sign((e.cam.x-sp.x)*Math.sin(sp.h)+(e.cam.z-sp.z)*Math.cos(sp.h))||1,m=Math.max(0,sp.box[1]-2);let b=null,bn=1e9;for(const s of sp.sf?[sp.sf]:[cs,-cs])for(const u of[0,2.5,-2.5,5,-5,7.5,-7.5]){if(Math.abs(u)>m)continue;const p=all(s,u),n=bad(p)+Math.abs(u)*.1;if(n<bn-.5){bn=n;b=p}}this.fl={id:sp.id,x:sp.x,z:sp.z,p:b,t:1.5,v:this.fn=(this.fn||0)+1}}
 // the nearest place to the floor nobody can see right now: out of the picture or behind the car. A dancer far away comes in from there
 comeIn(a,sp,e){if(!this.sees(a.tx,a.tz,e))return[a.tx,a.tz];const cx=e.cam.x,cz=e.cam.z,out=this.gap(cx,cz,sp)[0]>1,c=Math.cos(sp.h),s=Math.sin(sp.h),lx=(cx-sp.x)*c-(cz-sp.z)*s-sp.box[0],lz=(cx-sp.x)*s+(cz-sp.z)*c,X=sp.box[1]*.85,Z=sp.box[2]*.85;
  const hid=(x,z)=>{if(!out)return false;const mx=(x-sp.x)*c-(z-sp.z)*s-sp.box[0]-lx,mz=(x-sp.x)*s+(z-sp.z)*c-lz;let t0=0,t1=1;for(const[o,d,h]of[[lx,mx,X],[lz,mz,Z]]){if(Math.abs(d)<1e-6){if(Math.abs(o)>h)return false;continue}const u=(-h-o)/d,v=(h-o)/d;t0=Math.max(t0,Math.min(u,v));t1=Math.min(t1,Math.max(u,v))}return t1-t0>.02};
  let b=null,m=1e9;const q={};for(let t=0;t<24;t++){q.ri=rnd()*TAU;q.rr=1.6+rnd()*(t<14?4:15);this.ringAt(q,sp);const d=this.round(q.tx,q.tz,a.tx,a.tz,sp)[0];if(d<m&&!this.inView(q.tx,q.tz,e)&&this.free(q.tx,q.tz,e.cars,1.1)&&(!this.sees(q.tx,q.tz,e)||hid(q.tx,q.tz))){m=d;b=[q.tx,q.tz]}}return b}
 // the way from one place to another around the car: how long, and where to go first
 round(x,z,tx,tz,s){const c=Math.cos(s.h),q=Math.sin(s.h),X=s.box[1],Z=s.box[2],L=(x,z)=>[(x-s.x)*c-(z-s.z)*q-s.box[0],(x-s.x)*q+(z-s.z)*c],W=(x,z)=>[s.x+(x+s.box[0])*c+z*q,s.z-(x+s.box[0])*q+z*c],a=L(x,z),b=L(tx,tz),g=Math.sign(b[1])||1,dd=Math.hypot(tx-x,tz-z);
  if(a[1]*g>Z+.5||Math.abs(b[1])<Z)return[dd,tx,tz];const o=e=>Math.hypot(a[0]-e,a[1]-g*(Z+1.3))+Math.hypot(b[0]-e,b[1]-g*(Z+1.3)),E=X+1.6,e=o(E)<o(-E)?E:-E,w=W(e,a[0]*Math.sign(e)>X+1?g*(Z+1.3):Math.min(-g*a[1],Z+1.5)*-g);return[o(e),w[0],w[1]]}
 // one dancer on the floor: walks to the place, stays, faces the speakers
 onFloor(a,sp,e,dt,run){const f=this.fl,p=f.p[a.fj];a.tx=p[0];a.tz=p[1];if(a.fv!=f.id+'_'+f.v){a.fv=f.id+'_'+f.v;a.src=null;a.at=0;a.bd=1e9;a.bt=0;a.jt=0}if(Math.hypot(a.tx-a.x,a.tz-a.z)>14&&(a.jt=(a.jt||0)-dt)<=0){a.jt=.4+rnd()*.5;const q=this.age<3?[a.tx,a.tz]:this.sees(a.x,a.z,e)?null:this.comeIn(a,sp,e);if(q){a.x=q[0];a.z=q[1];a.v=0;a.fade=0;a.bd=1e9;a.bt=0}}
  const d=Math.hypot(a.tx-a.x,a.tz-a.z);if(d>1.9)a.at=0;if(d<.35||d<1.9&&this.stuck(a,d,dt))a.at=1;if(a.at){a.dance=1;const c=Math.cos(sp.h),s=Math.sin(sp.h),lx=(a.x-sp.x)*c-(a.z-sp.z)*s,k=lx*.55,x=sp.x+k*c,z=sp.z-k*s;a.fh=Math.atan2(-(z-a.z),x-a.x)+(a.seed-.5)*.5}const w=a.at||d<2?null:this.round(a.x,a.z,a.tx,a.tz,sp);return[a.at?0:clamp(d*.6,.4,run*1.15),w?w[1]:a.tx,w?w[2]:a.tz,a.at?1:0]}
 ringAt(a,s){""")
r('night.js',"for(let i=0;i<n.dance;i++)add('dance',{","for(let i=0,j=0;i<n.dance;i++)add('dance',{fj:i%5<4?j++:null,")
r('night.js',"    if(sp){if(a.src!=sp.id||a.ri==null)","    if(sp&&a.fj!=null&&this.fl){const f=this.onFloor(a,sp,e,dt,run);want=f[0];wx=f[1];wz=f[2];dn=f[3]}else if(sp){if(a.src!=sp.id||a.ri==null)")
r('night.js',"this.sp=sp;this.np=0;","this.sp=sp;this.floor(sp,e,dt);this.np=0;")
r('night.js',"if(still&&(a.k!='dance'||a.mill))this.goal(a,e)","if(still&&(a.k!='dance'||a.mill&&!(sp_(this)&&a.fj!=null)))this.goal(a,e)".replace('sp_(this)','this.fl'))
# ---- cheaper shadows: everyone close by casts the shadow of the simple body (2,600 triangles for 13,000, no fur layers)
r('people.js',"m.customDepthMaterial=this.depth(l,T,pi);return m}","m.customDepthMaterial=this.depth(l,T,pi);if(l==0)m.castShadow=false;if(l==1){m.onBeforeShadow=()=>{g.instanceCount=m._n+(m._s||0);g.setDrawRange(0,L.t*3)};m.onAfterShadow=()=>{g.instanceCount=m._n;g.setDrawRange(0,Infinity)}}return m}")
r('people.js',"for(const p of this.mesh)for(const m of p){m.geometry.instanceCount=m._n;m.visible=m._n>0;if(m._n)for(const a of m.geometry._a){a.clearUpdateRanges();a.addUpdateRange(0,m._n*4);a.needsUpdate=true}}","for(const p of this.mesh){const A=p[0],B=p[1],k=B._s=Math.min(A._n,this.o.max-B._n);if(k)B.geometry._a.forEach((b,i)=>b.array.set(A.geometry._a[i].array.subarray(0,k*4),B._n*4));for(const m of p){const n=m._n+(m._s||0);m.geometry.instanceCount=m._n;m.visible=n>0;if(n)for(const a of m.geometry._a){a.clearUpdateRanges();a.addUpdateRange(0,n*4);a.needsUpdate=true}}}")
# in a dense crowd: full bodies for the nearest 6 (High 12), middle ones up to the 16th person but at least to 6.5 m (High: all), simple ones behind
r('people.js',"this.cap=o.low?8:14;this._d=[]","this.cap=o.low?5:6;this.capm=o.low?10:16;this.cm=this.mid;this._d=[];this._e=[]")
r('people.js',"begin(){this._d.length=0;","begin(){this._d.length=this._e.length=0;")
r('people.js',"add(a,dist){if(dist<this.near)this._d.push(dist);","add(a,dist){if(dist<this.near)this._d.push(dist);if(dist<this.mid)this._e.push(dist);")
r('people.js',"(dist<this.cut?0:dist<this.mid?1:2)","(dist<this.cut?0:dist<this.cm?1:2)")
r('people.js',"else this.cut=this.near;","else this.cut=this.near;const q=this._e;if(q.length>this.capm){q.sort((a,b)=>a-b);this.cm=Math.min(this.mid,Math.max(6.5,q[this.capm]))}else this.cm=this.mid;")
r('app.js',"f.cap=Math.round(f.amBase[2]*k)","f.cap=Math.round(f.amBase[2]*(m==2?2:k));f.capm=m==2?99:low?10:16")
for f,s in T.items():open(D+'/'+f,'w',encoding='utf8').write(s)
shutil.copy(H+'/moves.js',D+'/moves.js');print('dancing: done')
