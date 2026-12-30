# wx.py W H mobile prefix: weather icons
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
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r); pg.goto('http://app.test/'); pg.wait_for_function("document.body.classList.contains('ready')"); time.sleep(2)
    O="""(()=>{const o=[],q=[...document.querySelectorAll('button,#time,h1')].filter(e=>e.offsetWidth&&getComputedStyle(e).visibility!='hidden'&&!e.closest('#row,#perf,#rail'));q.forEach((e,i)=>{const a=e.getBoundingClientRect();if(a.left<-1||a.right>innerWidth+1||a.bottom>innerHeight+1)o.push('off '+(e.id||e.title));q.forEach((f,j)=>{const c=f.getBoundingClientRect();if(j>i&&Math.min(a.right,c.right)-Math.max(a.left,c.left)>2&&Math.min(a.bottom,c.bottom)-Math.max(a.top,c.top)>2)o.push((e.id||e.title)+'/'+(f.id||f.title))})});return[document.body.className,[...document.querySelectorAll('[data-a]')].map(b=>b.getAttribute('aria-pressed')).join(),__app.state.dustTo,__app.state.windTo,__app.mud.to,'clash',o]})()"""
    n=[0]
    def s(t): n[0]+=1; pg.screenshot(path=f'out/{P}{n[0]}.png',timeout=120000); print(P,t,pg.evaluate(O))
    C=lambda q:(pg.tap if M else pg.click)(q,force=True)
    s('start'); pg.evaluate("__app.setMode('row')"); time.sleep(3); s('lineup'); pg.evaluate("__app.setMode('drive')"); time.sleep(3)
    if M: C('#tm'); time.sleep(1)
    s('driving')
    for i in(2,3,0,1): C(f'[data-a="{i}"]'); time.sleep(1); print(P,i,pg.evaluate(O)[1:5])
    C('[data-a="2"]'); time.sleep(12); s('dust storm'); b.close()
