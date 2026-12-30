from shot import run
import sys
H=open('h.js').read()
# six people in a row beside the car, chosen kinds, seen close up
ROW=lambda k,t,d=4.2,y=1.45,f=36:(H+";A.set(%s);A.setMode('drive');A.blendDone();sim(30);window.row=(k,d,y,f)=>{const l=A.life,S=A.S;l.inView=()=>false;l.steer=()=>{};const B=l.a.filter(a=>a.k==k).slice(0,7);l.a.forEach(a=>{if(!B.includes(a)){a.x=S.pos.x-90;a.z=S.pos.z-90}});const ch=Math.cos(S.h),sh=-Math.sin(S.h);B.forEach((a,i)=>{a.lead=null;a.fade=1;a.out=0;const q=(i-(B.length-1)/2)*(k=='ride'?2.2:.95);a.x=S.pos.x-sh*9+ch*q;a.z=S.pos.z+ch*9+sh*q;a.h=S.h-Math.PI/2+(i%%3-1)*.35+(k=='ride'?1.1:0);a.v=k=='walk'?1.3:k=='ride'?3:0;a.dance=k=='dance'?1:0;a.pi=null;});const cx=S.pos.x-sh*(9+d),cz=S.pos.z+ch*(9+d);look(cx,y,cz,S.pos.x-sh*9,1.0,S.pos.z+ch*9,f)};row('%s',%s,%s,%s);l0=A.life;sim(12);0")%(t,k,d,y,f)
S={'day':[('_h',ROW('walk',17.2)),('p1','go(2)'),('p2',"row('dance',4.2,1.45,36);go(14)"),('p3',"row('ride',6,1.5,40);go(14)")],
'night':[('_h',ROW('dance',21.8)),('p4','go(2)'),('p5',"row('ride',6,1.5,40);go(14)"),('p6',"row('walk',4.2,1.45,36);go(14)")]}
ST="(()=>{const f=A.life.folk,m=f?f.mesh.flat():[A.life.pn,A.life.pf],L=[0,0,0],T=[0,0,0];m.forEach((m,i)=>{const n=m.visible?m.geometry.instanceCount:0,k=f?i%3:i;L[k]+=n;T[k]+=n*m.userData.tris});const t0=performance.now();const r=A.comp.render;A.comp.render=()=>{};for(let i=0;i<60;i++)A.tick(.02);const u=A.life.update,all=performance.now()-t0;let ms=0;A.life.update=function(a,b){const q=performance.now();u.call(this,a,b);ms+=performance.now()-q};for(let i=0;i<60;i++)A.tick(.02);delete A.life.update;A.comp.render=r;return{people:L,tris:T.map(Math.round),bikes:[A.life.bn,A.life.bf].map(m=>m.geometry.instanceCount*m.userData.tris*(m.visible?1:0)),ms:ms/60}})()"
S['heart']=[('_h',H+";A.set(21.8);A.setMode('drive');A.blendDone();sim(160);(()=>{const S=A.S;look(S.pos.x+13,1.9,S.pos.z+12,S.pos.x,1.7,S.pos.z,50);go(2)})();0"),('h1',"go(1)"),('_st',ST),('h2',"A.set(18.3);go(2)")]
S['cmpd']=[('_h',ROW('walk',17.2)),('_z',"A.R.setPixelRatio(1.25);A.comp.setPixelRatio&&A.comp.setPixelRatio(1.25);0"),('c1','go(2)'),('c2',"row('dance',2.3,1.55,34);go(9)")]
S['cmpn']=[('_h',ROW('dance',21.8,3.6)),('c3','go(2)'),('c4',"row('walk',2.3,1.55,34);go(14)")]
Z=('_z',"A.R.setPixelRatio(1.5);A.comp.setPixelRatio&&A.comp.setPixelRatio(1.5);0")
S['fin1']=[('_h',ROW('walk',17.2,3.7)),Z,('f1','go(2)')]
S['fin2']=[('_h',ROW('walk',21.8,3.7)),Z,('f2','go(2)')]
S['fin3']=[('_h',ROW('dance',17.2,2.2,1.5,34)),Z,('f3','go(2)')]
S['fin4']=[('_h',ROW('ride',18.6,5,1.4,40)),Z,('f4','go(2)')]
S['fix']=[('_h',ROW('dance',17.2,3.4)),('_q',"(()=>{const F=A.life.folk,n=F.H.people.map(p=>p.id);const B=A.life.a.filter(a=>a.k=='dance'&&a.pi!=null&&Math.hypot(a.x-A.S.pos.x,a.z-A.S.pos.z)<20);['robe','kilt','skirt','bare','robe','kilt'].forEach((id,i)=>{if(B[i]){B[i].pi=n.indexOf(id);B[i].cf=i*7}});sim(9);return B.length})()"),('g1','go(2)'),('_w',"sim(22);0"),('g2','go(1)')]
S['capt']=S['fix']+[('_cap',"(()=>{const F=A.life.folk,c=()=>F.mesh.map(m=>m.map(x=>x._n)).reduce((a,b)=>a.map((v,i)=>v+b[i]),[0,0,0]);const o=[];const k=F.cap;for(const n of [k,3,1]){F.cap=n;sim(1);o.push([n,c(),F.cut])}F.cap=k;return JSON.stringify(o)})()")] if 'fix' in S else []
w=sys.argv[1];run([( n if n[0]=='_' else (n+sys.argv[2] if len(sys.argv)>2 else n),j) for n,j in S[w]],1300,720,'?still'+('&old' if len(sys.argv)>2 else '')+('#robot-heart' if w=='heart' else ''))
