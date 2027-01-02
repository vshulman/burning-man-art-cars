# python3 install.py <copy of the site>: gentler full moon, and Random never picks it (it stays in settings). Only moon.js, run once. Undo: 1.55 and 1.6 back
import sys
p=sys.argv[1]+'/moon.js';s=open(p).read()
for a,b in(("full:{k:1,lt:1.55,","full:{k:1,lt:.6,"),("es:0,sky:1.6,","es:0,sky:1.28,"),
 ("const ORDER=['crescent','half','full','none']","const ORDER=['crescent','half','none']")):
    if s.count(a)!=1:sys.exit('not found, nothing changed: '+a)
    s=s.replace(a,b)
open(p,'w').write(s);print('softer full moon in')
