"""python3 patch-intro-picture.py <site> [undo]: after patch-ride.py. The intro card's picture (garage.webp, 0.7 to 0.9 MB) is fetched when the card opens, not at every start. index.html only."""
import sys
f=sys.argv[1]+'/index.html';s=open(f,encoding='utf8').read()
a="#ti .pic{aspect-ratio:4/3;border-radius:8px;background-image:url(garage.webp);margin-bottom:18px}"
b="#ti .pic{aspect-ratio:4/3;border-radius:8px;margin-bottom:18px}#ti.on .pic,.touring #ti .pic{background-image:url(garage.webp)}"
if len(sys.argv)>2:a,b=b,a
assert s.count(a)==1,'not found, nothing changed'
open(f,'w',encoding='utf8').write(s.replace(a,b));print('done')
