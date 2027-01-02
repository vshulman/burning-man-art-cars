# python3 add.py <site folder>: adds this piece to art.js, once. Writes nothing if something doesn't fit
import sys,os,glob,re
S=sys.argv[1].rstrip('/');here=os.path.dirname(os.path.abspath(__file__));art=open(S+'/art.js').read();P=open(here+'/pieces.txt').read();F=open(here+'/surf.txt').read().strip()
def rep(a,b):
    global art
    if art.count(a)!=1:sys.exit(f'does not fit ({art.count(a)}): '+a[:80])
    art=art.replace(a,b)
i=re.search(r"id:'([^']+)'",P)[1]
if f"id:'{i}'" in art:sys.exit('already in')
rep("export const PIECES=[\n","export const PIECES=[\n"+P.rstrip('\n')+'\n')
F=''.join(x for x in re.findall(r'\w+:\[[^\]]*\],',F) if not re.search(r'[{,]'+x.split(':')[0]+r':\[',art));rep('const SURF={','const SURF={'+F)
for f in sorted(glob.glob(here+'/*.patch.py')):
    if os.path.basename(f)=='rays.patch.py' and ' rays(P,g){' in art:continue
    exec(open(f).read())
open(S+'/art.js','w').write(art)
for f in sorted(glob.glob(here+'/*.site.py')):exec(open(f).read())
print('added',i)
