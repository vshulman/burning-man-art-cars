# renders a firing sequence: drv.py outprefix car t view(x,y,z,ty,fov) orbitdeg nframes dt js
import sys,json,time,os,glob,mimetypes
from playwright.sync_api import sync_playwright
GPU=os.path.exists('/w/GPU')
OUT='/w/out' if GPU else '/root/work/out'
def run(site,car,steps,w=960,h=540,q='',scale=1):
    T='/w/three/node_modules/three' if GPU else os.path.expanduser('~/three/node_modules/three')
    with sync_playwright() as p:
        os.environ.setdefault('DISPLAY',':9');b=p.chromium.launch(**(dict(headless=False) if GPU else dict(executable_path='/opt/pw-browsers/chromium')),args=['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=vulkan','--enable-features=Vulkan','--ignore-gpu-blocklist'] if GPU else ['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=b.new_context(viewport={'width':w,'height':h},device_scale_factor=scale).new_page()
        seen=set()
        def log(m):
            if m.type in('error','warning') and 'GPU stall' not in m.text and 'GL Driver' not in m.text and m.text[:60] not in seen: seen.add(m.text[:60]);print('LOG',m.text[:1500])
        pg.on('console',log);pg.on('pageerror',lambda e:print('ERR',str(e)[:800]))
        def r(route):
            u=route.request.url.split('?')[0]
            if u.startswith('http://app.test/'): f=os.path.join(site,u[16:] or 'index.html')
            elif 'three@0.186.1' in u: f=T+u.split('three@0.186.1')[1]
            else: return route.abort()
            if not os.path.exists(f): print('404',u);return route.fulfill(status=404)
            route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream')
        pg.route('**/*',r);print('go',flush=True);pg.goto('http://app.test/?still'+q);print('gone',flush=True);t0=time.time()
        pg.wait_for_function("document.body.classList.contains('ready')||document.body.classList.contains('failed')",timeout=300000);print('ready %.0f'%(time.time()-t0),flush=True)
        for name,js in steps(pg):
            x=pg.evaluate(js)
            if x is not None:print(name,json.dumps(x)[:600],flush=True)
            if name and name[0]!='_':pg.screenshot(path=f'{OUT}/{name}.png',timeout=200000)
        b.close()
