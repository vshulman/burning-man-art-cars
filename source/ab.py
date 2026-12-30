# ab.py: a car's light version beside its detailed one. car-id mode(light|full) prefix
import sys,glob,os,mimetypes
from playwright.sync_api import sync_playwright
from shot import SITE,T
ID,light,pre=sys.argv[1],sys.argv[2]=='light',sys.argv[3]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport=dict(width=1100,height=560)); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(400000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        if light and u.endswith('models/'+ID+'.json'): return route.abort()
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r)
    if light:
        pg.goto('http://app.test/?car=golden-mean&time=19:20'); pg.wait_for_function("document.body.classList.contains('ready')"); pg.wait_for_function("!!__app.farCars"); pg.evaluate("__app.setMode('row')"); pg.wait_for_timeout(15000); pg.screenshot(path=f'out/{pre}_row.png',timeout=120000)
        pg.evaluate("__app.set(21.8,0)"); pg.wait_for_timeout(12000); pg.screenshot(path=f'out/{pre}_rown.png',timeout=120000)
    else:
        pg.goto('http://app.test/?car='+ID+'&time=19:20'); pg.wait_for_function("document.body.classList.contains('ready')"); pg.wait_for_timeout(9000); pg.screenshot(path=f'out/{pre}_show.png',timeout=120000)
        pg.evaluate("__app.setMode('row')"); pg.wait_for_timeout(20000); pg.screenshot(path=f'out/{pre}_row.png',timeout=120000)
        pg.evaluate("__app.set(21.8,0)"); pg.wait_for_timeout(12000); pg.screenshot(path=f'out/{pre}_rown.png',timeout=120000)
        pg.click('#swn',force=True) if False else None
        pg.evaluate("__app.setMode('drive')"); pg.wait_for_timeout(12000); pg.screenshot(path=f'out/{pre}_drive.png',timeout=120000)
    b.close()
