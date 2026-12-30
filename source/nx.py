# nx.py W H mobile prefix: garage, arrows, camera icon, Max, art tour, lineup, driving, other cars at the camera
import glob,os,mimetypes,sys
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H,M,P=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1',sys.argv[4]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else (route.abort(),print('missing',u[:90]))
    pg=b.new_context(viewport=dict(width=W,height=H),has_touch=M,is_mobile=M).new_page(); pg.set_default_timeout(500000); pg.on('pageerror',lambda e:print('ERR',e.stack[:400])); pg.on('console',lambda m:print('CON',m.text[:300]) if m.type=='error' else None); pg.route('**/*',r); pg.goto('http://app.test/?still'); pg.wait_for_function("document.body.classList.contains('ready')")
    t=lambda n,d=.1:(pg.evaluate(f"()=>{{for(let i=0;i<{n};i++)__app.tick({d})}}"),pg.wait_for_timeout(900))
    S=lambda n:(pg.screenshot(path=f'out/{P}_{n}.png'),print(n,flush=True)); click=lambda q:pg.evaluate("q=>document.querySelector(q).click()",q)
    t(12); S('1show'); pg.wait_for_function("__app.farCars&&__app.world.places.filter(p=>p.d).length>6"); pg.wait_for_timeout(60000)
    click('#gb'); pg.wait_for_timeout(1500); S('2garage'); print(pg.evaluate("[document.querySelectorAll('#gar .car').length,document.querySelector('#gar header p').textContent]")); pg.evaluate("[...document.querySelectorAll('#gar header button')].pop().click()")
    click('#pk .ar:last-child'); pg.wait_for_function("__app.state.sel==4"); t(20); S('3next'); print(pg.evaluate("[__app.state.sel,[...document.querySelectorAll('#lks a')].map(a=>a.textContent+' '+a.href)]"))
    click('#go'); t(25); click('#view'); t(3,.05); S('4drive'); click('#max'); t(10); S('5max'); print('max',pg.evaluate("document.querySelector('#max').getAttribute('aria-pressed')")); click('#max'); t(3)
    click('#trb'); t(60); S('6tour'); pg.evaluate("document.querySelector('#tnx').click()"); pg.wait_for_timeout(1500); t(60); S('7tour2'); print('tour',pg.evaluate("[__app.tour.on,__app.state.sel,__app.state.t,__app.tour.stop&&__app.tour.stop.n]")); click('#twh'); t(20); print('after',pg.evaluate("[__app.tour.on,__app.state.mode]")); S('8wheel')
    pg.evaluate("__app.setMode('row')"); t(30); S('9row'); b.close()
