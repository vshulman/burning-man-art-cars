import sys,json,time,re,os,mimetypes
from playwright.sync_api import sync_playwright
SITE=os.path.expanduser('~/site'); T=os.path.expanduser('~/three/node_modules/three')
def run(steps,w=1280,h=720,mobile=False,q=''):
    t0=time.time();seen={}
    with sync_playwright() as p:
        import glob
        exe=[x for x in glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')][0]
        b=p.chromium.launch(executable_path=exe,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--enable-unsafe-webgpu','--use-webgpu-adapter=swiftshader','--enable-features=Vulkan'])
        c=b.new_context(viewport={'width':w,'height':h},has_touch=mobile,is_mobile=mobile,device_scale_factor=1); pg=c.new_page()
        pg.on('console',lambda m:seen.setdefault(m.text[:60],print('LOG',m.type,m.text[:900])) if m.text[:60] not in seen and m.type in('error','warning') and 'GPU stall' not in m.text and 'GL Driver' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:600]))
        def r(route):
            u=route.request.url.split('?')[0]
            if u.startswith('http://localhost/'): f=os.path.join(SITE,u[17:] or 'index.html')
            elif 'three@0.186.1' in u: f=T+u.split('three@0.186.1')[1]
            else: return route.abort()
            if not os.path.exists(f): print('404',u); return route.fulfill(status=404)
            route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream')
        pg.route('**/*',r); pg.goto('http://localhost/'+q)
        pg.wait_for_function("document.body.classList.contains('ready')||document.body.classList.contains('failed')",timeout=100000); print('ready %.0fs'%(time.time()-t0))
        for name,js in steps:
            x=pg.evaluate(js); 
            if x is not None: print(name,json.dumps(x))
            if name[0]!='_': pg.screenshot(path=f'/root/work/out/{name}.png',timeout=120000)
            print(name,'%.0fs'%(time.time()-t0))
        b.close()
