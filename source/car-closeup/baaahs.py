# BAAAHS, the sheep bus. The skin is the crew's own panel model (github.com/baaahs/sparklemotion, MIT licence, inches), everything else is measured off photos.
# +x forward, +y left, metres. File space: x forward, y up, z right.
from vic import *
import os
from shapely.geometry import Polygon,Point
from scipy.spatial import Delaunay
random.seed(4); np.random.seed(4); I=.0254
def F(x,y,z): return V(((x+195)*I,-z*I,(y+3)*I))
M['baapanel']=mat('baapanel',(1,1,1),.86,0,emit=(1,1,1)); M['baamesh']=mat('baamesh',(1,1,1),.8,.0,emit=(1,1,1))
M['baasign']=mat('baasign',(.55,.48,.36),.8,0,emit=(1,1,1)); M['baaglow']=mat('baaglow',(.55,.16,.18),.6,0,emit=(1,.12,.16)); M['baarope']=mat('baarope_light',(.9,.8,.5),.4,0,emit=(1,.62,.14)); M['baarope'].name='glow'
M['baafrm']=mat('baafrm',(.50,.485,.45),.55,.3); M['mirror']=mat('mirror',(.86,.87,.88),.05,1); M['cloth']=mat('cloth',(1,1,1),.9,0); M['baatulle']=mat('baatulle',(.035,.035,.04),.85,0,emit=(1,1,1)); M['white']=mat('white',(1,1,1),.5,0); M['pale']=mat('pale',(1,1,1),.42,.55)
_p=B2(); _p.tube('steel',[(0,0,0),(0,0,1)],.1,8,cap=False); _f=_p.p['steel']; _q=[V(_f[0][i]) for i in _f[1][0]]; _c=sum(_q,V())/len(_q)
TUBE_IN=(_q[1]-_q[0]).cross(_q[2]-_q[0]).dot(V((_c.x,_c.y,0)))<0   # older lib.py winds tubes inward; turn them only if this one does
class B3(B2):
    def tube(s,m,*a,**k):
        if not TUBE_IN: return super().tube(m,*a,**k)
        q=s.p.setdefault(m,[[],[],[],[]]); i=len(q[1]); super().tube(m,*a,**k)
        for j in range(i,len(q[1])): q[1][j]=q[1][j][::-1]
b=B3(); g=B3()
# ---------------- the skin
v=[];P={};cur=None
for l in open('data/baaahs-model.obj'):
    s=l.split()
    if not s: continue
    if s[0]=='v': v.append(F(*map(float,s[1:4])))
    elif s[0]=='o': cur=s[1]
    elif s[0]=='f': P.setdefault(cur,[]).append([int(a.split('/')[0])-1 for a in s[1:]])
rnd={}; vid=[rnd.setdefault(tuple(round(c,3) for c in p),i) for i,p in enumerate(v)]
FAB=(.74,.715,.665); TAN=(.56,.475,.36); GREY=(.21,.205,.195)
SPK={'17D','18D','21D','22D','23D'}            # tan cloth in the day photos, dim at night: where the big speakers sit
def nrm(f): return (v[f[1]]-v[f[0]]).cross(v[f[2]]-v[f[0]])
def groups(fs,tol):
    fs=[[vid[k] for k in f] for f in fs]; fs=[f for f in fs if len(set(f))==3 and nrm(f).length>1e-6]; out=[]; left=set(range(len(fs)))
    while left:
        i=max(left,key=lambda q:nrm(fs[q]).length); n=nrm(fs[i]).normalized(); G={i}; left.discard(i); go=True
        while go:
            go=False
            for j in list(left):
                if abs(nrm(fs[j]).normalized().dot(n))>tol and any(len(set(fs[j])&set(fs[k]))==2 for k in G): G.add(j); left.discard(j); go=True
        out.append(([fs[j] for j in G],n))
    return out
