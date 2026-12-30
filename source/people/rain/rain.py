# after rain: nobody rides, a few bikes stay stranded, fewer people on foot. python3 rain.py <site folder>, once
import sys
d=sys.argv[1];new={}
def pat(f,L):
    s=open(d+'/'+f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
    new[f]=s
pat('world.js',[
# night.js draws the first 90 (40 on phones) itself. They were drawn twice
("inst('bike',bikes,4);","const nb=G.children.length;inst('bike',bikes.slice(low?40:90),4);const plain=G.children.slice(nb);"),
("return{group:G,bikes,","return{group:G,bikes,plain,"),
])
pat('app.js',[("const M=snd.music;e.song=null;let b=70;","e.wet=mud.wet;{const y=-1.4*Math.min(1,mud.wet*1.3);for(const m of world.plain)if(m.position.y!=y){m.position.y=y;m.visible=y>-1.39;m.updateMatrix()}}const M=snd.music;e.song=null;let b=70;")])
pat('night.js',[
("spin:0,lean:0,hy:0,...x};","spin:0,lean:0,hy:0,dry:k=='ride'||k=='spin'?1:x.lead?x.lead.dry:0,...x};"),
("const a=add('walk',{cr:.90+rnd()*.28});if(lead){a.lead=lead;","const a=add('walk',{cr:.90+rnd()*.28});if(!lead){a.dry=kw+m/2>n.walk*.42?1:0;if(!a.dry)kw+=m}if(lead){a.lead=lead;a.dry=lead.dry;"),
("for(let c=0;c<n.walk;){","let kw=0;for(let c=0;c<n.walk;){"),
("mt:rnd()*12}","mt:rnd()*12,dry:i%5==0||i%5==2?0:1}"),
("lean:.16,on:i%4!=3?1:0}","lean:.16,on:i%4!=3?1:0,wf:1,sd:i%9==4?1:0,fall:i%2}"),
("off:1,ex:1}","off:1,ex:1,wf:1,lean:.16,sd:i%7==3?1:0,fall:i%2}"),
("this.bikeAt(p.r,p.x,p.z,p.h,.16,0,rnd()*6,.8)}}}","p.cr=rnd()*6;this.bikeAt(p.r,p.x,p.z,p.h,p.lean,0,p.cr,.8*p.wf,p.wf)}}}"),
("let want=0,wx=a.tx,wz=a.tz,dn=0,run=a.cr||1.1;","let want=0,wx=a.tx,wz=a.tz,dn=0,run=(a.cr||1.1)*(wet?.72:1);"),
("this.join(dt,e);\n","const wet=this.wet=e.wet>(this.wet?.25:.4);if(!wet)this.join(dt,e);\n"),
("if(!a.fade)continue}else if(a.out){","if(!a.fade)continue}else if(wet&&a.dry){a.fol=a.slot=null;a.out=0;a.fade=Math.max(0,a.fade-dt*.8);if(!a.fade){a.hid=1;continue}}else if(a.hid){a.hid=0;this.settle(a,e,true)}else if(a.out){"),
("const b=this.a[k],ox=a.x-b.x,oz=a.z-b.z,","const b=this.a[k];if(b.hid)continue;const ox=a.x-b.x,oz=a.z-b.z,"),
("for(const a of this.a){if(a.fade<=0)continue;if(!seen","for(const a of this.a){if(a.fade<=0){if(a.k=='spin'){const n=this.TS*12;this.tp.array.fill(0,a.fi*n,a.fi*n+n);this.cp.array.fill(0,a.fi*12,a.fi*12+12)}continue}if(!seen"),
("for(const p of this.all){if(p.off)continue;","for(const p of this.all){{const t=p.ws!=wet&&(p.ws||wet)?0:wet&&!p.sd?0:1;if(p.wf!=t){p.wf=t>p.wf?Math.min(t,p.wf+dt*1.2):Math.max(t,p.wf-dt*1.2);this.bikeAt(p.r,p.x,p.z,p.h,p.lean,0,p.cr||0,(p.ws&&p.sd?.2:.8)*p.wf,p.wf)}else if(!p.wf&&p.ws!=wet){p.ws=wet;p.lean=wet&&p.sd&&p.fall?1.28:.16}}if(p.off||p.wf<=0)continue;"),
])
for f,s in new.items():open(d+'/'+f,'w').write(s)
