# rec.py name W H query setup.js frames fps every : steps the real page by hand, saves the picture itself (no buttons)
import sys,json,os,mimetypes,time,base64
from playwright.sync_api import sync_playwright
P,W,H,Q,SET,A0,A1,FPS=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],open(sys.argv[5]).read(),int(sys.argv[6]),int(sys.argv[7]),float(sys.argv[8]);EV=int(sys.argv[9]) if len(sys.argv)>9 else 1
SITE='/root/w/site';T='/root/w/three/package';t0=time.time();os.makedirs(f'out/{P}',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=W,height=H)).new_page();pg.set_default_timeout(300000);pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:m.type=='error' and 'ERR_FAILED' not in m.text and print('CON',m.text[:600],flush=True))
    def r(route):
        u=route.request.url.split('?')[0];f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        if not(f and os.path.exists(f)):return route.abort()
        d=open(f,'rb').read()
        if f.endswith('/app.js'):
            assert d.count(b'if(fc){')==1;d=d.replace(b'if(fc){',b'if(window.dcam){cam.clearViewOffset();window.dcam(cam);cam.updateProjectionMatrix();cam.updateMatrixWorld();return}else if(fc){')
        route.fulfill(status=200,body=d,content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream')
    # nothing random between runs, so parts of one clip fit together
    pg.add_init_script("let s=7;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647}")
    pg.route('**/*',r);pg.goto('http://app.test/'+Q);pg.wait_for_function("document.body.classList.contains('ready')");print(P,'ready %.0f'%(time.time()-t0),flush=True)
    pg.evaluate("__app.set(22,0);__app.setMode('drive');__app.quick=1;0");pg.wait_for_function("__app.life");pg.evaluate("__app.quick=0;0");print(P,'life %.0f'%(time.time()-t0),flush=True)
    try:pg.wait_for_function("__app.life&&__app.dino&&__app.dino.mesh.visible",timeout=90000)
    except Exception as e:print('no dino',str(e)[:100])
    pg.wait_for_timeout(int(os.environ.get('SETTLE','3000')));pg.evaluate("window.requestAnimationFrame=()=>0;__app.quick=0;0");print(P,'dino %.0f'%(time.time()-t0),flush=True)
    pg.evaluate(SET);n=0
    while n<=A1:
        # run up to the first wanted frame without drawing
        r_=pg.evaluate("""([n,a,ev,dt])=>{const A=__app;let k=n;const cr=A.comp.render;A.comp.render=()=>{};while(k<a||k%ev)window.step&&step(k),A.tick(dt),k++;A.comp.render=cr;window.step&&step(k);A.tick(dt);const u=A.R.domElement.toDataURL('image/jpeg',.93),d=A.dino;return[k+1,u,[k,d.st,+d.v.toFixed(2),+d.dist.toFixed(1),d.pos.x.toFixed(1),d.pos.z.toFixed(1)].join(' ')]}""",[n,A0,EV,1/FPS])
        n=r_[0]
        if n-1>A1:break
        open(f'out/{P}/{n-1:05d}.jpg','wb').write(base64.b64decode(r_[1].split(',')[1]))
        if EV>1 or (n-1)%24==0:print(P,r_[2],'%.0f'%(time.time()-t0),flush=True)
    b.close()
