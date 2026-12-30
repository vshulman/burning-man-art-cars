import sys
d=sys.argv[1];
def pat(f,L):
    s=open(f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:80]);s=s.replace(a,b)
    open(f,'w').write(s)
pat(d+'/app.js',[("song:(me||SOUND[r.c.id])&&r.c.song","song:SOUND[r.c.id]&&r.c.song")])
pat(d+'/night.js',[
("{ride:low?20:60,walk:low?10:30,dance:low?14:46,","{ride:low?14:38,walk:low?8:24,dance:low?9:26,"),
("{b:bk++,cr:3+rnd()*1.7}","{b:bk++,cr:2.2+rnd()*1.2}"),
("{cr:1.05+rnd()*.35}","{cr:.90+rnd()*.28}"),
("add('dance',{style:Math.floor(rnd()*5),cr:1.3+rnd()*.5})","add('dance',{style:Math.floor(rnd()*5),cr:.88+rnd()*.32,mill:i%5>1?(i&1?1:-1):0,mt:rnd()*12})"),
# visitors walk around a piece a few stops at a time
("goal(a,e){const o=this.o,far=a.k=='ride';","goal(a,e){const o=this.o,far=a.k=='ride';if(!far&&a.face&&a.lap>0){a.lap--;const s=a.face,w=Math.atan2(a.z-s[1],a.x-s[0])+a.way*(.5+rnd()*.5),r=s[2]+2.5+rnd()*4;a.tx=s[0]+Math.cos(w)*r;a.tz=s[1]+Math.sin(w)*r;if(this.open(a.tx,a.tz,1.2)&&!this.inView(a.tx,a.tz,e,1))return}"),
("a.tz=s[1]+Math.sin(w)*r;a.face=s}else","a.tz=s[1]+Math.sin(w)*r;a.face=s;a.lap=2+Math.floor(rnd()*4);a.way=rnd()<.5?-1:1}else"),
("a.wait=6+rnd()*14","a.wait=4+rnd()*7"),
("want=clamp(l.v+f*.9,0,run*1.5)","want=clamp(l.v+f*.6,0,run*1.25)"),
("if(!want)dn=1}\n","if(!want){dn=1;if(l.v<.3)a.fh=a.seed<.6?Math.atan2(-(l.z-a.z),l.x-a.x):l.h}}\n"),
# around a sound car: some dance, the rest stroll around it and stop now and then
("a.rr=2.2+Math.pow(rnd(),1.3)*8;","a.rr=a.mill?5+rnd()*11:3+Math.pow(rnd(),1.1)*9;"),
("this.ringAt(a,sp);wx=a.tx;wz=a.tz;const d=Math.hypot(wx-a.x,wz-a.z);want=d>1?clamp(d*.7,0,d>12?2.7:run):0;if(!want){dn=1;a.dance=1;",
 "this.ringAt(a,sp);let d=Math.hypot(a.tx-a.x,a.tz-a.z);if(a.mill){if((a.mt-=dt)<0){a.idle=!a.idle;a.mt=a.idle?3+rnd()*6:10+rnd()*18}if(!a.idle&&d<2.2){a.ri+=a.mill*run*dt*1.6/(a.rr+(sp.box[1]+sp.box[2])*.5);this.ringAt(a,sp)}}else if((a.mt-=dt)<0){a.mt=25+rnd()*40;a.ri+=(rnd()-.5)*.9;this.ringAt(a,sp)}wx=a.tx;wz=a.tz;d=Math.hypot(wx-a.x,wz-a.z);want=a.mill?a.idle&&d<6?0:Math.min(run,.35+d*.6):d>1?clamp(d*.6,.4,run*1.15):0;if(!want){dn=1;a.dance=a.mill?0:1;"),
# who follows: only the big sound cars, only while they roll slowly, and only a few
("(this.o.low?9:30)*(uN.value>.3?1:.45)","(this.o.low?4:10)*(uN.value>.3?1:.5)"),
("c.still>45+a.seed*60)","c.still>18+a.seed*40||c.fast>2.5)"),
("if(c.still>6)continue;const want","if(c.still>6||c.sp>4.8)continue;const want"),
("m.still=c.sp>.7?0:m.still+dt;","m.still=c.sp>.7?0:m.still+dt;m.fast=c.sp>5.6?(m.fast||0)+dt:0;c.fast=m.fast;"),
("let k=Math.min(want,3);","let k=Math.min(want,1);"),
("{b:-4-Math.pow(rnd(),.8)*22+(rnd()<.25?9:0),o:sg*(1.5+Math.pow(rnd(),1.4)*8),w:rnd()*9,ri:null}","{b:-8-rnd()*24,o:sg*(2+rnd()*11),w:rnd()*9,ri:null,go:rnd()<.7?sg:0}"),
("s.rr=5.5+rnd()*8;","s.rr=8+rnd()*11;"),
("s.tx=a.tx;s.tz=a.tz}const d=","s.tx=a.tx;s.tz=a.tz}if(s.go){a.ri=s.ri;a.rr=s.rr;this.ringAt(a,c);if(Math.hypot(a.tx-a.x,a.tz-a.z)<5){s.ri+=s.go*2.6*dt/(s.rr+(c.box[1]+c.box[2])*.5);a.ri=s.ri;this.ringAt(a,c)}return[clamp(Math.hypot(a.tx-a.x,a.tz-a.z)*.45,1.5,a.cr*.85),a.tx,a.tz,0]}const d="),
("return[clamp(d*.6,.9,4.5),s.tx,s.tz,0]","return[clamp(d*.5,.9,a.cr),s.tx,s.tz,0]"),
("clamp(c.sp+f*.45,.8,7.2)","clamp(c.sp+f*.22,.8,5.4)"),
# no sprinting, no spinning on the spot
("tv=Math.max(tv,rd?5.2:3.2*Math.max(hurry,.5))","tv=Math.max(tv,rd?3.8:2*Math.max(hurry,.5))"),
("-dt*(rd?3.2:5),dt*(hurry?7:rd?1.7:3)","-dt*(rd?2.4:2.2),dt*(hurry?4:rd?1.1:1.2)"),
("hurry?9:4.5,tr=","hurry?5:a.v<.25?1.3:2.4,tr="),
("clamp(a.v/(c.speed*lg),.35,2.1)","clamp(a.v/(c.speed*lg),.4,1.55)"),
("sp=a.rate;for(const k of[.5,1,2]){const q=b*k/c.bounce;if(q>.72&&q<1.42)sp=q}","sp=a.rate*.8;let bd=.3;for(const k of[.25,.5,1]){const q=b*k/c.bounce,o=Math.abs(q-.8);if(o<bd){bd=o;sp=q}}"),
])
