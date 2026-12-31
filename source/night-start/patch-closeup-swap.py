"""python3 patch-closeup-swap.py <site>: a piece's simpler version stays until every part of its close-up version has been drawn once.
Since perf/mac-stutter, parts with a new shader wait their turn on computers; meanwhile the flowers of Pulse & Bloom, for one, stood there without petals. Needs perf/mac-stutter. Writes nothing unless every spot is found exactly once."""
import sys,re
S=sys.argv[1].rstrip('/')+'/';rd=lambda f:open(S+f,encoding='utf8').read();a,l=rd('art.js'),rd('load.js')
if 'gate.drawn' in a:sys.exit('already installed')
def sub(s,o,n,w):
    if s.count(o)!=1:sys.exit(f'{w}: spot not found once ({s.count(o)}), nothing written: {o[:60]}')
    return s.replace(o,n)
m=re.findall(r"^import \{([^}]*)\} from './load\.js';",a,re.M)
if len(m)!=1:sys.exit('art.js: import not found, nothing written')
if 'gate' not in m[0].split(','):a=a.replace("import {"+m[0]+"} from './load.js'","import {gate,"+m[0]+"} from './load.js'")
a=sub(a,"if(h!=!!P.hOn){P.hOn=h;P.hi.visible=h;P.near.visible=n&&!h}}","if(h!=!!P.hOn){P.hOn=h;P.hi.visible=h;P.near.visible=n&&!h;P.hWt=gate.on&&h}if(P.hWt&&P.hOn){P.hWt=!gate.drawn(P.hi);P.near.visible=n&&P.hWt}}",'art.js')
l=sub(l," // raw: how long the last frame took\n"," // has everything that shows in g been drawn at least once? Behind the camera nothing is drawn, so this waits until someone looks\n drawn(g){let y=true;g.traverseVisible(o=>{if(y&&o.isMesh)for(const m of[].concat(o.material))if(!FINE.has(m))y=false});return y},\n // raw: how long the last frame took\n",'load.js')
open(S+'art.js','w',encoding='utf8').write(a);open(S+'load.js','w',encoding='utf8').write(l);print('installed')
