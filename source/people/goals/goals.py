# people on foot go somewhere, stop, look, chat and move on. python3 goals.py <site folder>, once. Only night.js changes
import sys
f=sys.argv[1]+'/night.js';s=open(f,encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:100]);s=s.replace(a,b)
r("if(!lead){a.dry=kw+m/2>n.walk*.42?1:0;","a.j=j;a.m=m;if(!lead){a.dry=kw+m/2>n.walk*.42?1:0;")
# ---- the plans
i=s.index(" goal(a,e){const o=this.o,far=a.k=='ride';");j=s.index("\n",i);g=s[i:j]
k0=g.index("if(!far&&a.face&&a.lap>0)");k1=g.index("for(let t=0;t<10;t++)")
g=g[:k0]+"if(!a.lead&&(a.k=='walk'||a.k=='dance'))return this.plan(a,e);"+g[k1:]
s=s[:i]+r""" // someone on foot decides where to go next: closer to the music, over to a friend, to a piece of art, or a little farther out to look around
 plan(a,e){const sp=this.sp,o=this.o,ds=sp?Math.hypot(sp.x-a.x,sp.z-a.z):1e9,ok=(x,z)=>this.free(x,z,e.cars,1.1)&&!this.inView(x,z,e,1),P=a.pl||(a.pl={});a.dw=0;a.bd=1e9;a.bt=0;a.tk=null;a.pace=.78+rnd()*.42;P.d=0;P.b=null;
  const put=(x,z,fx,fz,T,k,at)=>{P.x=a.tx=x;P.z=a.tz=z;P.fx=fx;P.fz=fz;P.T=T;P.k=k;P.s=at;return true},u=rnd(),near=a.k=='dance'?.42:.22;
  // the same piece from one more side, once
  if(P.k=='art'&&!P.again&&chance(.35)){const s=P.s,w0=Math.atan2(a.z-s[1],a.x-s[0]),r=Math.max(s[2]+2,Math.hypot(a.x-s[0],a.z-s[1])+(rnd()-.5)*3);for(let t=0;t<4;t++){const w=w0+(rnd()<.5?-1:1)*(.45+rnd()*.5),x=s[0]+Math.cos(w)*r,z=s[1]+Math.sin(w)*r;if(ok(x,z)){P.again=1;return put(x,z,s[0],s[1],9+rnd()*15,'art',s)}}}
  const last=P.k=='art'?P.s:P.was;P.was=last;P.again=0;
  if(ds<75&&u<near+(ds>30?.2:0)){const c=Math.cos(sp.h),q=Math.sin(sp.h),dx=a.x-sp.x,dz=a.z-sp.z,w=Math.atan2(dx*q+dz*c,dx*c-dz*q),t={};for(let i=0;i<8;i++){t.ri=w+(rnd()-.5)*(1.1+i*.2);t.rr=3.5+Math.pow(rnd(),1.2)*12;this.ringAt(t,sp);if(ok(t.tx,t.tz)&&Math.hypot(t.tx-a.x,t.tz-a.z)>2){P.d=chance(.5)?1:0;return put(t.tx,t.tz,sp.x,sp.z,14+rnd()*30,'car',null)}}}
  if(u<near+.24){let b=null,n=0;for(const c of this.a){if(c===a||c.k!='walk'&&c.k!='dance'||c.hid||c.fade<.9||c.v>.1||!(c.dw>4)||c.lead||c.tk||c.dance)continue;const d=Math.hypot(c.x-a.x,c.z-a.z);if(d<3||d>38)continue;n++;if(rnd()*n<1)b=c}
   if(b){const w=Math.atan2(a.z-b.z,a.x-b.x)+(rnd()-.5)*.6,x=b.x+Math.cos(w)*1.15,z=b.z+Math.sin(w)*1.15;if(ok(x,z)){P.b=b;return put(x,z,b.x,b.z,12+rnd()*22,'friend',null)}}}
  if(u<.86){let c=null,n=0;for(const s of o.spots){if(s===last)continue;const d=Math.hypot(s[0]-a.x,s[1]-a.z)-s[2];if(d<4||d>75||Math.hypot(s[0]-this.fx,s[1]-this.fz)>125)continue;const w=1/(12+d);n+=w;if(rnd()*n<w)c=s}
   if(c)for(let i=0;i<6;i++){const w=Math.atan2(a.z-c[1],a.x-c[0])+(rnd()-.5)*1.7,r=c[2]+2.2+rnd()*5.5,x=c[0]+Math.cos(w)*r,z=c[1]+Math.sin(w)*r;if(ok(x,z))return put(x,z,c[0],c[1],13+rnd()*26,'art',c)}}
  for(let i=0;i<10;i++){const out=Math.hypot(a.x-this.fx,a.z-this.fz)>62,h=(out?Math.atan2(-(this.fz-a.z),this.fx-a.x):a.h)+(rnd()-.5)*(1.3+i*.5),r=10+rnd()*26,x=a.x+Math.cos(h)*r,z=a.z-Math.sin(h)*r;if(ok(x,z)){const v=h+(rnd()-.5)*2.4;return put(x,z,x+Math.cos(v)*30,z-Math.sin(v)*30,4+rnd()*8,'out',null)}}
  put(a.x,a.z,a.x+Math.cos(a.h)*9,a.z-Math.sin(a.h)*9,3+rnd()*4,'out',null)}
 // no closer to a place for a while: something is in the way
 stuck(a,d,dt){if(d<a.bd-.25||!(a.bd<1e9)){a.bd=d;a.bt=0}else a.bt=(a.bt||0)+dt;return a.bt>2.6}
 // walking there, then standing around. Gives: speed, where to, standing or not
 visit(a,dt,e,run){const P=a.pl;if(!P||!P.k){this.plan(a,e);return[0,a.x,a.z,1]}
  if(a.dw>0){a.dw-=dt;if(a.tk&&(a.tk.t-=dt)<=0)a.tk=null;let x=P.fx,z=P.fz;if(P.b){x=P.b.x;z=P.b.z;if(P.b.v>.4)a.dw=Math.min(a.dw,1+a.seed*2)}else if(a.tk){x=a.tk.o.x;z=a.tk.o.z}a.fh=Math.atan2(-(z-a.z),x-a.x);a.dance=P.d&&!a.tk?1:0;if(a.dw<=0)this.plan(a,e);return[0,a.x,a.z,1]}
  const b=P.b;if(b){if(b.v>.35||b.hid||b.fade<.5){this.plan(a,e);return[0,a.x,a.z,1]}}
  const d=Math.hypot(P.x-a.x,P.z-a.z),st=this.stuck(a,d,dt);if(d<.55||st&&d<5){a.dw=P.T;a.arr=(a.arr||0)+1;a.stand=(a.stand||0)+1;if(b){const o=a;b.tk={o,t:P.T};b.dw=Math.max(b.dw,P.T+.5+rnd()*3)}return[0,a.x,a.z,1]}
  if(st){this.plan(a,e);return[0,a.x,a.z,1]}if(a.m>1&&(a.i+Math.floor(uT.value*2))%2==0)a.slow=this.a.some(f=>f.lead===a&&!f.hid&&(f.x-a.x)**2+(f.z-a.z)**2>36);if(a.slow){a.bt=0;return[.3,P.x,P.z,0]}return[Math.min(run*a.pace,.4+d*.55),P.x,P.z,0]}
 // friends of someone who walks: beside them on the way; where they stop, each finds one place, in a row in front of what they look at or in a circle to talk
 along(a,dt,e,run){const l=a.lead,P=l.pl;if(l.dw>0&&P){if(a.sn!==l.stand){a.sn=l.stand;a.bd=1e9;a.bt=0;const h=Math.atan2(-(P.fz-l.z),P.fx-l.x),c=Math.cos(h),q=-Math.sin(h);a.ring=a.m>2&&P.k!='car'&&(P.k=='out'||(l.stand+l.i)%3==0)||P.k=='out';
    if(a.ring){const R=a.m>3?.95:.72,w=Math.PI+a.j/a.m*TAU,u=R+Math.cos(w)*R,v=Math.sin(w)*R;a.sx=l.x+c*u-q*v;a.sz=l.z+q*u+c*v;a.lx=l.x+c*R;a.lz=l.z+q*R}else{const v=((a.j&1)?1:-1)*Math.ceil(a.j/2)*(.82+a.seed*.35),u=-.15-a.seed*.45;a.sx=l.x+c*u-q*v;a.sz=l.z+q*u+c*v;a.lx=P.fx;a.lz=P.fz}a.at=0}
   const d=Math.hypot(a.sx-a.x,a.sz-a.z);if(a.at||d<.35||this.stuck(a,d,dt)){a.at=1;a.wt=rnd()*1.4;a.fh=Math.atan2(-(a.lz-a.z),a.lx-a.x);a.dance=P.d&&a.seed<.7?1:0;return[0,a.x,a.z,1]}return[clamp(d*.8,.3,run),a.sx,a.sz,0]}
  if(a.wt>0){a.wt-=dt;return[0,a.x,a.z,1]}
  const c=Math.cos(l.h),s=-Math.sin(l.h),x=l.x+c*a.off[0]-s*a.off[1],z=l.z+s*a.off[0]+c*a.off[1],f=(x-a.x)*c+(z-a.z)*s;if(l.v<.15&&Math.hypot(x-a.x,z-a.z)<1.6)return[0,a.x,a.z,1];const d=Math.hypot(x-a.x,z-a.z);if(d>5&&this.stuck(a,d,dt)){a.bd=1e9;a.bt=0;if(this.sees(a.x,a.z,e))a.wt=2+rnd()*3;else a.out=1}return d>3?[Math.min(run*1.3,.5+d*.5),x,z,0]:[clamp(l.v+f*.6,0,run*1.25),x+c*Math.max(2,l.v*2),z+s*Math.max(2,l.v*2),0]}
"""+g+s[j:]
r("this.np=0;this.age=","this.sp=sp;this.np=0;this.age=")
r("else if(a.lead){const l=a.lead,c=Math.cos(l.h),s=-Math.sin(l.h);wx=","else if(a.lead&&a.k=='walk'){const f=this.along(a,dt,e,run);want=f[0];wx=f[1];wz=f[2];dn=f[3]}\n   else if(a.lead){const l=a.lead,c=Math.cos(l.h),s=-Math.sin(l.h);wx=")
r("{dn=1;if(l.v<.3)a.fh=a.seed<.6?Math.atan2(-(l.z-a.z),l.x-a.x):l.h}","dn=1")
# the crowd at a sound car: dancers keep a place, everyone else lives by plans
r("a.ri=rnd()*TAU;a.rr=a.mill?5+rnd()*11:3+Math.pow(rnd(),1.1)*9;","a.ri=rnd()*TAU;a.rr=a.mill?4+rnd()*13:3+Math.pow(rnd(),1.1)*9;")
r("a.x=a.tx;a.z=a.tz;a.v=0;a.fade=0}}else if((a.chk","a.x=a.tx;a.z=a.tz;a.v=0;a.fade=0;if(a.mill){this.plan(a,e);const P=a.pl;P.k='car';P.b=null;P.fx=sp.x;P.fz=sp.z;P.x=a.x;P.z=a.z;P.d=chance(.4)?1:0;a.dw=3+rnd()*25;a.stand=(a.stand||0)+1}}}else if(a.mill);else if((a.chk")
i=s.index("this.ringAt(a,sp);let d=Math.hypot(a.tx-a.x,a.tz-a.z);if(a.mill)");j=s.index("else{a.ri=null;const d=Math.hypot(wx-a.x,wz-a.z);want=d>1.5?run:0;",i)
end="if(!want&&(a.wait-=dt)<-6-a.seed*9){a.wait=0;this.goal(a,e)}}}";k=s.index(end,j)+len(end)
s=s[:i]+"""if(a.mill){const f=this.visit(a,dt,e,run);want=f[0];wx=f[1];wz=f[2];dn=f[3]}else{if((a.mt-=dt)<0){a.mt=25+rnd()*40;a.ri+=(rnd()-.5)*.9;a.at=0;a.bd=1e9;a.bt=0}this.ringAt(a,sp);wx=a.tx;wz=a.tz;const d=Math.hypot(wx-a.x,wz-a.z);if(d>6)a.at=0;if(d<1||d<4&&this.stuck(a,d,dt))a.at=1;want=a.at?0:clamp(d*.6,.4,run*1.15);if(!want){dn=1;a.dance=1;a.fh=Math.atan2(-(sp.z-a.z),sp.x-a.x)}}}
    else{a.ri=null;const f=this.visit(a,dt,e,run);want=f[0];wx=f[1];wz=f[2];dn=f[3]}}
   else if(a.k=='walk'){const f=this.visit(a,dt,e,run);want=f[0];wx=f[1];wz=f[2];dn=f[3]}"""+s[k:]
