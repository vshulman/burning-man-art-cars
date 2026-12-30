# u2.py W H mobile prefix: launch interface pass 2
import sys,time,glob,os,mimetypes
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H,M,P=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1',sys.argv[4]
FAKE="export const TOP=3.3;export const canHDR=()=>true;export async function makeHDR(src){const cv=document.createElement('canvas');return{cv,on:false,lost:false,draw(){}}}"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport=dict(width=W,height=H),has_touch=M,is_mobile=M,**({'user_agent':'Mozilla/5.0 (iPhone; CPU iPhone OS 26_1 like Mac OS X) AppleWebKit/605.1.15 Version/26.1 Mobile/15E148 Safari/604.1'} if M else {})); pg=c.new_page(); pg.set_default_timeout(100000); pg.on('pageerror',lambda e:print(P,'ERR',str(e)[:300]))
    def r(route):
        u=route.request.url.split('?')[0]
        if u.endswith('/hdr.js'): return route.fulfill(status=200,body=FAKE,content_type='text/javascript')
        f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        if not f or not os.path.exists(f): return route.abort()
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream')
    pg.route('**/*',r); pg.goto('http://app.test/'); pg.wait_for_function("document.body.classList.contains('ready')",timeout=100000); time.sleep(2)
    n=[0]
    def s(t): n[0]+=1; pg.screenshot(path=f'out/{P}{n[0]}.png',timeout=120000); print(P,n[0],t,pg.evaluate("[document.body.className,document.activeElement.id||document.activeElement.tagName,__app.snd.on,__app.snd.c&&__app.snd.c.state,document.querySelector('#hdrb b').textContent,document.querySelector('#hdx').getAttribute('aria-pressed'),(()=>{const o=[],q=[...document.querySelectorAll('button')].filter(e=>e.offsetWidth&&getComputedStyle(e).visibility!='hidden');const R=q.map(e=>e.getBoundingClientRect());q.forEach((e,i)=>{const a=R[i];if(a.left<-1||a.right>innerWidth+1||a.bottom>innerHeight+1)o.push('off '+e.id);q.forEach((f,j)=>{const c=R[j];if(j>i&&!e.closest('#perf,#row,#info .row')&&!f.closest('#perf,#row')&&Math.min(a.right,c.right)-Math.max(a.left,c.left)>2&&Math.min(a.bottom,c.bottom)-Math.max(a.top,c.top)>2)o.push(e.id+'/'+(f.id||f.textContent))})});return o})()]"))
    C=lambda q:(pg.tap if M else pg.click)(q,timeout=60000,force=True)
    OP=lambda:M and not pg.evaluate("document.body.classList.contains('tm')") and (C('#tm'),time.sleep(.5))
    s('start'); C('#hdx'); time.sleep(1.5); s('hdr clicked')
    pg.mouse.move(W/2,H/2); pg.wait_for_function("document.body.classList.contains('slim')",timeout=200000); time.sleep(2); s('slim')
    pg.evaluate("document.querySelector('#rx').click()"); time.sleep(1.5); s('open'); pg.evaluate("document.querySelector('#lnb').click()"); time.sleep(5); s('lineup'); pg.evaluate("document.querySelector('#lnb').click()"); time.sleep(4)
    OP(); C('#perfb'); time.sleep(4); s('settings'); pg.evaluate("window.lg=[];for(const t of ['pointerdown','pointercancel','click'])addEventListener(t,e=>lg.push([t,e.target.id||e.target.tagName]),true)"); C('#pdone'); time.sleep(2); print(P,pg.evaluate('lg'))
    pg.keyboard.press('Space'); time.sleep(.3); print(P,'panel closed after space',pg.evaluate("document.querySelector('#perf').hidden"))
    C('#go'); time.sleep(5); OP(); C('#perfb'); time.sleep(3); C('#pdone'); time.sleep(2); pg.keyboard.down('Space'); time.sleep(1); print(P,'space fires',pg.evaluate("[!!__app.keys.fire,document.querySelector('#perf').hidden]")); pg.keyboard.up('Space')
    pg.evaluate("document.body.classList.add('slim')"); pg.keyboard.down('ArrowUp'); pg.wait_for_function("document.querySelector('#sign').classList.contains('on')",timeout=200000); time.sleep(2); s('fast '+pg.evaluate("document.querySelector('#mph').textContent")); pg.keyboard.up('ArrowUp')
    if M: C('#swn'); time.sleep(1); s('picking'); C('#swn')
    if M: OP(); s('menu')
    C('#mus'); C('#snd'); print(P,'edges',pg.evaluate("[...document.querySelectorAll('.edge')].map(e=>e.style.cssText)"))
    pg.reload(); pg.wait_for_function("document.body.classList.contains('ready')",timeout=100000); C('#hdx'); time.sleep(1); print(P,'after reload, sound was off:',pg.evaluate("[__app.snd.on||false,document.querySelector('#snd').getAttribute('aria-pressed'),document.querySelector('#mus').getAttribute('aria-pressed'),{...localStorage}]")); b.close()