def loops(fs):
    E={}
    for f in fs:
        for a,c in zip(f,f[1:]+f[:1]): E.setdefault(frozenset((a,c)),0); E[frozenset((a,c))]+=1
    ad={}
    for e,c in E.items():
        if c==1: a,d=e; ad.setdefault(a,[]).append(d); ad.setdefault(d,[]).append(a)
    L=[]
    while ad:
        s=min(ad); p=[s]; q=ad[s][0]; 
        while True:
            a=p[-1]; ad[a].remove(q); ad[q].remove(a)
            for z in(a,q):
                if not ad[z]: del ad[z]
            if q==s: break
            p.append(q)
            if q not in ad: break
            q=ad[q][0]
        L.append(p)
    return L
def clean(pts): # drop points on straight runs
    o=[]; n=len(pts)
    for i in range(n):
        a,p,c=pts[i-1],pts[i],pts[(i+1)%n]
        if (p-a).length>1e-4 and (p-a).normalized().angle((c-p).normalized() if (c-p).length>1e-6 else V((1,0,0)),0)>.03: o.append(p)
    return o
PID=0; NP=0
def panel(m,pts,out,pid,tint,holes=(),gap=.011,step=.21):
    """one stretched panel: a rounded lip at the frame, then a gently wrinkled sheet. uv.x = metres to the nearest edge, uv.y = panel number"""
    c=sum(pts,V())/len(pts); n=V((0,0,0))
    for i in range(len(pts)): n+=(pts[i]-c).cross(pts[(i+1)%len(pts)]-c)
    n.normalize()
    if n.dot(out)<0: n=-n; pts=pts[::-1]
    u=(pts[1]-pts[0]); u=(u-n*u.dot(n)).normalized(); w=n.cross(u)
    q=[((p-c).dot(u),(p-c).dot(w),(p-c).dot(n)) for p in pts]; po=Polygon([a[:2] for a in q])
    if not po.is_valid or po.area<.004: return
    def lift(x,y): # bent panels: follow the corners
        s=0;t=0
        for a in q: d=1/((x-a[0])**2+(y-a[1])**2+1e-4)**1.5; s+=d*a[2]; t+=d
        return s/t
    H=[Polygon([((p-c).dot(u),(p-c).dot(w)) for p in h]) for h in holes]
    inr=0; s=po
    while not s.is_empty and inr<1: inr+=.02; s=po.buffer(-inr)
    dm=lambda x,y: po.exterior.distance(Point(x,y))
    def inset(d):
        r=po.buffer(-d,join_style=2,mitre_limit=20)
        if r.is_empty or r.geom_type!='Polygon': return None
        k=np.array(r.exterior.coords)[:-1]
        if len(k)!=len(q): return None
        # start at the corner nearest the first one, same direction
        o=np.array([a[:2] for a in q]); 
        if (Polygon(k).exterior.is_ccw)!=(Polygon(o).exterior.is_ccw): k=k[::-1]
        j=min(range(len(k)),key=lambda j:sum(np.hypot(*(np.roll(k,-j,0)-o).T))); return np.roll(k,-j,0)
    ds=[(gap,-.045),(gap,-.006),(gap+.010,0)]+([(.055,-.004)] if inr>.12 else [])+([(.12,-.007)] if inr>.24 else []); R=[]
    for d,h in ds:
        k=inset(d)
        if k is None: break
        r=[]
        for i in range(len(k)):
            a,e=k[i],k[(i+1)%len(k)]; ne=max(1,int(round(np.hypot(*(np.array(q[i][:2])-np.array(q[(i+1)%len(k)][:2])))/step)))
            for j in range(ne): x=a+(e-a)*j/ne; r.append((x[0],x[1],h,d))
        R.append(r)
    if len(R)<2: return
    pv=[];uv=[];fs=[];nn=len(R[0])
    for r in R:
        for x,y,h,d in r: pv.append((x,y,h)); uv.append((min(.99,max(0,d-gap)),(pid+.5)/256))
    for i in range(len(R)-1):
        for j in range(nn): a=i*nn+j; e=i*nn+(j+1)%nn; fs.append((a,e,e+nn,a+nn))
    ring=[(x,y) for x,y,h,d in R[-1]]; ip=Polygon(ring); base=(len(R)-1)*nn; A=[base+j for j in range(nn)]; Q=list(ring); xs=po.bounds
    X=np.arange(xs[0]+.05,xs[2],step*.93); Y=np.arange(xs[1]+.05,xs[3],step*.8)
    for yi,y in enumerate(Y):
        for x in X:
            x=x+(yi%2)*step*.46+rr(-.02,.02); p=Point(x,y+rr(-.02,.02))
            if ip.contains(p) and ip.exterior.distance(p)>step*.42 and all(not h.buffer(.03).contains(p) for h in H): A.append(len(pv)); Q.append((p.x,p.y)); d=dm(p.x,p.y); pv.append((p.x,p.y,-.008-.010*min(1,d/.5)*rr(.4,1.5))); uv.append((min(.99,d),(pid+.5)/256))
    if H:
        for h in H:
            for x,y in list(h.exterior.coords)[:-1]: A.append(len(pv)); Q.append((x,y)); pv.append((x,y,-.004)); uv.append((min(.99,dm(x,y)),(pid+.5)/256))
    if len(Q)>=3:
        for t in ([(0,1,2)] if len(Q)==3 else Delaunay(np.array(Q),qhull_options='QJ').simplices):
            T_=[Q[i] for i in t]; tp=Polygon(T_)
            if tp.area<1e-7: continue
            ce=tp.representative_point()
            if ip.buffer(1e-6).contains(ce) and not any(h.contains(ce) for h in H):
                f=[A[i] for i in t]; ar=(T_[1][0]-T_[0][0])*(T_[2][1]-T_[0][1])-(T_[1][1]-T_[0][1])*(T_[2][0]-T_[0][0]); fs.append(tuple(f if ar>0 else f[::-1]))
    # ring faces: same winding as the sheet
    f0=fs[0]; sg=sum((pv[f0[i]][0]*pv[f0[(i+1)%4]][1]-pv[f0[(i+1)%4]][0]*pv[f0[i]][1]) for i in range(4))
    ccw=Polygon([a[:2] for a in q]).exterior.is_ccw
    if not ccw: fs=[f[::-1] if len(f)==4 else f for f in fs]
    old=b.tint; k=rr(.94,1.04); b.tint=tuple(t*k for t in tint)
    b.add(m,[c+u*x+w*y+n*(z+lift(x,y)) for x,y,z in pv],fs,uv); b.tint=old
