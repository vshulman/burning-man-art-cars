# bl.py piece dist: one art piece with each grounding option, dust sheets on and off, to find stray bright spots
import time,glob,os,mimetypes,sys
from playwright.sync_api import sync_playwright
from shot import SITE,T
ID,D=sys.argv[1],float(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport=dict(width=1000,height=560)); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:print('CON',m.text[:300]) if m.type=='error' else None); pg.set_default_timeout(500000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else (route.abort(),print('missing',u[:90]))
    pg.route('**/*',r); pg.goto('http://app.test/?still'); pg.wait_for_function("document.body.classList.contains('ready')");
    pg.wait_for_function("__app.farCars&&__app.world.places.some(p=>p.n=='Big Rig Jig')")
    pg.evaluate("()=>{const A=__app;A.setMode('drive');for(let i=0;i<30;i++)A.tick(.1)}")
    from PIL import Image; import io
    sh=lambda n:(lambda im:(im.save(f'out/be_{n}.png'),im)[1])(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
    def blob(im):
        px=im.load(); return max((px[x,y][1]*2-px[x,y][0]*.7-px[x,y][2]*1.0,x,y,px[x,y]) for x in range(20,560) for y in range(170,260))
    pg.evaluate("()=>{for(let i=0;i<20;i++)__app.tick(.1)}")
    C=lambda n:sh(n).crop((60,180,260,300)).resize((600,360)).save(f'out/bf_{n}.png')
    print(pg.evaluate("""async()=>{const A=__app,R=A.R||A.renderer,c=A.comp,out=[];const pass=c.passes[0],old=pass.render.bind(pass);let cap=null;pass.render=(r,w,rd,...x)=>{old(r,w,rd,...x);cap=rd};
     const W=()=>{const t=cap,w=t.width,h=t.height,b=new Uint16Array(w*h*4);R.readRenderTargetPixels(t,0,0,w,h,b);let nan=0,mx=0,at=0,na=0;for(let i=0;i<b.length;i++){if(i%4==3)continue;const v=b[i]&0x7fff;if(v>=0x7c00){nan++;na=i}else if(v>mx&&!(b[i]>>15)){mx=v;at=i}}const f=v=>{const e=v>>10,m=v&1023;return e?2**(e-15)*(1+m/1024):0};const xy=i=>[(i>>2)%w/w*1000|0,560-((i>>2)/w|0)/h*560|0];return[nan,nan?xy(na):0,Math.round(f(mx)),xy(at)]};
     for(const lev of[3,0,3,0]){A.root.set(lev);const r={lev,bad:0,where:[],big:[]};for(let i=0;i<45;i++){A.tick(.05);const q=W();if(q[0]){r.bad++;if(r.where.length<6)r.where.push(q[1])}if(q[2]>60&&r.big.length<6)r.big.push([q[2],q[3]])}out.push(JSON.stringify(r));await new Promise(r=>setTimeout(r))}return out.join('\\n')}"""))
    b.close()
