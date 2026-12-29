# ground light: gt.py <prefix> <car> <las 0|1> <sheen> [time]
import sys
from shot import run
p,car,las,sh=sys.argv[1:5];t=sys.argv[5] if len(sys.argv)>5 else 21.8
js="(()=>{document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;A.set(%s);A.setMode('show');A.blendDone();A.orb.autoRotate=false;A.state.las=%s;A.state.sheen=%s;A.quick=1;for(let i=0;i<100;i++)A.tick(.05);A.quick=0;for(let i=0;i<8;i++)A.tick(.02);})()"%(t,las,sh)
run([(p,js)],900,560,q='?still#'+car)
