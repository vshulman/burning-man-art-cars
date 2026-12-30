# cmp.py W H mobile prefix hour ids: the Esplanade camps from the road, with everything else running
import time,glob,os,mimetypes,sys
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H,M,P=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1',sys.argv[4]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=W,height=H),has_touch=M,is_mobile=M).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:m.type=='error' and print('CON',m.text[:300])); pg.set_default_timeout(500000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r); pg.goto('http://app.test/'); pg.wait_for_function("document.body.classList.contains('ready')")
    t0=time.time(); pg.evaluate(f"__app.set({sys.argv[5]},0);__app.setMode('drive');__app.quick=1")
    while time.time()-t0<400 and not pg.evaluate("!!(__app.camps&&__app.camps.done)"): time.sleep(3)
    print(P,'camps loaded',pg.evaluate("[__app.camps.done,__app.camps.list.length,__app.world.places.filter(p=>p.k=='camp').map(p=>p.n).join()]"),round(time.time()-t0))
    pg.evaluate('__app.quick=0')
    for j,c in enumerate(sys.argv[6].split(',')):
        pg.evaluate("([c,m])=>{const e=__app.camps.list.find(e=>e.c.id==c),l=Math.hypot(e.p.x,e.p.z),k=(l-(m?36:26))/l,S=__app.S;S.pos.x=e.p.x*k;S.pos.z=e.p.z*k;S.h=Math.atan2(-e.p.z,e.p.x)+(m?.35:Math.PI+.4);S.vx=S.vz=0}",[c,M]); time.sleep(16); pg.screenshot(path=f'out/{P}{j}.png'); print(P,c,pg.evaluate("__app.camps.list.filter(e=>e.near).map(e=>e.c.id).join()"))
    (pg.tap if M else pg.click)('#map',force=True); time.sleep(5); pg.screenshot(path=f'out/{P}m.png'); b.close()
