import sys,json,os,mimetypes,time
from playwright.sync_api import sync_playwright
from PIL import Image
import io
def R(route):
    u=route.request.url.split('?')[0][16:];f='/tmp/w/b/stage.html' if u=='' else '/root/three/node_modules/three/'+u[6:] if u.startswith('three/') else '/tmp/w/'+u if u.startswith('site/') else '/tmp/w/site/'+u
    if not os.path.isfile(f): print('404',u);return route.fulfill(status=404)
    route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream')
def sheet(out,shots,q,w=520,h=620,cols=4,pre=''):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});seen=set()
        def lg(m):
            if m.type in('error','warning') and 'stall' not in m.text and m.text[:50] not in seen: seen.add(m.text[:50]);print('LOG',m.text[:1800])
        pg.on('console',lg);pg.on('pageerror',lambda e:print('ERR',str(e.stack)[:900]));pg.route('**/*',R);t=time.time();pg.goto(f'http://app.test/?w={w}&h={h}&{q}')
        try: pg.wait_for_function('window.ok',timeout=60000)
        except Exception as e: print('no start');return
        if pre: pg.evaluate(pre)
        im=[]
        for js in shots: pg.evaluate(js);im.append(Image.open(io.BytesIO(pg.screenshot())))
        print('%.0fs'%(time.time()-t));b.close()
    r=(len(im)+cols-1)//cols;s=Image.new('RGB',(w*cols,h*r))
    for i,m in enumerate(im): s.paste(m,(i%cols*w,i//cols*h))
    s.save(out,quality=90)
if __name__=='__main__':
    n=sys.argv[1];pre="S_.at=[[0,0,-1.57],[40,0,0],[80,0,0]];S_.who=[%s,4,2];0"%(sys.argv[3] if len(sys.argv)>3 else 5)
    T=[2.5,5.5,7,10.2,13.5,17.5,19.8,22.5,24,27.5,30.5,35,36.5,39]
    A=[f"(()=>{{const t={t};S_.shared.uTime.value=t-1.2;for(let i=0;i<30;i++)S_.tick(.04);S_.draw([.4,1.35,3.3,0,1.3,0,38]);return 0}})()" for t in T]
    sheet(f'/root/work/out/{n}.jpg',A[:8] if len(sys.argv)<5 else A[6:],'n='+sys.argv[2],pre=pre)
