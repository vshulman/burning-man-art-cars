# nt.py W H mobile prefix: bikes behind a sound car at night, the crowd when it stops, art blurbs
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
    while time.time()-t0<330 and not pg.evaluate("Object.values(__app.rigs).some(r=>r.c.id=='robot-heart')&&!!__app.life"): time.sleep(3)
    print(P,pg.evaluate("[Object.keys(__app.rigs).length,!!__app.life]"),round(time.time()-t0)); pg.evaluate("__app.set(22,0);__app.setMode('drive')"); time.sleep(3)
    FOL="(()=>{const T=__app.traffic,c=T.cars.find(c=>c.id=='robot-heart'),S=__app.S;S.pos.x=c.x-Math.cos(c.h)*20-Math.sin(c.h)*9;S.pos.z=c.z+Math.sin(c.h)*20-Math.cos(c.h)*9;S.h=c.h;S.vx=S.vz=0})()"
    R="(()=>{const T=__app.traffic,c=T.cars.find(c=>c.id=='robot-heart'),f=__app.life.a.filter(a=>a.fol);return[c.v.toFixed(1),c.moving,'followers',f.length,'by car',[...new Set(f.map(a=>a.fol))].join()]})()"
    run="(async(n)=>{const A=__app;A.quick=0;for(let i=0;i<n;i++){A.tick(.05);if(i%8==0){"+FOL+"};if(i%30==0)await new Promise(r=>setTimeout(r))}})"
    pg.evaluate("for(let i=0;i<400&&!__app.traffic.A[Object.keys(__app.rigs).find(k=>__app.rigs[k].c.id=='robot-heart')];i++){__app.quick=1;__app.tick(.05)}__app.traffic.A[Object.keys(__app.rigs).find(k=>__app.rigs[k].c.id=='robot-heart')].wait=0"); pg.evaluate("("+run+")(170)"); print(P,'moving',pg.evaluate(R)); pg.screenshot(path=f'out/{P}1.png')
    pg.evaluate("(()=>{const k=Object.keys(__app.rigs).find(k=>__app.rigs[k].c.id=='robot-heart'),a=__app.traffic.A[k];a.q=[];a.wait=60})()"); pg.evaluate("("+run+")(170)"); print(P,'stopped',pg.evaluate(R)); pg.screenshot(path=f'out/{P}2.png')
    pg.evaluate("(()=>{const p=__app.world.places.find(p=>p.d&&p.n.includes('BELIEVE'))||__app.world.places.find(p=>p.d);const S=__app.S;S.pos.x=p.x+20;S.pos.z=p.z+4;S.h=2.6})()")
    time.sleep(12 if not M else 9); A="[document.querySelector('#art').className,document.querySelector('#art').textContent.slice(0,40)]"; print(P,'art',pg.evaluate(A)); pg.screenshot(path=f'out/{P}3.png')
    pg.evaluate("__app.S.pos.x+=120"); time.sleep(5); print(P,'left',pg.evaluate(A)); pg.evaluate("__app.setMode('row')"); time.sleep(4); pg.screenshot(path=f'out/{P}4.png'); b.close()
