import time,glob,os,mimetypes,sys
from playwright.sync_api import sync_playwright
hold=[0]
v,W,H,M=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]=='1';full=len(sys.argv)>5
S=os.path.expanduser(f'~/work/s{v}/');T=os.path.expanduser('~/three/node_modules/three');O=os.path.expanduser('~/work/shots/');t0=time.time();log=lambda *a:print(v,W,round(time.time()-t0),*a,flush=True)
INIT="const h=setInterval(()=>{const R=window.__app&&__app.R;if(!R)return;clearInterval(h);R.render=()=>{};R.compileAsync=async()=>{}},5)"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=W,height=H),has_touch=M,is_mobile=M,device_scale_factor=2).new_page();pg.set_default_timeout(50000)
    pg.on('pageerror',lambda e:log('ERR',str(e)[:300]))
    def r(route):
        u=route.request.url.split('?')[0]
        if hold[0] and '/models/' in u: return
        if 'fonts.g' in u: return route.continue_()
        f=S+(u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        if not f or not os.path.exists(f): return route.fulfill(status=404) if 'app.test' in u else route.abort()
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream')
    pg.route('**/*',r);pg.add_init_script(INIT);pg.goto('http://app.test/?low');pg.wait_for_function("document.body.classList.contains('ready')");log('ready')
    J=pg.evaluate;C=lambda q:(pg.tap if M else pg.click)(q);ok=lambda n,c:log('PASS' if c else 'FAIL',n)
    J("document.querySelector('#gb').click()");time.sleep(.6);hold[0]=1;J("window.__raf=requestAnimationFrame;window.__q=[];window.requestAnimationFrame=f=>__q.push(f);document.querySelector('#c').style.display='none';0")
    # pictures in full colour, as once every car has loaded
    if full: J("__s=document.createElement('style');__s.textContent='.car .pic{opacity:1!important;filter:none!important}.car small,.car i{display:none!important}#gar header p{visibility:hidden}';document.head.append(__s);0")
    time.sleep(.6);pg.screenshot(path=f'{O}{v}-{W}-top.png')
    ok('32 cars once each',J("document.querySelectorAll('#gar .cars .car').length==32&&new Set([...document.querySelectorAll('#gar .car strong')].map(e=>e.textContent)).size==32"))
    ok('no sideways scroll',J("document.querySelector('#gar').scrollWidth<=document.querySelector('#gar').clientWidth"))
    n=J("document.querySelectorAll('.kn button').length")
    for i in range(n):
        C(f'.kn button:nth-child({i+1})');time.sleep(.9)
        q=J("i=>{const h=document.querySelectorAll('#gar h3')[i],k=document.querySelector('.kn').getBoundingClientRect(),r=h.getBoundingClientRect(),g=document.querySelector('#gar');return [r.top>=k.bottom-1,r.top-k.bottom,g.scrollTop+g.clientHeight>=g.scrollHeight-2,document.querySelector('.kn [aria-current]').textContent==h.textContent,h.textContent]}",i)
        ok(f'jump {q}',q[0] and (q[3] or q[2]) and (q[1]<30 or q[2]))
        if i==2: pg.screenshot(path=f'{O}{v}-{W}-jump.png')
    if full:
        h=J("document.querySelector('#gar').scrollHeight");J("document.querySelector('#gar').scrollTop=0");pg.set_viewport_size(dict(width=W,height=min(h,7000)));time.sleep(1);J("document.querySelector('#gar').scrollTop=0");J("document.querySelector('.kn').scrollLeft=0");time.sleep(.3);J("document.querySelectorAll('.kn button').forEach((b,i)=>i?b.removeAttribute('aria-current'):b.setAttribute('aria-current','true'))");pg.screenshot(path=f'{O}{v}-{W}-all.png');pg.set_viewport_size(dict(width=W,height=H))
    J('window.requestAnimationFrame=__raf;__q.forEach(f=>f(performance.now()));0')
    nm=J("(()=>{const c=document.querySelectorAll('#gar .car')[1];c.click();return c.querySelector('strong').textContent})()")
    try: pg.wait_for_function("n=>document.querySelector('#nm').textContent==n&&!document.querySelector('#gar').open",arg=nm,timeout=15000);ok('picking opens '+nm,True)
    except Exception as e: ok('picking '+nm,False)
    b.close()
