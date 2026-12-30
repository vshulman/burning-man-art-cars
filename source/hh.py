import glob,os,mimetypes
from playwright.sync_api import sync_playwright
from shot import SITE,T
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for n,W,H,m in(('m',390,760,True),('d',1280,720,False)):
        pg=b.new_context(viewport=dict(width=W,height=H),is_mobile=m,has_touch=m).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(200000)
        def r(route):
            u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
            route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
        pg.route('**/*',r); pg.goto('http://app.test/'); pg.wait_for_function("document.body.classList.contains('ready')"); pg.wait_for_timeout(1800); pg.screenshot(path=f'out/hh_{n}.png',timeout=120000); pg.wait_for_timeout(9000); print(n,'hint gone',pg.evaluate("!document.querySelector('#hear')")); pg.close()
    b.close()
