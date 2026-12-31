#!/usr/bin/env python3
"""patch-phone-shader-queue.py <site folder> [undo]: phones build shaders a few at a time once the game runs, not up to about 60 in one go.
Real iPhones (aws/results/fz-*) froze 4 to 6 s when the light cars were built: prebuild() gave up after 9 s with shaders still in the phone's own
queue, and the next thing drawn waited for that whole queue. Now at most three are waiting there, the newest request first.
Loading before the start and computers stay as they are. Same picture; the light cars can show a few seconds later."""
import sys
P={'load.js':[("export function prebuild(R,scene,[cam,target],o){","""// pace.max: how many of these may be under way at once while the game runs (phones), 0 for no limit. The rest wait here, the newest goes first
const JOBS=[];let busy=0;const pump=()=>{while(busy<pace.max&&JOBS.length){const[a,r]=JOBS.pop();busy++;build(...a).then(()=>{busy--;r();pump()})}};
export const prebuild=(...a)=>pace.fast||!pace.max?build(...a):new Promise(r=>{JOBS.push([a,r]);pump()});
function build(R,scene,[cam,target],o){"""),
("neu&&!pace.fast?300:0","neu&&!pace.fast?pace.max?60:300:0")],
'app.js':[("async function boot(){pace.fast=true;","async function boot(){pace.fast=true;pace.max=small?3:0;")]}
undo=sys.argv[2:]==['undo'];out={}
for n,L in P.items():
    s=open(sys.argv[1]+'/'+n,encoding='utf8').read()
    for a,b in L:
        if undo:a,b=b,a
        if s.count(a)!=1 or (not undo and s.count(b)):sys.exit(f'{n}: found {s.count(a)} times, nothing written: {a[:60]}')
        s=s.replace(a,b)
    out[n]=s
for n,s in out.items():open(sys.argv[1]+'/'+n,'w',encoding='utf8').write(s)
print('undone' if undo else 'done')
