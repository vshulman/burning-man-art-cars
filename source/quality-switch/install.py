#!/usr/bin/env python3
"""python3 install.py <site folder>: the picture quality switch (Auto, Low, Medium, High) left of the camera icon, an icon under the weather on phones, and the message about lower resolution.
After start-buttons/cog, iphone-perf/patch-phone-size-at-start.py and patch-phone-sharp-climb.py (works without those two as well), before playa-size/patch-size.py or after it.
Writes nothing if a spot has changed. To take it out, start from a copy without it."""
import sys,os,shutil
S=sys.argv[1].rstrip('/')+'/';H=os.path.dirname(os.path.abspath(__file__))+'/'
F={f:open(S+f,encoding='utf8').read() for f in('app.js','index.html','phone.js')}
if 'quality.js' in F['app.js']:sys.exit('already installed')
if 'cog-plank' not in F['index.html']:sys.exit('needs start-buttons/cog first. Nothing written')
start='startDpr' in F['app.js']
E=[
('app.js',"import {bloomOnly","import {makeQuality} from './quality.js';import {bloomOnly"),
# the Resolution row under Advanced goes: the slider does that now, and a stored choice would fight with it
('app.js',"for(const[k,,v]of PF)if(v[o[k]])mine[k]=Q[k]=o[k]","for(const[k,,v]of PF)if(k!='res'&&v[o[k]])mine[k]=Q[k]=o[k]"),
('app.js',"for(const[k,n,v]of PF){const b=el('button')","for(const[k,n,v]of PF){if(k=='res')continue;const b=el('button')"),
# Auto only works while Auto is chosen
('app.js'," if(!qv('res')){"," quality.tick(raw);if(!qv('res')&&pick=='auto'){"),
('app.js',"if(!qv('res'))dpr=%s();resize()}fl.setBright"%('startDpr' if start else 'topDpr'),"if(!qv('res'))dpr=pick=='low'||pick=='medium'?pickDpr(pick):%s();resize()}fl.setBright"%('startDpr' if start else 'topDpr')),
('app.js',"$('#max').onclick=()=>setMax(!maxed);","""// ---- the quality slider. auto: AutoRes and level() as above, and it goes on where it was. low: fewer pixels, no reflections, softer edges, two cars in detail, lighter fire, simpler far people.
// medium: a fixed, full picture with the usual effects. high: Max, everything at its highest. Rows a visitor set under Settings stay as they are, except on high
let pick='auto',ownA=null;const fullDpr=()=>Math.min(devicePixelRatio||1,dprCap),smallDpr=()=>up&&!up.off?UPK*fullDpr():Math.max(fullDpr()*.6,Math.min(1,devicePixelRatio||1)*.7);
function pickDpr(v){return v=='low'?(up&&!up.off?fullDpr()*.5:smallDpr()):up&&!up.off?Math.max(smallDpr(),fullDpr()*.8):fullDpr()}
function setPick(v){if(v==pick)return;if(pick=='auto')ownA={lite,dpr};pick=v;if(v=='high'){setMax(true);return}if(maxed)setMax(false);level(v=='auto'?ownA.lite:v=='low'?3:0);if(v=='low'){setQ('refl',0);applyQ()}dpr=v=='auto'?Math.min(ownA.dpr,topDpr()):pickDpr(v);resize();auto_.a.length=0;auto_.from=null;auto_.cap=9;auto_.good=0;auto_.hold=performance.now()+600}
// which level Auto comes closest to: mostly by how many pixels it draws, because that shows most. Phones without patch-phone-sharp-climb.py always draw one size on Auto, so there it says nothing
function nearLevel(){const k=dpr/fullDpr(),s=up&&!up.off;if(s&&typeof startDpr=='undefined')return null;return s?k<.65?'low':k<.9?'medium':'high':k<.8||lite>3?'low':lite<0&&k>.97?'high':'medium'}
const quality=window.__app.quality=makeQuality({pick:setPick,near:nearLevel,phone:small,calm,back:!!back,home:()=>canvas.focus({preventScroll:true}),lowered:ms=>state.mode=='drive'&&!tour.on&&(up&&!up.off?dpr<smallDpr()*1.03&&ms>28.5:dpr<fullDpr()*.87)});
$('#max').onclick=()=>quality.choose(maxed?'auto':'high');"""),
('app.js',"gauge();pace.fast=false;","gauge();quality.start();pace.fast=false;"),
('phone.js',"['Max graphics',on('#max'),'#max'],",""),
('index.html','aria-label="Camera, music and screen">','aria-label="Camera, music and screen"><div id="qy"><b>Quality</b><button id="qb" data-l="auto" aria-haspopup="true" aria-expanded="false" title="Picture quality: Auto"><svg viewBox="0 0 28 28" aria-hidden="true"></svg></button></div>'),
]
if F['app.js'].count("import {bloomOnly")!=1:E[0]=('app.js',"import {GroundLight","import {makeQuality} from './quality.js';import {GroundLight")
bad=[f'{f}: {F[f].count(a)} times: {a[:80]}' for f,a,b in E if F[f].count(a)!=1]
if bad:sys.exit('nothing written\n'+'\n'.join(bad))
for f,a,b in E:F[f]=F[f].replace(a,b)
# a block of its own, so that no other package takes it out along with its own styles
h=F['index.html'];i=h.index('</head>');F['index.html']=h[:i]+'<style id="qcss">'+open(H+'quality.css').read()+'</style>'+h[i:]
for f,s in F.items():open(S+f,'w',encoding='utf8').write(s)
shutil.copyfile(H+'quality.js',S+'quality.js')
print('installed')
