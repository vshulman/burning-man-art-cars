#!/usr/bin/env python3
"""Smoother picture while "Loading playa..." shows: helper pictures were drawn with shaders nobody had prepared, and each time the page waited for every shader still in the browser's queue.
  1. the colored light of Dream Slide and Space Whale by day (art.js, shed)   2. the same at night (spill)    3. the long shadows of distant things (root.js, caster and folk)
  4. the wind that wears tracks away (tracks.js)   5. the glow of the Sonic Runway (runway.js)
They are built in the background now and drawn when they are ready, a moment later than before. Same picture.
python3 smoother/install.py <site folder> [undo], on the live line from live-next/12 on or on the try-out, before playa-size/patch-size.py. Writes nothing if a line has moved.
?late=0 : as before, on the same build. ?pace=full : without the gentler pace while the caption shows. Both together = live version 13"""
import sys,os
site=sys.argv[1];undo=len(sys.argv)>2 and sys.argv[2]=='undo'
E=[]
def e(f,a,b,n=1):E.append((f,a,b,n))
e('load.js',"const BUILT=new WeakSet();","""// a helper picture drawn in a scene of its own: its shaders are built in the background first, then go() draws it. While the page itself loads, at once. ?late=0 : always at once, as before
const LATE=!/[?&]late=0\\b/.test(location.search);export const later=(R,sc,cam,target,o,go,always)=>{if(!LATE||!smooth||pace.fast&&!always)go();else prebuild(R,sc,[cam,target],o,1).then(go)};
const BUILT=new WeakSet();""")
e('art.js',"import {Runway} from './runway.js';","import {Runway} from './runway.js';\nimport {later} from './load.js';")
e('art.js',"S.sc.clear();const x=new THREE.Mesh(o.geometry,S.bm);","S.sc.clear();if(!S.ok){S.from=null;if(!S.ask){S.ask=1;this.draw_(S.rt,1,()=>R.render(S.sc,S.cam));later(R,S.sc,S.cam,S.rt,new THREE.Mesh(o.geometry,S.bm),()=>S.ok=1)}if(!S.ok)return;S.from=o}const x=new THREE.Mesh(o.geometry,S.bm);")
e('art.js',"this.draw_(rt,0,()=>{for(const l of N){L.value.set(...l);R.render(sc,c)}});","this.draw_(rt,0,()=>R.render(new THREE.Scene(),c));later(R,sc,c,rt,x,()=>this.draw_(rt,0,()=>{for(const l of N){L.value.set(...l);R.render(sc,c)}}));")
e('root.js',"import {shared} from './sky.js';","import {shared} from './sky.js';\nimport {later} from './load.js';")
e('root.js',"this.mv.push([o,car]);this.cs.add(o)}else this.fs.add(o);this.stale=true}","this.mv.push([o,car]);this.add(this.cs,o)}else this.add(this.fs,o)}\n // the first of each kind waits for its shader, the others of that kind with it\n add(s,o,own){const k=own||(o.isInstancedMesh?'many':'one'),W=this.wt||(this.wt=new Map()),go=()=>{s.add(o);this.stale=true};let w=W.get(k);if(w===1)return go();if(w){w.push(go);return}W.set(k,w=[go]);later(this.R,s,this.fc,this.frs,o,()=>{W.set(k,1);for(const f of w)f()})}")
e('root.js',"o.frustumCulled=false;o.matrixAutoUpdate=false;this.cs.add(o)}}","o.frustumCulled=false;o.matrixAutoUpdate=false;this.add(this.cs,o,o.material)}}")
e('app.js',"let n=Math.floor(aS);aS-=n;if(!free&&n){n=now<aT?0:1}","let n=Math.floor(aS);aS-=n;if(SOFT&&near_.on){if(aP){aX+=(Math.max(0,raw-20)-aX)*.3;aP=0;aT=now+aX*.4}n=n&&now>=aT?1:0;if(n&&ahead_.ready.length)aP=1}if(!free&&n){n=now<aT?0:1}")
e('app.js',"aT=now+aX*(ahead_.due?4:10)","aT=now+aX*(ahead_.due?SOFT?3:4:10)")
e('ahead.js',"clearTimeout(h);ok()}}}})}","clearTimeout(h);ok()}}}this.ready.sort((a,b)=>!!b[6]-!!a[6])})} // what is built already moves up too, or it waits for everything else in that line")
e('ahead.js',"this.scan(at)}while(ask-->0&&","this.scan(at)}\n  while(ask>0&&this.wait.length&&this.wait[0][0]<-5e3){ask--;this.ask(this.wait.shift())} // what is about to appear asks even while forty others are open\n  while(ask-->0&&")
e('app.js',"for(const x of v)jobs.push(prebuild(R,scene,x,o))});jobs.push(prebuild(R,GL_.s,","for(const x of v)jobs.push(prebuild(R,scene,x,o,0,1))});jobs.push(prebuild(R,GL_.s,")
e('load.js',"new Promise(r=>{JOBS.push([a,r]);pump()})","new Promise(r=>{a[5]&&LATE?JOBS.unshift([a,r]):JOBS.push([a,r]);pump()})") # the people come last: their 130 or so jobs go below everything else, not on top
e('load.js',"pace.fast||!pace.max?build(...a)","pace.fast||!pace.max||LATE&&a[5]==2?build(...a)") # the fire's three shaders skip the queue, or its button comes on 5 s later
e('app.js',"prebuild(R,fireS,[cam,fl.pass.rt],fl.mesh)","prebuild(R,fireS,[cam,fl.pass.rt],fl.mesh,0,2)")
e('app.js',"prebuild(R,fireS,[cam,t],q._mesh)","prebuild(R,fireS,[cam,t],q._mesh,0,2)")
e('load.js',"for(const p of P)if(!p.isReady())return","for(const p of P)if(p.program&&!p.isReady())return") # one that was thrown away meanwhile never reports ready
e('app.js',"let aT=0,aX=0,aD=0;","let aT=0,aX=0,aD=0,aP=0;// while the caption shows: after each new thing a pause of 0.4 times what it cost. A whole pause was smoother still, but cars and people came 12 s later. ?pace=full : as before\nconst SOFT=!/[?&]pace=full\\b/.test(location.search);")
# the wind that wears tracks away draws its first strip just after the start; until its shader is there, no wind
e('tracks.js',"import * as THREE from 'three';","import * as THREE from 'three';\nimport {later} from './load.js';")
e('tracks.js',"this.fs=new THREE.Scene();this.fs.add(this.fm)}","this.fs=new THREE.Scene();this.fs.add(this.fm);later(this.R,this.fs,this.c,this.rt,this.fm,()=>this.fo=1,1)}if(!this.fo)return;")
# visible=undefined counts as visible: the hoops and their glow were drawn before their shaders were there
e('runway.js',"const show=this.ok&&on>.002&&d<900;","const show=!!this.ok&&on>.002&&d<900;")
# after 9 s without an answer the next draw went ahead and waited for everything still in the queue
e('load.js',"const end=performance.now()+9000;","const end=performance.now()+(LATE?30000:9000);")
src={};bad=[]
for f,a,b,n in E:
    p=os.path.join(site,f);src.setdefault(f,open(p,encoding='utf8',newline='').read());x,y=(b,a) if undo else (a,b)
    if not undo and b in src[f]: bad.append(f+' already has: '+b[:70]);continue
    if src[f].count(x)!=n: bad.append(f'{f}: found {src[f].count(x)} times, wanted {n}: {x[:90]}');continue
    src[f]=src[f].replace(x,y)
if bad: print('NOTHING WRITTEN');print('\n'.join(bad));sys.exit(1)
for f,s in src.items(): open(os.path.join(site,f),'w',encoding='utf8',newline='').write(s)
print('undone' if undo else 'installed',len(E),'edits in',', '.join(src))
