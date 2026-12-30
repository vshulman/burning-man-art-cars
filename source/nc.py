# nc.py W H mobile prefix ids hour: look at a car, drive it, press its button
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
    import json
    pg.wait_for_function("Object.keys(__app.rigs).length>=1"); L=pg.evaluate("import('/cars.js').then(m=>m.CARS.map(c=>c.id))")
    for c in sys.argv[5].split(','):
        k=L.index(c); pg.evaluate(f"__app.setMode('show');__app.select({k})"); pg.wait_for_function(f"!!__app.rigs[{k}]"); time.sleep(8); pg.evaluate(f"__app.set({sys.argv[6]},0)"); time.sleep(5); pg.screenshot(path=f'out/{P}{c[:4]}0.png'); pg.evaluate("__app.setMode('drive')")
        pg.evaluate(f"__app.set({sys.argv[6]},0)"); pg.keyboard.down('ArrowUp'); time.sleep(20); pg.screenshot(path=f'out/{P}{c[:4]}1.png'); print(c,pg.evaluate("[__app.state.sel,__app.S.v]")); pg.keyboard.up('ArrowUp'); pg.keyboard.down(' '); time.sleep(10); pg.screenshot(path=f'out/{P}{c[:4]}2.png'); pg.keyboard.up(' ')
    b.close()
