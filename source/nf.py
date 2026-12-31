# nf.py prefix: phone size, night: switch through many cars so old ones leave memory; every tick must finish and the picture must keep moving
import glob,os,mimetypes,sys
from playwright.sync_api import sync_playwright
from shot import SITE,T
P=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg=b.new_context(viewport=dict(width=390,height=760),has_touch=True,is_mobile=True).new_page(); pg.set_default_timeout(280000); pg.on('pageerror',lambda e:print('ERR',e.stack[:200])); pg.on('console',lambda m:print('CON',m.text[:200]) if m.type=='error' else None); pg.route('**/*',r); pg.goto('http://app.test/?still&time=night&car=golden-mean')
    pg.wait_for_function("window.__app&&document.body.classList.contains('ready')&&__app.life"); pg.evaluate("()=>{const A=__app;A.setMode('drive');for(let i=0;i<20;i++)A.tick(.05)}"); pg.wait_for_function("()=>{__app.quick=0;return !!__app.dino}"); 
    bad=0
    for k in [6,9,12,15,18,21,2]:
        pg.evaluate(f"__app.select({k})"); pg.wait_for_function(f"!!__app.rigs[{k}]")
        for w in range(3): pg.wait_for_timeout(1200); d=pg.evaluate("()=>{const A=__app;let bad=0,msg='';for(let i=0;i<4;i++)try{A.tick(.05)}catch(e){bad++;msg=e.stack.slice(0,120)}return[bad,msg,Object.keys(A.rigs).join(' '),A.state.sel]}"); bad+=d[0]
        print(k,d,flush=True)
    print(P,'failed ticks',bad); b.close()
