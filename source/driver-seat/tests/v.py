# v.py ids job outdir: job is a js-free python expression list, see calls
import sys,glob,os,mimetypes,json
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright
SITE='/tmp/w/site';T=os.path.expanduser('~/three/node_modules/three')
def page(p):
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport=dict(width=1000,height=700));pg.on('pageerror',lambda e:print('ERR',e));pg.set_default_timeout(120000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:]) if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r);pg.goto('http://app.test/v.html');pg.wait_for_function('window.ok');return b,pg
def work(a):
    ids,fn=a
    with sync_playwright() as p:
        b,pg=page(p)
        for i in ids: 
            try: fn(pg,i,pg.evaluate('i=>load(i)',i))
            except Exception as e: print('FAIL',i,str(e)[:300])
        b.close()
def go(ids,fn,n=4):
    with ProcessPoolExecutor(n) as ex: list(ex.map(work,[(ids[k::n],fn) for k in range(n)]))
IDS='la-contessa neverwas-haul abraxas golden-mean robot-heart el-pulpo-mecanico mayan-warrior mister-fusion walking-pod baaahs ghost valyrian-steel axolotl burnstream-lighthouse sepia-lux el-pulpo-magnifico lucy-escargo mayan-warrior-galaxyer retroman dont-panic'.split()
