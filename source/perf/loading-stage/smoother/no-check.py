#!/usr/bin/env python3
"""no-check.py <site before the size patch> [undo]. three.js no longer asks the graphics driver for an error log after each new shader. On a Mac that question made the page wait about 0.1 s each time.
Nothing looks different. ?chk=1 asks again, for tests of new shaders. Changes load.js, installs before or after install.py."""
import sys,os
f=os.path.join(sys.argv[1],'load.js');t=open(f,encoding='utf-8').read()
a="function build(R,scene,[cam,target],o,solo){";b=a+"R.debug.checkShaderErrors=CHK;"
c="// The first use of a new shader makes the page wait";d="const CHK=/[?&]chk=1\\b/.test(location.search);\n"+c
E=[(a,b),(c,d)]
if 'undo' in sys.argv[2:]:E=[(y,x) for x,y in E]
elif 'checkShaderErrors' in t:sys.exit('already in, nothing written')
for x,y in E:
    if t.count(x)!=1:sys.exit(f'{t.count(x)}x {x[:50]!r}, nothing written')
    t=t.replace(x,y)
open(f,'w',encoding='utf-8').write(t);print('undone' if 'undo' in sys.argv[2:] else 'installed')
