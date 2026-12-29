# hard braking: br.py <prefix> <car> <time> <air> 
import sys
from shot import run
p,car,t,air=sys.argv[1:5]
js="""(()=>{document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;A.set(%s);A.setAir(%s);A.setMode('drive');A.blendDone();A.keys.up=1;A.quick=1;for(let i=0;i<110;i++)A.tick(.05);const v=A.S.v;A.keys.up=0;A.keys.down=1;let m=0,n=0;const R=()=>A.rigs[A.state.sel];for(let i=0;i<11;i++){A.quick=i<9;A.tick(.04);const d=R().dig||0;m=Math.max(m,d);if(d>0)n++}A.quick=0;A.tick(.02);return [v,A.S.v,m,n,A.mud.wet]})()"""%(t,air)
run([(p,js)],900,560,q='?still#'+car)
