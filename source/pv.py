# pv.py: phone picture of cars before driving. car-ids... (prefix pv)
import sys,glob,os,mimetypes
from playwright.sync_api import sync_playwright
from shot import SITE,T
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    cx=b.new_context(viewport=dict(width=390,height=760),is_mobile=True,has_touch=True)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    cx.route('**/*',r)
    for c in sys.argv[1:]:
        pg=cx.new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(280000); pg.goto('http://app.test/?car='+c+'&time=19:20'); pg.wait_for_function("document.body.classList.contains('ready')"); pg.wait_for_timeout(9000); pg.screenshot(path=f'out/pv_{c}.png',timeout=120000); pg.close()
    b.close()
