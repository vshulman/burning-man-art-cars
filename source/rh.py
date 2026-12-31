# rh.py W H mobile prefix: Rhino Redemption: show, night, fire, driving, seat
import sys,glob,os,mimetypes,base64
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H=int(sys.argv[1]),int(sys.argv[2]);mob=sys.argv[3]=='mobile';pre=sys.argv[4];E=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=W,height=H),is_mobile=mob,has_touch=mob).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:(E.append(1) if 'INVALID' in m.text else print('CON',m.text[:200])) if m.type=='error' and 'ERR_FAILED' not in m.text or 'INVALID' in m.text else None); pg.set_default_timeout(400000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    def snap(f): open(f'out/{pre}_{f}.png','wb').write(base64.b64decode(pg.evaluate("()=>{__app.tick(.0001);return document.querySelector('#c').toDataURL('image/png')}").split(',')[1]))
    pg.route('**/*',r); pg.goto('http://app.test/?still&car='+(sys.argv[5] if len(sys.argv)>5 else 'rhino-redemption')+''); pg.wait_for_function("document.body.classList.contains('ready')"); pg.wait_for_function("__app.farCars&&__app.world.places.filter(p=>p.k=='art').length>5")
    print(pre,pg.evaluate("[__app.state.sel,__app.CARS?__app.CARS.length:0,document.title]"))
    tk="()=>{for(let i=0;i<20;i++)__app.tick(.06)}"
    pg.evaluate(tk); pg.wait_for_timeout(4000); [pg.evaluate(tk) for _ in range(5)]; snap('show'); pg.evaluate("__app.set(22,0)"); pg.evaluate(tk); snap('night')
    pg.evaluate("__app.setMode('drive');__app.set(17.5,0)"); pg.evaluate(tk)
    pg.keyboard.down('ArrowUp'); pg.keyboard.down('Space'); pg.evaluate("()=>{for(let i=0;i<40;i++)__app.tick(.05)}"); snap('drive'); pg.keyboard.up('Space'); pg.keyboard.up('ArrowUp'); print(pre,'gl',len(E)); b.close()
