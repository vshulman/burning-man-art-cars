# ZARVAN, Gazelle Dasti, 2026. Face, ears, crown and bust from points solved in four photos (zvsolve.py, zvmesh.py), flowers as flat cut shapes (zvseg.py, zvpaint.py)
# LOD=0,1,2 python3 a_zarvan.py. Front faces -y
import os;LOD=int(os.environ.get('LOD','0'));os.environ['FAR']='far' if LOD==2 else ''
from artlib import *
import numpy as np
from shapely.geometry import Polygon,Point
from shapely import constrained_delaunay_triangles as cdt
import zvmesh as Z
HQ=LOD==0;FARV=LOD==2;pick=lambda h,n,f:(h,n,f)[LOD];random.seed(7)
import json as _j;MEAN={k:tuple(v) for k,v in _j.load(open('/root/work/zv/mean.json')).items()};MEAN.update(dark=(1,1,1),eye=(1,1,1),zinc=(1,1,1))
for k in MEAN:mm(k,(1,1,1),.5,0)
class E_(A):
    def add(s,m,*a,**k):
        t=s.tint;s.tint=tuple(min(2,x/y) for x,y in zip(t,MEAN[m]));super().add(m,*a,**k);s.tint=t
b=E_()
lin=lambda c:tuple((x/255/12.92 if x/255<=.04045 else ((x/255+.055)/1.055)**2.4) for x in c)
BLUE=(.012,.225,.275);GOLD=(.62,.335,.008)
INK=[lin(c) for c in [(30,28,26),(0,0,0),(64,182,122),(188,138,62),(160,76,34),(246,190,22),(246,232,192),(112,8,16),(74,26,66),(190,148,218),(240,132,112),(150,30,105)]]
Vt=Z.V;N_=lambda v:v/np.linalg.norm(v)
def uvof(P,n):
    u=np.cross(n,[0,0,1.]) if abs(n[2])<.95 else np.array([1.,0,0]);u=N_(u);w=np.cross(n,u);return [(float(p@u),float(p@w)) for p in P]
def tris(m,T,tint):                         # a heap of flat triangles, both halves
    T=np.asarray(T,float)
    for mi in(1,-1):
        vs=[];uv=[];fs=[]
        for t in T:
            P=t*[mi,1,1];P=P if mi==1 else P[::-1];n=np.cross(P[1]-P[0],P[2]-P[0]);l=np.linalg.norm(n)
            if l<1e-9:continue
            k=len(vs);vs+=[V(p) for p in P];uv+=uvof(P,n/l);fs.append((k,k+1,k+2))
        b.tint=tint;b.add(m,vs,fs,uv,False)
def split(t,mx):
    t=[np.array(p) for p in t];e=[np.linalg.norm(t[(i+1)%3]-t[i]) for i in range(3)];i=int(np.argmax(e))
    if e[i]<=mx:return [t]
    m=(t[i]+t[(i+1)%3])/2;return split([t[i],m,t[(i+2)%3]],mx)+split([m,t[(i+1)%3],t[(i+2)%3]],mx)
# ---- painted steel: crown band, sides, neck, bust
if FARV:
    q=np.load('zv/paint_near.npz');T=[]
    col={}
    ar=np.linalg.norm(np.cross(q['v'][:,1]-q['v'][:,0],q['v'][:,2]-q['v'][:,0]),axis=1)
    for i,t in enumerate(Z.BODY):           # one mean colour for each facet
        m=q['f']==i;w=ar[m];c=np.array([BLUE if k==1 else INK[k] for k in q['k'][m]]);c=(c*w[:,None]).sum(0)/w.sum() if len(w) else BLUE;tris('zvblue',[[Vt[n] for n in t]],tuple(c))
else:
    q=np.load('zv/paint_hq.npz' if HQ else 'zv/paint_near.npz');v=q['v'];k=q['k']
    for c in range(12):
        m=k==c
        if not m.any():continue
        T=v[m];T=[s for t in T for s in split(t,pick(.22,.6,9))] if c==1 else T
        tris('zvblue' if c==1 else 'zvink',T,BLUE if c==1 else INK[c])
