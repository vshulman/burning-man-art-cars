# lost.py W H mobile prefix: takes the 3D picture away during the art tour; the page must come back at the same car, place, time, tour on
import glob,os,mimetypes,sys
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H,M,P=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1',sys.argv[4]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg=b.new_context(viewport=dict(width=W,height=H),has_touch=M,is_mobile=M).new_page(); pg.set_default_timeout(280000); pg.on('pageerror',lambda e:print('ERR',e.stack[:300])); pg.on('console',lambda m:print('CON',m.text[:200]) if m.type=='error' else None); pg.route('**/*',r); pg.goto('http://app.test/?still&car=walter-the-bus&time=night')
    rd=lambda:pg.wait_for_function("window.__app&&document.body.classList.contains('ready')")
    st=lambda n:print(n,pg.evaluate("[__app.state.sel,__app.state.mode,__app.state.t,__app.tour.on,__app.tour.stop&&__app.tour.stop.n,__app.tour.on?__app.tour.seen():0,[__app.S.pos.x|0,__app.S.pos.z|0],location.search]"),flush=True)
    t=lambda n,d=.1:pg.evaluate(f"()=>{{__app.quick=1;for(let i=0;i<{n};i++)__app.tick(i<{n}-1?{d}:{d},__app.quick=i<{n}-1?1:0)}}")
    lose=lambda:pg.evaluate("window.OLD=1;[...document.querySelectorAll('canvas')].map(c=>c.getContext('webgl2')).filter(g=>g&&!g.isContextLost()).sort((a,b)=>b.canvas.width-a.canvas.width)[0].getExtension('WEBGL_lose_context').loseContext()")
    rd(); pg.wait_for_function("__app.world.places.filter(p=>p.d).length>25"); pg.evaluate("document.querySelector('#trb').click()"); t(400); st('before')
    for k in range(4):
        lose()
        try: pg.wait_for_function("!window.OLD",timeout=15000)
        except Exception: print('round',k,'no reload'); break
        rd(); pg.wait_for_timeout(1500); st(f'back{k}')
        if k==0: t(30); st('later'); pg.screenshot(path=f'out/{P}_back.png')
    b.close()
