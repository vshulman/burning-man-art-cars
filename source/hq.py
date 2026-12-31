# hq.py W H mobile prefix: close-up art: loads near, looks, goes away
import sys,glob,os,mimetypes,base64
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H=int(sys.argv[1]),int(sys.argv[2]);mob=sys.argv[3]=='mobile';pre=sys.argv[4];E=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=W,height=H),is_mobile=mob,has_touch=mob).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:(E.append(1) if 'INVALID' in m.text else print('CON',m.text[:200])) if m.type=='error' and 'ERR_FAILED' not in m.text or 'INVALID' in m.text else None); pg.set_default_timeout(400000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    def snap(f): open(f'out/{pre}_{f}.png','wb').write(base64.b64decode(pg.evaluate("()=>{__app.tick(.0001);return document.querySelector('#c').toDataURL('image/png')}").split(',')[1]))
    pg.route('**/*',r); pg.goto('http://app.test/?still'); pg.wait_for_function("document.body.classList.contains('ready')"); pg.wait_for_function("__app.farCars&&__app.world.places.filter(p=>p.k=='art').length>5")
    pg.evaluate("__app.setMode('drive')"); art='(__app.art||__app.world.art)'
    for id,nm in [(q,'') for q in (sys.argv[5].split(',') if len(sys.argv)>5 else ['big-rig-jig','looners-balloon'])]:
        print(pre,id,pg.evaluate("id=>{const A=__app,P=A.art.list.find(p=>p.id==id),g=P.G.position,r=P.rad+7;window.PP=P;A.S.pos.x=g.x+r;A.S.pos.z=g.z+r*.5;A.S.v=0;A.set(17.5,0);A.freecam=null;return[g.x,g.z,P.rad]}",id))
        pg.wait_for_function("()=>{__app.tick(.05);return PP.hOn}",polling=200)
        pg.evaluate("()=>{const A=__app,g=PP.G.position,S=A.S.pos;A.freecam=[11,2.4,-2,4.5,75];}")
        for n,h in(('day',16.5),('night',22)):
            pg.evaluate("h=>{const A=__app;A.set(h,0);for(let i=0;i<25;i++)A.tick(.06)}",h); snap(id+'_'+n)
    pg.evaluate("()=>{const A=__app;A.freecam=null;A.S.pos.x=-PP.G.position.x;A.S.pos.z=-PP.G.position.z;for(let i=0;i<20;i++)A.tick(.06)}"); print(pre,'far: on',pg.evaluate("[PP.hOn,!!A_.hq]".replace('A_','__app.art')),'gl',len(E)); b.close()
