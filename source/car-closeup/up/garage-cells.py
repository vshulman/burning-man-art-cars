# icons.py: a small cut-out picture of every car for the dock. Renders site/models/*.json on a clear background and packs one strip, site/icons.webp
import sys,os,glob,mimetypes,json,io,base64
from playwright.sync_api import sync_playwright
from PIL import Image
S='/root/w/site2/'; T=os.path.expanduser('~/three/node_modules/three')
HTML=r'''<!doctype html><body style="margin:0;background:transparent"><script type="importmap">{"imports":{"three":"https://x/three@0.186.1/build/three.module.js","three/addons/":"https://x/three@0.186.1/examples/jsm/"}}</script><script type="module">
import * as THREE from 'three';import{GLTFLoader}from'three/addons/loaders/GLTFLoader.js';import{RoomEnvironment}from'three/addons/environments/RoomEnvironment.js';import{CARS}from'./cars.js';import{model,picPlugin}from'./load.js';import{UPC,upcMat}from'./upclose.js';import{MeshoptDecoder}from'three/addons/libs/meshopt_decoder.module.js';await MeshoptDecoder.ready;const GL=new GLTFLoader().register(picPlugin);GL.setMeshoptDecoder(MeshoptDecoder);
const W=720,H=540,R=new THREE.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true});R.setSize(W,H);R.setClearColor(0,0);R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.25;document.body.append(R.domElement);
const env=new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture;
window.CARS=CARS.map(c=>c.id);window.shot=async(i,yaw)=>{const c=CARS[i],b=await model(c.file),g=await GL.parseAsync(b,'');const s=new THREE.Scene();s.environment=env;s.environmentIntensity=c.id=='baaahs'?.55:.9;s.add(g.scene);
 const k=new THREE.DirectionalLight(0xfff0dc,3.2),v=new THREE.Vector3(...c.view);if(yaw!=null)v.applyAxisAngle(new THREE.Vector3(0,1,0),yaw);const side=new THREE.Vector3(v.z,0,-v.x).normalize();k.position.copy(v).setY(v.length()*.9).addScaledVector(side,v.length()*.6);s.add(k);
 const mats={};g.scene.traverse(o=>{if(o.isMesh){const n=o.material.name;if(UPC.test(n)){upcMat(o.material,n);o.material.emissive.set(0,0,0)}if(n=='baafrm')o.material.color.multiplyScalar(.12);if(n=='baapanel')o.material.color.multiplyScalar(.72);mats[n]=1;if(/glow|neon|bulb|lamp|light|dots|skin|led|neo|pac|gho|ax[onw]|eyed/i.test(n)){o.material=o.material.clone();o.material.emissive=o.material.color.clone();o.material.emissiveIntensity=.35}}});
 s.updateMatrixWorld(true);
 // cars whose skin is a light show get one typical look
 const LK={gho:'vec2 e=vec2(abs(q.x-.05)-.42,q.y-.22);c=vec3(1.,.02,.02);if(length(e*vec2(1.3,1.))<.27)c=vec3(1.);if(length((e+vec2(0.,.06))*vec2(1.3,1.))<.13)c=vec3(.02,.05,.8);',
  pac:'float a=atan(q.y,q.x);c=vec3(1.,.72,.0);if(abs(a)<.55)c=vec3(.0);if(length(q-vec2(.12,.55))<.11)c=vec3(.0);',
  axo:'c=hsv(q.x*.45+.55);',axn:'c=hsv(.72);',axw:'c=hsv(.95+q.x*.2);',skin:'c=mix(hsv(q.x*.28+.72),vec3(1.),.12);',lucyskin:'c=mix(vec3(.05,.35,.9),vec3(.0,.8,.5),q.x*.5+.5);',lucynet:'c=hsv(atan(q.y,q.x)*.159*1.+length(q)*.8);',lucyled:'c=hsv(atan(q.y,q.x)*.159*1.+length(q)*.8);',lucytube:'c=hsv(atan(q.y,q.x)*.159+length(q)*.8);'};
 g.scene.traverse(o=>{if(!o.isMesh)return;const n=o.material.name.split('.')[0],L=LK[n];if(!L)return;const B=new THREE.Box3().setFromObject(o),cc=B.getCenter(new THREE.Vector3()),z=B.getSize(new THREE.Vector3());const m=o.material=o.material.clone();m.emissive=new THREE.Color(0);m.onBeforeCompile=h=>{h.uniforms.bc={value:cc};h.uniforms.bs={value:z};h.vertexShader=h.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 wP;').replace('#include <begin_vertex>','#include <begin_vertex>\nwP=(modelMatrix*vec4(position,1.)).xyz;');
  h.fragmentShader=h.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 wP;uniform vec3 bc,bs;vec3 hsv(float h){vec3 k=clamp(abs(fract(h+vec3(0.,2./3.,1./3.))*6.-3.)-1.,0.,1.);return k*k*(3.-2.*k);}').replace('#include <emissivemap_fragment>','vec2 q=(wP.xy-bc.xy)/bs.xy*2.;vec3 c=vec3(1.);'+L+'diffuseColor.rgb=mix(diffuseColor.rgb,vec3(1.),.6)*(c*'+(n=='gho'||n=='pac'?'.42':'.8')+'+.02);totalEmissiveRadiance=c*c*'+(n=='gho'||n=='pac'?'.05':'.24')+';')};m.customProgramCacheKey=()=>n+i;m.needsUpdate=true});
 const cam=new THREE.OrthographicCamera(-1,1,1,-1,.1,400);const d=v.clone().setY(v.length()*.16).normalize();cam.position.copy(d).multiplyScalar(120);cam.lookAt(0,0,0);cam.updateMatrixWorld();cam.updateWorldMatrix(true,true);
 // frame by the real points
 let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;const p=new THREE.Vector3();g.scene.traverse(o=>{if(o.isMesh&&o.visible){const a=o.geometry.attributes.position;for(let q=0;q<a.count;q+=3){p.fromBufferAttribute(a,q).applyMatrix4(o.matrixWorld).applyMatrix4(cam.matrixWorldInverse);x0=Math.min(x0,p.x);x1=Math.max(x1,p.x);y0=Math.min(y0,p.y);y1=Math.max(y1,p.y)}}});
 const cx=(x0+x1)/2,cy=(y0+y1)/2,h=Math.max((y1-y0)/2,(x1-x0)/2*H/W)*1.03;cam.left=cx-h*W/H;cam.right=cx+h*W/H;cam.top=cy+h;cam.bottom=cy-h;cam.updateProjectionMatrix();R.toneMappingExposure={'mayan-warrior-galaxyer':1.2,'mayan-warrior':.9,baaahs:.5,'la-contessa':1.1}[c.id]||1.25;R.render(s,cam);return[R.domElement.toDataURL('image/png'),Object.keys(mats).join(' '),(x1-x0)/(y1-y0)]};window.ok=1</script><meta name=models content=json>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_context(viewport=dict(width=740,height=560)).new_page(); pg.on('pageerror',lambda e:print('ERR',str(e)[:300]))
    def r(route):
        u=route.request.url.split('?')[0]
        if u=='http://app.test/i.html': return route.fulfill(status=200,body=HTML,content_type='text/html')
        f=os.path.join(S,u[16:]) if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        if not f or not os.path.exists(f): return route.abort()
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream')
    pg.route('**/*',r); pg.goto('http://app.test/i.html'); pg.wait_for_function('window.ok',timeout=60000)
    ids=pg.evaluate('CARS'); os.makedirs('out/icons',exist_ok=True)
    only=sys.argv[1:]
    for i,n in enumerate(ids):
        if only and n not in only: continue
        u,m,a=pg.evaluate('([i])=>shot(i)',[i]); im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA'); im.save(f'out/icons/{n}.png'); print(n,round(a,2),m[:200])
    b.close()
