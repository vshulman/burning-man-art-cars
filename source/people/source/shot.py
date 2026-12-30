import sys,json,os,mimetypes,time,glob
from playwright.sync_api import sync_playwright
SITE='/root/w/site';T='/root/three/node_modules/three'
def run(steps,w=1280,h=720,q='?still',mobile=False,site=None):
    SITE=site or globals()['SITE']
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.isfile('/opt/pw-browsers/chromium') else glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=b.new_context(viewport={'width':w,'height':h},has_touch=mobile,is_mobile=mobile);pg=c.new_page();n={}
        def log(m):
            k=m.text[:60]
            if m.type in('error','warning') and 'GPU stall' not in m.text and k not in n: n[k]=1;print('LOG',m.text[:1500])
        pg.on('console',log);pg.on('pageerror',lambda e:print('ERR',str(e)[:800]))
        def r(route):
            u=route.request.url.split('?')[0]
            f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
            if not f: return route.abort()
            if not os.path.exists(f): return route.fulfill(status=404)
            route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream')
        pg.route('**/*',r);t0=time.time();pg.goto('http://app.test/'+q)
        pg.wait_for_function("document.body.classList.contains('ready')||document.body.classList.contains('failed')",timeout=240000)
        pg.wait_for_function("__app.life&&(__app.life.folk||/[?&]old/.test(location.search))",timeout=240000);print('ready',round(time.time()-t0))
        pg.evaluate("document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}body>*:not(canvas){visibility:hidden!important}body *{visibility:hidden!important;opacity:0!important}#c{visibility:visible!important;opacity:1!important}</style>')")
        for name,js in steps:
            x=pg.evaluate(js)
            if x is not None: print(name,json.dumps(x))
            if name[0]!='_': pg.screenshot(path=f'/root/work/out/{name}.png',timeout=240000)
            print(name,round(time.time()-t0))
        b.close()
