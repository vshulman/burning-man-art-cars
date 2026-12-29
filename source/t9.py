# click through all cars on the rail, twice; then drive the last one
from shot import run
C="new Promise(async r=>{const b=[...document.querySelectorAll('button')].filter(x=>x.textContent.includes('%s'))[0];b.click();const t=performance.now();while((document.querySelector('#go').disabled)&&performance.now()-t<60000)await new Promise(q=>setTimeout(q,100));const A=__app;A.set(21.8);for(let i=0;i<3;i++){A.quick=i<2;A.tick(.03)}A.quick=0;A.tick(.001);r({n:document.querySelector('#nm').textContent,go:document.querySelector('#go').textContent,vis:Object.entries(A.rigs).map(([k,x])=>k+':'+x.body.visible),sec:+((performance.now()-t)/1000).toFixed(1)})})"
N=['Robot Heart','El Pulpo','Mayan','Golden','Robot Heart']
run([(f'sw{i}',C%n) for i,n in enumerate(N)],700,440,q='?still')