LAY=[]; FRM={}; skip={'TailA','TailB','R2X'}
ctr={'Face':F(-8,185,0),'EarAD':F(-58,212,-72),'EarBD':F(-58,212,-72),'EarAP':F(-58,212,72),'EarBP':F(-58,212,72)}
EYE=[]
for sd in(-1,1): EYE.append((F(-13.09,202.44,27.43*sd),V((.875,-.484*sd,0)).normalized(),13.0*I))
for name,fs in P.items():
    if name in skip: continue
    head=name=='Face' or name.startswith('Ear'); feet=name[:2] in('10','38') and name[2:] in('D','P') or name in('F7D',)
    tol=math.cos(math.radians(4 if head else 14)) if name not in('37D','37P','34D','34P') else math.cos(math.radians(9))
    if name in('21D','15D','15P','7D','7P','8D','8P','21P'): tol=.9
    for G,n in groups(fs,tol):
        L=loops(G)
        for lp in L:
            pts=clean([v[k] for k in lp])
            if len(pts)<3: continue
            c=sum(pts,V())/len(pts)
            if name=='Face':
                eye=min((c-e[0]).length for e in EYE)
                A=sum(((pts[i]-c).cross(pts[(i+1)%len(pts)]-c) for i in range(len(pts))),V()).length/2
                if A<.012: continue
            o=c-(ctr[name] if name in ctr else V((min(4.3,max(-4.3,c.x)),0,1.9)) if not name.startswith('F') or c.z<4.2 else F(-55,205,0))
            if name in('EarAD','EarAP'): o=V((0,0,1))
            if name in('EarBD','EarBP'): o=c-ctr[name]+V((0,0,-.2))
            if name[0]=='F' and name!='Face' and c.x>F(-60,0,0).x and abs(n.x)>.35: o=V((1,0,0))
            dark=head or feet; pid=PID; PID+=1
            panel('baamesh' if dark else 'baapanel',pts,o,pid+(0 if dark else 0),GREY if dark else TAN if name in SPK else FAB,gap=.016 if dark else .013,step=.24)
            if not dark:
                for i in range(len(pts)):
                    a_,e_=pts[i],pts[(i+1)%len(pts)]; FRM.setdefault(frozenset((tuple(round(q,2) for q in a_),tuple(round(q,2) for q in e_))),(a_,e_,o.normalized()))
            LAY.append((pid,name,round(c.x,2),round(c.y,2),round(c.z,2)))
            if dark: # pale steel edges, as on the face, ears and feet
                b.tint=(.62,.61,.58)
                for i in range(len(pts)): b.tube('pale',[pts[i],pts[(i+1)%len(pts)]],.013,5,cap=False)
                b.tint=(1,1,1)
