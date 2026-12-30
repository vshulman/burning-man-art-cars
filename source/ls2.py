# ls2.py: does everything arrive after the start? drawing paused so the queue runs fast. W H mobile prefix
import sys,glob,os,mimetypes,time
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H=int(sys.argv[1]),int(sys.argv[2]);mob=sys.argv[3]=='mobile';pre=sys.argv[4];E=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=W,height=H),is_mobile=mob,has_touch=mob).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:(E.append(m.text) if 'INVALID' in m.text else print('CON',m.text[:200]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)); pg.set_default_timeout(280000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        if 'golden-mean.json' in u: pg.wait_for_timeout(1) if False else time.sleep(6)
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r); pg.goto('http://app.test/?still',wait_until='commit')
    try: pg.wait_for_function("document.querySelector('#pct')&&parseInt(document.querySelector('#pct').textContent)>8",timeout=60000); pg.screenshot(path=f'out/{pre}_1load.png',timeout=60000); print(pg.evaluate("[document.querySelector('#pct').textContent,document.querySelector('#msg').textContent]"))
    except Exception as e: print('no loading picture',str(e)[:80])
    pg.wait_for_function("document.body.classList.contains('ready')"); t0=time.time()
    for n,q in [('light cars','!!__app.farCars'),('people','!!(__app.life||window.__life)'),('8 cars','Object.keys(__app.rigs).length>4')]:
        try: pg.wait_for_function(q,timeout=150000); print(n,round(time.time()-t0))
        except Exception as e: print(n,'NOT after',round(time.time()-t0),pg.evaluate("[Object.keys(__app.rigs).length,Object.keys(__app).join()]"))
    pg.evaluate("()=>{__app.setMode('drive');for(let i=0;i<25;i++)__app.tick(.08)}"); pg.screenshot(path=f'out/{pre}_5drive.png',timeout=120000)
    pg.evaluate("()=>{__app.set(21.8,0);__app.keys&&0;window.dispatchEvent(new KeyboardEvent('keydown',{code:'Space'}));for(let i=0;i<14;i++)__app.tick(.07)}"); pg.screenshot(path=f'out/{pre}_6fire.png',timeout=120000); print('gl',len(E)); b.close()
