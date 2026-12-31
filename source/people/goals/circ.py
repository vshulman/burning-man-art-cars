# who walks in circles: python3 circ.py <site> <hash> [phone]
import sys
from shot import run
H=open('h.js').read();site,h=sys.argv[1:3];ph=len(sys.argv)>3
P="""(()=>{const l=A.life,W=new Map(),dt=.05,out={},ex=[];const N=%d;let near={};const life={walk:0,stand:0,t:0};const t0=performance.now();let ms=0;
const upd=l.update;l.update=function(a,b){const q=performance.now();upd.call(l,a,b);ms+=performance.now()-q};
for(let i=0;i<N;i++){go(1,dt);for(const a of l.a){if(a.k=='ride'||a.k=='kite'||a.k=='spin'||a.fade<.5||a.hid)continue;let w=W.get(a);if(!w)W.set(a,w={p:[],h:a.h,turn:0,tight:0,loop:0,la:null});if(i%%5)continue;w.p.push([a.x,a.z,a.h,a.v]);life.t++;if(a.v>.18)life.walk++;else life.stand++}}
l.update=upd;const wr=x=>Math.atan2(Math.sin(x),Math.cos(x));
for(const[a,w]of W){const p=w.p;for(let s=0;s+60<=p.length;s+=20){let t=0,x0=1e9,x1=-1e9,z0=1e9,z1=-1e9,mv=0,len=0;for(let j=s;j<s+60;j++){if(j>s){const D=Math.hypot(p[j][0]-p[j-1][0],p[j][1]-p[j-1][1]);if(D>2){len=-1e9}t+=wr(p[j][2]-p[j-1][2]);len+=D}mv+=p[j][3]>.18?1:0;x0=Math.min(x0,p[j][0]);x1=Math.max(x1,p[j][0]);z0=Math.min(z0,p[j][1]);z1=Math.max(z1,p[j][1])}
 if(mv>50&&Math.abs(t)>5.5&&len>0){const e=Math.max(x1-x0,z1-z0);w.tight++;if(ex.length<14)ex.push([a.k,a.i,a.lead?'f':'l',a.mill||0,+e.toFixed(1),+(t/6.28).toFixed(1),a.face?1:0])}}
 // long arcs the same way: total turn over the whole run against the path
 let T=0,len=0;for(let j=1;j<p.length;j++){const D=Math.hypot(p[j][0]-p[j-1][0],p[j][1]-p[j-1][1]);if(D<2&&p[j][3]>.18){T+=wr(p[j][2]-p[j-1][2]);len+=D}}w.T=T;
 const k=a.k+(a.mill?'-mill':'');const o=out[k]=out[k]||{n:0,tight:0,loop:0,far:0};o.n++;if(w.tight)o.tight++;if(Math.abs(T)>6.28*1.2)o.loop++;}
return JSON.stringify({out,ex,walking:+(life.walk/life.t).toFixed(2),ms:+(ms/N).toFixed(2)})})()"""
run([('_h',H+";A.set(17.6);A.setMode('drive');A.blendDone();const r0=A.comp.render;A.comp.render=()=>{};sim(100);0"),('_a',P%2400),('_b',P%2400)],600,400,('?still&phone' if ph else '?still')+'#'+h,site=site,mobile=ph)
