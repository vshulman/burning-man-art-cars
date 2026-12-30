import sys
from shot import run
H=open('h.js').read()
B=";A.set(21.8);A.setMode('drive');A.blendDone();sim(30);0"
one=lambda k,d:"(()=>{const l=A.life,S=A.S,a=l.a.find(a=>a.k=='%s');l.steer=()=>{};const x=S.pos.x+14,z=S.pos.z+14;if('%s'=='spin')a.pi=2;a.cf=a.cf||0;a.tint=[1.3,.9,.9];l.a.forEach(b=>{if(b!==a&&Math.hypot(b.x-x,b.z-z)<9){b.x-=60}});a.x=x;a.z=z;a.fade=1;a.out=0;a.lead=null;look(x+%s,1.6,z+%s,x,1.2,z,40);for(let i=0;i<4;i++){a.x=x;a.z=z;a.fade=1;sim(1)}look(a.x+%s,1.6,a.z+%s,a.x,1.2,a.z,40);go(1);return [a.k,a.pi,a.fade]})()"%(k,k,d,d*.4,d,d*.4)
ph=len(sys.argv)>1
if ph: run([('_h',H+B),('_c',"(()=>{A.set(21.8);const F=A.life.folk;return[F.cap,F.near,F.mesh[0][0].material.map.image.width]})()"),('_s',"sim(160);0"),('ph',"go(2)")],390,800,'?still&phone#robot-heart',mobile=True)
else: run([('_h',H+B),('_a',one('spin',3.6)),('sp1',"0"),('_b',one('kite',3.6)),('sp2',"0"),('_d',H+";A.set(17.2);A.setMode('drive');A.blendDone();sim(30);0"),('_e',"(()=>{const l=A.life,S=A.S;l.steer=()=>{};const w=l.a.filter(a=>a.k=='dance').slice(0,3);l.a.forEach(b=>{if(!w.includes(b))b.x=S.pos.x-95});for(let i=0;i<5;i++){w.forEach((a,j)=>{a.pi=2;a.fade=1;a.out=0;a.lead=null;a.x=S.pos.x+14+(j-1)*1.2;a.z=S.pos.z+14;a.h=[-1.57,1.57,0][j];a.lit=1;a.tint=[[1.3,.8,.8],[1,1,1],[.7,1,1.3]][j]});sim(1)}look(S.pos.x+14,1.3,S.pos.z+18.5,S.pos.x+14,1,S.pos.z+14,40);go(1);return 0})()"),('sp3',"0")],1000,700)
