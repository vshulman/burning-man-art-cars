# one petal of the rose: outline and the 14 openings, chained from the line segments of the makers' published drawing, in metres (x across, y from the hub outwards)
import re,json,math
s=open('/root/r26/gf/petal-combined-path-v3.svg').read()
def layer(n):
    i=s.index(f'id="{n}"');j=s.find('<g ',i+5);t=s[i:j if j>0 else len(s)]
    S=set()
    for m in re.finditer(r'<line[^>]*x1="([\d.-]+)" y1="([\d.-]+)" x2="([\d.-]+)" y2="([\d.-]+)"',t):
        a=(round(float(m[1])),round(float(m[2])));b=(round(float(m[3])),round(float(m[4])))
        if a!=b:S.add((min(a,b),max(a,b)))
    return S
def loops(S,tol=2):
    import collections
    pts=[];idx={}
    def nid(p):
        for dx in range(-tol,tol+1):
            for dy in range(-tol,tol+1):
                if (p[0]+dx,p[1]+dy) in idx:return idx[(p[0]+dx,p[1]+dy)]
        idx[p]=len(pts);pts.append(p);return idx[p]
    G=collections.defaultdict(set)
    for a,b in S:
        i,j=nid(a),nid(b)
        if i!=j:G[i].add(j);G[j].add(i)
    out=[];seen=set()
    for k in list(G):
        if k in seen:continue
        L=[k];seen.add(k);c=k
        while 1:
            n=[q for q in G[c] if q not in seen]
            if not n:break
            c=n[0];seen.add(c);L.append(c)
        out.append(([pts[q] for q in L],L[0] in G[L[-1]]))
    return out
def simp(P,t):   # Douglas-Peucker on a closed loop
    def dp(a):
        if len(a)<3:return a
        p,q=a[0],a[-1];l=math.hypot(q[0]-p[0],q[1]-p[1]) or 1e-9;d=[abs((q[0]-p[0])*(p[1]-r[1])-(p[0]-r[0])*(q[1]-p[1]))/l if l>1e-6 else math.hypot(r[0]-p[0],r[1]-p[1]) for r in a];k=max(range(len(a)),key=lambda i:d[i])
        return dp(a[:k+1])[:-1]+dp(a[k:]) if d[k]>t else [p,q]
    k=max(range(len(P)),key=lambda i:math.hypot(P[i][0]-P[0][0],P[i][1]-P[0][1]));return dp(P[:k+1])[:-1]+dp(P[k:]+P[:1])[:-1]
if __name__=='__main__':
    K=2.01/5725;o={}
    for l,t in(('hq',3),('near',16),('far',60)):
        A=[]
        for L,cl in loops(layer('tracery')):
            P=simp(L,t);P=[((x-1176)*K,(5782-y)*K) for x,y in P];a=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(P,P[1:]+P[:1]));A.append(P if a>0 else P[::-1])
        A.sort(key=lambda P:-(max(p[1] for p in P)-min(p[1] for p in P)));o[l]=A;print(l,[len(a) for a in A])
    json.dump(o,open('/root/work/out/gfpetal.json','w'))