b.tint=(1,1,1)
for a_,e_,o_ in FRM.values():
    if (a_-e_).length>.05: b.tube('baafrm',[a_-o_*.016,e_-o_*.016],.019,6,cap=False)
b.tint=(1,1,1); print('FRAMES',len(FRM))
print('PANELS',PID,'TUBE_IN',TUBE_IN)
json_=[(p,n) for p,n,*_ in LAY]; print('SPK',sorted(p for p,n in json_ if n in SPK)); print('NECK',sorted(p for p,n in json_ if n=='Face'))
# ---------------- eyes: a mirrored dome by day, a moving searchlight by night
for i,(c,n,r) in enumerate(EYE):
    b.tint=(.05,.05,.05); b.lathe('dark',c-n*.03,n,[(-.06,r*1.16),(.01,r*1.16),(.012,r*.98),(-.05,r*.96),(-.06,0)],32); b.tint=(.62,.61,.58); b.torus('pale',c+n*.004,n,r*1.12,.014,32,6); b.tint=(1,1,1)
    e=empty('eyeday_'+'LR'[i],c); m_=B3(); m_.lathe('mirror',(0,0,0),n,[(math.sin(a)*r*.93-.02,math.cos(a)*r*.93) for a in np.linspace(0,pi/2,14)],36); up=V((0,0,1)); px=(n*.80+up*.42+V((0,(-1 if i==0 else 1)*-.18,0))).normalized()
    m_.lathe('dark',px*(r*.93-.02+.004),px,[(-.012,.062),(.002,.056),(.004,0)],20); m_.make('eyeday',parent=e)
    e2=empty('eyenight_'+'LR'[i],c); s_=B3(); s_.tint=(.05,.05,.055); s_.lathe('dark',(0,0,0),n,[(-.02,.13),(.13,.15),(.15,.15),(.15,.125)],24); s_.tint=(1,1,1); s_.make('eyenight',parent=e2); s_=B3(); s_.lathe('glow',(0,0,0),n,[(.142,.126),(.15,0)],24); s_.make('eyenightglow',parent=e2)
    empty('sharpy_'+'LR'[i],c+n*.16)
# ---------------- the school bus under it
WH=(.80,.80,.77); hw=1.17; x0,x1=F(-386,0,0).x,F(-60,0,0).x; zb,zt=.55,3.02
def quad(m,p,out,uv=None):
    p=[V(a) for a in p]; n=(p[1]-p[0]).cross(p[2]-p[0]); f=(0,1,2,3) if n.dot(V(out))>0 else (3,2,1,0); b.add(m,p,[f],uv,False)
wx=[F(-117.5,0,0).x,F(-273,0,0).x]; Rw=.505
b.tint=WH
for s in(-1,1): # sides in strips, with arches cut over the wheels
    y=s*hw; N=70; X=[x0+(x1-x0)*i/N for i in range(N+1)]
    lo=[max([zb]+[Rw+math.sqrt(max(0,.66**2-(x-w)**2)) for w in wx if abs(x-w)<.66]) for x in X]
    vs=[(x,y,z) for x,z in zip(X,lo)]+[(x,y,2.05) for x in X]+[(x,y,2.72) for x in X]+[(x,s*(hw-.16),zt) for x in X]; n=N+1
    fs=[(a*n+i,a*n+i+1,a*n+n+i+1,a*n+n+i) for a in range(3) for i in range(N)]; b.add('white',vs,fs if s<0 else [f[::-1] for f in fs])
    b.tint=(.03,.035,.04)
    for i in range(9): c=x0+.75+i*.83; b.box('dark',(c,s*(hw+.004),2.37),(.70,.012,.52),bev=.004)
    b.tint=(.30,.30,.30)
    for z in(1.95,1.25): b.box('white',((x0+x1)/2,s*(hw+.01),z),(x1-x0-.1,.03,.05),bev=.008)
    b.tint=WH
    for w in wx: b.tube('white',[(w+math.cos(a)*.665,s*(hw+.005),Rw+math.sin(a)*.665) for a in np.linspace(.08,pi-.08,18)],.022,6)
