# av.py W H mobile prefix hour ids: drive up to art pieces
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
    pg.route('**/*',r); pg.goto('http://app.test/?f=1'); pg.wait_for_function("document.body.classList.contains('ready')")
    print(P,'by day',pg.evaluate("!!__app.drones")); pg.evaluate("__app.set(22,0)"); pg.wait_for_function("!!__app.drones"); time.sleep(5)
    pg.evaluate(f"__app.set({sys.argv[5]},0);__app.setMode('drive');__app.quick=1")
    t=time.time(); pg.wait_for_function("__app.world.places.filter(p=>p.k=='art').length>12 && (!location.search.includes('f')||__app.life&&__app.life.folk)"); print(P,'ready',round(time.time()-t)); pg.evaluate('__app.quick=0')
    for j,c in enumerate(sys.argv[6].split(',')):
        print(P,c,pg.evaluate("(c)=>{const p=c=='?'?__app.world.places.find(p=>p.k=='art'&&!p.n):__app.world.places.find(p=>p.n&&p.n.includes(c));if(!p)return'none';const l=Math.hypot(p.x,p.z),k=(p.r||4)+13,S=__app.S,ux=-p.x/l,uz=-p.z/l;S.pos.x=p.x+ux*k;S.pos.z=p.z+uz*k;S.h=Math.atan2(uz,-ux);S.vx=S.vz=0;return p.n}",c)); time.sleep(28); pg.screenshot(path=f'out/{P}{j}.png'); print(P,pg.evaluate("[document.querySelector('#art').className,document.querySelector('#art').textContent.slice(0,60)]"))
    b.close()