r("if(a.k=='walk'&&a.face)a.wait=4+rnd()*7;else this.goal(a,e)","this.goal(a,e)")
# the strip between camera and car: someone on foot walks along its edge, not in and out
r("px+=-bz/L*sg*1.6;pz+=bx/L*sg*1.6;","if(rd||still||a.out)px+=-bz/L*sg*1.6,pz+=bx/L*sg*1.6;else slide(-bz/L*sg,bx/L*sg);")
# parked cars: along the side and around, not straight at them
r("dx/=l;dz/=l;if(still)dx=dz=0;let px=0,pz=0,hurry=0;","dx/=l;dz/=l;if(still)dx=dz=0;let px=0,pz=0,hurry=0;const slide=(nx,nz)=>{if(dx*nx+dz*nz>.12)return;const m=a.wl>this.age,c=m?nx*a.wz-nz*a.wx:dz*nx-dx*nz,w=c<0?-1:1;a.wl=this.age+3;a.wx=-nz*w;a.wz=nx*w;dx=a.wx*.985+nx*.17;dz=a.wz*.985+nz*.17};")
r("if(d<m){const k=1-(d-gy)/(m-gy);px+=nx*k*1.6;","if(d<m&&!rd&&!still&&c.sp<.5&&d>gy*.6){slide(nx,nz);continue}if(d<m){const k=1-(d-gy)/(m-gy);px+=nx*k*1.6;")
# riders at a parked car: some, for less than one round
r("go:rnd()<.7?sg:0}","go:rnd()<.35?sg:0,lap:0}")
r("s.ri+=s.go*2.6*dt/(s.rr+(c.box[1]+c.box[2])*.5);","const q=2.6*dt/(s.rr+(c.box[1]+c.box[2])*.5);s.ri+=s.go*q;if((s.lap+=q)>4.4){s.go=0;s.tx=a.x;s.tz=a.z;s.in=1}")
# on foot: walk around whatever is straight ahead, on one side, and leave the rest alone
r("if(!still||rd)for(const s of this.o.solid){","if(!rd&&!still){let hit=null,hd=2.2;for(const s of this.o.solid){const ox=a.x-s[0],oz=a.z-s[1],R=s[2]+gy;if(Math.abs(ox)>R+2.2||Math.abs(oz)>R+2.2)continue;const d=Math.hypot(ox,oz)||1;if(d<R-.05){px+=ox/d*1.3;pz+=oz/d*1.3}if(l<d-R)continue;const al=-(ox*dx+oz*dz);if(al>0&&Math.abs(ox*dz-oz*dx)<R&&d-R<hd){hd=d-R;hit=s}}if(hit){const ox=a.x-hit[0],oz=a.z-hit[1],d=Math.hypot(ox,oz)||1;if(a.ob!==hit){if(!(a.obt>this.age))a.sg=Math.sign(ox*dz-oz*dx)||1;a.ob=hit}a.obt=this.age+2.5;const k=clamp(1-hd/2.2,0,1),n=.25+.35*k,tx=oz/d*a.sg,tz=-ox/d*a.sg;dx=lerp(dx,tx*-1+ox/d*n,k);dz=lerp(dz,tz*-1+oz/d*n,k)}}\n  if(rd)for(const s of this.o.solid){")
r("if(still&&a.k!='dance')this.goal(a,e)}","if(still&&(a.k!='dance'||a.mill))this.goal(a,e)}")
# standing for long: another way of standing now and then
r("else{const kind=a.v>.18?'walk':a.dance?'dance':'idle';if(a.kind!=kind){","else{const kind=a.v>.18?'walk':a.dance?'dance':'idle';if(kind=='idle'&&(a.sw=(a.sw??4+rnd()*9)-dt)<0){a.sw=6+rnd()*10;a.vr=(a.vr||0)+1;a.kind=null}if(a.kind!=kind){")
r("a.clip=o[Math.floor(a.seed*997)%o.length]","a.clip=o[(Math.floor(a.seed*997)+(kind=='idle'?a.vr||0:0))%o.length]")
open(f,'w',encoding='utf8').write(s)