quad('white',[(x0,-hw+.16,zt),(x1,-hw+.16,zt),(x1,hw-.16,zt),(x0,hw-.16,zt)],(0,0,1))
# rear wall
quad('white',[(x0,-hw,zb),(x0,hw,zb),(x0,hw,2.72),(x0,-hw,2.72)],(-1,0,0)); quad('white',[(x0,-hw,2.72),(x0,hw,2.72),(x0,hw-.16,zt),(x0,-hw+.16,zt)],(-1,0,0))
b.tint=(.07,.07,.07); b.box('white',(x0-.08,0,.60),(.14,2.36,.24)); b.box('dark',((x0+x1)/2,0,.62),(x1-x0-.6,.9,.22)); b.box('dark',(wx[0],0,Rw),(.12,1.7,.12)); b.box('dark',(wx[1],0,Rw),(.16,1.5,.16))
b.tint=(1,1,1)
for s in(-1,1):
    b.box('red',(x0-.012,s*.98,1.02),(.03,.16,.16),bev=.01); b.tint=(.7,.7,.68); b.box('white',(x0-.012,s*.98,.84),(.03,.16,.12),bev=.01); b.tint=(1,1,1)
# flat front, seen through the sheep's mouth: two-piece windscreen, white dash, grille and bumper below the lip
xf=x1; b.tint=WH; quad('white',[(xf,-hw,zb),(xf,hw,zb),(xf+.05,hw,1.45),(xf+.05,-hw,1.45)],(1,0,0)); quad('white',[(xf-.12,-hw,2.55),(xf-.12,hw,2.55),(xf-.22,hw-.16,zt),(xf-.22,-hw+.16,zt)],(1,0,.2))
for s in(-1,1): quad('white',[(xf+.05,s*hw,1.45),(xf+.05,s*(hw-.07),1.45),(xf-.12,s*(hw-.07),2.55),(xf-.12,s*hw,2.55)],(1,0,0))
b.box('white',(xf-.03,0,2.0),(.05,.07,1.12),Matrix.Rotation(-.153,3,'Y'),.01)
b.tint=(.02,.024,.028); quad('dark',[(xf+.03,-hw+.07,1.46),(xf+.03,hw-.07,1.46),(xf-.135,hw-.07,2.54),(xf-.135,-hw+.07,2.54)],(1,0,.1))
b.tint=(.05,.05,.05)
for s in(-1,1): b.tube('dark',[(xf+.07,s*.15,1.44),(xf+.045,s*.62,1.56),(xf+.0,s*.75,2.05)],.012,5)
for i in range(6): b.box('dark',(xf+.055,0,.74+i*.075),(.03,1.5,.03),bev=.006)
b.box('dark',(xf+.20,0,.52),(.26,2.34,.26),bev=.03); b.box('dark',(xf+.17,0,.33),(.2,1.7,.10),bev=.02)
b.tint=(1,1,1)
for s in(-1,1): b.lathe('chrome',(xf+.05,s*.95,.98),(1,0,0),[(0,.12),(.03,.115),(.035,.10)],20); b.tint=(.75,.76,.78); b.lathe('white',(xf+.06,s*.95,.98),(1,0,0),[(0,.10),(.018,.05),(.02,0)],20); b.tint=(1,1,1)
# ---------------- roof deck, rails, DJ bay on the left (the crew's "party side")
DZ=F(0,146,0).z; dk0,dk1=F(-348,0,0).x,F(-92,0,0).x; b.tint=(.34,.30,.24)
for i in range(13): x=dk0+(dk1-dk0)*(i+.5)/13; b.box('wood',(x,0,DZ-.02),((dk1-dk0)/13-.008,4.0 if -2.1<x<.4 else 3.6,.035),bev=.004)
b.tint=(.12,.12,.12)
for i in range(7): x=dk0+.1+(dk1-dk0-.2)*i/6; b.box('dark',(x,0,DZ-.10),(.06,3.6,.12))
for i in range(4):
    for s in(-1,1): b.box('dark',(dk0+.4+(dk1-dk0-.8)*i/3,s*1.0,(zt+DZ)/2-.05),(.06,.06,DZ-zt),bev=.005)
