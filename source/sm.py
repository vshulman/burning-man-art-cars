# chimney smoke while driving: sm.py <prefix> <time> <dt frames>
import sys
from shot import run
p,t=sys.argv[1:3]
js="""(()=>{document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;A.set(%s);A.setMode('drive');A.blendDone();A.keys.up=1;A.quick=0;for(let i=0;i<110;i++){A.quick=i%%4?1:0;A.tick(.05)}A.quick=0;A.tick(.02);return A.S.v})()"""%t
run([(p,js)],900,560,q='?still#neverwas-haul')
