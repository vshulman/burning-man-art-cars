# dn.py W H mobile prefix: Doloresaurus at night, gone by day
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
    pg.route('**/*',r); pg.goto('http://app.test/?still'); pg.wait_for_function("document.body.classList.contains('ready')"); pg.wait_for_function("__app.farCars&&__app.world.places.filter(p=>p.k=='art').length>5")
    pg.evaluate("__app.setMode('drive');__app.set(22,0)"); pg.wait_for_function("()=>{__app.tick(.08);return __app.dino&&__app.dino.mesh.visible}",polling=300); print(pre,'out')
    pg.evaluate("()=>{const A=__app,S=A.S,d=A.dino.pos;S.pos.x=d.x-9;S.pos.z=d.z+5;S.h=Math.atan2(5,9);S.v=0;A.freecam=[-7,2.6,-4,1.4,55];for(let i=0;i<40;i++)A.tick(.08)}"); snap('a'); pg.evaluate("for(let i=0;i<30;i++)__app.tick(.08)"); snap('b')
    print(pre,pg.evaluate("()=>{const A=__app;return[A.dino.state||A.dino.mode,Math.hypot(A.dino.pos.x-A.S.pos.x,A.dino.pos.z-A.S.pos.z),A.world.places.filter(p=>p.k=='dino').length]}"))
    pg.evaluate("()=>{const A=__app;A.set(13,0);A.S.pos.x+=120;for(let i=0;i<40;i++)A.tick(.1)}"); print(pre,'by day visible',pg.evaluate("__app.dino.mesh.visible"),'gl',len(E)); b.close()
