# dk.py W H mobile prefix: walks the interface and takes pictures
import sys,time,glob,os,mimetypes
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H,M,P=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1',sys.argv[4]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport=dict(width=W,height=H),has_touch=M,is_mobile=M,device_scale_factor=1); pg=c.new_page(); pg.on('pageerror',lambda e:print(P,'ERR',str(e)[:300]))
    pg.on('console',lambda m:print(P,'CON',m.text[:200]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)
    def r(route):
        u=route.request.url.split('?')[0]
        f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        if not f or not os.path.exists(f): return route.abort()
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream')
    pg.route('**/*',r); pg.goto('http://app.test/'); pg.wait_for_function("document.body.classList.contains('ready')",timeout=100000); time.sleep(3)
    s=lambda n:(pg.screenshot(path=f'out/{P}{n}.png',timeout=120000),print(P,n,pg.evaluate("[__app.state.mode,__app.state.sel,Object.keys(__app.rigs).length,[...document.querySelectorAll('#rail button')].map(b=>b.className||'ok').join(' '),(()=>{const o=[];for(const e of document.querySelectorAll('button')){const q=e.getBoundingClientRect(),v=getComputedStyle(e);if(q.width&&v.visibility!='hidden'&&e.checkVisibility({opacityProperty:true})&&(q.left<-1||q.right>innerWidth+1||q.bottom>innerHeight+1||q.height<38))o.push(e.id+'|'+e.textContent.slice(0,12)+'|'+Math.round(q.width)+'x'+Math.round(q.height))}return o})()]")))
    C=lambda q:pg.click(q,timeout=30000,force=True)
    s(1); C('#lnb'); time.sleep(4); s(2); C('#car5'); time.sleep(5); C('#car4')
    pg.wait_for_function('__app.rigs[4]',timeout=200000); C('#lnb'); time.sleep(4); print(P,'lineup off',pg.evaluate('__app.state.mode'))
    C('#go'); time.sleep(4); s(3)
    if not pg.is_visible('#rail'): C('#swn'); time.sleep(2); s(4)
    C('#car3'); pg.wait_for_function('__app.state.sel==3',timeout=200000); time.sleep(4); s(5)
    C('#exit'); time.sleep(3); C('#crb'); time.sleep(1); s(6); C('#cx'); C('#perfb'); time.sleep(1); s(7); print(P,'done'); b.close()
