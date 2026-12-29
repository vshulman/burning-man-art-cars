import sys
from shot import run
W,H,m=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1'
run([('u0',"(()=>{const A=__app;A.set(21.8);for(let i=0;i<4;i++)A.tick(.04)})()"),('u1',"(()=>{const A=__app;document.querySelector('#row .on .alt').click();for(let i=0;i<12;i++)A.tick(.04);document.querySelector('#perfb').click();document.querySelectorAll('#pr button')[0].click();A.tick(.02)})()"),
('u2',"(()=>{const A=__app;document.querySelector('#go').click();for(let i=0;i<4;i++)A.tick(.04);const b=[...document.querySelectorAll('#pr button')];b.forEach(x=>x.click());A.tick(.02);return [A.state.sheen,b.map(x=>x.textContent)]})()")],W,H,m,'?still#el-pulpo-mecanico')
