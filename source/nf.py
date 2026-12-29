# new fire: nf.py <prefix> <car> <time> <wet> <freecam|-> <mode>
import sys
from shot import run
p,car,t,w,c,m=sys.argv[1:7]
js="""(async()=>{document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;while(!A.fl.ready)await new Promise(r=>setTimeout(r,200));
A.set(%s);A.setAir(%s);A.setMode('%s');A.blendDone();%s A.orb.autoRotate=false;if('%s'=='drive')A.keys.up=1;A.quick=1;for(let i=0;i<30;i++)A.tick(.05);A.keys.fire=1;for(let i=0;i<34;i++)A.tick(.05);A.quick=0;A.set(%s);for(let i=0;i<5;i++)A.tick(.04);return [A.fl.list.length,A.fl.lum,A.mud.wet]})()"""%(t,'3' if w=='1' else '1',m,'' if c=='-' else 'A.freecam=[%s];'%c,m,t)
run([(p,js)],900,560,q='?still#'+car)
