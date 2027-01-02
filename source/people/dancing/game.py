# in the game: python3 game.py <site> <tag> <hour> <hash> <what: pick|time|vid> [phone]
import sys
from shot import run
H=open('h.js').read();site,tag,hr,hs,what=sys.argv[1:6];ph=len(sys.argv)>6
SET=H+";A.set(%s);A.setMode('drive');A.blendDone();window.R0=A.comp.render;A.comp.render=()=>{};go(160,.05);[A.life.sp&&A.life.sp.id,A.life.bpm]"%hr
PICK="""(()=>{const L=A.life,n={},o=[];for(let i=0;i<240;i++){go(1,.04);for(const a of L.a)if(a.k!='ride'&&a.dance&&a.kind=='dance'&&a.clip){const k=a.clip.name;n[k]=(n[k]||0)+1}}const t=Object.values(n).reduce((a,b)=>a+b,0);for(const k in n)n[k]=Math.round(n[k]/t*100);return{share:n,dancing:+(t/240).toFixed(1),bpm:L.bpm}})()"""
TIME="""(()=>{const L=A.life,u=L.update,T=[];L.update=function(a,b){const t=performance.now();u.call(L,a,b);T.push(performance.now()-t)};go(400,.033);L.update=u;T.sort((a,b)=>a-b);return{median:+T[200].toFixed(2),p95:+T[380].toFixed(2)}})()"""
VIEW="""(()=>{A.comp.render=R0;const S=A.S,L=A.life,s=L.sp,iv=Object.getPrototypeOf(L).inView;const c0=A.cam.position.clone();L.inView=function(x,z,e,p){return iv.call(this,x,z,{...e,cam:c0},p)};
// the densest bunch of dancers, seen from the side of the car
const D=L.a.filter(a=>a.dance&&a.fade>.9&&a.k!='ride');let b=null,m=-1;for(const a of D){const n=D.filter(q=>Math.hypot(q.x-a.x,q.z-a.z)<4).length;if(n>m){m=n;b=a}}window.B=[b.x,b.z,s.x,s.z];const dx=b.x-s.x,dz=b.z-s.z,l=Math.hypot(dx,dz),nx=dx/l,nz=dz/l;look(b.x+nx*5.5-nz*5,2.3,b.z+nz*5.5+nx*5,b.x-nx*1,1.0,b.z-nz*1,46);go(1);return[m,D.length]})()"""
st=[('_s',SET)]
if what=='vid':st+=[('_v',VIEW)]+[(f'v/{tag}{i:03d}',"go(1,.0417);null") for i in range(int(sys.argv[7]) if len(sys.argv)>7 else 192)]
elif what=='time':st+=[('_a',TIME),('_b',TIME)]
else:st+=[('_p',PICK)]
run(st,960 if what=='vid' else 640,540 if what=='vid' else 400,('?still&phone' if ph and sys.argv[6]=='phone' else '?still')+'#'+hs,site=site,mobile=ph and sys.argv[6]=='phone')
