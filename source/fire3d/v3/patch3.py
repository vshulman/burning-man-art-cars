# Fire grades and the speed test. usage: patch3.py <site folder>. Edits app.js and index.html by exact text.
import sys
def ed(f,pairs):
    p=sys.argv[1]+'/'+f;s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,('missing',f,a[:80]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('app.js',[
 ("['fireq','Fire detail',[['Low',11],['Medium',16],['High',26]]]","['fireq','Fire grade',[['3',3],['5',5],['6',6],['7',7],['8',8],['9',9],['10',10]]]"),
 ("fireq:low?0:1,","fireq:low?0:2,"),
 ("fl.m.uniforms.uSt.value=qv('fireq');{const q=Q.fireq;fl.scale=[.45,.6,.9][q];fl.floor=[400,600,900][q];fl.thin=[.6,.67,1][q]}","setFire(qv('fireq'));"),
 ("$('#pdone').onclick=()=>$('#perfb').click();","""$('#pdone').onclick=()=>$('#perfb').click();
// grades 9 and 10 play a finer flame, fetched the first time one of them is chosen
let fineP=null;const fine=()=>fineP||(fineP=fl.load('models/flame-fine.json').then(()=>{uFT.value=fl.sheet}));function setFire(g){if(g>=9&&!fl.fine){fine().then(applyQ).catch(console.error);g=8}fl.setLevel(g)}
// times whole frames, drawn and waited for, with no fire and with each grade, where the visitor is standing
async function fireTest(){const b=$('#ftest'),out=$('#fres'),gl=R.getContext(),px=new Uint8Array(4),rows=[],was=paused,W=Math.round(innerWidth*dpr),Hh=Math.round(innerHeight*dpr);if(b.disabled)return;b.disabled=true;paused=true;out.hidden=false;out.textContent='Testing, about 20 seconds';
 try{await fine();const N=window.__app.ftn||110,run=async(g,on)=>{if(g){fl.setLevel(g);fl.pass.setSize(innerWidth*dpr,innerHeight*dpr)}const T=[];for(let i=0;i<N;i++){inp.fire=on;const t=performance.now();R.info.reset();tick(1/60);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);if(i>=N*.6)T.push(performance.now()-t);if(i%12==11)await new Promise(r=>setTimeout(r))}T.sort((x,y)=>x-y);return T[T.length>>1]};
  await run(6,true);const lit=fl.list.length;rows.push(['No fire',await run(0,false)]);for(const g of[3,5,6,7,8,9,10]){rows.push(['Grade '+g,await run(g,true)]);out.textContent='Testing, grade '+g+' done'}
  const e=gl.getExtension('WEBGL_debug_renderer_info'),base=rows[0][1];out.textContent=(lit?'':'This car has no flames. Pick El Pulpo and test again.\\n')+rows.map(([n,m],i)=>n.padEnd(9)+m.toFixed(1).padStart(6)+' ms'+(i?'  +'+Math.max(0,m-base).toFixed(1):'')+'  '+Math.round(1000/m)+' fps').join('\\n')+'\\n'+W+' x '+Hh+', '+lit+' flames, '+CARS[state.sel].id+'\\n'+(e?gl.getParameter(e.UNMASKED_RENDERER_WEBGL):'');navigator.clipboard?.writeText(out.textContent).catch(()=>{})}
 catch(x){out.textContent='Test failed: '+x.message}inp.fire=false;paused=was;b.disabled=false;applyQ()}
$('#ftest').onclick=fireTest;"""),
])
ed('index.html',[
 ('<button id="pdone" class="alt">Done</button>','<button id="ftest" class="alt" style="width:100%;height:44px;margin:8px 0 0">Test fire speed</button><pre id="fres" hidden style="margin:8px 0 0;font:500 12px/1.5 ui-monospace,Menlo,monospace;white-space:pre-wrap;user-select:text;-webkit-user-select:text"></pre><button id="pdone" class="alt">Done</button>'),
])
