# The "Better with audio" hint on phones: with the signs on, the car's name stands higher, so the hint moves to the top, under the time buttons.
# python3 install.py <site> [undo]
import sys
f=sys.argv[1]+'/index.html';s=open(f,encoding='utf8').read()
A='#guide.on~#hear{visibility:hidden}'
B=A+'@media(max-width:600px) and (min-height:561px){.signs:not(.driving):not(.lineup) #hear{top:124px;bottom:auto}}'
a,b=(B,A) if 'undo' in sys.argv else (A,B)
if s.count(a)!=1 or(a==A and B in s):sys.exit('not changed: line not found or already in')
open(f,'w',encoding='utf8').write(s.replace(a,b));print('done')