b.tint=(.62,.62,.62); pip=lambda *p,r=.024: b.tube('pale',[F(*q) for q in p],r,8)
pip((-96,190,-66),(-146,190,-66),(-150,190,-66),(-150,146,-66)); pip((-150,168,-66),(-100,168,-66)); pip((-255,140,-66),(-255,196,-66)); pip((-255,191,-66),(-284,192,-62)); pip((-255,191,-66),(-255,191,-22)); pip((-255,168,-66),(-282,168,-64))
for x in(-282,): pip((x,146,-50),(x,192,-60+(-255-x)*-.12))
# bay: posts, back wall with the light screen, canopy, desk
xa,xb=-152,-242; zi,zo=-24,-82
for x in(xa,xb): pip((x,146,zi),(x,190,zi)); pip((x,146,zo),(x,187 if x==xa else 191,zo)); pip((x,189,zi),(x,187 if x==xa else 191,zo))
pip((xa,187,zo),(xb,191,zo)); pip((xa,190,zi),(xb,190,zi))
b.tint=(.40,.33,.24); quad('matte',[F(xa,146,zi+1),F(xb,146,zi+1),F(xb,190,zi+1),F(xa,190,zi+1)],(0,-1,0)); b.tint=(1,1,1)
p=[F(xa-1,148,zi-1),F(xb+1,148,zi-1),F(xb+1,187,zi-1),F(xa-1,187,zi-1)]; g.add('baasign',p,[(0,1,2,3) if (p[1]-p[0]).cross(p[2]-p[0]).y>0 else (3,2,1,0)],[(0,0),(1,0),(1,1),(0,1)],False)
# canvas shade with a ragged drop edge
def can(u,w): # u along, w from the back over the front edge
    x=xa+6+(xb-xa-12)*u; sag=5*math.sin(pi*u)*(.4+.6*math.sin(pi*min(1,w/.8)))+1.2*math.sin(u*23+w*3)*w
    if w<.8: k=w/.8; return F(x,192+(k*-1.5)+u*3*k-sag,zi+4+(zo-zi-10)*k)
    k=(w-.8)/.2; return F(x,190.5+u*3-sag*.5-k*(8+2.5*math.sin(u*31)+1.5*math.sin(u*77)),zo-6-1.5*math.sin(u*19)*k)
G=[[can(i/40,j/14) for j in range(15)] for i in range(41)]; b.tint=(.62,.54,.40); b.grid('cloth',G,[[(i/40*2.2,j/14*1.7) for j in range(15)] for i in range(41)],flip=((G[1][0]-G[0][0]).cross(G[0][1]-G[0][0])).z<0)
# desk: a white front under the bay, decks, mixer, laptop, two wedge monitors
b.tint=(.78,.77,.74); c=F(-206,0,-86); 
b.box('white',F(-206,151,-83),(92*I,.03,13*I),bev=.006); b.box('white',F(-206,157,-75),(92*I,17*I,.03),bev=.005)
b.tint=(.035,.035,.04)
for x in(-185,-222): b.box('dark',F(x,159.5,-75),(13*I,14*I,4*I),bev=.01)
b.box('dark',F(-203.5,160,-75),(13*I,14*I,4*I),bev=.01)
b.tint=(.5,.5,.52)
for x in(-185,-222): b.lathe('steel',F(x,161.6,-75),(0,0,1),[(0,.13),(.012,.13),(.014,0)],24)
b.tint=(.6,.6,.62); b.box('alu',F(-170,163,-78),(13*I,.012,9*I),Matrix.Rotation(.25,3,'X'),.004)
b.tint=(.03,.03,.03)
for x in(-159,-236): b.box('dark',F(x,166,-72),(16*I,13*I,18*I),Matrix.Rotation(-.35 if x>-200 else .35,3,'Z'),.02)
# the ram badge on the back wall (its real outline: a black heart-like head with a white face)
def flat(col,pts,off,cx=-214,cy=172,s=1):
    p=[F(cx+a*s,cy+e*s,zi-2-off) for a,e in pts]; n=(p[1]-p[0]).cross(p[2]-p[0]); b.tint=col; q=tuple(range(len(p))); ar=sum((p[i]-p[0]).cross(p[(i+1)%len(p)]-p[0]).y for i in range(len(p))); b.add('dark' if col[0]<.1 else 'white',p,[q if ar>0 else q[::-1]],None,False); b.tint=(1,1,1)
