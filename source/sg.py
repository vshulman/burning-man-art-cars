# sg.py W H mobile prefix: the speed limit sign, with a made-up speed
import time,glob,os,mimetypes,sys
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H,M,P=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1',sys.argv[4]
FAKE="export const TOP=3.3;export const canHDR=()=>true;export async function makeHDR(src){return{cv:document.createElement('canvas'),on:false,lost:false,draw(){}}}"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=W,height=H),has_touch=M,is_mobile=M).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(200000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        if u.endswith('/hdr.js'): return route.fulfill(status=200,body=FAKE,content_type='text/javascript')
        if u.endswith('/app.js'): return route.fulfill(status=200,body=open(f).read()+"\nwindow.__lim=limit;",content_type='text/javascript')
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r); pg.goto('http://app.test/?still'); pg.wait_for_function("document.body.classList.contains('ready')"); pg.evaluate("__app.setMode('drive');__app.blendDone();__app.tick(.05)"); time.sleep(1)
    def go(sec,m,wait=1.3):
        pg.evaluate(f"for(let i=0;i<{int(sec*10)};i++)__lim(.1,{m})"); time.sleep(wait)
        return pg.evaluate("(()=>{const e=document.querySelector('#sign'),a=e.getBoundingClientRect(),o=[];for(const q of document.querySelectorAll('button,h1,#time,#swn,#spd')){const c=q.getBoundingClientRect(),v=getComputedStyle(q);if(c.width&&v.visibility!='hidden'&&Math.min(a.right,c.right)-Math.max(a.left,c.left)>1&&Math.min(a.bottom,c.bottom)-Math.max(a.top,c.top)>1)o.push(q.id||q.tagName)}return[e.className,'opacity '+getComputedStyle(e).opacity,[a.left,a.top,a.width,a.height].map(Math.round),'over',o]})()")
    print(P,'10',go(1,10)); print(P,'11 for 2s',go(2,11)); pg.screenshot(path=f'out/{P}1.png'); print(P,'5s',go(3,14)); pg.screenshot(path=f'out/{P}2.png')
    n=pg.evaluate("(()=>{const e=document.querySelector('#sign');let n=0,w=e.className;for(let i=0;i<200;i++){__lim(.05,[9,10,11,8][i%4]);if(e.className!=w)n++;w=e.className}return n})()"); print(P,'changes while hovering around 10:',n)
    print(P,'slow',go(2,4)); print(P,'fast again soon',go(.2,12)); print(P,'slow',go(2,4)); go(20,3); print(P,'fast much later',go(.2,12)); b.close()
