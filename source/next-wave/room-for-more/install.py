# install.py <site folder>: room for more pieces in the ground shade atlas (96 -> 144 places). Run once, before or after the art packages, before the size patch
# The 8 columns stay, because art.js knows the grid too. Only rows are added, in both files.
import sys,os
d=sys.argv[1];R=18
def sub(f,a,b):
    p=os.path.join(d,f);s=open(p).read();n=s.count(a)
    if n!=1:sys.exit(f'{f}: {a!r} found {n} times, nothing changed')
    return p,s.replace(a,b)
w=[sub('root.js','const CELL=[8,12]',f'const CELL=[8,{R}]'),sub('art.js','*.498+.5)/vec2(8.,12.))',f'*.498+.5)/vec2(8.,{R}.))')]
for p,s in w:open(p,'w').write(s)
print('ground shade atlas: 8 x',R)