half=[(0,5.2),(1.6,7.4),(4.4,8.6),(7.2,7.6),(8.6,4.6),(8.2,.6),(6.0,-3.4),(3.2,-7.0),(0,-9.6)]; flat((.015,.015,.015),half+[(-a,e) for a,e in half[-2:0:-1]],1)
hf=[(0,3.0),(2.0,3.4),(3.2,1.8),(2.6,-1.6),(1.6,-5.0),(0,-6.4)]; flat((.8,.8,.78),hf+[(-a,e) for a,e in hf[-2:0:-1]],1.8)
# struts from the deck up into the hollow head
b.tint=(.30,.30,.30)
for z in(-28,28): pip((-60,121,z),(-60,228,z),r=.03); pip((-92,146,z),(-86,192,z),r=.03); pip((-60,176,z),(-28,200,z)); 
pip((-60,190,-28),(-60,190,28),r=.03); pip((-28,200,-28),(-28,200,28)); pip((-60,150,-40),(-60,150,40),r=.03); b.tint=(1,1,1)
# ---------------- the way in: a pink ring in the rear, a curtain below it, and the rolling stairs
cr=F(-372,143,0); rr0=.61; b.tint=(.55,.55,.55)
bx=F(-370,0,0).x; b.tint=(.16,.13,.13)
# wall round the ring, cut as a fan
n=48; vs=[];h0,h1=DZ-.75,F(0,177,0).z
for i in range(n):
    a=2*pi*i/n; d=V((0,math.cos(a),math.sin(a))); vs.append(cr+d*rr0)
    t=min([1.10/abs(d.y) if abs(d.y)>1e-6 else 9]+([(h1-cr.z)/d.z] if d.z>1e-6 else [(cr.z-h0)/-d.z] if d.z<-1e-6 else [9])); vs.append(cr+d*max(t,rr0))
fs=[(2*i,2*i+1,(2*i+3)%(2*n),(2*i+2)%(2*n)) for i in range(n)]; b.add('matte',vs,fs,None,False); 
if (vs[1]-vs[0]).cross(vs[3]-vs[0]).x>0: b.p['matte'][1][-n:]=[f[::-1] for f in fs]
b.tint=(1,1,1)
W=[[cr+V((x,math.cos(2*pi*j/40)*rr0,math.sin(2*pi*j/40)*rr0)) for x in(0,.3,.62,.95)] for j in range(40)]
g.grid('baaglow',W,[[(j/40,x/3) for x in range(4)] for j in range(40)],close_u=True,flip=True); g.lathe('baaglow',cr+V((.95,0,0)),(-1,0,0),[(0,rr0),(.02,0)],32); g.torus('baaglow',cr+V((-.03,0,0)),(1,0,0),rr0+.03,.045,48,8)
CU=[[V((bx-.10-.035*math.sin(u*46),-.95+1.9*u,z+.0)) for z in np.linspace(1.0,cr.z-rr0-.02,8)] for u in np.linspace(0,1,120)]; b.tint=(.74,.73,.71); b.grid('cloth',CU,None,flip=False); b.tint=(1,1,1)
st0,st1=F(-392,116,0),F(-474,6,0); N=11; b.tint=(.22,.22,.23); hw2=.36; cy=.0
for i in range(N):
    t=i/(N-1); p=st0.lerp(st1,t); b.box('pale',(p.x,cy,p.z),(.20,hw2*2,.025),bev=.004)
