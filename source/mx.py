# mx.py: Max on and off again, three pictures. W H mobile prefix query
import sys,glob,os,mimetypes
from playwright.sync_api import sync_playwright
from shot import SITE,T
E=[]
W,H=int(sys.argv[1]),int(sys.argv[2]);mob=sys.argv[3]=='mobile';pre=sys.argv[4];q=sys.argv[5]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=W,height=H),is_mobile=mob,has_touch=mob).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:(E.append(m.text) if 'INVALID' in m.text else None)); pg.set_default_timeout(400000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r); pg.goto('http://app.test/'+q); pg.wait_for_function("document.body.classList.contains('ready')"); pg.wait_for_timeout(45000)
    for n in ['a_auto','b_max','c_auto']:
        if n!='a_auto': pg.evaluate("document.querySelector('#max').click()"); pg.wait_for_timeout(25000)
        print(n,'gl errors so far',len(E),pg.evaluate("[document.querySelector('#max').getAttribute('aria-pressed'),__app.key?.shadow?.mapSize?.x,Object.keys(__app.rigs).length]")); pg.screenshot(path=f'out/{pre}_{n}.png',timeout=120000)
    b.close()
