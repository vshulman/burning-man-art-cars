# hd.py: iPhone HDR start and phone camera, with a stand-in for the HDR canvas (no such screen here)
import glob,os,mimetypes,time
from playwright.sync_api import sync_playwright
from shot import SITE,T
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 26_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1'
FAKE="export const TOP=3.3;export const canHDR=()=>!window.noHdr;export async function makeHDR(src){const cv=document.createElement('canvas');return{cv,on:false,lost:false,draw(){window.hd=(window.hd||0)+1}}}"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    def go(name,ua,mob,store,no=False,shot=None):
        c=b.new_context(viewport=dict(width=390,height=760) if mob else dict(width=900,height=560),has_touch=mob,is_mobile=mob,**({'user_agent':ua} if ua else {})); pg=c.new_page(); pg.on('pageerror',lambda e:print(name,'ERR',str(e)[:300]))
        def r(route):
            u=route.request.url.split('?')[0]
            if u.endswith('/hdr.js'): return route.fulfill(status=200,body=FAKE,content_type='text/javascript')
            f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
            if not f or not os.path.exists(f): return route.abort()
            route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream')
        pg.route('**/*',r); pg.add_init_script((f"window.noHdr={'true' if no else 'false'};")+''.join(f"if(!sessionStorage.s_{i}){{localStorage.setItem('{k}','{v}');sessionStorage.s_{i}=1}};" for i,(k,v) in enumerate(store)))
        pg.goto('http://app.test/'); pg.wait_for_function("document.body.classList.contains('ready')",timeout=100000)
        early=pg.evaluate("document.querySelector('#hdrb b').textContent"); time.sleep(6)
        st="[document.querySelector('#hdrb b').textContent,window.hd||0,{...localStorage}]"; print(name,'at ready',early,'later',pg.evaluate(st))
        if shot:
            pg.evaluate("document.querySelector('#go').click()"); time.sleep(9); print(name,'view',pg.evaluate("[__app.state.view,document.querySelector('#view').textContent,__app.cc.ang]")); pg.screenshot(path=f'out/{shot}.png',timeout=120000)
            pg.evaluate("document.querySelector('#hdrb').click()"); time.sleep(1); print(name,'tapped',pg.evaluate(st)); pg.reload(); pg.wait_for_function("document.body.classList.contains('ready')",timeout=100000); time.sleep(5); print(name,'reloaded',pg.evaluate(st))
        c.close()
    go('iphone',UA,True,[],shot='v1'); go('iphone no hdr',UA,True,[],no=True); go('iphone after crash',UA,True,[('artcars-hdr-try','1')]); go('computer',None,False,[],shot='v2'); b.close()
