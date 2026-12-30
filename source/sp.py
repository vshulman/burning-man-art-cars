# sp.py W H mobile prefix: the first seconds after pressing Drive. What is drawn, how many detailed cars, where the others are; then the lineup and back
import time,glob,os,mimetypes,sys,json
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H,M,P=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1',sys.argv[4]
Q="""(async s=>{const A=__app,R=A.R,o=[],n=s*10;for(let i=0;i<n;i++){R.info.autoReset=false;R.info.reset();const t=performance.now();A.tick(.1);R.getContext().finish();o.push([performance.now()-t,R.info.render.calls,R.info.render.triangles,Object.values(A.rigs).filter(r=>r.root.visible).length]);if(i%5==0)await new Promise(r=>setTimeout(r))}R.info.autoReset=true;const m=k=>Math.round(o.reduce((a,b)=>a+b[k],0)/n),x=k=>Math.round(Math.max(...o.map(q=>q[k])));return{ms:m(0),calls:[m(1),x(1)],tris:[m(2),x(2)],detailed:[m(3),x(3)],loaded:Object.keys(A.rigs).length}})"""
POS="(()=>{const A=__app,p=A.traffic.cars.map(c=>[c.id,Math.round(c.x),Math.round(c.z),Math.round(Math.hypot(c.x-A.S.pos.x,c.z-A.S.pos.z))]);return p})()"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=W,height=H),has_touch=M,is_mobile=M).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:print('CON',m.text[:200]) if m.type=='error' else None); pg.set_default_timeout(500000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r); t0=time.time(); pg.goto('http://app.test/?still'); pg.wait_for_function("document.body.classList.contains('ready')"); t0=time.time(); print(P,'ready',round(time.time()-t0)); pg.evaluate('(()=>{for(let i=0;i<12;i++)__app.tick(.1)})()'); pg.screenshot(path=f'out/{P}_a.png')
    for k in range(16): time.sleep(15); print(P,round(time.time()-t0),'s loaded',pg.evaluate("Object.keys(__app.rigs).length"),flush=True)
    pg.evaluate("__app.setMode('drive')"); print(P,'drive first 20 s',json.dumps(pg.evaluate(Q+"(20)"))); print(P,pg.evaluate(POS)); pg.screenshot(path=f'out/{P}_b.png')
    pg.evaluate("__app.setMode('row')"); pg.evaluate('(()=>{for(let i=0;i<25;i++)__app.tick(.1)})()'); pg.screenshot(path=f'out/{P}_c.png')
    pg.evaluate("__app.setMode('drive')"); pg.evaluate("(()=>{for(let i=0;i<8;i++)__app.tick(.1)})()"); pg.screenshot(path=f'out/{P}_d.png'); print(P,'from lineup',json.dumps(pg.evaluate(Q+"(20)"))); print(P,pg.evaluate(POS)); pg.screenshot(path=f'out/{P}_e.png'); b.close()
