import sys
from shot import run
q,t,n=sys.argv[1:4]
js="(()=>{document.querySelector('#load')?.remove();document.querySelectorAll('.ui,.shade').forEach(e=>e.style.display='none');const A=__app;A.set(%s);A.setMode('drive');A.blendDone();A.S.pos.set(3,0,34);A.S.h=.3;A.freecam=[%s];for(let i=0;i<14;i++)A.tick(.03);return A.R.info.render.triangles})()"%(t,'-2,3,17,9,60')
run([(n,js)],900,560,q='?still'+q+'#golden-mean')
