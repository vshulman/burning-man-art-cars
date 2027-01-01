#!/usr/bin/env python3
"""install.py <site folder> [undo]: adds the anonymous notes to the game. One import line in app.js and the file notes.js. Safe to run twice."""
import sys,shutil,os
d=sys.argv[1];f=d+'/app.js';s=open(f,encoding='utf8').read();A="import {makeQuality} from './quality.js';";L=A+"import './notes.js';"
B='const quality=window.__app.quality=makeQuality(';M='window.__app.carId=()=>C.id;'+B
if 'undo' in sys.argv[2:]:
    s=s.replace(L,A).replace(M,B)
    if os.path.exists(d+'/notes.js'): os.remove(d+'/notes.js')
else:
    if L not in s:
        assert s.count(A)==1,'app.js: quality import not found once'
        assert s.count(B)==1,'app.js: makeQuality call not found once'
        s=s.replace(A,L).replace(B,M)
    shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)),'notes.js'),d+'/notes.js')
open(f,'w',encoding='utf8').write(s);print('notes:','out' if 'undo' in sys.argv[2:] else 'in')
