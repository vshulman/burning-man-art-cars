# python3 patch-calm.py <site folder>: the calm camera from above, 20 seconds at a piece, two or three pieces with a car. After patch-freeze.py. Needs calm-camera.txt beside it
import sys,os
D=sys.argv[1]+'/';cam=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'calm-camera.txt'),encoding='utf-8').read()
s=open(D+'tour.js',encoding='utf-8').read();a=open(D+'app.js',encoding='utf-8').read()
if 'one calm eye' in s:sys.exit('already in')
if 'T.past=new Set' not in s:sys.exit('stopped, nothing written: run patch-freeze.py first')
def r(t,x,y):
    if t.count(x)!=1:sys.exit('stopped, nothing written: '+str(t.count(x))+' '+x[:70])
    return t.replace(x,y)
for m in(" // ---- the camera"," // the wheel is handed back:"):
    if s.count(m)!=1:sys.exit('stopped, nothing written: '+m)
s=s[:s.index(" // ---- the camera")]+cam+s[s.index(" // the wheel is handed back:"):]
s=r(s,"T.cut=()=>T.sh=null;","")
s=r(s,"LINGER=25,","LINGER=20,")
s=r(s,"const A=take(S.pos.x,S.pos.z),B=take(A.x,A.z);T.q=B?[A,B]:[A];","const A=take(S.pos.x,S.pos.z),B=take(A.x,A.z),C=B&&Math.random()<.5?take(B.x,B.z):null;T.q=[A,B,C].filter(Boolean);")
s=r(s,"// two pieces with one car","// two or three pieces with one car")
a=r(a,"o.push({x:A[k].x,z:A[k].z,hit:A[k].c.hit})","o.push({x:A[k].x,z:A[k].z,hit:A[k].c.hit,tall:A[k].c.tall})")
open(D+'tour.js','w',encoding='utf-8').write(s);open(D+'app.js','w',encoding='utf-8').write(a);print('done')
