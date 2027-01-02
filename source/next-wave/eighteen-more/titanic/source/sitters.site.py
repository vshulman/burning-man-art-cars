# people sitting on art: sitters.js and one call in night.js, once (S = site folder)
import shutil,os
n=open(S+'/night.js').read()
if 'sitters(F,e,dt)' not in n:
    for a,b in(("import{Lying}from'./lying.js';","import{Lying}from'./lying.js';\nimport{sitters}from'./sitters.js';"),("this.o.ride?.(F,e,dt);","this.o.ride?.(F,e,dt);sitters(F,e,dt);")):
        if n.count(a)!=1:raise SystemExit('night.js does not fit: '+a)
        n=n.replace(a,b)
    open(S+'/night.js','w').write(n)
shutil.copy(here+'/sitters.js',S+'/sitters.js')
