# tracks how people move: python3 mo.py <site> <tag>
import sys
from shot import run
H=open('h.js').read()
PROBE="""(()=>{const l=A.life,S=A.S,T={},c=A.life.mv;let P=null;const n=%d;const st=[];let mx={};for(let i=0;i<n;i++){%s;sim(1);for(const a of l.a){if(a.fade<.9)continue;const t=T[a.k]=T[a.k]||{v:[],still:0,n:0,tr:0};t.v.push(a.v);t.n++;if(a.v<.1)t.still++;}if(i%%50==0)st.push([i*.04,+(S.v||0).toFixed(1),l.a.filter(a=>a.fol).length])}
const o={};for(const k in T){const v=T[k].v.sort((a,b)=>a-b);o[k]={mean:+(v.reduce((x,y)=>x+y,0)/v.length).toFixed(2),p95:+v[Math.floor(v.length*.95)].toFixed(2),max:+v[v.length-1].toFixed(2),still:+(T[k].still/T[k].n).toFixed(2)}}return JSON.stringify({o,fol:st,near:l.a.filter(a=>Math.hypot(a.x-S.pos.x,a.z-S.pos.z)<25).length})})()"""
site,tag=sys.argv[1],sys.argv[2];car=sys.argv[3] if len(sys.argv)>3 else 'robot-heart'
mv="S.pos.x+=Math.cos(S.h)*%s*.04;S.pos.z-=Math.sin(S.h)*%s*.04"
run([('_h',H+";A.set(21.8);A.setMode('drive');A.blendDone();sim(150);0"),('_park',PROBE%(600,'')),('_s1',"(()=>{const S=A.S;look(S.pos.x+17,5,S.pos.z+15,S.pos.x,1,S.pos.z,50);go(1)})()"),(tag+'1',"0"),
 ('_slow',PROBE%(700,mv%(3.5,3.5))),('_s2',"(()=>{const S=A.S,c=Math.cos(S.h),s=-Math.sin(S.h);look(S.pos.x-c*30+s*10,7,S.pos.z-s*30-c*10,S.pos.x-c*6,1,S.pos.z-s*6,50);go(1)})()"),(tag+'2',"0"),('_stop',PROBE%(500,'')),('_fast',PROBE%(350,mv%(11,11)))],1300,720,'?still#'+car,site=site)
