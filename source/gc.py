# gc.py W H mobile prefix: driving the Ghost. RetroMan is away at first, comes from behind after 5 s of driving
import sys,glob,os,mimetypes,json,base64
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H=int(sys.argv[1]),int(sys.argv[2]);mob=sys.argv[3]=='mobile';pre=sys.argv[4]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=W,height=H),is_mobile=mob,has_touch=mob).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(500000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    def snap(f): open(f'out/{pre}_{f}.png','wb').write(base64.b64decode(pg.evaluate("()=>{__app.tick(.0001);return document.querySelector('#c').toDataURL('image/png')}").split(',')[1]))
    pg.route('**/*',r); pg.goto('http://app.test/?still'); pg.wait_for_function("document.body.classList.contains('ready')"); pg.wait_for_function("__app.farCars&&__app.world.places.filter(p=>p.k=='art').length>5")
    I=pg.evaluate("async()=>{const C=(await import('/cars.js')).CARS;return[C.findIndex(c=>c.id=='ghost'),C.findIndex(c=>c.id=='retroman')]}")
    def pick(i): pg.evaluate("i=>{__app.setMode('show');__app.select(i)}",i); pg.wait_for_function("i=>{__app.quick=1;__app.tick(.02);__app.quick=0;return __app.state.sel==i&&!!__app.rigs[i]}",arg=i,polling=300); pg.evaluate("__app.setMode('drive')")
    RUN="""([sec,thr,oth,me])=>{const A=__app,S=A.S,o=[];A.quick=1;const q=()=>A.traffic.cars.find(c=>c.i==oth);let mn=99,out=0,jump=0,l;for(let k=0;k<sec*20;k++){const v=thr;/* steady driving in a wide circle on open ground */ S.h+=.004*(v?1:0);S.v=v;S.vx=Math.cos(S.h)*v;S.vz=-Math.sin(S.h)*v;A.tick(.05);const c=q(),d=Math.hypot(c.x-S.pos.x,c.z-S.pos.z),f=((c.x-S.pos.x)*Math.cos(S.h)-(c.z-S.pos.z)*Math.sin(S.h)),n=new A.THREE.Vector3(c.x,1.5,c.z).project(A.cam),see=n.z<1&&Math.abs(n.x)<1&&Math.abs(n.y)<1;if(see)out++;mn=Math.min(mn,d);if(l&&Math.hypot(l[0]-c.x,l[1]-c.z)>2)jump++;l=[c.x,c.z];if(k%20==19)o.push(Math.round(d)+(see?'*':'')+(f>0?'^':''))}A.quick=0;return{gap:o.join(' '),min:+mn.toFixed(1),seen:+(out/20).toFixed(1),jump}}"""
    pick(I[0]); pg.wait_for_function("i=>{__app.quick=1;__app.tick(.001);__app.quick=0;return !!__app.rigs[i]}",arg=I[1],polling=500); pg.evaluate("()=>{const S=__app.S;S.pos.x=60;S.pos.z=80;S.h=.4;__app.setMode('show');__app.setMode('drive')}")
    print(pre,'standing',pg.evaluate(RUN,[8,0,I[1],0])); print(pre,'driving',pg.evaluate(RUN,[4,7,I[1],0])); print(pre,'then',pg.evaluate(RUN,[6,7,I[1],0])); snap('a'); print(pre,'then',pg.evaluate(RUN,[5,7,I[1],0])); snap('b'); print(pre,'more',pg.evaluate(RUN,[30,7,I[1],0])); snap('c'); print(pre,'fast',pg.evaluate(RUN,[12,14,I[1],0])); print(pre,'stop',pg.evaluate(RUN,[12,0,I[1],0])); snap('d')
    pick(I[1]); print(pre,'as RetroMan',pg.evaluate(RUN,[12,7,I[0],0])); pick(3); print(pre,'as the snail',pg.evaluate(RUN,[3,7,I[0],0]),pg.evaluate("__app.traffic.hunt")); b.close()
