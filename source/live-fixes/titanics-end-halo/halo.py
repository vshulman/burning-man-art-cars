# python3 halo.py <site folder>. Titanic's End: no more white patches on the ground at night. One expression in nextcars.js.
# The haze of its laser fans took pow() of a number just below zero at the far edge. Apple's graphics answer that with "not a number",
# and the blurred ground reflection spread it into white blocks. Safe to run twice.
import sys
f=sys.argv[1]+'/nextcars.js';s=open(f,encoding='utf8').read();a='*n*pow(1.-x,2.2)*';b='*n*pow(clamp(1.-x,1e-4,1.),2.2)*'
if b in s:print('halo: already in')
else:
    assert s.count(a)==1,s.count(a);open(f,'w',encoding='utf8').write(s.replace(a,b));print('halo: ok')
