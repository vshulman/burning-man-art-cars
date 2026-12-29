# vt.py <prefix> <car> <time> x y z ty fov [js]
import sys
from shot import run
p,car,t=sys.argv[1:4];f=sys.argv[4:9];x=sys.argv[9] if len(sys.argv)>9 else ''
js="(()=>{document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;A.set(%s);A.setMode('show');A.blendDone();A.freecam=[%s];%s for(let i=0;i<12;i++)A.tick(.03);})()"%(t,','.join(f),x)
run([(p,js)],900,560,q='?still#'+car)
