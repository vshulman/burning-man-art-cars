# python3 add.py <site folder> [ids]: writes the pieces (all six, or only those named) into art.js and root.js of a folder before the size patch. Stops if a text does not fit
import sys,os,re
H=os.path.dirname(os.path.abspath(__file__));S=C=sys.argv[1].rstrip('/');ids=sys.argv[2:];art=open(S+'/art.js').read()
L=[l if l.endswith('\n') else l+'\n' for l in open(H+'/pieces.txt') if l.strip()];I=lambda l:re.search(r"id:'([^']+)'",l)[1]
bad=[i for i in ids if i not in map(I,L)]
if bad:sys.exit('unknown: '+' '.join(bad))
L=[l for l in L if not ids or I(l) in ids];twice=[I(l) for l in L if f"id:'{I(l)}'" in art]
if twice:sys.exit('already there: '+' '.join(twice))
def rep(a,b):
    global art
    if art.count(a)!=1:sys.exit(f'does not fit ({art.count(a)}): '+a[:80])
    art=art.replace(a,b)
rep("export const PIECES=[\n","export const PIECES=[\n"+''.join(L));rep('const SURF={','const SURF={'+open(H+'/surf6.txt').read().strip())
exec(open(H+'/code.py').read());open(S+'/art.js','w').write(art)
