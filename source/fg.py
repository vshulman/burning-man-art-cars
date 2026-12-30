import sys
from shot import run
p,g,q,mob=sys.argv[1:5]
js="""(async()=>{const A=__app;while(!A.fl.ready)await new Promise(r=>setTimeout(r,200));document.querySelector('#load')?.remove();document.querySelectorAll('.ui,.shade').forEach(e=>e.style.display='none');A.set(21.8);A.setAir(1);A.setMode('show');A.blendDone();A.orb.autoRotate=false;const b=document.querySelector('[data-q=fgrade]');while(b.querySelector('b').textContent!='%s')b.click();A.freecam=[0,4.5,17,6.5,60];A.keys.fire=1;A.quick=1;for(let i=0;i<30;i++)A.tick(.05);A.quick=0;for(let i=0;i<4;i++)A.tick(.03);return [A.fl.level,A.fl.bright,A.fl.list.length]})()"""%g
run([(p,js)],*((390,760,True) if mob=='1' else (900,560)),q='?still'+q+'#el-pulpo-mecanico')
