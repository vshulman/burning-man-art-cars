# app.py site ids hour out: the real page, driver's seat in each car. Each process takes its share
import sys,os;sys.path.insert(0,'/tmp/w/t');import v
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright
import glob,mimetypes,time
def work(a):
    site,ids,hour,out=a
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=b.new_context(viewport=dict(width=800,height=450)).new_page();pg.on('pageerror',lambda e:print('ERR',ids,e));pg.on('console',lambda m:m.type=='error' and print('CON',ids,m.text[:400]));pg.set_default_timeout(500000)
        def r(route):
            u=route.request.url.split('?')[0]; f=os.path.join(site,u[16:] or 'index.html') if u.startswith('http://app.test/') else v.T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
            route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
        pg.route('**/*',r)
        for i in ids:
            t=time.time();i==ids[0] and (pg.goto('http://app.test/?car='+i),pg.wait_for_function("document.body.classList.contains('ready')"));k=pg.evaluate("i=>import('/cars.js').then(m=>m.CARS.findIndex(c=>c.id==i))",i)
            pg.evaluate("k=>__app.select(k)",k);pg.wait_for_function("k=>!!__app.rigs[k]&&__app.state.sel==k",arg=k)
            pg.evaluate(f"__app.set({hour},0);__app.setMode('drive')");pg.evaluate("()=>{__app.state.view=3;__app.blendDone()}")
            for _ in range(6): pg.wait_for_timeout(400);pg.evaluate("__app.blendDone()")
            print(i,round(time.time()-t),pg.evaluate("[__app.rigs[__app.state.sel].uCut?.value,__app.state.view,__app.cam.position.y,Object.values(__app.rigs).filter(r=>r.uCut?.value).length]"),flush=True);pg.keyboard.down('ArrowUp');pg.keyboard.down('ArrowLeft');pg.wait_for_timeout(9000);pg.screenshot(path=f'{out}/{i}.png');pg.keyboard.up('ArrowUp');pg.keyboard.up('ArrowLeft');A=pg.evaluate("[__app.S.v,__app.rigs[__app.state.sel].uCut.value]");pg.click('#view',force=True);pg.wait_for_timeout(3000);print(i,'moving',A,'next view',pg.evaluate("[__app.state.view,Object.values(__app.rigs).filter(r=>r.uCut.value).length]"));pg.screenshot(path=f'{out}/{i}_out.png')
        b.close()
if __name__=='__main__':
    site,ids,hour,out=sys.argv[1:5];ids=v.IDS if ids=='all' else ids.split(',');os.makedirs(out,exist_ok=True)
    with ProcessPoolExecutor(4) as ex: list(ex.map(work,[(site,ids[k::4],hour,out) for k in range(4) if ids[k::4]]))
