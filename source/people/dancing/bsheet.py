# python3 bsheet.py <tag> <moves> <side deg> [pi0] : each row a move, 8 moments over two beats
import sys,glob,os,mimetypes
from playwright.sync_api import sync_playwright
T='/root/three/node_modules/three';tag,mv,sd=sys.argv[1:4];p0=int(sys.argv[4]) if len(sys.argv)>4 else 0;beats=float(sys.argv[5]) if len(sys.argv)>5 else 2
mv=mv.split(',');JS="""(()=>{const mv=%r,sd=%s*Math.PI/180,n=mv.length;F.force=1;F.begin();mv.forEach((m,j)=>{const c=F.mv[m];for(let i=0;i<8;i++){const pi=(j*3+%d)%%10,at=pi*F.fr,f=Math.floor(i/8*%s*c.pb)%%c.n;F.add({pi,x:i*1.25,y:0,z:-j*2.6,h:-1.57+sd,lean:0,s:1,seed:.3,r0:at+c.at+f,r1:at+c.at+f,w:0,fade:1,lit:0,g:[0,0,0],m1:0,g2:[0,0,0],m2:0,tint:[1,1,1],glow:0},1)}});F.end();F.cut=1;cam.position.set(4.4,1.6+n*.9,13);cam.lookAt(4.4,.95,-(n-1)*.9);cam.fov=n*7+5;cam.updateProjectionMatrix();R.render(sc,cam);return [F.fr,Math.round(F.loadMs),F.mat.byteLength/1e6]})()"""%(mv,sd,p0,beats)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=([x for x in ['/opt/pw-browsers/chromium'] if os.path.isfile(x)] or glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome'))[0],args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':1500,'height':330*len(mv)+60})
    pg.on('console',lambda m:print('LOG',m.text[:600]) if m.type in('error','warning') and 'stall' not in m.text else 0);pg.on('pageerror',lambda e:print('ERR',str(e)[:600]))
    def r(rt):
        u=rt.request.url.split('?')[0];f='bench/'+(u[16:] or 'index.html') if 'app.test' in u else T+u.split('three@0.186.1')[1]
        if not os.path.exists(f):print('404',f);return rt.fulfill(status=404)
        rt.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream')
    pg.route('**/*',r);pg.goto('http://app.test/'+('?phone' if 'phone' in tag else ''));pg.wait_for_function("document.body.classList.contains('ready')",timeout=40000);print(pg.evaluate(JS));pg.screenshot(path=f'/root/work/out/{tag}.png');b.close()
