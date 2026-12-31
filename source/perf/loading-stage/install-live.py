#!/usr/bin/env python3
"""For the live line (live-next/<n>-before-size): the new loading (before-drive), the close start (follow-start) and the longer "Loading playa..." (loading-stage) in one go, without the try-out's switches.
python3 install-live.py <site folder> [undo], then playa-size/patch-size.py. Works on a copy and writes only if every step fits.
Two lines were changed later by fire-first and side-view; they are put back for a moment, so the older packages find what they expect."""
import sys,os,shutil,subprocess,tempfile
site=sys.argv[1];undo='undo' in sys.argv[2:];P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
if os.path.exists(site+'/size.js'): sys.exit('nothing written: goes in before the larger playa')
T=tempfile.mkdtemp();F=[f for f in os.listdir(site) if f.endswith(('.js','.html'))]
for f in F: shutil.copy(os.path.join(site,f),T)
def swap(a,b):
    p=T+'/app.js';s=open(p,encoding='utf8').read()
    if s.count(a)!=1: sys.exit('nothing written: app.js has %d times %s'%(s.count(a),a))
    open(p,'w',encoding='utf8').write(s.replace(a,b))
def run(n):
    r=subprocess.run([sys.executable,P+'/'+n+'/install.py',T]+(['undo'] if undo else []),capture_output=True,text=True);print(n,r.stdout.strip()[:600],r.stderr[-300:])
    if r.returncode: sys.exit('nothing written')
A=("loadFar,people,()=>life","loadFar,lit,people,()=>life");B=("pit=cc.pitch*(show?.62:1)+(qv?cc.up:0);","pit=cc.pitch*(show?.62:1);")
if undo: run('loading-stage');swap(*A);swap(*B);run('follow-start');run('before-drive');swap(*A[::-1]);swap(*B[::-1])
else: swap(*A);swap(*B);run('before-drive');run('follow-start');swap(*A[::-1]);swap(*B[::-1]);run('loading-stage')
for f in os.listdir(T): shutil.copyfile(T+'/'+f,os.path.join(site,f))
if undo and os.path.exists(site+'/ahead.js'): os.remove(site+'/ahead.js')
print('undone' if undo else 'done')
