#!/usr/bin/env python3
"""patch-phone-less-stutter.py <site folder> [undo]: phones and tablets get the Mac stutter fix, and distant cars fade in again.
For a site with perf/mac-stutter (install.py, computers-only.py, start-whole.py), with or without perf/loading-stage: live-next/10 to 12, try-out/site.
One step: it takes computers-only.py's condition out, keeps alpha to coverage on for distant cars from the first time they are drawn
(so Metal builds each material once), and makes ?pop=cars the normal way on phones. Everything is checked before anything is written.
Do not use together with patch-phone-car-fade.py, which is included. Computers run the same lines as before.
Compare on the same build: ?same=0&pop=old is the behaviour of 2026-12-31, 12:14 Pacific.
Real iPhone 14 and 14 Pro, first visits, 2.4 minutes at night (aws/results/round-2026-12-31-afternoon.txt): longest freeze 1.6 -> 0.7 s (medians),
time spent in freezes over a quarter second 18 -> 6 s. Measured on version 8, without loading-stage."""
import sys,os
T="matchMedia('(pointer:coarse)').matches||/iPhone|iPad|iPod|Android/.test(navigator.userAgent)||navigator.maxTouchPoints>1&&/Mac/.test(navigator.platform)||new URLSearchParams(location.search).has('phone')"
ALWAYS="""// the distant cars on phones: alpha to coverage on from the first time they are drawn, and for good, see patch-phone-less-stutter.py
export function always(r){if(pop!='cars')return;r.userData.cars=1;r.traverse(o=>{if(!o.isMesh||[].concat(o.material).some(m=>m.transparent))return;o.a2c=true;o.userData.a2c=1;const a=o.onBeforeRender,b=o.onAfterRender;
 o.onBeforeRender=function(R,...q){a.call(this,R,...q);const g=R.getContext();R.state.disable(g.SAMPLE_ALPHA_TO_COVERAGE);g.enable(g.SAMPLE_ALPHA_TO_COVERAGE)};o.onAfterRender=function(R,...q){const g=R.getContext();g.disable(g.SAMPLE_ALPHA_TO_COVERAGE);b.call(this,R,...q)}})}
const keepA2C="""
def one(f,a,b):return (f,[(a,b)])
P=[one('glow.js',"export const same=!/[?&]same=0\\b/.test(location.search)&&!("+T+");","export const same=!/[?&]same=0\\b/.test(location.search);"),
one('load.js',"on:!/[?&](gate|same)=0\\b/.test(location.search)&&!("+T+"),","on:!/[?&](gate|same)=0\\b/.test(location.search),"),
one('sky.js',"const keepA2C=!/[?&]same=0\\b/.test(location.search)&&!("+T+");",ALWAYS+"!/[?&]same=0\\b/.test(location.search);"),
one('sky.js',"/[?&]pop=(old|fade|haze)/","/[?&]pop=(old|fade|haze|cars)/"),
one('sky.js',"has('phone')?'old':'fade');","has('phone')?'cars':'fade');"),
one('sky.js',"if(pop=='old')return;const U=","if(pop=='old'||pop=='cars'&&!o.userData?.cars)return;const U="),
('sky.js',[("if(y){const a=o.onBeforeRender","if(y&&!o.userData.a2c){const a=o.onBeforeRender"),("if(y){o.a2c=keepA2C;const a=o.onBeforeRender","if(y&&!o.userData.a2c){o.a2c=keepA2C;const a=o.onBeforeRender")]),
one('app.js',"pop,enter,enterTick} from './sky.js'","pop,enter,enterTick,always} from './sky.js'"),
one('app.js',"s.visible=false;scene.add(c.root);","s.visible=false;always(c.root);scene.add(c.root);")]
undo='undo' in sys.argv[2:];S={}
for f,V in (P[::-1] if undo else P):
    p=os.path.join(sys.argv[1],f)
    if p not in S:S[p]=open(p,encoding='utf8',newline='').read()
    W=[(b,a) if undo else (a,b) for a,b in V];H=[(x,y) for x,y in W if S[p].count(x)==1]
    if len(H)!=1:sys.exit(f'{f}: found {[S[p].count(x) for x,_ in W]} times instead of once, NOTHING written: {W[0][0][:80]}')
    S[p]=S[p].replace(*H[0])
for p,s in S.items():open(p,'w',encoding='utf8',newline='').write(s)
print('undone' if undo else 'done')
