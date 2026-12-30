# all17.py: loads every car in turn, reports page errors and shows each in the lineup and the drive view at night
import time,glob,os,mimetypes,sys
from playwright.sync_api import sync_playwright
from shot import SITE,T
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=900,height=520)).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:print('LOG',m.text[:200]) if m.type=='error' and 'ERR_FAILED' not in m.text else None); pg.set_default_timeout(400000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r); pg.goto('http://app.test/?cars=3'); pg.wait_for_function("document.body.classList.contains('ready')")
    for i in [int(x) for x in sys.argv[1].split(',')]:
        pg.evaluate(f"__app.set({19.84 if i%2 else 21.8},0);__app.setMode('row');__app.select({i})"); pg.wait_for_function(f"!!__app.rigs[{i}]"); time.sleep(25); pg.screenshot(path=f'out/x{i}.png'); print(i,pg.evaluate("[document.querySelector('#rail').children.length,__app.world.places.map(p=>p.n).join()]"))
    b.close()
