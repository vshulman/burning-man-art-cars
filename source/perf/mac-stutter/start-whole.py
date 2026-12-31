# After install.py (before or after computers-only.py). What was drawn while loading counts as built, so the start screen comes up whole;
# before, the ground, the car and the signs were queued again after "ready" and came in piece by piece. Things marked userData.now never wait.
# python3 start-whole.py <site> [undo]
import sys
E=[('load.js',"if(sc!==scene||FINE.has(m)||pace.fast)return old.call(R,cam,sc,geo,m,o,grp);","if(sc!==scene||FINE.has(m))return old.call(R,cam,sc,geo,m,o,grp);if(pace.fast||o.userData.now){old.call(R,cam,sc,geo,m,o,grp);const p=P.get(m).currentProgram;if(p)SEEN.add(p);FINE.add(m);WANT.delete(m);return}"),
 ('signs.js',"scene.add(root);addEventListener('resize',inset);","root.traverse(o=>o.userData.now=1);scene.add(root);addEventListener('resize',inset);")]
S={}
for f,a,b in E:
    if 'undo' in sys.argv:a,b=b,a
    p=sys.argv[1]+'/'+f;s=open(p,encoding='utf8',newline='').read()
    if s.count(a)!=1:sys.exit('nothing written: '+f)
    S[p]=s.replace(a,b)
for p,s in S.items():open(p,'w',encoding='utf8',newline='').write(s)
print('done')
