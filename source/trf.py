# trf.py W H mobile prefix: cars that drive by themselves. Runs 12 minutes of driving without drawing, then looks at the picture
import time,glob,os,mimetypes,sys,json
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H,M,P=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1',sys.argv[4]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=W,height=H),has_touch=M,is_mobile=M).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(500000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r); pg.goto('http://app.test/?cars=6'); pg.wait_for_function("document.body.classList.contains('ready')"); t0=time.time()
    n=3 if M else 9
    while time.time()-t0<200 and pg.evaluate("Object.keys(__app.rigs).length")<min(n,3): time.sleep(3)
    print(P,'loaded',pg.evaluate("Object.keys(__app.rigs).length"),round(time.time()-t0)); pg.evaluate("__app.setMode('drive')"); time.sleep(4); pg.screenshot(path=f'out/{P}1.png')
    print(P,json.dumps(pg.evaluate("""(async()=>{const HIT=Object.fromEntries((await import('/cars.js')).CARS.map(c=>[c.id,c]));const A=__app,o={},T=A.traffic,St={},bad={solid:0,out:0,touch:0,jump:0};window.__app.quick=1;for(let q=0;q<(+'0');q++);const last={};let vmax=0;
     const ms=performance.now();for(let i=0;i<20*60*20;i++){A.tick(.05);if(i%400==0)await new Promise(r=>setTimeout(r));for(const c of T.cars){if(c.me)continue;const s=St[c.id]||(St[c.id]={dist:0,stops:0,still:0,longest:0,run:0,was:0});const l=last[c.id];if(l){const d=Math.hypot(c.x-l.x,c.z-l.z);if(d>1)bad.jump++;s.dist+=d}last[c.id]={x:c.x,z:c.z};vmax=Math.max(vmax,c.v);if(!c.moving){s.still+=.05;s.run+=.05;s.longest=Math.max(s.longest,s.run)}else{if(s.run>8)s.stops++;s.run=0}
       const X=HIT[c.id];for(const[x,z,r]of A.world.solid)if(Math.hypot(x-c.x,z-c.z)<r+X.hit-.6)bad.solid++;const R=Math.hypot(c.x,c.z);let ck=Math.atan2(c.x,-c.z)/Math.PI*6;if(ck<0)ck+=12;if(ck>2&&ck<10&&R>424)bad.out++;
       for(const e of T.cars)if(e.i>c.i){const Y={c:HIT[e.id]};if(Y&&Math.hypot(e.x-c.x,e.z-c.z)<(Y.c.hit+X.hit)*.8){bad.touch++;const k=c.id+'/'+e.id,q=Math.hypot(e.x-c.x,e.z-c.z)/(Y.c.hit+X.hit),w=(bad.p??={})[k]??=[0,9];w[0]++;w[1]=Math.min(w[1],+q.toFixed(2));w[2]=[c.moving,e.moving,+c.v.toFixed(1),+e.v.toFixed(1)]}}}}
     window.__app.quick=0;for(const k in St)for(const q in St[k])St[k][q]=Math.round(St[k][q]);return{St,bad,vmax,ms:Math.round(performance.now()-ms),me:[A.S.pos.x,A.S.pos.z]}})()"""),indent=None))
    time.sleep(4); pg.screenshot(path=f'out/{P}2.png')
    (pg.tap if M else pg.click)('#map',force=True); time.sleep(4); pg.screenshot(path=f'out/{P}3.png'); (pg.tap if M else pg.click)('#map',force=True)
    q=pg.evaluate("""(()=>{const c=__app.traffic.cars.find(c=>!c.me&&c.moving)||__app.traffic.cars.find(c=>!c.me),S=__app.S;S.pos.x=c.x-Math.cos(c.h)*16;S.pos.z=c.z+Math.sin(c.h)*16;S.h=c.h;return[c.id,c.v]})()"""); time.sleep(5); pg.screenshot(path=f'out/{P}4.png'); print(P,q)
    pg.keyboard.press('Tab'); time.sleep(4); print(P,'tab',pg.evaluate("[__app.state.sel,__app.traffic.cars.length]"))
    pg.evaluate("__app.setMode('show')"); time.sleep(2); print(P,'show',pg.evaluate("[__app.traffic.on,__app.traffic.cars.length]")); pg.evaluate("__app.setMode('row')"); time.sleep(25); pg.screenshot(path=f'out/{P}5.png'); print(P,'row',pg.evaluate("[__app.traffic.on,__app.traffic.cars.length]")); b.close()
