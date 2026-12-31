# python3 add.py <site folder>: Paraluna into art.js and tour.js, its crowd into people.js, night.js, app.js and lying.js. Run once. Writes nothing if something doesn't fit
import sys,os,re
sys.dont_write_bytecode=True
S=sys.argv[1].rstrip('/');here=os.path.dirname(os.path.abspath(__file__));art=open(S+'/art.js').read();P=open(here+'/pieces.txt').read()
def need(c,m):
    if not c:sys.exit('does not fit: '+m)
need("id:'paraluna'" not in art,'already in');need(art.count("export const PIECES=[\n")==1,'PIECES')
sys.path.insert(0,here);from disc import disc;from lyp import crowd
tour=open(S+'/tour.js').read();need(tour.count(',BEST={')==1,'BEST in tour.js');tour=tour.replace(',BEST={',",BEST={paraluna:'night',")
art=disc(art.replace("export const PIECES=[\n","export const PIECES=[\n"+P),need)
files=crowd(S,need)
files['art.js']=art;files['tour.js']=tour;files['lying.js']=open(here+'/lying.js').read()
for f,t in files.items():open(S+'/'+f,'w').write(t)
print('added paraluna;',', '.join(sorted(files)))
