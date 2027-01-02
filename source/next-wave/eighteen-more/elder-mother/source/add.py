# python3 add.py <site folder>: puts this piece into art.js. Run once. Writes nothing if something doesn't fit
import sys,os,json
S=sys.argv[1].rstrip('/');here=os.path.dirname(os.path.abspath(__file__));art=open(S+'/art.js').read();P=open(here+'/pieces.txt').read();sf=json.load(open(here+'/surfaces.json'))
def rep(a,b):
    global art
    if art.count(a)!=1:sys.exit(f'does not fit ({art.count(a)}): '+a[:80])
    art=art.replace(a,b)
id=P.split("id:'")[1].split("'")[0]
if f"id:'{id}'" in art:sys.exit('already in')
rep("export const PIECES=[\n","export const PIECES=[\n"+P)
for k,v in sf.items():
    if f'{k}:[' not in art[art.index('const SURF={'):].split('};')[0]:rep('const SURF={','const SURF={'+f'{k}:{json.dumps(v)},'.replace(' ',''))
if os.path.exists(here+'/extra.py'):exec(open(here+'/extra.py').read())
open(S+'/art.js','w').write(art);print('added',id)
