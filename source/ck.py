# ck.py W H mobile prefix: plain start, lineup, night, rain, a scene link, settings links
import glob,os,mimetypes,sys
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H,M,P=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1',sys.argv[4]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else (route.abort(),print('missing',u[:90]))
    def page(q):
        pg=b.new_context(viewport=dict(width=W,height=H),has_touch=M,is_mobile=M).new_page(); pg.set_default_timeout(500000); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:print('CON',m.text[:300]) if m.type=='error' else None); pg.route('**/*',r); pg.goto('http://app.test/?still'+q); pg.wait_for_function("document.body.classList.contains('ready')"); return pg
    t=lambda n,d=.1:pg.evaluate(f"()=>{{for(let i=0;i<{n};i++)__app.tick({d})}}")
    pg=page('&car=robot-heart&place=temple&time=night&weather=dust&drive'); t(30); pg.screenshot(path=f'out/{P}_link.png'); print(pg.evaluate("[__app.state.mode,__app.state.sel,__app.S.pos.x,__app.S.pos.z,__app.traffic.cars.length]")); pg.context.close()
    pg=page(''); pg.wait_for_function("__app.farCars"); pg.wait_for_timeout(100000); pg.evaluate("__app.setMode('row')"); t(30); pg.screenshot(path=f'out/{P}_row.png')
    pg.evaluate("__app.setMode('drive')"); t(30); pg.evaluate("()=>{__app.state.t=21.8}"); pg.evaluate("document.querySelector('[data-t=night]').click()"); t(60); pg.screenshot(path=f'out/{P}_night.png')
    pg.evaluate("document.querySelector('[data-t=sunset]').click()"); pg.evaluate("document.querySelectorAll('#air button, .air button').forEach((b,i,a)=>i==a.length-1&&b.click())"); t(120); pg.screenshot(path=f'out/{P}_rain.png'); print('wet',pg.evaluate("__app.mud&&__app.mud.wet"))
    pg.evaluate("document.querySelector('#perfb').click()"); pg.evaluate("document.querySelector('#adv').open=true"); t(3); pg.wait_for_timeout(400); pg.screenshot(path=f'out/{P}_set.png'); pg.evaluate("document.querySelector('#perfb').click();document.querySelector('#crb').click()"); pg.evaluate("document.querySelector('#cred').scrollTop=9999"); pg.wait_for_timeout(400); pg.screenshot(path=f'out/{P}_cred.png'); b.close()
