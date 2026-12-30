# dr.py W H mobile prefix: the drone show at night with everything else running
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
    Q="[__app.drones.i,__app.drones.group.visible,__app.world.places.filter(p=>p.k=='show').length]"
    for i,a in enumerate(['WELCOME HOME','bicycle']):
        if i: pg.evaluate("__app.setMode('drive');(()=>{const S=__app.S;S.pos.x=-60;S.pos.z=-250;S.h=1.9})()"); time.sleep(6)
        pg.evaluate("__app.drones.seek('%s',3,__app.cam?__app.cam.position:undefined)"%a); time.sleep(5); print(P,a,pg.evaluate(Q)); pg.screenshot(path=f'out/{P}{i}.png')
    pg.evaluate("__app.set(12,0)"); time.sleep(6); print(P,'day again',pg.evaluate(Q)); b.close()
