# sw.py: switching cars while driving jumps to where the chosen car is. W H mobile prefix
import sys,glob,os,mimetypes
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H=int(sys.argv[1]),int(sys.argv[2]);mob=sys.argv[3]=='mobile';pre=sys.argv[4]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=W,height=H),is_mobile=mob,has_touch=mob).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(450000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r); pg.goto('http://app.test/'); pg.wait_for_function("document.body.classList.contains('ready')")
    J="(()=>{const a=__app,S=a.S,i=a.state.sel;return {sel:i,name:document.querySelector('#swn').textContent,me:[S.pos.x,S.pos.z,S.h].map(v=>+v.toFixed(1)),dip:document.querySelector('#dip').className,loaded:Object.keys(a.rigs).join()}})()"
    where="i=>{const q=__app.rigs[i]||__app.gh[i];return [q.x,q.z,q.h].map(v=>+v.toFixed(1))}"
    pg.wait_for_function("Object.keys(__app.rigs).length>2"); pg.click('#go',force=True); pg.wait_for_timeout(4000); print('driving',pg.evaluate(J))
    def go(label,act,n):
        o=pg.evaluate("__app.state.sel");wo=pg.evaluate("[__app.S.pos.x,__app.S.pos.z].map(v=>+v.toFixed(1))");w=pg.evaluate(where,n);act()
        pg.wait_for_function("n=>__app.state.sel==n",arg=n);a=pg.evaluate(J);print(label,'| target was',w,'| now',a,'| old car left at',wo,'is at',pg.evaluate(where,o));pg.wait_for_timeout(2500);print('  dip after:',repr(pg.evaluate("document.querySelector('#dip').className")));pg.screenshot(path=f'out/{pre}_{label}.png',timeout=120000)
    n=pg.evaluate("CARS=>__app.state.sel+1",0); go('arrow',lambda:pg.click('#swx',force=True),n)
    go('back',lambda:pg.click('#swp',force=True),n-1)
    far=pg.evaluate("[...Array(19).keys()].reverse().find(i=>!__app.rigs[i])??18"); print('garage pick',far)
    def g(): pg.click('#swn',force=True); pg.wait_for_timeout(1200); pg.evaluate("i=>document.querySelectorAll('.car')[i].click()",far)
    go('garage',g,far)
    # two fast presses end on the second
    s0=pg.evaluate("__app.state.sel"); pg.evaluate("()=>{const a=document.querySelector('#swp');a.click();a.click()}"); pg.wait_for_function("n=>__app.state.sel==n",arg=s0-2); pg.wait_for_timeout(2500); print('fast',pg.evaluate(J)); pg.screenshot(path=f'out/{pre}_fast.png',timeout=120000)
    # start the tour, then switch: takes over in place
    pg.evaluate("document.querySelector('#trb').click()"); pg.wait_for_timeout(5000); o=pg.evaluate(J); pg.evaluate("document.querySelector('#swx').click()"); pg.wait_for_function("n=>__app.state.sel==n",arg=s0-1); print('tour',o['me'],pg.evaluate(J)); b.close()
