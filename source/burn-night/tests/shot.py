# prints job lines: stills of every cut's middle, with the cut's own camera
import re,json,sys
s=open('/home/user/burn/shots.js').read();S=json.loads(s[s.index('{'):s.rindex(';')])
def cams(id,ts):
    o=[]
    for t in ts:
        c=[c for c in S[id] if c[0]<=t<=c[1]]
        k=c[0][2];a,b=k[0],k[-1];u=(t-a[0])/(b[0]-a[0]);m=lambda p,q:p+(q-p)*u
        o.append([t-.01,[round(m(p,q),3) for p,q in zip(a[1],b[1])],[round(m(p,q),3) for p,q in zip(a[2],b[2])],round(m(a[3],b[3]),2)]);o.append([t+.01]+o[-1][1:])
    return json.dumps(o,separators=(',',':'))
for a in sys.argv[1:]:
    n,id,ts=a.split(':')[:3];ex=a.split(':')[3] if a.count(':')>2 else ''
    T=[float(x) for x in ts.split(',')];print(f"( f {n} 'id={id}&res=1&s=.7&lin=1{ex}' {ts} '{cams(id,T)}' ) &\nsleep 6")