# ---- the bare face: every steel plate with its broken edge
FC=Z.FACE
if not HQ:tris('zvblue',[[Vt[n] for n in t] for t in FC],BLUE)
else:
    w=.0045;ins={};edge={}
    for i,t in enumerate(FC):
        P=[Vt[n] for n in t]
        for j in range(3):
            a=N_(P[(j+1)%3]-P[j]);c=N_(P[j-1]-P[j]);s=np.linalg.norm(np.cross(a,c));ins[i,t[j]]=P[j]+(a+c)*w/max(s,.25);edge[t[j],t[(j+1)%3]]=i
    tris('zvblue',[s for i,t in enumerate(FC) for s in split([ins[i,n] for n in t],.16)],BLUE);S=[]
    for (a,c),i in edge.items():
        j=edge.get((c,a))
        if j is None:S+=[[Vt[a],Vt[c],ins[i,c]],[Vt[a],ins[i,c],ins[i,a]]]
        elif a<c:S+=[[ins[i,c],ins[i,a],ins[j,a]],[ins[i,c],ins[j,a],ins[j,c]]]
    for n in {n for t in FC for n in t}:    # the little corner piece where plates meet
        nx={};
        for t in FC:
            if n in t:j=t.index(n);nx[t[(j+1)%3]]=(FC.index(t),t[(j+2)%3])
        st=[a for a in nx if a not in [v_[1] for v_ in nx.values()]];a=st[0] if st else next(iter(nx));r=[]
        for _ in range(len(nx)):
            if a not in nx:break
            i,a2=nx[a];r.append(ins[i,n]);a=a2
        if st:r=[Vt[n]]+r
        S+=[[r[0],r[i],r[i+1]] for i in range(1,len(r)-1)]
    tris('zvblue',S,mul(BLUE,1.25))
# ---- eyes: a slit with a periscope window behind it
E=['EI','L1','L2','EO','D2','D1'];back={n:Vt[n]+np.array([0,.055,-.004]) for n in E}
tris('eye',[[back[n] for n in t] for t in Z.SLIT],(.020,.012,.006))
if not FARV:
    ring=['EI','D1','D2','EO','L2','L1'];T=[]
    for i in range(6):
        a,c=ring[i],ring[(i+1)%6];T.append(([Vt[c],Vt[a],back[c]],[back[c],Vt[a],back[a]],i<3))
    for lo in(0,1):tris('zvink',[t for A_ in T if A_[2]==bool(lo) for t in A_[:2]],lin((216,190,150)) if lo else mul(BLUE,.6))
# ---- nostrils
if not FARV:
    g=lambda x,y:Z.onplane('40',2580+x/.830057,2824+y/.830057,Vt['W1'],Vt['N2'],Vt['N3']);Q=[g(*p) for p in((1118,1066),(1180,1029),(1250,1031),(1146,1082))];nn=N_(np.cross(Vt['N3']-Vt['N2'],Vt['W1']-Vt['N2']));nn=nn if nn[2]<0 else -nn
    Q=[p+nn*.002 for p in Q];T=[[Q[0],Q[1],Q[2]],[Q[0],Q[2],Q[3]]];T=[t if np.cross(t[1]-t[0],t[2]-t[0])@nn>0 else t[::-1] for t in T];tris('dark',T,(.012,.016,.018))
# ---- ears
hp=lambda x,y,X:Z.onaxis('40',1787+x/.559811,2234+y/.559811,0,X)
EV=dict(hG=Vt['hG'],h4=Vt['h4'],e1=Vt['e1'],e2=Vt['e2'],e3=Vt['e3'],e4=Vt['e4'],e5=Vt['e5'],e1b=hp(85,697,-1.25),e6=hp(230,857,-1.165),e7=hp(195,958,-1.20),e8=hp(95,843,-1.275),e3b=hp(172,1095,-1.215),eb=np.array([-1.10,.40,3.62]))
T=[('e1b','e1','hG'),('e1b','hG','e6'),('e1b','e6','e8'),('e1b','e8','e2'),('e2','e8','e3'),('e8','e6','e7'),('e8','e7','e3'),('e3','e7','e3b'),('e7','e4','e3b'),('e7','e6','e4'),('e6','e5','e4'),('e6','h4','e5'),('e6','hG','h4'),('e1','e1b','eb'),('e1b','e2','eb'),('e2','e3','eb'),('e3','e3b','eb'),('e3b','e4','eb'),('e4','e5','eb'),('e5','h4','eb'),('hG','e1','eb')]
cn=np.array([-1.165,.06,3.6]);TT=[]
for t in T:
    P=[EV[n] for n in t];n=np.cross(P[1]-P[0],P[2]-P[0]);TT.append(P if n@(np.mean(P,0)-cn)>0 else P[::-1])
