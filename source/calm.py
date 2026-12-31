# calm.py W H mobile prefix: art tour from above, a picture every 12 s of tour, and how the car sits in view
import glob,os,mimetypes,sys,base64
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H,M,P=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1',sys.argv[4]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg=b.new_context(viewport=dict(width=W,height=H),has_touch=M,is_mobile=M).new_page(); pg.set_default_timeout(280000); pg.on('pageerror',lambda e:print('ERR',e.stack[:300])); pg.on('console',lambda m:print('CON',m.text[:200]) if m.type=='error' else None); pg.route('**/*',r); pg.goto('http://app.test/?still')
    pg.wait_for_function("window.__app&&document.body.classList.contains('ready')&&__app.world.places.filter(p=>p.d).length>25"); pg.evaluate("document.querySelector('#trb').click()")
    for k in range(15):
        d=pg.evaluate("()=>{const A=__app;A.quick=1;for(let i=0;i<240;i++)A.tick(.05);A.quick=0;A.tick(.02);return [document.querySelector('#c').toDataURL('image/jpeg'),[A.state.sel,+A.state.t.toFixed(1),A.tour.on,A.tour.stop&&A.tour.stop.n,A.tour.sh&&A.tour.sh.k,+A.S.v.toFixed(1)]]}")
        open(f'out/{P}_{k:02d}.jpg','wb').write(base64.b64decode(d[0].split(',')[1])); print(k*12+12,d[1],flush=True); pg.wait_for_timeout(1500)
    pg.evaluate("document.querySelector('#twh').click()"); pg.evaluate("()=>{for(let i=0;i<30;i++)__app.tick(.05)}"); pg.screenshot(path=f'out/{P}_wheel.png'); print(pg.evaluate("[__app.tour.on,__app.state.mode]")); b.close()
