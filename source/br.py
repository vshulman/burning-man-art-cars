# br.py: the picture behind iPhone Safari's bars: ?bars=160 must frame like ?bars=0
import sys,glob,os,mimetypes
from playwright.sync_api import sync_playwright
from shot import SITE,T
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for q in ('160','0'):
        pg=b.new_context(viewport=dict(width=402,height=714),is_mobile=True,has_touch=True).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(280000)
        def r(route):
            u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
            route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
        pg.route('**/*',r); pg.goto('http://app.test/?still&bars='+q); pg.wait_for_function("document.body.classList.contains('ready')"); pg.wait_for_timeout(8000)
        pg.evaluate("for(let i=0;i<8;i++)__app.tick(.05)"); print(q,pg.evaluate("[scrollY,innerHeight,document.querySelector('#c').getBoundingClientRect().top,document.querySelector('#c').getBoundingClientRect().height]"))
        pg.evaluate("__app.tick(.001)"); pg.wait_for_timeout(300)
        pg.evaluate("()=>{const l=()=>{__app.tick(.0001);requestAnimationFrame(l)};l()}"); pg.screenshot(path=f'out/br_{q}.png',timeout=250000); pg.close()
    b.close()