tris('zvblue',[s for t in TT for s in split(t,pick(.16,1,9))],BLUE)
# ---- speaking tubes
def both(f):
    for mi in(1,-1):f(mi)
E0,E1,E2=Vt['E0'],Vt['E1'],Vt['E2'];J=hp(203,990,-1.165);rc=(Vt['HT']+Vt['HB'])/2;ax_=N_(rc-E2);R_h=np.linalg.norm(Vt['HT']-Vt['HB'])/2
def fillet(P,r,n):
    o=[P[0]]
    for i in range(1,len(P)-1):
        a=N_(P[i-1]-P[i]);c=N_(P[i+1]-P[i]);d=min(r,.45*np.linalg.norm(P[i-1]-P[i]),.45*np.linalg.norm(P[i+1]-P[i]));p,q_=P[i]+a*d,P[i]+c*d
        o+=[(1-t)**2*p+2*t*(1-t)*P[i]+t*t*q_ for t in np.linspace(0,1,n+1)]
    return o+[P[-1]]
def tube(mi):
    P=fillet([J,np.array([E0[0],E0[1]-.0,J[2]+.02]),E1,E2+ax_*.02],.17,pick(8,3,1));s=[V(p*[mi,1,1]) for p in P];b.tint=GOLD;B2.tube(b,'zvgold',s,pick(.045,.045,.05),pick(20,8,4),False,False,1)
    o=V(E2*[mi,1,1]);d=V(ax_*[mi,1,1]);up=V((0,0,1));u=(up-d*up.dot(d)).normalized();w=d.cross(u);L_=np.linalg.norm(rc-E2);pr=[(0,.047),(.05,.056),(.16,.085),(.27,.135),(.37,.205),(.45,.285),(1,R_h)];n=8
    pr=[(a if a<1 else L_+.03,r) for a,r in pr if a<L_ or a==1]
    if not HQ:pr=pr[::2]
    def pt(a,r,j):t=2*pi*(j+.5)/n;rr_=r/math.cos(pi/n)*1.0;return o+d*a+(u*math.cos(t)+w*math.sin(t))*rr_
    for j in range(n):                      # eight bent plates, outside and inside
        for side,off in((1,0),(-1,.004)):
            vs=[];uv=[];fs=[]
            for a,r in pr:
                for jj in(j,j+1):vs.append(pt(a+off,r-off,jj));uv.append((a*1.1,(jj-j)*r*.8+j*.17))
            for i in range(len(pr)-1):k=2*i;f=(k,k+1,k+3,k+2);fs.append(f if side>0 else f[::-1])
            nn=(vs[1]-vs[0]).cross(vs[2]-vs[0]);out=(vs[0]+vs[1])*.5-(o+d*pr[0][0])
            if nn.dot(out)<0:fs=[f[::-1] for f in fs]
            b.tint=mul(GOLD,1.0 if side>0 else 1.12);b.add('zvgold',vs,fs,uv,HQ)
both(tube)
# ---- crown: nine panels, each two gold plates with the glass between them, screwed together
px=lambda p:((p[0]-298)/620,(1423-p[1])/620)
ARCH=[(298,17),(274,42),(250,70),(224,105),(200,142),(174,185),(150,232),(124,285),(100,340),(84,384),(70,430),(59,475),(50,520),(45,570),(43,620),(43,1423)]
GL=[('teal',[(263,152),(246,170),(238,190),(248,208),(263,224)]),('blue',[(228,220),(266,248),(266,272),(200,340),(174,326),(177,300),(204,234)]),('amb',[(174,334),(180,348),(144,394),(140,384),(152,352)]),('plum',[(263,302),(263,442),(235,435),(206,380),(212,354)]),
 ('purp',[(188,388),(202,400),(223,460),(166,522),(111,600),(104,580),(108,530),(122,455),(150,412)]),('open',[(263,478),(263,725),(252,758),(196,838),(140,922),(106,954),(99,945),(99,660),(112,626),(136,590),(174,546),(222,500)]),
 ('hot',[(263,800),(263,940),(245,953),(212,924),(172,912),(178,898),(224,838)]),('purp',[(163,930),(215,938),(238,970),(206,1030),(180,1086),(164,1080),(116,1030),(121,1000),(144,938)]),('teal',[(114,1046),(174,1110),(104,1183),(99,1176),(101,1062)]),
 ('amb',[(249,993),(263,1030),(263,1217),(252,1216),(200,1186),(192,1170),(192,1090),(216,1036)]),('blue',[(174,1144),(178,1152),(178,1356),(99,1356),(99,1212),(112,1198)]),('plum',[(192,1206),(232,1218),(263,1243),(263,1356),(192,1356)])]
