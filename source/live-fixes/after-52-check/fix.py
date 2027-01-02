"""fix.py <site>: two repairs found by the full check of 52. After car-closeup/up/hook.py with the Mayan Warriors and the art packages, before the size patch.
1. On computers all distant cars share one shader (uber.js). The Mayan mask and windows read a picture (map) there, but parts without a picture, like the crown and the light tubes, then didn't build and stayed invisible.
2. Elder Mother's near and distant models lost the number that marks a light cube: made again with elder-mother.mjs."""
import sys,os,shutil
S=sys.argv[1].rstrip('/')+'/';H=os.path.dirname(os.path.abspath(__file__))+'/'
t=open(S+'upclose.js',encoding='utf8').read();a='texture2D(map,vMapUv).rgb'
if 'UPPIC' not in t:
    assert t.count(a)==2,t.count(a)
    t=t.replace(a,'UPPIC');b='export const UPC_DEFS=`\n';assert t.count(b)==1
    t=t.replace(b,b+'#ifdef USE_MAP\n#define UPPIC texture2D(map,vMapUv).rgb\n#else\n#define UPPIC vec3(.2)\n#endif\n')
    open(S+'upclose.js','w',encoding='utf8').write(t)
for f in('mother','mother_far'):
    p=S+'models/art/'+f+'.json';os.path.exists(p) and os.remove(p);shutil.copyfile(H+f+'.json',p)
print('distant Mayan Warrior, Elder Mother')
