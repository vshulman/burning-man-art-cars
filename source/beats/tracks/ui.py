import sys
from shot import run
k=sys.argv[1]
W="const A=__app,w=ms=>new Promise(r=>setTimeout(r,ms)),b=document.querySelector('#trk'),D=()=>{const M=A.snd.music,x=M&&M.lead&&M.decks.find(d=>d.key==M.lead);return[b.dataset.n,b.className,x&&x.track,x&&x.name,x&&x.C&&Math.round(x.C.bpm),x&&+x.vol.gain.value.toFixed(2),b.querySelector('span').textContent]};"
clash="""(()=>{const a=document.querySelector('#trk').getBoundingClientRect(),o=[];for(const e of document.querySelectorAll('button,#time,h1,#map,#fpsx,#sw')){if(e.id=='trk'||!e.offsetWidth||getComputedStyle(e).visibility=='hidden')continue;const c=e.getBoundingClientRect();if(Math.min(a.right,c.right)-Math.max(a.left,c.left)>2&&Math.min(a.bottom,c.bottom)-Math.max(a.top,c.top)>2)o.push(e.id||e.title||e.tagName)}return[[a.left,a.top,a.width,a.height].map(Math.round),o]})()"""
if k=='logic':
    run([('_logic',"(async()=>{%sconst o=[];b.click();await w(2500);o.push(D());for(let i=0;i<4;i++){b.click();await w(1800);o.push([A.state.track,...D()])}A.goTime('night');await w(4500);o.push(['night',A.state.track,...D()]);A.goTime('sunrise');await w(5000);o.push(['sunrise',...D()]);b.click();await w(1500);b.click();await w(1500);A.goTime('sunset');await w(5000);o.push(['picked bass then sunset',A.state.track,...D()]);document.querySelector('#mus').click();await w(1000);o.push(['music off',...D()]);b.click();await w(1500);o.push(['on again',...D()]);return o})()"%W)],320,200,q='?low')
else:
    w,h,m={'desk':(1280,720,False),'phone':(390,760,True),'land':(844,390,True)}[k]
    s="(async()=>{%sA.setMode('%s');await w(2500);b.click();b.click();await w(500);return %s})()"
    run([(k+'-show',s%(W,'show',clash)),(k+'-drive',s%(W,'drive',clash)),(k+'-row',s%(W,'row',clash))],w,h,mobile=m)