for s in(-1,1):
    y=cy+s*hw2; a=V((st0.x+.08,y,st0.z)); e=V((st1.x-.08,y,st1.z-.10)); q=lambda *p,r=.019:b.tube('pale',p,r,7)
    q(a,e); u=V((0,0,.92)); q(a+u+V((.12,0,0)),e+u*.98+V((.06,0,0)),e+V((-.05,0,.55)),e); q(a+u*.5,e+u*.5+V((.05,0,0)))
    for t in(0,.33,.66,1): p=a.lerp(e,t); q(p,p+u*.98)
    q(a,V((a.x,y,.12))); q(V((a.x,y,.12)),V((e.x,y,.12))); q(V((a.x,y,.12)),a.lerp(e,.5)); q(V((x0,s*.36,.62)),V((a.x,y,.62)))
    for x in(a.x,e.x+.1): b.tint=(.12,.12,.12); b.lathe('rubber',(x,y-.02,.115),(0,1,0),[(0,.0),(0,.07),(.04,.07),(.04,0)],16); b.tint=(.22,.22,.23)
    # warm rope light up both rails
    A,E=a+u*1.0+V((.12,0,.03)),e+u*.98+V((.06,0,.03)); 
    for j in range(5): g.tube('baarope',[A.lerp(E,j/5+.02),A.lerp(E,(j+1)/5-.02)],.011,6)
q(V((st0.x+.2,-hw2,.62)),V((st0.x+.2,hw2,.62)))
b.tint=(1,1,1); b.tint=(.22,.22,.23); b.box('pale',(st0.x+.10,cy,st0.z),(.34,.74,.03),bev=.004); b.tint=(1,1,1)
# ---------------- the black tulle sash on the left flank
path=[F(-283,193,-66),F(-284,172,-80),F(-286,146,-92),F(-288,118,-100),F(-289,90,-102),F(-289,62,-98),F(-291,34,-96),F(-292,14,-95),F(-293,10,-96)]; D_=cat([tuple(p) for p in path],10); ln=len(D_)
for k in range(260):
    t=rr(0,.93); i=int(t*(ln-1)); c=V(D_[i]); tg=(V(D_[min(i+2,ln-1)])-V(D_[max(0,i-2)])).normalized(); L_=rr(.35,.85); wd=rr(.14,.34); x=rr(-.26,.26)*(1+.5*t); o=rr(.03,.17); G=[]
    for a in range(5):
        r=[]
        for j in range(7):
            s=j/6-.5; f=a/4; r.append(c+tg*(f*L_*(1+.12*math.sin(k*3+j*2.1)*f))+V((x+s*wd*(1+f*.7),(o*(1-.2*f)+.035*math.sin(j*2.6+k)+.05*f)*1,0)))
        G.append(r)
    q=rr(.5,1.7); b.tint=(q,q,q); G=[[V((q.x,q.y,max(q.z,.14+.03*(j%3)))) for j,q in enumerate(r)] for r in G]; b.grid('baatulle',G,[[(j/6,a/4+k%7) for j in range(7)] for a in range(5)])
b.tint=(1,1,1)
b.make('body'); gl=g.make('lights_glow')
for n,(x,y,w) in {'FL':(wx[0],1.03,.27),'FR':(wx[0],-1.03,.27),'RL':(wx[1],1.05,.27),'RR':(wx[1],-1.05,.27),'RL2':(wx[1],.73,.27),'RR2':(wx[1],-.73,.27)}.items(): wheel(n,x,y,Rw,w,rim=(.60,.60,.58))
st=empty('steer',(x1-.32,.62,1.62)); st.rotation_euler=(0,-.9,0); w_=B3(); w_.torus('dark',(0,0,0),(0,0,1),.21,.016,24,6); w_.tube('dark',[(-.2,0,0),(.2,0,0)],.012,6); w_.make('steer',parent=st)
print('WB',wx[0]-wx[1],'mid',(wx[0]+wx[1])/2,'X',min(p[0] for q in b.p.values() for p in q[0]),max(p[0] for q in b.p.values() for p in q[0]),'EYE',[tuple(round(a,2) for a in e[0]) for e in EYE])
finish_('baaahs')
