"""python3 install.py <site> [undo]: driving keys never stay held down after leaving the page and coming back. app.js only. See README.md."""
import sys
f=sys.argv[1].rstrip('/')+'/app.js';s=open(f,encoding='utf8').read();u=len(sys.argv)>2
R=[("if(state.mode=='drive'||e.code=='Space')e.preventDefault();keys[K[e.code]]=1;if(tour.on&&K[e.code]!='fire')setTour(false)}if(e.repeat)return;",
"if(state.mode=='drive'||e.code=='Space')e.preventDefault();if(!e.metaKey&&!e.ctrlKey&&!e.altKey){keys[K[e.code]]=1;inp.touch=false;if(tour.on&&K[e.code]!='fire')setTour(false)}}if(e.repeat)return;"),
("addEventListener('keyup',e=>{if(K[e.code])keys[K[e.code]]=0});addEventListener('blur',()=>{for(const k in keys)keys[k]=0;inp.fire=false});",
"""// Leaving the page or a shortcut can swallow the moment a key is let go. Shift is the handbrake and stronger than every engine: left on, the car stands still whatever is pressed.
// So everything is let go with Cmd, Ctrl, Alt and on leaving, and Shift counts only while the browser says it is down
addEventListener('keyup',e=>{if(K[e.code])keys[K[e.code]]=0});{const off=()=>{for(const k in keys)keys[k]=0;inp.fire=false};addEventListener('blur',off);document.addEventListener('visibilitychange',off);for(const t of['keydown','keyup','pointermove','pointerdown'])addEventListener(t,e=>{if(e.metaKey||e.ctrlKey||e.altKey)off();else if(e.shiftKey===false)keys.hb=0},true)}""")]
for a,b in R:
    if u:a,b=b,a
    if s.count(b)==1 and s.count(a)==0:continue
    assert s.count(a)==1,'app.js not as expected, nothing changed'
    s=s.replace(a,b)
open(f,'w',encoding='utf8').write(s);print('undone' if u else 'done')
