# se.py prefix ids...: the driver's seat view of some cars, phone landscape, then the two new art pieces from nearby
import sys,glob,os,mimetypes,base64
from playwright.sync_api import sync_playwright
from shot import SITE,T
pre=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=720,height=400)).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:print('CON',m.text[:200]) if m.type=='error' and 'ERR_FAILED' not in m.text else None); pg.set_default_timeout(400000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    def snap(f): open(f'out/{pre}_{f}.png','wb').write(base64.b64decode(pg.evaluate("()=>{__app.tick(.0001);return document.querySelector('#c').toDataURL('image/png')}").split(',')[1]))
    pg.route('**/*',r); pg.goto('http://app.test/?still'); pg.wait_for_function("document.body.classList.contains('ready')"); pg.wait_for_function("__app.farCars&&__app.world.places.some(p=>/Dream Slide/.test(p.n))"); print([x for x in pg.evaluate("__app.world.places.filter(p=>/Mariposa|Dream Slide/.test(p.n)).map(p=>[p.n,p.x,p.z])")])
    for n in sys.argv[2:]:
        i=pg.evaluate("async n=>(await import('/cars.js')).CARS.findIndex(c=>c.id==n)",n); pg.evaluate("i=>{__app.setMode('show');__app.select(i)}",i); pg.wait_for_function("i=>{__app.quick=1;__app.tick(.02);__app.quick=0;return __app.state.sel==i&&!!__app.rigs[i]}",arg=i,polling=300); pg.evaluate("()=>{const A=__app;A.setMode('drive');A.S.pos.x=120;A.S.pos.z=60;A.S.h=2.2;A.state.view=3;for(let k=0;k<40;k++)A.tick(.08)}"); snap(n)
    for n,x,z,d in [(q[0][:4],q[1],q[2],q[3]) for q in pg.evaluate("__app.world.places.filter(p=>/Mariposa|Dream Slide/.test(p.n)).map(p=>[p.n,p.x,p.z,(p.r||8)*1.3+9])")]:
        for t in (18.6,21.8):
            pg.evaluate("([x,z,d,t])=>{const A=__app,S=A.S;A.set(t,0);S.pos.x=x+d*.75;S.pos.z=z+d*.75;S.h=Math.atan2(d,-d);S.v=0;A.freecam=[-9,3.2,3,3.6,58];A.quick=1;for(let k=0;k<20;k++)A.tick(.1);A.quick=0;for(let k=0;k<5;k++)A.tick(.1)}",[x,z,d,t]); pg.wait_for_timeout(4000); snap(n+str(int(t)))
    b.close()
