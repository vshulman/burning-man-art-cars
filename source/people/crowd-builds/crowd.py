#!/usr/bin/env python3
# python3 crowd.py <site folder>   once, on a folder that already has the livelier dancing (41-before-size), before the size patch
import sys,os
S=sys.argv[1].rstrip('/')+'/';H=os.path.dirname(os.path.abspath(__file__))+'/'
def R(f):return open(S+f,encoding='utf-8').read()
n=R('night.js');k=R('kin.js');a=R('app.js')
if 'gather(dt,e,wet)' in n:sys.exit('already in')
def one(t,o,w,c=1):
    if t.count(o)!=c:sys.exit('not found %d: %s'%(t.count(o),o[:90]))
    return t.replace(o,w)
def cut(t,a_,b_):
    i=t.index(a_);j=t.index(b_,i);return t[:i]+t[j:]
# who is here: fewer on foot, most by bike
n=one(n,"this.n={ride:low?14:38,walk:low?8:24,dance:low?9:26,","this.n={ride:low?17:62,walk:low?4:10,dance:low?3:8,")
n=one(n,"...o.n};const n=this.n,","...o.n};if(o.more>1)this.n.ride=Math.round(this.n.ride*o.more);const n=this.n,")
# bikes: frame reaches up to saddle and bar, lamps sit on it, a saddle with a shape instead of two boxes
n=one(n,"[[BB[0],BB[1],0],[-.24,.90,0]]","[[BB[0],BB[1],0],[-.246,.925,0]]")
n=one(n,"[[.35,.70,0],[.30,.96,0]]","[[.35,.70,0],[.302,.985,0]]")
n=one(n,"s.box(0,7,-1,[-.27,.935,0],[.10,.022,.062]);s.box(0,7,-1,[-.15,.935,0],[.06,.016,.022]);","s.tube(0,7,-1,[[-.07,.938,0],[-.20,.935,.020],[-.31,.934,.058],[-.368,.938,.036],[-.368,.938,-.036],[-.31,.934,-.058],[-.20,.935,-.020]],.021,q?5:3,true);for(const m of[-1,1])s.tube(0,7,-1,[[-.19,.934,.010*m],[-.28,.932,.022*m],[-.36,.936,.020*m]],.022,4);")
n=one(n,"HEAD,[.37,.93,0]","HEAD,[.338,.93,0]");n=one(n,"TAIL,[-.29,.82,0]","TAIL,[-.244,.82,0]")
# bikes: a stand that folds out when it is parked (L(6).y: which side, 0: folded away)
n=one(n," ring;s.tube(3,2,-1,"," s.tube(4,2,-1,[[-.16,.31,.035],[-.25,.030,.20]],.008,4);ring;s.tube(3,2,-1,")
n=one(n," if(b>0){vec2 o=b==1?vec2("," if(b==4){p.z*=L(6).y;n.z*=L(6).y;}else if(b>0){vec2 o=b==1?vec2(")
n=one(n," if(!has(K.z,aB.z))gP=vec3(0.,-50.,0.);\n vC=c==1?k1"," if(!has(K.z,aB.z)||b==4&&L(6).y==0.)gP=vec3(0.,-50.,0.);\n vC=c==1?k1")
n=one(n,"for(const p of this.pk)this.bikeAt(p.r,p.x,p.z,p.h,p.lean,0,rnd()*6,.8);","for(const p of this.pk){p.cr=rnd()*6;this.stand(p)}")
n=one(n,"EX=low?6:18,","EX0=low?4:9,EX=EX0+n.ride,")
n=one(n,"NB=this.NB=n.ride+PK.length+EX;","NB=this.NB=n.ride+PK.length+EX0;")
n=one(n,"const a=add('ride',{b:bk++,","const a=add('ride',{fx:1,b:bk++,")
n=one(n,"{fj:i%5<4?j++:null,style:","{style:")
n=one(n,"mill:i%5>1?(i&1?1:-1):0,mt:rnd()*12,","")
i=n.index("this.ex=Array.from({length:EX}");j=n.index("this.all=this.pk.concat(this.ex)",i)
n=n[:i]+"this.ex=Array.from({length:EX},(_,i)=>{const r=i<EX0?n.ride+PK.length+i:-1;if(r>=0)this.bike(r,i%5!=4);return{x:0,z:i*.01,h:0,r,off:1,ex:1,wf:1,lean:.16,by:0,bp:0,sd:i%7==3?1:0,fall:i%2}});"+n[j:]
n=one(n,"settle(a,e,any){if(a.lead)","settle(a,e,any){this.grab(a);if(a.lead)")
n=one(n,"spawn(a,e,any){const o=this.o;","spawn(a,e,any){this.grab(a);const o=this.o;")
n=one(n,"this.track(e,dt);const sp","this.e_=e;this.track(e,dt);const sp")
n=one(n,"this.floor(sp,e,dt);","")
n=one(n,"this.leave(sp,e);","")
n=one(n,"this.away=0;for(const a of this.a){a.fol=a.slot=null;a.ri=null;a.out=0;","this.away=0;this.fresh=1.5;for(const a of this.a){a.fol=a.slot=null;a.out=0;if(a.cw)this.tidy(a);")
n=one(n,"spin:low?1:3,","spin:1,")
# fire dancers are rare: one act at a time, only at night, now and then, and it stays where it is when you drive on
n=one(n,"if(!this.started){for(const a of this.a)this.spawn","this.acts(dt,e);if(!this.started){for(const a of this.a)this.spawn")
# it lights up 38 to 75 m away on the side you look to, so you do get to see it
n=one(n,"if(a.fan){if(any&&!a.mate){const r=13+rnd()*22;","if(a.k=='spin'){if(!a.mate){const r=38+rnd()*37,w=t<5?Math.atan2(this.fz-e.cam.z,this.fx-e.cam.x)+(rnd()-.5):rnd()*TAU;")
n=one(n,"if(this.open(a.x,a.z,1.5)&&!this.inView(a.x,a.z,e))break","if(this.open(a.x,a.z,1.5)&&(a.k=='spin'?a.mate||t>12||this.sees(a.x,a.z,e):!this.inView(a.x,a.z,e)))break")
n=one(n,"a.fade=any?1:0;a.gone=1;","a.fade=any&&!a.rest?1:0;a.gone=1;")
n=one(n,"else if(wet&&a.dry){","else if(a.rest){a.fade=Math.max(0,a.fade-dt*.8);if(!a.fade){a.hid=1;continue}}else if(wet&&a.dry){")
n=one(n,"if(!wet)this.join(dt,e);","if(!wet)this.join(dt,e);this.gather(dt,e,wet);")
n=one(n,"if(this.away){a.fade=Math.max(0,a.fade-dt*4)","if(a.an){this.handle(a,dt);a.R=Math.hypot(a.x-e.cam.x,a.z-e.cam.z);a.fade=Math.min(1,a.fade+dt);continue}if(this.away){a.fade=Math.max(0,a.fade-dt*4)")
# should a person's place ever stop being a number, start again somewhere else (this.nan counts it, must stay 0)
n=one(n,"for(const a of this.a){const d0=Math.hypot(a.x-this.fx,a.z-this.fz),","for(const a of this.a){if(!isFinite(a.x+a.z+a.h+a.v)){this.nan=(this.nan||0)+1;a.h=a.v=a.tr=a.gv=0;a.gp=null;a.bd=1e9;a.fh=null;a.x=this.fx;a.z=this.fz;this.settle(a,e)}const d0=Math.hypot(a.x-this.fx,a.z-this.fz),")
n=one(n,"if(a.fol){if(d0>mx+60)","if(a.cw){}else if(a.fol){if(d0>mx+60)")
n=one(n,"if(a.fol){const f=this.follow(a,dt,e);","if(a.cw||a.fx&&a.k=='dance'){const f=a.cw?this.attend(a,dt,e,run):this.away_(a,dt,e,run);want=f[0];wx=f[1];wz=f[2];dn=f[3];if(a.an)continue}\n   else if(a.fol){const f=this.follow(a,dt,e);")
i=n.index("   else if(a.k=='dance'){// a place in the crowd");j=n.index("   else if(a.k=='walk'){const f=this.visit",i)
n=n[:i]+"   else if(a.k=='dance'){const f=this.visit(a,dt,e,run);want=f[0];wx=f[1];wz=f[2];dn=f[3]}\n"+n[j:]
# bikes that stand or lie around
n=one(n,"for(const p of this.all){{const t=","for(const p of this.all){if(p.r<0)continue;{const t=")
n=one(n,"this.bikeAt(p.r,p.x,p.z,p.h,p.lean,0,p.cr||0,(p.ws&&p.sd?.2:.8)*p.wf,p.wf)}else if(!p.wf&&p.ws!=wet){p.ws=wet;p.lean=.16}","this.stand(p)}else if(!p.wf&&p.ws!=wet){p.ws=wet;if(!p.ex)p.lean=.16}")
# a car that stays: seconds since it was parked. One you come across has been there for a while
n=one(n,"vx:0,vz:0,still:9})","vx:0,vz:0,still:9,par:Math.hypot(c.x-this.fx,c.z-this.fz)<3?14:40+rnd()*200})")
n=one(n,"m.still=c.sp>.7?0:m.still+dt;","if(Math.hypot(dx,dz)>5)m.par=Math.hypot(c.x-this.fx,c.z-this.fz)<3?14:60+rnd()*150;m.still=c.sp>.7?0:m.still+dt;m.par=c.sp>.7?0:m.par+dt;c.par=m.par;")
n=one(n,"this.a.filter(a=>a.k=='ride'&&!a.fol)","this.a.filter(a=>a.k=='ride'&&!a.fol&&!a.cw)")
# the old floor goes, the new crowds come
n=cut(n," // friends leave their bikes in a loose ring outside"," // the nearest place to the floor nobody can see")
n=cut(n," // the nearest place to the floor nobody can see"," // the way from one place to another around the car")
n=cut(n," // one dancer on the floor: walks to the place"," ringAt(a,s){")
n=one(n," ringAt(a,s){",open(H+'gather.js',encoding='utf-8').read()+" ringAt(a,s){")
# standing in the way of the camera: only what is close to it. On the way through nobody is pushed against the car any more
n=one(n,"if(this.inView(a.x,a.z,e,rd?1.5:.4)){","if(!(a.calm>0)&&(rd?!a.cw:1)&&(rd||still&&!a.cw&&a.k!='dance'?this.inView(a.x,a.z,e,rd?1.5:.4):this.nearView(a.x,a.z,e,.2))){")
n=one(n,"if(still&&(a.k!='dance'||a.mill&&!(this.fl&&a.fj!=null)))this.goal(a,e)}","if(still&&!a.cw&&!(a.fx&&a.k=='dance'))this.goal(a,e)}")
n=one(n,"steer(a,e,want,wx,wz,dt,cars,still){const rd=a.k=='ride',","steer(a,e,want,wx,wz,dt,cars,still){const rd=a.k=='ride',ox_=a.x,oz_=a.z,")
n=one(n,"if(r>lm){a.x*=lm/r;a.z*=lm/r;if(!a.lead)this.goal(a,e)}}","if(r>lm){a.x*=lm/r;a.z*=lm/r;if(!a.lead)this.goal(a,e)}\n  // how fast someone on foot really gets ahead. Legs follow that, and who gets nowhere stops\n  if(!rd&&dt>0){const q=Math.hypot(a.x-ox_,a.z-oz_)/dt;a.gv=lerp(a.gv??a.v,Math.min(q,3),Math.min(1,dt*5));a.calm=Math.max(0,(a.calm||0)-dt);if(a.gp==null||(a.gt=(a.gt||0)+dt)>1){const m=a.gp==null?9:Math.hypot(a.x-a.gp,a.z-a.gq);if(m<.22&&a.v>.25&&a.k!='kite')this.halt(a,e);a.gp=a.x;a.gq=a.z;a.gt=0}}}")
n=one(n,"const kind=a.v>.18?'walk'","const kind=a.v>.18&&(a.gv??1)>.12?'walk'")
n=one(n,"if(kind=='walk')sp=clamp(a.v/(c.speed*lg),.4,1.55)","if(kind=='walk')sp=clamp(Math.min(a.v,(a.gv??a.v)*1.15+.08)/(c.speed*lg),.4,1.55)")
n=one(n,"move(a,e){const F=this.folk,s=this.sp,","move(a,e){const F=this.folk,s=a.cw&&a.cw.g.c||this.sp,")
# who rides can't wear a tutu or a robe
k=one(k,"for(const p of L.ex)if(!p.off&&p.wf>0&&!(p.lean>1))one(p.x,p.z,p.h,p.wf,1,1)}","""for(const p of L.ex)if(!p.off&&p.r>=0&&p.wf>0){if(Math.abs(p.lean)<1)one(p.x,p.z,p.h,p.wf,1,1);else{const d=Math.hypot(p.x-e.cam.x,p.z-e.cam.z),c=Math.cos(p.h),s=-Math.sin(p.h);if(p.lean>2&&d<R*.6){const q=k0*p.wf*(1-SM(d,R*.4,R*.6));this.put(p.x-c*.07,p.z-s*.07,c,s,.24,.17,0,q*1.5,-1,0);for(const m of[-.25,.25])this.put(p.x+c*.38-s*m,p.z+s*.38+c*m,c,s,.18,.15,0,q*1.4,-1,0)}const o=p.lean>2?0:p.lean>0?.45:-.45;if(d<R)this.put(p.x-s*o,p.z+c*o,c,s,1.6,1.3,0,k0*.8*p.wf*(1-SM(d,R*.7,R)),0,0)}}}""")
DINO="""   // the dinosaur puppet: dark under the feet and the long body, and a shadow away from the light, like everyone else
   const D=L.dino;if(D&&D.mesh.visible){const d=Math.hypot(D.pos.x-e.cam.x,D.pos.z-e.cam.z);if(d<R*1.3){const f=1-SM(d,R*.9,R*1.3),c=Math.cos(D.h),s=-Math.sin(D.h);for(const t of D.foot){const a=Math.cos(t.h),b=-Math.sin(t.h),w=Math.max(0,1-t.y*6);for(const o of[0,.17*t.s])this.put(t.x-b*o+a*.05,t.z+a*o+b*.05,a,b,.45,.28,0,k0*1.15*f*w,-1,0)}
    for(const[o,w]of[[-2,.35],[-1.2,.6],[-.4,.9],[.35,1],[1.1,.6],[1.8,.4]])this.put(D.pos.x+c*o,D.pos.z+s*o,c,s,1.5,1.4,0,k0*1.5*w*f,0,0);
    if(e.night>.02)for(const[o,w,H]of[[-1.7,.20,1.5],[-.8,.30,1.8],[0,.36,1.95],[.8,.26,1.7],[1.7,.20,1.9]]){const x=D.pos.x+c*o,z=D.pos.z+s*o,q=this.src(x,z,e.gl.u,e.P,e.Q,e.nl);if(!q)continue;const dx=x-q[0],dz=z-q[1],l=Math.hypot(dx,dz)||1,len=Math.min(5.5,Math.max(1.8,H*l/Math.max(1.2,q[2]-H*.35)*.8));this.put(x,z,dx/l,dz/l,len*.5+.35,w+len*.42,len,Math.max(.6,q[3])*e.night*f*.95,0,w)}}}
"""
k=one(k,"   for(const a of L.a){if(a.fade<=.02||a.hid)continue;",DINO+"   for(const a of L.a){if(a.fade<=.02||a.hid)continue;")
k=one(k,"const MAX=420,","const MAX=640,")
a=one(a,"const d=dn_;if(!d)return;const p=d.pos","const d=dn_;if(!d)return;life.dino=d;const p=d.pos")
a=one(a,"song:SOUND[r.c.id]&&r.c.song,","song:SOUND[r.c.id]&&r.c.song,mus:r.c.song,loud:subs(r.c.song),sf:r.c.sf||0,")
# the smaller music cars set the beat too, for those who dance right beside one
a=one(a,"if(d<b&&state.mus[c.id]!==false){b=d;e.song=c}}e.kick=","if(d<b&&state.mus[c.id]!==false){b=d;e.song=c}}if(!e.song){b=35;for(const c of L_)if(c.mus&&c.loud>=.3&&c.play){const d=Math.hypot(c.x-e.foc.x,c.z-e.foc.z);if(d<b){b=d;e.song=c}}}e.kick=")
for f,t in(('night.js',n),('kin.js',k),('app.js',a)):open(S+f,'w',encoding='utf-8').write(t)
print('crowds are in')
# a few people with odd moves
m=R('moves.js')
m=one(m," // head and shoulders on the beat, knees loose, hands low\n nod(b,r)",open(H+'odd.js',encoding='utf-8').read()+" // head and shoulders on the beat, knees loose, hands low\n nod(b,r)")
n=R('night.js')
n=one(n,"let k;for(let t=0;t<6;t++){k=pick(l);","const odd=a.i%9==4&&(a.cw&&!a.cw.g.a?rnd()<.85:0)&&!a.totem,lo=odd?ODD.filter(k=>k!='whirl'||F.H.people[a.pi].id!='robe'):l;let k;for(let t=0;t<6;t++){k=pick(lo);")
n=one(n,"let k;for(let t=0;t<6;t++){k=pick(lo);","let k;for(let t=0;t<6;t++){k=pick(lo);if(odd){if(k!=a.mvn)break;continue}")
n=one(n,"a.mvt=Math.ceil(this.bt/4)*4+(","a.mvt=Math.ceil(this.bt/4)*4+(odd?k=='whirl'?8:16:")
n=one(n,"const still_=a=>a.v<.05;","const still_=a=>a.v<.05,ODD=['tube','robot','bird','limbo','swim','whirl'];")
n=one(n,"z:a.z,h:a.h,lean:a.k=='ride'?a.lean","z:a.z,h:a.h+(a.wh=c&&c.name=='whirl'?wrap((this.bt-(a.mlag||0))*Math.PI/2*(a.i&1?1:-1)):a.wh?Math.abs(a.wh)<.08?0:a.wh*.9:0),lean:a.k=='ride'?a.lean")
open(S+'moves.js','w',encoding='utf-8').write(m);open(S+'night.js','w',encoding='utf-8').write(n)
# a bike a car runs into dissolves where it lies
b=R('bikes.js')
b=one(b,"life.bikeAt(p.r,p.x,p.z,p.h,p.lean,0,p.cr||0,.8*p.wf*f,p.wf*f)}","life.stand(p,f)}")
open(S+'bikes.js','w',encoding='utf-8').write(b)
import subprocess
subprocess.run([sys.executable,H+'lamp-shadows.py',sys.argv[1]],check=True)
subprocess.run([sys.executable,H+'bike-levels.py',sys.argv[1]],check=True)
