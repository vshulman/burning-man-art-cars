# st2.py W H mobile car label: drive fast and straight for 70 s, one step per 1/60 s, and look for camera jumps
import time,glob,os,mimetypes,sys
from playwright.sync_api import sync_playwright
from shot import SITE,T
W,H,M,car,P=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1',sys.argv[4],sys.argv[5]
UA={'user_agent':'Mozilla/5.0 (iPhone; CPU iPhone OS 26_1 like Mac OS X) AppleWebKit/605.1.15 Version/26.1 Mobile/15E148 Safari/604.1'} if M else {}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=W,height=H),has_touch=M,is_mobile=M,**UA).new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(300000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r); pg.goto('http://app.test/?still#'+car); pg.wait_for_function("document.body.classList.contains('ready')")
    print(P,pg.evaluate("""([car])=>{const A=__app;A.setMode('drive');A.blendDone();A.quick=1;A.keys.up=1;const out=[];
     for(let v=0;v<4;v++){if(v){A.state.view=v;}const S=A.S;let R=[],mx=0,o=null,top=0;
      for(let i=0;i<70*60;i++){if(i%900==0){S.pos.set(-420,0,60+v);S.h=0;S.vz=0;S.vx=Math.abs(S.v)||0;A.cc.h=0;o=null;R.skip=60}A.tick(1/60);const c=A.cam,p=c.position,f={x:p.x-S.pos.x,y:p.y,z:p.z-S.pos.z,fov:c.fov,q:c.quaternion.clone()};top=Math.max(top,Math.abs(S.v));
       if(o&&R.skip--<0){const j=Math.hypot(f.x-o.x,f.y-o.y,f.z-o.z),df=Math.abs(f.fov-o.fov),a=2*Math.acos(Math.min(1,Math.abs(f.q.dot(o.q))))*57.3;if(j>.25||df>.6||a>1)R.push([+(i/60).toFixed(1),+j.toFixed(2),+df.toFixed(1),+a.toFixed(1)])}o=f}
      out.push(['Showcase','Cinematic','Behind','Seat'][v]+' '+Math.round(top*2.237)+' mph, fov end '+A.cam.fov.toFixed(1)+', jumps '+R.length+' '+JSON.stringify(R.slice(0,4)))}
     return out}""",[car])); b.close()
