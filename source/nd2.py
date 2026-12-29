# new dust: nd.py <prefix> <car> <time> <freecam|-> <js after drive>
import sys
from shot import run
p,car,t,c,x=sys.argv[1:6]
js="""(async()=>{document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;while(!A.fl.ready)await new Promise(r=>setTimeout(r,200));
A.set(%s);A.setMode('drive');A.blendDone();%s A.orb.autoRotate=false;A.keys.up=1;%s;A.setQ0;A.quick=0;for(let i=0;i<60;i++){if(i==20)A.keys.left=1;A.tick(.045)}return [A.S.v,A.kd.live,A.kd.on]})()"""%(t,'' if c=='-' else 'A.freecam=[%s];'%c,x)
run([(p,js)],900,560,q='?still#'+car)
