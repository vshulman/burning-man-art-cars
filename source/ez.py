import sys
from shot import run
p,e=sys.argv[1:3]
js="""(async()=>{const A=__app;while(!A.fl.ready)await new Promise(r=>setTimeout(r,200));document.querySelector('#load')?.remove();document.querySelectorAll('.ui,.shade').forEach(e=>e.style.display='none');A.set(21.8);A.setMode('show');A.blendDone();A.orb.autoRotate=false;A.fl.ease=%s;A.fl.setLevel(8);A.fl.pass.setSize(innerWidth*2,innerHeight*2);A.freecam=[0,4.5,17,6.5,60];A.keys.fire=1;A.quick=1;for(let i=0;i<30;i++)A.tick(.05);A.quick=0;for(let i=0;i<4;i++)A.tick(.03);return [A.fl.level,A.fl.ease,document.querySelector('[data-q=fgrade] b').textContent,A.gauge]})()"""%e
run([(p,js)],390,760,True,q='?still&phone#el-pulpo-mecanico')
