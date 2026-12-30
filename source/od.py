# od.py: another car drives past; dust behind it. W H mobile prefix
import sys,glob,os,mimetypes
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H=int(sys.argv[1]),int(sys.argv[2]);mob=sys.argv[3]=='mobile';pre=sys.argv[4];E=[]
with sync_playwright() as p:
    import base64
    def snap(f): open(f,'wb').write(base64.b64decode(pg.evaluate("()=>{__app.tick(.0001);return document.querySelector('#c').toDataURL('image/png')}").split(',')[1]))
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=W,height=H),is_mobile=mob,has_touch=mob).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:(E.append(m.text) if 'INVALID' in m.text else print('CON',m.text[:300]) if m.type=='error' and 'ERR_FAILED' not in m.text else None)); pg.set_default_timeout(280000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r); pg.goto('http://app.test/?still'); pg.wait_for_function("document.body.classList.contains('ready')"); pg.wait_for_function("Object.keys(__app.rigs).length>1")
    print(pg.evaluate("""()=>{const A=__app,S=A.S;A.setMode('drive');for(let i=0;i<70;i++)A.tick(.1);const f=new A.THREE.Vector3();A.cam.getWorldDirection(f);const l=Math.hypot(f.x,f.z),cx=A.cam.position.x,cz=A.cam.position.z,ux=f.x/l,uz=f.z/l,sx=-uz,sz=ux;const k=Object.keys(A.rigs).map(Number).find(i=>i!=A.state.sel),r=A.rigs[k];window.__k=k;
      window.__run=(n)=>{for(let i=0;i<n;i++){const t=window.__t=(window.__t||0)+.06;const d=24,q=-16+t*4.2;const T=A.traffic.cars.find(c=>c.i==k);T.x=r.x=cx+ux*d+sx*q;T.z=r.z=cz+uz*d+sz*q;T.h=r.h=Math.atan2(-sz,sx);A.tick(.06)}};__run(65);return[k,Object.keys(A.rigs).length]}""")); snap(f'out/{pre}_1.png')
    pg.evaluate("__run(50)"); snap(f'out/{pre}_2.png'); pg.evaluate("__app.set(21.8,0);__run(12)"); snap(f'out/{pre}_3.png'); print('gl',len(E)); b.close()
