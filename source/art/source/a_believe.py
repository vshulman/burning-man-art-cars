from artlib import *
import bmesh
from mathutils.geometry import tessellate_polygon
b=A();HT=3.66;ST=.66
fl=lambda z:.15*abs(z/HT*2-1)**4
def stem(x0,x1,zs=9):  # both edges flare at the top and bottom
    zz=np.linspace(0,HT,zs);return[(x0-fl(z),z) for z in zz],[(x1+fl(z),z) for z in zz]
def curve(f,a,c,n):return[f(t) for t in np.linspace(a,c,n)]
def E(w,top=True,mid=True):
    l,_=stem(0,ST);s=ST;P=[(x,z) for x,z in l[::-1]]  # down the left side
    P+=[(w,0),(w+.03,.66)]+curve(lambda t:(w+.03-t*(w-s-.10),.66-.26*math.sin(t*pi/2)),.1,.75,5)+[(s+.12,.40),(s,.46)]
    if mid:P+=[(s,1.66),(w-.12,1.66),(w-.12,2.04),(s,2.04)]
    if top:P+=[(s,3.20),(s+.12,3.26)]+curve(lambda t:(w+.03-t*(w-s-.10),3.00+.26*math.sin(t*pi/2)),.75,.1,5)+[(w+.03,3.00),(w,HT)]
    else:P+=[(s,2.6),(s+.02,3.2),(s+.15,HT)]
    return[P]
def Bl(w):
    l,_=stem(0,ST);P=l[::-1];m=1.98
    P+=[(1.2,0)]+curve(lambda a:(1.45+(w-1.45)*math.cos(a),m/2+.02+(m/2+.02)*math.sin(a)),-pi/2,pi/2-.35,12)+curve(lambda a:(1.35+(w-.22-1.35)*math.cos(a),2.83+(HT-2.83)*math.sin(a)),-.85,pi/2,10)+[(1.2,HT)]
    h1=[(ST,.40),(1.2,.40)]+curve(lambda a:(1.35+(w-.62-1.35)*math.cos(a),1.04+.64*math.sin(a)),-pi/2,pi/2,10)+[(1.2,1.68),(ST,1.68)]
    h2=[(ST,2.10),(1.2,2.10)]+curve(lambda a:(1.30+(w-.80-1.30)*math.cos(a),2.68+.58*math.sin(a)),-pi/2,pi/2,10)+[(1.2,3.26),(ST,3.26)]
    return[P,h1[::-1],h2[::-1]]
def I(w):l,r=stem(.05,w-.05);return[l[::-1]+r]
def Vv(w):
    c=w/2;P=[(-.06,HT),(.10,3.2),(c-.36,0),(c+.36,0),(w-.10,3.2),(w+.06,HT),(w-.68,HT),(w-.62,3.2),(c+.02,.85),(c-.02,.85),(.62,3.2),(.68,HT)];return[P]
px=lambda a:(a-340)*.0385
LET=[(px(68),Bl(2.77)),(px(162),E(2.15)),(px(248),E(2.05,top=False,mid=False)),(px(333),I(.80)),(px(383),E(2.1)),(px(463),Vv(2.6)),(px(553),E(2.25))]
dep=lambda z:.47+.14*abs(z/HT*2-1)**4
for x0,loops in LET:
    pts=[V((x+x0,z,0)) for l in loops for x,z in l];tri=tessellate_polygon([[V((x+x0,z,0)) for x,z in l] for l in loops])
    bm=bmesh.new();vs=[bm.verts.new((p.x,0,p.y)) for p in pts]
    for t in tri:
        try:bm.faces.new([vs[i] for i in t])
        except ValueError:pass
    for z in np.linspace(0,HT,13)[1:-1]:bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,z),plane_no=(0,0,1))
    bm.verts.index_update();v=[q.co.copy() for q in bm.verts];fs=[[q.index for q in f.verts] for f in bm.faces];T_=6.25
    for sg in(-1,1):
        b.tint=(.62,.40,.20);vv=[V((p.x,sg*dep(p.z),p.z)) for p in v];F=[]
        for f in fs:
            n=(v[f[1]]-v[f[0]]).cross(v[f[2]]-v[f[0]]);F.append(tuple(f) if n.y*sg>0 else tuple(f[::-1]))
        b.add('birds',vv,F,[(p.x*T_,p.z*T_) for p in vv],False)
    bm.free()
    for l in loops:
        P=[]
        for i in range(len(l)):  # long edges get extra points so the sides can bend outwards too
            a,c=V(l[i]),V(l[(i+1)%len(l)]);n=max(1,int(abs(c.y-a.y)/.35));P+=[a.lerp(c,k/n) for k in range(n)]
        u=0;G=[];U=[]
        for i in range(len(P)+1):
            p=P[i%len(P)];u+=(p-P[i-1]).length if i else 0;d=dep(p.y);G.append([V((p.x+x0,-d,p.y)),V((p.x+x0,d,p.y))]);U.append([(u*T_,-d*T_),(u*T_,d*T_)])
        ar=sum(P[i-1].x*P[i].y-P[i].x*P[i-1].y for i in range(len(P)))
        for i in range(len(P)):
            q=[G[i][0],G[i+1][0],G[i+1][1],G[i][1]];b.tint=(.55,.35,.18);b.add('birds',q,[(0,1,2,3) if ar>0 else(3,2,1,0)],[U[i][0],U[i+1][0],U[i+1][1],U[i][1]],False)
            for k in(0,1):b.bar('rust',G[i][k],G[i+1][k],.035,.035,tint=(.16,.10,.07))
done(b,'believe')
