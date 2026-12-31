"""python3 loading-switch.py <site>: TRY-OUT ONLY. After perf/follow-start/install.py. Replaces the button of perf/before-drive/loading-switch.py by one with three choices: Loading: new / no close start / old."""
import sys
S=sys.argv[1];f=S+'/app.js';s=open(f,encoding='utf8').read()
import re
assert 'near_.on' in s and 'tour-switch' in s
s,n=re.subn(r"\n// loading-switch, try-out only.*?\},300\)\}\)\(\);\n","\n",s,flags=re.S);assert n<2 and 'loading-switch' not in s
open(f,'w',encoding='utf8').write(s.rstrip('\n')+"""
// loading-switch, try-out only: old or new loading before Drive. The page starts again with the choice
(async()=>{while(!document.body.classList.contains('ready'))await new Promise(r=>setTimeout(r,300));
 const K=['','&follow=0','&early=0'],N=['new','no close start','old'],at=Math.max(0,K.indexOf(window.__try||'')),b=el('button','ui');b.id='lsw';b.style.cssText=`${small?'left:calc(16px + var(--sl));top:calc(228px + var(--st))':'left:50%;translate:-50% 0;top:calc(112px + var(--st))'};display:none;z-index:4;height:44px;padding:0 14px;border-radius:22px;background:#1a100bd9;font-size:14px;font-weight:600;opacity:1;visibility:visible`;b.textContent='Loading: '+N[at];
 b.onclick=()=>{b.textContent='Starting again';try{sessionStorage.setItem('artcars-try',K[(at+1)%3])}catch(e){}location.reload()};document.body.append(b);setInterval(()=>{b.style.display=state.mode=='show'&&!tour.on?'':'none'},300)})();
""")
print('ok')
