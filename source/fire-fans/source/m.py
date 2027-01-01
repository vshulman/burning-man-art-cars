from playwright.sync_api import sync_playwright
from st import R
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':64,'height':56});pg.on('pageerror',lambda e:print('ERR',e));pg.route('**/*',R);pg.goto('http://app.test/?w=64&h=56&n=1');pg.wait_for_function('window.ok',timeout=60000)
    for fps in(60,24):
        print(fps,json.dumps(pg.evaluate("""(fps)=>{S_.at=[[0,0,-1.57],[50,0,-1.57],[80,0,0]];S_.who=[5,4,2];S_.shared.uTime.value=0;const f=S_.l.fans;let P=null,V=null,mv=0,bad=[],near={},T={},t0=performance.now(),n=0;const O=['bloom','crown','wheel','open','eights','crown','updown','halo','scoop'],D=[3.9,4.2,4.3,3.7,5.4,3.6,5,4.7,5];for(let i=0;i<66*fps;i++){S_.tick(1/fps);n++;const t=S_.shared.uTime.value;let k=(t*.62)%39.8,m=0;while(k>D[m]){k-=D[m];m=(m+1)%9}const H=f.st[0].h[0].w.flat(),J=f.B.j; // joints of the last dancer posed
 if(P)H.forEach((h,j)=>{const v=h.distanceTo(P[j])*fps;mv=Math.max(mv,v);T[O[m]]=Math.max(T[O[m]]||0,+v.toFixed(1));if(V&&Math.abs(v-V[j])>1.2&&i>fps&&v>1)bad.push([+t.toFixed(2),O[m],+(v-V[j]).toFixed(1)]);(V||(V=[]))[j]=v});else V=H.map(()=>0);P=H.map(h=>h.clone());
 H.forEach(h=>{const dh=Math.hypot(h.x,h.z+0),y=h.y;if(y>.2&&y<1.5){const q=near[O[m]];if(!q||dh<q)near[O[m]]=+dh.toFixed(2)}})}
 return{mv,T,near,nbad:bad.length,bad:bad.slice(0,12),ms:(performance.now()-t0)/n}}""",fps)))
    b.close()
