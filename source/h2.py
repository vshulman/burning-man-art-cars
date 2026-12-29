import sys,glob
from playwright.sync_api import sync_playwright
src=open('/root/site/hdr.js').read().replace("dev.lost.then(()=>{","dev.lost.then(i=>{console.log('LOST',i.reason,i.message);")
html="<body style='margin:0;background:#333'><canvas id=c width=600 height=300></canvas><script type=module src=t.js></script>"
t="""import {makeHDR} from './hdr.js';const c=document.querySelector('#c'),g=c.getContext('webgl2');const paint=()=>{g.enable(g.SCISSOR_TEST);for(let i=0;i<12;i++){g.scissor(i*50,0,50,300);const v=Math.pow(i/11,1);g.clearColor(v,v*.5,v*.25,1);g.clear(g.COLOR_BUFFER_BIT)}};
let dv,tex;const rq=GPUAdapter.prototype.requestDevice;GPUAdapter.prototype.requestDevice=async function(){dv=await rq.call(this);dv.addEventListener('uncapturederror',e=>console.log('GPUERR',e.error.message));return dv};const gc=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(k,...a){return k=='webgpu'?{configure(){tex=dv.createTexture({size:[600,300],format:'rgba16float',usage:17})},getCurrentTexture:()=>tex}:gc.call(this,k,...a)};
try{const h=await makeHDR(c);paint();h.draw();await new Promise(r=>requestAnimationFrame(r));paint();h.draw();{const b=dv.createBuffer({size:4864*300,usage:9}),e=dv.createCommandEncoder();e.copyTextureToBuffer({texture:tex},{buffer:b,bytesPerRow:4864},[600,300]);dv.queue.submit([e.finish()]);await b.mapAsync(1);const a=new Uint16Array(b.getMappedRange()),hf=v=>{const s=v>>10&31,m=v&1023;return s?(1+m/1024)*2**(s-15):m/1024*2**-14};console.log([0,3,6,9,11].map(i=>[0,1,2].map(k=>hf(a[150*2432+(i*50+25)*4+k]).toFixed(3)).join('/')).join('  '))}}catch(e){console.log('EX',e.message)};window.done=1"""
for args in (['--enable-unsafe-webgpu','--use-webgpu-adapter=swiftshader'],['--enable-unsafe-webgpu','--use-webgpu-adapter=swiftshader','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']):
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=args);pg=b.new_page(viewport=dict(width=600,height=620));pg.on('console',lambda m:print(m.type,m.text[:500]))
    F={'':(html,'text/html'),'t.js':(t,'text/javascript'),'hdr.js':(src,'text/javascript')}
    pg.route('**/*',lambda r:(lambda k:r.fulfill(status=200,body=F[k][0],content_type=F[k][1]) if k in F else r.abort())(r.request.url.split('localhost/')[1]))
    print(b.version);pg.goto('http://localhost/')
    try: pg.wait_for_function('window.done',timeout=15000)
    except Exception as e: print('timeout')
    pg.wait_for_timeout(500);pg.screenshot(path='out/h2.png');b.close()