GCOL=dict(teal=lin((120,190,178)),blue=lin((54,78,150)),amb=lin((190,160,70)),plum=lin((146,44,98)),purp=lin((86,46,136)),hot=lin((216,10,116)))
NG=pick(4,2,1)
def rnd(P,r):p=Polygon([px(a) for a in P]).buffer(0);return p.buffer(-r,quad_segs=NG).buffer(r,quad_segs=NG) if not FARV else p
outer=[px(a) for a in ARCH];outer=outer+[(-x,z) for x,z in outer[::-1][:-1]];OUT=Polygon(outer).buffer(0)
cuts=[(c,g) for c,P in GL for s in(1,-1) for g in [rnd(P,.012)] for g in [g if s>0 else Polygon([(-x,z) for x,z in g.exterior.coords])]]
if FARV:cuts=[c for c in cuts if c[1].area>.016]
cuts=[(c,g.simplify(pick(.0006,.004,.012))) for c,g in cuts];OUT=OUT.simplify(pick(.0006,.005,.02))
PL=OUT.difference(__import__('shapely').union_all([g for _,g in cuts]));TP=[list(t.exterior.coords)[:3] for t in cdt(PL).geoms]
Rn=[Vt[f'C{i}'] for i in range(1,6)];RL=[p*[-1,1,1] for p in Rn[3::-1]];BASE=[Rn[0]*[-1,1,1]]+Rn[:5]+RL[:3] if False else None
ring=[Rn[0]*[-1,1,1],Rn[0],Rn[1],Rn[2],Rn[3],Rn[4],Rn[3]*[-1,1,1],Rn[2]*[-1,1,1],Rn[1]*[-1,1,1]]     # from the viewer's right front corner round by the left
AX=Vt['F0']-np.array([0,Vt['C1'][1],Vt['C1'][2]]);H_=np.linalg.norm(AX);AX=AX/H_;TH=.030
W0=.855
for i in range(9):
    a,c=ring[i],ring[(i+1)%9];xd=(a-c);wd=np.linalg.norm(xd);xd/=wd;nn=np.cross(xd,AX);nn/=np.linalg.norm(nn);cc=(a+c)/2;sx=wd/(510/620)
    P3=lambda x,z,o:cc+xd*x*sx+AX*(z-.012)+nn*o
    sg=1 if nn@(cc-np.array([0,.1,cc[2]]))>0 else -1;nn=nn*sg
    def face(m,T,o,tint,outw,uvk=0):
        vs=[];uv=[];fs=[]
        idx={}
        for t in T:
            f=[]
            for p in t:
                if p not in idx:idx[p]=len(vs);vs.append(V(P3(p[0],p[1],o)));uv.append((p[0]+i*.37+uvk,p[1]+i*.21))
                f.append(idx[p])
            n=(vs[f[1]]-vs[f[0]]).cross(vs[f[2]]-vs[f[0]]);fs.append(tuple(f) if (n.dot(V(nn))>0)==outw else tuple(f[::-1]))
        b.tint=tint;b.add(m,vs,fs,uv,False)
    gt=mul(GOLD,rr(.97,1.03))
    face('zvgold',TP,TH/2,gt,True);face('zvgold',TP,-TH/2,gt,False,.5)
    for col,g in cuts:                      # glass seen from outside and from inside, and the cut edge of the plates
        if col!='open':
            T=[list(t.exterior.coords)[:3] for t in cdt(g).geoms];cc_=mul(GCOL[col],1);face('zvglass',T,.003,cc_,True);face('zvglass',T,-.003,cc_,False,.5)
    if not FARV:
        for poly,inn in [(OUT,False)]+[(g,True) for _,g in cuts]:
            r=list(poly.exterior.coords);vs=[];uv=[];fs=[];l=0
            for j,p in enumerate(r):
                if j:l+=math.dist(p,r[j-1])
                for o,u in((TH/2,0),(-TH/2,TH)):vs.append(V(P3(p[0],p[1],o)));uv.append((l,u+i*.1))
            ce=np.array(poly.centroid.coords[0]);k0=0
            for j in range(len(r)-1):k=2*j;fs.append((k,k+1,k+3,k+2))
            p0,p1=np.array(r[0]),np.array(r[1]);d2=p1-p0;no=np.array([d2[1],-d2[0]]);ins_=poly.contains(Point(*((p0+p1)/2+no/np.linalg.norm(no)*.002)));no=-no if ins_ else no    # away from the shape
            no=-no if inn else no;w3=V(xd*no[0]+AX*no[1]);n=(vs[1]-vs[0]).cross(vs[2]-vs[0]);fs=fs if n.dot(w3)>0 else [f[::-1] for f in fs]
            b.tint=mul(gt,.92);b.add('zvgold',vs,fs,uv,False)
    if HQ:
        b.tint=(.42,.36,.24)
        SC=[(s*x,z) for s in(1,-1) for x,z in [px(p) for p in((262,114),(290,209),(199,209),(146,310),(290,339),(106,418),(290,469),(83,532),(290,600),(82,646),(104,655),(290,730),(78,761),(290,860),(78,876),(290,990),(78,990),(290,1119),(78,1105),(290,1248),(78,1220),(290,1334),(78,1334))]]
        for x,z in SC:b.lathe('zinc',V(P3(x,z,TH/2)),V(nn),[(0,.0052),(.0016,.0050),(.0026,.0030),(.0012,.0014),(.0012,0)],7)
    # the lip under the panels
    if not FARV:
        q_=[P3(-510/1240,-.004+.012,TH/2+.012),P3(510/1240,-.004+.012,TH/2+.012)];b.tint=mul(gt,.9);b.bar('zvgold',V(q_[0]-AX*.012),V(q_[1]-AX*.012),.022,.016) if False else None
