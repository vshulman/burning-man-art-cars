# ic.py: a parked car around the camera is left out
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
    print(P,'by day',pg.evaluate("!!__app.drones")); pg.evaluate("__app.set(22,0)"); pg.wait_for_function("!!__app.drones"); time.sleep(5)
    pg.evaluate("__app.set(18.6,0);__app.setMode('drive')")
    t=time.time()
    while time.time()-t<300 and not pg.evaluate("Object.keys(__app.rigs).length>1"): time.sleep(3)
    time.sleep(8)
    for on in (1,0):
        print(P,pg.evaluate("(on)=>{const k=Object.keys(__app.rigs).find(k=>__app.rigs[k]!=__app.rigs[__app.state.sel]),r=__app.rigs[k],c=__app.cam.position;const a=__app.traffic.A[k];if(a){a.q=[];a.wait=99}r.x=c.x+(on?0:14);r.z=c.z+(on?0:14);return[r.c.id,r.root.visible]}",on)); time.sleep(5); print(P,pg.evaluate("Object.values(__app.rigs).map(r=>[r.c.id,r.root.visible,Math.round(Math.hypot(r.x-__app.cam.position.x,r.z-__app.cam.position.z))])")); pg.screenshot(path=f'out/{P}{on}.png')
    b.close()
