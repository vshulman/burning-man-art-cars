# mt.py <prefix> <car> <time> <wet 0|1> <mode show|row|drive>
import sys
from shot import run
p,car,t,w,m=sys.argv[1:6]
js="(()=>{document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;A.set(%s);A.setAir(%s);A.setMode('%s');A.blendDone();A.orb.autoRotate=false;if('%s'=='drive')A.keys.up=1;A.quick=1;for(let i=0;i<90;i++)A.tick(.05);A.quick=0;A.set(%s);for(let i=0;i<8;i++)A.tick(.04);return [A.mud.wet,A.state.wind,A.state.dust]})()"%(t,'3' if w=='1' else '1',m,m,t)
run([(p,js)],900,560,q='?still#'+car)
