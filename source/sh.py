# sh.py W H mobile prefix: shadows on, off, on again while driving: shaders built, time of that frame, pictures
import glob,os,mimetypes,sys,base64
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H,M,P=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1',sys.argv[4]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg=b.new_context(viewport=dict(width=W,height=H),has_touch=M,is_mobile=M).new_page(); pg.set_default_timeout(400000); pg.on('pageerror',lambda e:print('ERR',e.stack[:300])); pg.on('console',lambda m:print('CON',m.text[:200]) if m.type=='error' or 'INVALID' in m.text else None); pg.route('**/*',r); pg.goto('http://app.test/?still&car=the-bull')
    pg.wait_for_function("window.__app&&document.body.classList.contains('ready')&&__app.farCars&&__app.world.places.filter(p=>p.d).length>25")
    pg.evaluate("()=>{const A=__app;A.setMode('drive');A.S.pos.x=60;A.S.pos.z=80;A.S.h=.5;A.freecam=[7,2.5,8,1.2,50];A.set(16.5,0);for(let i=0;i<40;i++)A.tick(.05)}")
    def go(n):
        for w in range(3): pg.wait_for_timeout(1200); d=pg.evaluate("()=>{const A=__app,t=performance.now(),a=A.R.info.programs.length;A.tick(.02);A.R.getContext().finish();const u=performance.now()-t;for(let i=0;i<4;i++)A.tick(.02);return[document.querySelector('#c').toDataURL('image/png'),a,A.R.info.programs.length,u|0]}"); print(P,n,d[1:],flush=True)
        open(f'out/{P}_{n}.png','wb').write(base64.b64decode(d[0].split(',')[1]))
    tog=lambda:(pg.evaluate("()=>{const b=document.querySelector('[data-q=shad]');(b.matches('button')?b:b.querySelector('button')||b).click()}"),print('shad',pg.evaluate("document.querySelector('[data-q=shad]').textContent")))
    go('on'); tog(); go('off'); pg.evaluate("()=>{__app.set(22,0);for(let i=0;i<20;i++)__app.tick(.05)}"); go('nightoff'); tog(); go('nighton'); pg.evaluate("()=>{__app.set(16.5,0);for(let i=0;i<20;i++)__app.tick(.05)}"); go('dayon'); b.close()
