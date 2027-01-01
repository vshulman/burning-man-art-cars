#!/usr/bin/env python3
"""fox-swap.py <site> [undo]. After new-temple/game/pkg/source/add.py. While the Sleeping Fox's close-up version waits for its colors, its depth layer stays off: it cut holes in the simpler version that still shows. Changes art.js."""
import sys,os
f=os.path.join(sys.argv[1],'art.js');t=open(f,encoding='utf-8').read()
E=[("z.material.customProgramCacheKey=()=>'foxz'}","z.material.customProgramCacheKey=()=>'foxz';P.hz=z}"),
("if(P.hWt&&P.hOn){P.hWt=!gate.drawn(P.hi);P.near.visible=n&&P.hWt}}","if(P.hz)P.hz.visible=!P.hWt;if(P.hWt&&P.hOn){P.hWt=!gate.drawn(P.hi);P.near.visible=n&&P.hWt}}")]
if 'undo' in sys.argv[2:]:E=[(y,x) for x,y in E]
elif 'P.hz' in t:sys.exit('already in, nothing written')
for x,y in E:
    if t.count(x)!=1:sys.exit(f'{t.count(x)}x {x[:60]!r}, nothing written')
    t=t.replace(x,y)
open(f,'w',encoding='utf-8').write(t);print('undone' if 'undo' in sys.argv[2:] else 'fox swap in')
