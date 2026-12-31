#!/usr/bin/env python3
"""Drive pressed while the playa is still loading: the camera stays close to the car until the rest is there, with "Loading playa" and a bar. Runs after perf/before-drive/install.py.
python3 install.py <site folder> [undo]. Writes nothing if a line has moved. ?follow=0 plays without it, on the same build."""
import sys,os
site=sys.argv[1];undo=len(sys.argv)>2 and sys.argv[2]=='undo'
E=[]
def e(f,a,b,n=1):E.append((f,a,b,n))
# Drive pressed early: the far art goes on first, then the rest. Before, it waited behind the other cars and people and was complete only after 20 to 30 s
e('load.js',"export const lane=()=>{const l=","export const lane=first=>{const l=")
e('load.js',"LN.push(l);return l}","first?LN.unshift(l):LN.push(l);return l}")
e('art.js',"const l=lane();try{for(let P;P=L.shift();)","const l=lane(true);try{for(let P;P=L.shift();)")
e('app.js',"pace.idle=state.mode!='drive'||!!tour.hold;","follow(dt);pace.idle=state.mode!='drive'||!!tour.hold;")
e('app.js',"const VIEWS=['Showcase',","""// Drive pressed before the playa is there: the camera stays close to the car until the pieces in the distance stand. Whoever drives keeps the wheel all the time.
// After 12 s in any case. Loading faster in that time was tried: no sooner done, more stutter
const near_={on:false,k:0,t:0,max:12,ok:early&&!/[?&]follow=0\\b/.test(location.search+(window.__try||''))};
const playaIn=()=>art?Math.min(1,art.list.length/PIECES.length):0;
function follow(dt){const o=near_,b=$('#lpl');if(o.on){o.t+=dt;const p=playaIn();b.firstElementChild.firstElementChild.style.transform=`scaleX(${p.toFixed(3)})`;if(!behind||p>.99||o.t>o.max||state.mode!='drive'||tour.on){o.on=false;b.classList.remove('on')}}o.k+=((o.on&&!calm?1:0)-o.k)*(1-Math.exp(-dt*(o.on?3:.9)))}
const VIEWS=['Showcase',""")
e('app.js',"d=(cc.d*(show?1.06:1)+av*.10)*(wide<.8?1.3:1),pit=cc.pitch*(show?.62:1);","d=(cc.d*(show?1.06:1)*(1-.3*near_.k)+av*.10*(1-near_.k))*(wide<.8?1.3:1),pit=cc.pitch*(show?.62:1);")
e('app.js',"P.t.set(S.pos.x+fx*cc.lead,C.ty*1.1,S.pos.z+fz*cc.lead);","{const l=cc.lead*(1-.8*near_.k);P.t.set(S.pos.x+fx*l,C.ty*1.1,S.pos.z+fz*l)}")
e('app.js',"if(m=='drive'){traffic.start();","if(m=='drive'){if(near_.ok&&behind&&!tour.on&&playaIn()<.8){near_.on=true;near_.t=0;$('#lpl').classList.add('on')}traffic.start();")
e('index.html',"#aud{position:fixed;","#lpl{position:fixed;left:50%;bottom:calc(92px + var(--sb));transform:translateX(-50%);display:grid;gap:7px;justify-items:center;padding:9px 18px 11px;border-radius:12px;background:#140b0799;font:700 20px/1.1 'Barlow Condensed',sans-serif;white-space:nowrap;pointer-events:none;opacity:0;visibility:hidden;transition:opacity .6s,visibility .6s;z-index:3}#lpl.on{opacity:1;visibility:visible}#lpl i{order:2;width:120px;height:4px;border-radius:4px;background:#fbf1e240;overflow:hidden}#lpl b{display:block;height:100%;background:var(--hot);transform:scaleX(0);transform-origin:0 0;transition:transform .4s linear}@media(pointer:coarse){#lpl{bottom:calc(300px + var(--sb))}}@media(max-height:560px){#lpl{bottom:auto;top:calc(64px + var(--st))}}\n#aud{position:fixed;")
e('index.html','<button id="map" class="ui d"></button>','<div id="lpl" role="status"><i><b></b></i><span>Loading playa</span></div><button id="map" class="ui d"></button>')
e('index.html','#load,#hear,#dip,#aud','#load,#lpl,#hear,#dip,#aud')
src={};bad=[]
for f,a,b,n in E:
    p=os.path.join(site,f);src.setdefault(f,open(p,encoding='utf8').read());x,y=(b,a) if undo else (a,b)
    if not undo and b in src[f] and b!=a: bad.append(f+' already has: '+b[:70]);continue
    if src[f].count(x)!=n: bad.append(f'{f}: found {src[f].count(x)} times, wanted {n}: {x[:90]}');continue
    src[f]=src[f].replace(x,y)
if bad: print('NOTHING WRITTEN');print('\n'.join(bad));sys.exit(1)
for f,s in src.items(): open(os.path.join(site,f),'w',encoding='utf8').write(s)
print('undone' if undo else 'installed',len(E),'edits in',', '.join(src))
