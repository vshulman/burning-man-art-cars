# sh.py: Share link round trip and a scene picture. W H mobile prefix query
import sys,glob,os,mimetypes
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H=int(sys.argv[1]),int(sys.argv[2]);mob=sys.argv[3]=='mobile';pre=sys.argv[4];q=sys.argv[5]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    cx=b.new_context(viewport=dict(width=W,height=H),is_mobile=mob,has_touch=mob)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    cx.route('**/*',r); J="[__app.state.sel,__app.state.mode,+__app.S.pos.x.toFixed(1),+__app.S.pos.z.toFixed(1),+__app.S.h.toFixed(2),+(__app.state.to??__app.state.t).toFixed(2)]"
    def op(q):
        pg=cx.new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(280000); pg.goto('http://app.test/'+q); pg.wait_for_function("document.body.classList.contains('ready')"); pg.wait_for_timeout(9000); return pg
    pg=op(q); print('open',pg.evaluate(J)); pg.screenshot(path=f'out/{pre}_a.png',timeout=120000)
    if 'noswitch' not in sys.argv:
        s=pg.evaluate("__app.state.sel"); pg.evaluate("document.querySelector('#swx').click()"); pg.wait_for_function("s=>__app.state.sel!=s",arg=s); pg.wait_for_timeout(9000)
    pg.evaluate("document.querySelector('#share').click()"); pg.wait_for_timeout(800); u=pg.evaluate("document.querySelector('#shl').value"); print('share',u,pg.evaluate("document.querySelector('#share').textContent")); a=pg.evaluate(J); pg.screenshot(path=f'out/{pre}_b.png',timeout=120000); pg.close()
    pg=op(u[u.index('?'):]); print('was',a,'opened',pg.evaluate(J)); pg.screenshot(path=f'out/{pre}_c.png',timeout=120000); b.close()
