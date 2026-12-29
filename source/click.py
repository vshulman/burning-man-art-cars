import time,sys
from playwright.sync_api import sync_playwright
import shot,glob,os,mimetypes
from shot import SITE,T
w,h,car=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport=dict(width=w,height=h)); pg.on('pageerror',lambda e:print('ERR',str(e)[:400])); pg.on('console',lambda m:print('CON',m.text[:300]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)
    def r(route):
        u=route.request.url.split('?')[0]
        if u.startswith('http://app.test/'): f=os.path.join(SITE,u[16:] or 'index.html')
        elif 'three@0.186.1' in u: f=T+u.split('three@0.186.1')[1]
        else: return route.abort()
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream')
    pg.route('**/*',r); pg.goto('http://app.test/#'+car); pg.wait_for_function("document.body.classList.contains('ready')",timeout=60000); t0=time.time()
    st=lambda n:print(n,'%.0fs'%(time.time()-t0),pg.evaluate('[__app.state.mode,__app.state.sel,__app.state.view,!!__app.state.las,__app.S.v.toFixed(1),Object.keys(__app.rigs).length,document.querySelector("#fpsx").textContent,__app.rigs[__app.state.sel]?.dig]'))
    C=lambda s:pg.click(s,timeout=20000,force=True)
    st('start'); C('#row article.on .alt'); st('look'); C('#info .las') if pg.is_visible('#info .las') else print('no laser button'); st('laser'); C('#go'); st('drive'); pg.keyboard.down('ArrowUp'); time.sleep(4); pg.keyboard.up('ArrowUp'); pg.keyboard.press('c'); pg.keyboard.press('m'); st('drove'); pg.keyboard.press('Escape'); st('esc'); C('#back') if pg.is_visible('#back') else None; st('back'); pg.keyboard.press('ArrowRight'); time.sleep(5); st('right'); b.close()
