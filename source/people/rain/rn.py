import sys
from shot import run
H=open('h.js').read();ph=len(sys.argv)>2
C="(()=>{const l=A.life,c={};for(const a of l.a)if(a.fade>.05)c[a.k]=(c[a.k]||0)+1;return JSON.stringify({c,parked:l.pk.filter(p=>p.wf>.05).length,ring:l.ex.filter(p=>!p.off&&p.wf>.05).length,plainY:A.world?.plain?.[0]?.position.y,wet:l.wet,fire:l.tp.array.some(v=>v)})})()"
rain="document.querySelectorAll('[data-a]')[3].click();0"
clear="document.querySelectorAll('[data-a]')[0].click();0"
L="(()=>{const S=A.S;look(S.pos.x+15,3.2,S.pos.z+15,S.pos.x,.8,S.pos.z,55);go(1)})();0"
st=[('_h',H+";A.set(17.6);A.setMode('drive');A.blendDone();sim(300);0"),('_dry',C),('_l',L),('r1',"0"),('_r',rain),('_t1',"sim(30);"+C),('_t2',"sim(200);"+C),('_l',L),('r2',"0"),
('_l2',"(()=>{const p=A.life.pk.find(p=>p.sd&&p.fall);look(p.x+5,1.8,p.z+4,p.x,.4,p.z,50);go(1);return[p.x,p.z]})()"),('r3',"0"),('_n',"A.set(21.8);sim(60);"+L),('r4',"0"),('_c',clear),('_t3',"sim(250);"+C),('_l',L),('r5',"0")]
st=st[:9]+[('_w',"go(8)"),('r3',"0")] if not ph else st
if ph: st=[s for s in st if s[0] in('_h','_dry','_r','_t2','_t3','_c')]
run(st,1300,720,('?still&phone' if ph else '?still')+'#robot-heart',site=sys.argv[1],mobile=ph)
