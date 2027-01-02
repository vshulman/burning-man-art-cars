# python3 add.py <site folder> [ids]: writes the pieces (all six, or only those named) into art.js and root.js of a folder before the size patch. Stops, and writes nothing, if a text does not fit
import sys,os,re
H=os.path.dirname(os.path.abspath(__file__));S=sys.argv[1].rstrip('/');ids=sys.argv[2:];art=open(S+'/art.js').read();ROOT=None
L=[l if l.endswith('\n') else l+'\n' for l in open(H+'/pieces.txt') if l.strip()];I=lambda l:re.search(r"id:'([^']+)'",l)[1]
bad=[i for i in ids if i not in map(I,L)]
if bad:sys.exit('unknown: '+' '.join(bad))
L=[l for l in L if not ids or I(l) in ids];twice=[I(l) for l in L if f"id:'{I(l)}'" in art]
if twice:print('already there, only its models are renewed: '+' '.join(twice));L=[l for l in L if I(l) not in twice]
def rep(a,b):
    global art
    if art.count(a)!=1:sys.exit(f'does not fit ({art.count(a)}): '+a[:80])
    art=art.replace(a,b)
SU=re.findall(r'(\w+):(\[[^\]]*\]),',open(H+'/surf6.txt').read());k=art.index('const SURF={');have=art[k:art.index('}',k)]
rep("export const PIECES=[\n","export const PIECES=[\n"+''.join(L));rep('const SURF={','const SURF={'+''.join(f'{n}:{v},' for n,v in SU if not re.search(r'[{,\s]'+n+':',have)))
exec(open(H+'/code.py').read());open(S+'/art.js','w').write(art)
if ROOT:open(S+'/root.js','w').write(ROOT)
print('added',*map(I,L))
