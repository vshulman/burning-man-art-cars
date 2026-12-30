# sw2.py: every car's Share button on a phone: width and whether it is cut off; then the note
import glob,os,mimetypes
from playwright.sync_api import sync_playwright
from shot import SITE,T
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=390,height=760),is_mobile=True,has_touch=True).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(280000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r); pg.goto('http://app.test/?still'); pg.wait_for_function("document.body.classList.contains('ready')")
    print(pg.evaluate("""async()=>{const {CARS}=await import('http://app.test/cars.js');const s=document.querySelector('#share'),n=s.querySelector('.sn'),o=[],w=n.textContent;for(const c of CARS){n.textContent=c.sn||c.n.replace(/^The /,'');o.push([n.textContent,s.offsetWidth,s.scrollWidth>s.clientWidth])}n.textContent=w;return o}"""))
    pg.evaluate("document.querySelector('#share').click()"); pg.wait_for_timeout(1500); print(pg.inner_text('#shn')); pg.screenshot(path='out/note.png',timeout=200000); b.close()
