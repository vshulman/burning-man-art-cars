# ar.py: a car arriving; its path, and pictures along the way
import time,glob,os,mimetypes,sys
from playwright.sync_api import sync_playwright
from shot import SITE,T
mode,P=sys.argv[1],sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport=dict(width=900,height=500)); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(200000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        if u.endswith('/app.js'): return route.fulfill(status=200,body=open(f).read()+"\nwindow.__inl=inl;",content_type='text/javascript')
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r); pg.goto('http://app.test/'); pg.wait_for_function("document.body.classList.contains('ready')"); pg.evaluate(f"__app.setMode('row');__app.select(4)"); time.sleep(.3)
    pg.wait_for_function("window.__inl.some(q=>q.r.c.id=='el-pulpo-mecanico')",polling=20); n=0
    for k in range(40):
        q=pg.evaluate("(()=>{const q=__inl.find(q=>q.r.c.id=='el-pulpo-mecanico');if(!q)return null;const p=q.r.root.position,v=p.clone();v.y=2;v.project(__app.cam);return[q.r.c.id,+q.t.toFixed(2),q.l,q.o,+q.T.toFixed(1),+q.x.toFixed(1),+q.z.toFixed(1),+q.h.toFixed(2),'screen',+v.x.toFixed(2),+v.y.toFixed(2),q.r.root.visible]})()")
        print(P,q)
        if not q: break
        if k%2==0 and n<8: n+=1; pg.screenshot(path=f'out/{P}{n}.png',timeout=120000)
        time.sleep(.3)
    time.sleep(1); print(P,pg.evaluate("Object.values(__app.rigs).map(r=>[r.c.id,+(r.root.position.x-r.x).toFixed(2),+(r.root.position.z-r.z).toFixed(2),+(r.root.rotation.y-r.h).toFixed(3)])")); b.close()
