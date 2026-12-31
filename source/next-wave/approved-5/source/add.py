# python3 add.py <site folder> : adds pieces to a site that already has approved-1 (Coyote and the others). Run once. Writes nothing if something doesn't fit
import sys,os,re
sys.dont_write_bytecode=True
S=sys.argv[1].rstrip('/');here=os.path.dirname(os.path.abspath(__file__));art=open(S+'/art.js').read();root=open(S+'/root.js').read();P=open(here+'/pieces.txt').read()
def need(c,m):
    if not c:sys.exit('does not fit: '+m)
need("id:'coyote'" in art,'approved-1 is not in yet');need(art.count("export const PIECES=[\n")==1,'PIECES')
ids=re.findall(r"^ \{id:'([^']+)'",P,re.M);need(not[i for i in ids if f"id:'{i}'" in art],'already in')
need(os.path.exists(here+'/mirror.json'),'mirror.json')
sys.path.insert(0,here);from med import med
tour=open(S+'/tour.js').read();need(tour.count(',BEST={')==1,'BEST in tour.js')
if 'BEST={medusa:' not in tour:tour=tour.replace(',BEST={',",BEST={medusa:'night',")
m=re.search(r"CELL=\[8,(\d+)\]",root);need(m,'CELL in root.js')
art=art.replace("export const PIECES=[\n","export const PIECES=[\n"+P)
# the map of ground shade had 64 places and 59 were taken: room for 96
if int(m[1])<12:root=root.replace(m[0],'CELL=[8,12]')
art=med(art,need)
open(S+'/tour.js','w').write(tour);open(S+'/art.js','w').write(art);open(S+'/root.js','w').write(root);print('added',ids)
