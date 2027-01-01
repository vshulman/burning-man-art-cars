from playwright.sync_api import sync_playwright
from st import R
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':64,'height':56});pg.on('pageerror',lambda e:print('ERR',e));pg.route('**/*',R);pg.goto('http://app.test/?w=64&h=56&n=1');pg.wait_for_function('window.ok',timeout=60000)
    for fps in(60,24):
        print(fps,json.dumps(pg.evaluate("""(fps)=>{S_.at=[[0,0,-1.57],[50,0,-1.57],[80,0,0]];S_.who=[5,4,2];S_.shared.uTime.value=0;const f=S_.l.fans,O=['bloom','crown','wheel','open','eights','crown2','updown','halo','scoop'],D=[3.9,4.2,4.3,3.7,5.4,3.6,5,4.7,5];f.st.forEach(s=>s&&(s.n=0));
 const H=S_.l.folk.H.people;const o=f.pose,out={},ev=[];let k0,mv;f.pose=function(a,dt,F,e){const r=o.call(this,a,dt,F,e),s=f.st[a.fan-1],c=Math.cos(a.h),q=Math.sin(a.h),z=a.s,w=j=>{const v=f.B.j[j];return[a.x+(v.x*c+v.z*q)*z,v.y*z,a.z+(-v.x*q+v.z*c)*z]};const hd=w(5);hd[1]+=.11;const ch=w(3);
  const now=S_.shared.uTime.value;if(now<1)return r;for(const d of[0,1]){const ww=s.h[0].w[d],C=s.c[d],U=ww[1].clone().sub(C).normalize(),O_=C.clone().addScaledVector(U,-.25);for(const W of ww)for(let t=0;t<=1;t+=.125){const P=O_.clone().lerp(W,t),h=Math.hypot(P.x-hd[0],P.y-hd[1],P.z-hd[2]);const K=mv+'/'+a.fan;const g=out[K]||(out[K]=[9,9,9]);if(h<g[0])g[0]=+h.toFixed(3);if(t==1&&h<g[1]){g[1]=+h.toFixed(3);}if(P.y<ch[1]+.05&&P.y>ch[1]-.5)g[2]=Math.min(g[2],+Math.hypot(P.x-ch[0],P.z-ch[2]).toFixed(3));if(h<.2)ev.push(+now.toFixed(1)+':'+a.fan)}}return r};
 for(let i=0;i<66*fps;i++){let k=((S_.shared.uTime.value+1/fps)*.62)%39.8,m=0;while(k>D[m]){k-=D[m];m=(m+1)%9}mv=O[m];S_.tick(1/fps)}f.pose=o;return{head:out,t:[...new Set(ev)].slice(0,40)}}""",fps)))
    b.close()
