# pl.py W H mobile prefix query: RetroMan chases the Ghost while you drive another car. Minutes of driving without drawing, then a picture; then driving each of the two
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
    pg.route('**/*',r); pg.goto('http://app.test/?still'); pg.wait_for_function("document.body.classList.contains('ready')"); pg.wait_for_timeout(5000)
    pg.wait_for_function("__app.world.places.filter(p=>p.k=='art').length>5"); pg.evaluate("__app.setMode('drive')"); pg.wait_for_function("()=>{__app.quick=1;__app.tick(.03);__app.quick=0;return __app.traffic.cars.length>15}",polling=400)
    print(pre,len(pg.evaluate("__app.traffic.cars.map(c=>c.id)")),'cars')
    SIM="""async(min)=>{const C=Object.fromEntries((await import('/cars.js')).CARS.map(c=>[c.id,c]));const A=__app,T=A.traffic,g=[],o={solid:0,out:0,touch:{},jump:0,vp:0,vg:0,near:0,hunt:0,distG:0,nan:0};A.quick=1;let l={};const N=min*1200;for(let i=0;i<N;i++){A.tick(.05);if(i%300==0)await new Promise(r=>setTimeout(r));const c=Object.fromEntries(T.cars.map(c=>[c.id,c])),P=c.retroman,G=c.ghost;if(!P||!G)return'missing';const d=Math.hypot(P.x-G.x,P.z-G.z);if(!(d>=0))o.nan++;if(i%600==0)g.push(Math.round(d));if(d>45){o.lost=(o.lost||0)+.05;o.at=[P.x,P.z,G.x,G.z].map(Math.round)}o.hunt+=T.hunt/N;o.vp=Math.max(o.vp,P.v);o.vg=Math.max(o.vg,G.v);
      for(const q of[P,G]){const m=l[q.id];if(m){const e=Math.hypot(m.x-q.x,m.z-q.z);if(e>1)o.jump++;if(q==G)o.distG+=e}l[q.id]={x:q.x,z:q.z};if(q.me)continue;for(const[x,z,r]of A.world.solid)if(Math.hypot(x-q.x,z-q.z)<r+C[q.id].hit-.6)o.solid++;if(q.z>-300&&Math.hypot(q.x,q.z)>424)o.out++;for(const e of T.cars)if(e.i!=q.i&&Math.hypot(e.x-q.x,e.z-q.z)<(C[e.id].hit+C[q.id].hit)*.8)o.touch[q.id+'/'+e.id]=(o.touch[q.id+'/'+e.id]||0)+1}}A.quick=0;o.gaps=g;return o}"""
    print(pre,json.dumps(pg.evaluate(SIM,1)),flush=True)
    pg.evaluate("""()=>{const A=__app,T=A.traffic,S=A.S;const at=()=>{const G=T.cars.find(c=>c.id=='ghost'),P=T.cars.find(c=>c.id=='retroman');return[(G.x+P.x)/2,(G.z+P.z)/2,Math.hypot(G.x-P.x,G.z-P.z),G.h]};
     for(let i=0;i<40;i++){const[mx,mz,,h]=at(),a=h+Math.PI/2+(i%2)*Math.PI,d=17;S.pos.x=mx+Math.cos(a)*d;S.pos.z=mz-Math.sin(a)*d;S.v=S.vx=S.vz=0;A.quick=1;for(let n=0;n<(i<39?25:4);n++)A.tick(.05);A.quick=0;if(A.world.solid.every(s=>Math.hypot(s[0]-S.pos.x,s[1]-S.pos.z)>12&&Math.hypot(s[0]-mx,s[1]-mz)>12))break}
     const[mx,mz]=at(),l=Math.hypot(mx-S.pos.x,mz-S.pos.z);const wx=(S.pos.x-mx)/l*6,wz=(S.pos.z-mz)/l*6;S.pos.x+=wx*1.5;S.pos.z+=wz*1.5;S.h=Math.atan2(wz,-wx);S.v=0;A.freecam=[-13,4.2,4,1.6,50];A.tick(.03);A.tick(.03)}""")
    snap('a'); pg.evaluate("__app.set(21.6,0);for(let i=0;i<8;i++)__app.tick(.05)"); snap('b')
    for n in ('retroman','ghost'):
        i=pg.evaluate("async n=>(await import('/cars.js')).CARS.findIndex(c=>c.id==n)",n); pg.evaluate("i=>__app.select(i)",i); pg.wait_for_function("i=>{__app.tick(.02);return __app.state.sel==i&&__app.rigs[i]}",arg=i); pg.evaluate("__app.setMode('drive')"); pg.wait_for_timeout(15000); pg.evaluate("for(let i=0;i<40;i++)__app.tick(.05)")
        print(pre,'driving',n,json.dumps(pg.evaluate(SIM,.5)),flush=True)
    pg.evaluate("__app.select(0)"); pg.wait_for_function("()=>{__app.tick(.02);return __app.state.sel==0&&__app.rigs[0]}"); pg.evaluate("__app.setMode('drive')"); print(pre,'after',json.dumps(pg.evaluate(SIM,2))); b.close()
