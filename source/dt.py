# dust: dt.py <prefix> <car> <time> <storm 0|1> [thump]
import sys
from shot import run
p,car,t,st=sys.argv[1:5];th=len(sys.argv)>5
js="(()=>{document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;A.set(%s,%s);A.setMode('show');A.blendDone();A.orb.autoRotate=false;A.quick=1;for(let i=0;i<40;i++)A.tick(.05);%s A.quick=0;for(let i=0;i<8;i++)A.tick(.03);})()"%(t,st,"for(let k=0;k<4;k++){A.thump(A.rig,18);for(let i=0;i<10;i++)A.tick(.05)}A.thump(A.rig,18);" if th else "")
run([(p,js)],900,560,q='?still#'+car)
