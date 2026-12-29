import sys,os,glob,time,mimetypes
from playwright.sync_api import sync_playwright
import shot
from shot import SITE,T
w,h,mob,car,pre=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1',sys.argv[4],sys.argv[5]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport=dict(width=w,height=h),is_mobile=mob,has_touch=mob); pg.on('pageerror',lambda e:print('ERR',str(e)[:400])); pg.on('console',lambda m:print('CON',m.text[:300]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)
    def r(route):
        u=route.request.url.split('?')[0]
        if u.startswith('http://app.test/'): f=os.path.join(SITE,u[16:] or 'index.html')
        elif 'three@0.186.1' in u: f=T+u.split('three@0.186.1')[1]
        else: return route.abort()
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream')
    pg.route('**/*',r); pg.goto('http://app.test/?still#'+car); pg.wait_for_function("document.body.classList.contains('ready')",timeout=60000); t0=time.time()
    J=pg.evaluate
    st=lambda n:print(n,'%.0fs'%(time.time()-t0),J("[__app.state.mode,__app.state.sel,__app.S.pos.x.toFixed(1),__app.S.pos.z.toFixed(1),__app.S.h.toFixed(2),document.querySelector('#swn').textContent,document.querySelector('#fpsx').textContent,Object.keys(__app.rigs).length]"),flush=True)
    tick=lambda n=6:J("n=>{for(let i=0;i<n;i++)__app.tick(.04)}",n)
    sh=lambda n:(pg.screenshot(path=os.path.expanduser(f'~/work/out/{pre}{n}.png'),timeout=90000))
    J("__app.set(20.2)");J("document.querySelector('#row .on .alt').click()");tick();st('look');sh(0)
    J("document.querySelector('#go').click()");tick(5);J("__app.S.pos.x+=9;__app.S.pos.z+=6;__app.S.h+=.5");tick(2);st('drive');sh(1)
    for k in range(2):
        s=J("__app.state.sel");J("document.querySelector('#swx').click()")
        pg.wait_for_function("s=>__app.state.sel!=s",arg=s,timeout=90000);tick(5);st('next%d'%k)
    sh(2)
    print('dust',J("(()=>{const d=document.querySelector('#dst');d.click();const a=d.getAttribute('aria-pressed');d.click();return [a,d.getAttribute('aria-pressed'),d.textContent]})()"))
    J("document.querySelector('#exit').click()");tick(3);st('exit');pg.keyboard.press('[');time.sleep(3);tick(3);st('prev key');b.close()
