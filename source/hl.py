# hl.py: highlights with HDR on, as a phone screen with little room above white could show them. Rows: HDR off, old, new
import time,glob,os,mimetypes,base64
from playwright.sync_api import sync_playwright
from shot import T
from PIL import Image
import numpy as np
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 26_1 like Mac OS X) AppleWebKit/605.1.15 Version/26.1 Mobile/15E148 Safari/604.1'
def grabs(SITE):
    out={}
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=b.new_context(viewport=dict(width=390,height=600),has_touch=True,is_mobile=True,user_agent=UA).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(300000)
        def r(route):
            u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
            if u.endswith('/app.js'): return route.fulfill(status=200,body=open(f).read()+"\nwindow.__grade=grade;",content_type='text/javascript')
            route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
        pg.route('**/*',r); pg.goto('http://app.test/?still#el-pulpo-mecanico'); pg.wait_for_function("document.body.classList.contains('ready')&&__app.fl.ready")
        J="""(v)=>{const A=__app,g=A.R.getContext();__grade.uniforms.uHdr.value=v;A.tick(0);const w=g.drawingBufferWidth,h=g.drawingBufferHeight,p=new Uint8Array(w*h*4);g.readPixels(0,0,w,h,g.RGBA,g.UNSIGNED_BYTE,p);let s='';for(let i=0;i<p.length;i+=32768)s+=String.fromCharCode(...p.subarray(i,i+32768));return[w,h,btoa(s)]}"""
        def cap(n):
            for v in(0,2.3):
                w,h,d=pg.evaluate(J,v); a=np.frombuffer(base64.b64decode(d),np.uint8).reshape(h,w,4)[::-1,:,:3]/255.; out[n,v]=a
        pg.evaluate("(()=>{const A=__app;A.R.setPixelRatio(1);A.R.setSize(390,600,false);A.comp.setPixelRatio(1);A.comp.setSize(390,600);A.setMode('show');A.blendDone();A.set(19.2);const s=[];A.tick(.03);let d=null;A.scene.traverse(o=>{if(o.isDirectionalLight&&o.userData.y!=null)d=o.userData});const k=26;A.freecam=null;window.__sd=d&&[d.x,d.y,d.z]})()")
        sd=pg.evaluate("__sd"); print('sun',sd)
        # look at the sun over the car
        import math
        h=pg.evaluate("__app.S.h"); 
        pg.evaluate("([s,h])=>{const A=__app,l=Math.hypot(s[0],s[2]),x=-s[0]/l*22,z=-s[2]/l*22;const c=Math.cos(-h),n=Math.sin(-h);A.freecam=[x*c+z*n,3,-x*n+z*c,6,50];A.tick(.03)}",[sd,h]); cap('sun')
        pg.evaluate("(()=>{const A=__app;A.set(21.8);A.freecam=[0,4.5,17,6.5,60];A.keys.fire=1;A.quick=1;for(let i=0;i<30;i++)A.tick(.05);A.quick=0;for(let i=0;i<3;i++)A.tick(.03)})()"); cap('fire'); b.close()
    return out
lin=lambda x:np.where(x<=.04045,x/12.92,((np.maximum(x,0)+.055)/1.055)**2.4); enc=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.maximum(x,1e-9)**(1/2.4)-.055)
from concurrent.futures import ThreadPoolExecutor
def run(s):
    import subprocess,sys,pickle; return pickle.loads(subprocess.run([sys.executable,'-c',f"import hl,pickle,sys;o=sys.stdout;sys.stdout=sys.stderr;d=hl.grabs('{s}');o.buffer.write(pickle.dumps(d))"],capture_output=True,check=True,env={**os.environ}).stdout)
if __name__=='__main__':
    with ThreadPoolExecutor(2) as ex: old,new=ex.map(run,['/root/site','/root/site_h'])
    for n in('sun','fire'):
        rows=[]
        for d in(old,new):
            L=lin(3.3*d[n,2.3]**2); c=[]
            for H in(1,2,4):
                m=L.max(2,keepdims=True); sc=L*np.minimum(1,H/np.maximum(m,1e-6)); cl=np.minimum(L,H)
                # shown at half exposure where H>1, to see what is above white
                for x in(cl,sc): c.append(enc(np.clip(x/H,0,1)))
            rows.append(np.concatenate([d[n,0]]+c,1))
            s=d[n,0]; M=L.max(2); print(n,'peak linear',M.max().round(1),'share above 2.5:',(M>2.5).mean().round(4))
        Image.fromarray((np.concatenate(rows,0)*255).astype(np.uint8)).resize((1950,860)).save(f'out/hl_{n}.jpg',quality=90)