# two flood panels standing on the ground in front (one is seen in a night photo; the other is known by its light)
for x,y in((-5.2,-5.6),(5.4,-4.9)):
    o=V((x,y,0));d=(V((0,0,4.2))-V((x,y,.3))).normalized();s_=d.cross(V((0,0,1))).normalized();u=s_.cross(d);c=V((x,y,.36));R_=.25
    def bxx(m,c,a,b_,e,t,bk=True):
        vs=[c+s_*a*i+u*b_*j+d*e*k for i in(-1,1) for j in(-1,1) for k in(-1,1)];b.tint=t
        for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)):
            n=(vs[f[1]]-vs[f[0]]).cross(vs[f[2]]-vs[f[0]]);g=sum((vs[i] for i in f),V((0,0,0)))/4-c;b.add(m,[vs[i] for i in (f if n.dot(g)>0 else f[::-1])],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],False)
    bxx('dark',c,.27,.20,.035,(.03,.03,.032));bxx('eye',c+d*.037,.235,.165,.002,(.30,.27,.22) if x<0 else (.30,.16,.05))
    if not FARV:
        for q_ in(-1,1):b.tint=(.03,.03,.032);b.bar('dark',V((x,y,.01))+s_*q_*.30,c+s_*q_*.30,.03,.012)
        b.bar('dark',V((x,y,.012))-s_*.32,V((x,y,.012))+s_*.32,.05,.012)
# the lid of the head, under the crown
top=[Vt['k0']]+[Vt[f'k{i}'] for i in range(1,6)];cz=np.array([0,.12,np.mean([p[2] for p in top])-.0]);tris('zvblue',[t if np.cross(t[1]-t[0],t[2]-t[0])[2]>0 else t[::-1] for t in [[cz,top[i],top[i+1]] for i in range(5)]],mul(BLUE,.8))
done(b,f'zarvan_{LOD}');bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/zarvan_{LOD}.blend'))
