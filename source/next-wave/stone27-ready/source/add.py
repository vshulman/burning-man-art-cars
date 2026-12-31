# python3 add.py <site folder>: Stone 27 into art.js. Run once. Writes nothing if something doesn't fit
import sys,os
S=sys.argv[1].rstrip('/');here=os.path.dirname(os.path.abspath(__file__));art=open(S+'/art.js').read();P=open(here+'/pieces.txt').read()
def need(c,m):
    if not c:sys.exit('does not fit: '+m)
need("id:'stone27'" not in art,'already in');need(art.count("export const PIECES=[\n")==1,'PIECES');need(art.count('const SURF={')==1,'SURF')
art=art.replace("export const PIECES=[\n","export const PIECES=[\n"+P)
if 'stone:[' not in art:art=art.replace('const SURF={','const SURF={stone:[0,.16,.30,3.6],')
open(S+'/art.js','w').write(art);print('added stone27')
