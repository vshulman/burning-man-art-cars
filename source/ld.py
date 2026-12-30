# ld.py: when the light cars and the detailed cars are ready
import time,glob,os,mimetypes,sys
from playwright.sync_api import sync_playwright
from shot import SITE,T
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=640,height=360)).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(400000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else (route.abort(),print('missing',u[:90]))
    t=time.time(); pg.route('**/*',r); pg.goto('http://app.test/'); pg.wait_for_function("document.body.classList.contains('ready')"); print(SITE,'ready',round(time.time()-t))
    n=0
    while time.time()-t<240:
        k=pg.evaluate("Object.keys(__app.rigs).length")
        if k!=n: print(SITE[-6:],k,'cars',round(time.time()-t)); n=k
        time.sleep(1)
    b.close()
