# tk.py W H mobile prefix hour: the track button, on show, in the row and while driving
import time,glob,os,mimetypes,sys
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H,M,P=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1',sys.argv[4]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=W,height=H),has_touch=M,is_mobile=M).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:m.type=='error' and print('CON',m.text[:300])); pg.set_default_timeout(500000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r); pg.goto('http://app.test/'); pg.wait_for_function("document.body.classList.contains('ready')")
    print(P,'by day',pg.evaluate("!!__app.drones")); pg.evaluate("__app.set(22,0)"); pg.wait_for_function("!!__app.drones"); time.sleep(5)
    pg.evaluate(f"__app.set({sys.argv[5]},0)"); time.sleep(3); tap=pg.tap if M else pg.click
    OV="(()=>{const v=e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return r.width&&c.visibility!='hidden'&&c.opacity>.05?r:null},a=v(document.querySelector('#trk')),o=[];for(const e of document.querySelectorAll('button,#map,h1,#swn,#sp')){if(e.id=='trk')continue;const r=v(e);if(r&&a&&r.left<a.right-1&&r.right>a.left+1&&r.top<a.bottom-1&&r.bottom>a.top+1)o.push(e.id||e.className||e.textContent.slice(0,12))}return[a&&[a.left,a.top,a.width,a.height].map(Math.round),o,document.querySelector('#trk').title]})()"
    print(P,'show',pg.evaluate(OV))
    for k in range(5): tap('#trk'); time.sleep(1.2); print(P,k,pg.evaluate("document.querySelector('#trk').title")); k==1 and pg.screenshot(path=f'out/{P}0.png')
    pg.evaluate("__app.setMode('drive')"); time.sleep(5); tap('#trk'); time.sleep(1); pg.screenshot(path=f'out/{P}1.png'); print(P,'drive',pg.evaluate(OV)); b.close()
