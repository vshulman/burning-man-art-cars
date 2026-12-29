import sys
from shot import run
p,t,*cs=sys.argv[1:]
js="""(async()=>{document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;A.set(%s);A.setMode('show');A.blendDone();A.orb.autoRotate=false;for(let i=0;i<8;i++)A.tick(.04)})()"""%t
for c in cs: run([(p+c,js)],600,400,q='?still#'+c)
