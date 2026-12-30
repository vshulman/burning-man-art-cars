import sys
from shot import run
p,w,h,m,q=sys.argv[1:6]
js="""(async()=>{const A=__app;while(!A.fl.ready)await new Promise(r=>setTimeout(r,200));document.querySelector('#load')?.remove();A.setMode('show');A.blendDone();document.querySelector('#hdrb').hidden=false;document.querySelector('#perfb').click();document.querySelector('#adv summary').click();for(let i=0;i<4;i++)A.tick(.05);const r=[...document.querySelectorAll('#perf button')].map(b=>b.innerText.replace(/\\s+/g,' ')),P=document.querySelector('#perf').getBoundingClientRect();P.x;return [r,A.fl.level,A.fl.bright,A.gauge,P.top,P.bottom,innerHeight,document.querySelector('#adv').open]})()"""
run([(p,js)],int(w),int(h),m=='1',q='?still'+q+'#golden-mean')
