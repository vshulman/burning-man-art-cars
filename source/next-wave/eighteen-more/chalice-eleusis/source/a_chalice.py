# Chalice to Eleusis (House of Fabl, 2023): a copper goblet on its side, half sunk in the dust. Mouth towards -x, foot towards +x. Measured in 1737 (side), x1 (behind), 1738 (into the mouth), 1739 (the disc at the end)
from nwlib import *
from geo2 import *
from shapely.affinity import rotate as srot,scale as ssc
import json
random.seed(2023);rng=random.Random(11)
PM=tuple(json.load(open('chalice.hq.json'))['materials']['patina'][5])
MEAN.update(patina=PM,cloth=tuple(json.load(open("chalice.hq.json"))["materials"]["cloth"][5]),sheet=(.544,.531,.506),iron=(.157,.118,.102),ink=(.79,.79,.79),letter=(.79,.79,.79),rimv=(.544,.531,.506),linv=(.157,.118,.102),wood=(.312,.256,.191))
for k_ in MEAN:
    if k_ not in M:mm(k_,(1,1,1),.5,0)
b=K();Z=V((0,0,1));R_=math.radians
# stations, solved from four photos at once: distance along, centre x y z, lean and turn in degrees, radius. The stem curls sideways
X0=4.8
ST=[(a,x-X0,y,z,l,t,r) for a,x,y,z,l,t,r in((0,0,0,2.185,18.3,0,2.96),(1.06,1.006,0,1.852,18.3,0,2.945),(2.13,2.022,0,1.516,18.3,0,2.898),(3.24,3.076,0,1.167,18.3,0,2.69),(3.98,3.78,0,.935,18.3,0,2.34),(4.68,4.445,0,.714,18.3,0,1.83),(5.15,4.89,.01,.575,17,1,1.32),(5.60,5.32,.02,.445,15,2,.96),(6.10,5.81,.04,.29,12,5,.69),(6.80,6.49,.09,.12,7,10,.535),(7.40,7.08,.14,.06,1,13,.515),(7.80,7.47,.23,.05,-3,17,.56),(8.15,7.80,.32,.05,-6,19,.66),(8.50,8.13,.42,.05,-9,21,.86),(8.82,8.43,.52,.06,-11,22,1.16),(9.15,8.74,.61,.06,-12,22,1.50),(9.48,9.05,.72,.07,-12,22,1.75),(9.80,9.35,.82,.07,-12,22,1.86),(10.20,9.73,.92,.08,-12,22,1.90))]
def sta(s):
    s=max(0,min(ST[-1][0]-1e-6,s));i=max(j for j in range(len(ST)) if ST[j][0]<=s);i=min(i,len(ST)-2);p,q=np.array(ST[i]),np.array(ST[i+1]);a=np.array(ST[max(0,i-1)]);c=np.array(ST[min(len(ST)-1,i+2)]);t=(s-p[0])/(q[0]-p[0]);h=q[0]-p[0]
    m0=(q-a)/max(1e-6,q[0]-a[0])*h if i else (q-p);m1=(c-p)/max(1e-6,c[0]-p[0])*h if i<len(ST)-2 else (q-p);return (2*t**3-3*t*t+1)*p+(t**3-2*t*t+t)*m0+(-2*t**3+3*t*t)*q+(t**3-t*t)*m1
def axes(s):
    _,x,y,z,l,t,r=sta(s);l=R_(l);t=R_(t);return V((x,y,z)),V((math.sin(l)*math.cos(t),math.sin(l)*math.sin(t),math.cos(l))),V((math.sin(t),-math.cos(t),0)),V((math.cos(l)*math.cos(t),math.cos(l)*math.sin(t),-math.sin(l))),r
def at(s,f,h=0):  # f: degrees from the top, towards -y; h: outwards, or a rule for it along the way
    c,u,i,_,r=axes(s);a=R_(f);r+=h(s) if callable(h) else h;return c+u*r*math.cos(a)+i*r*math.sin(a)
def nrm(s,f):
    e=.02;u=at(s+e,f)-at(s-e,f);v=at(s,f+.5)-at(s,f-.5);n=v.cross(u) ;n.normalize();o=at(s,f,.1)-at(s,f);return n if n.dot(o)>0 else -n
LON=[-8.2+36*i-(360 if i>4 else 0) for i in range(10)];RIBS=[0,1.06,2.13,3.24,4.68];FR=[5.75,7.55,8.75,9.55]
LOW=-.10
# the keyhole, in the skin's own flat measure: along the goblet and around it
KS,KF=1.60,-62.2
def kh(g=0):
    head=Point(0,0).buffer(.42,pick(12,6,3));sk=Polygon([(.10,-.20),(.58,-.24),(1.42,-.66),(1.42,.60),(.62,.24),(.10,.20)]);return shapely.unary_union([head,sk]).buffer(g,join_style=2)
KEY=kh();R0=2.92
def sf(p):return KS+p[0],KF+math.degrees(p[1]/R0)
def fs(s,f):return s-KS,R_(f-KF)*R0
SEED_=[rng.uniform(0,6) for _ in range(6)]
def burn(s,f,s0,s1,f0,f1):  # soot of the torch: along the seams, longer in some places, more towards the ground
    if FARL:return 1.
    n=lambda a,c:math.sin(a+SEED_[0])+math.sin(a*2.3+c+SEED_[1])*.7+math.sin(a*5.1-c*1.7+SEED_[2])*.45
    r=sta(s)[6];ds=min(s-s0,s1-s);df0=abs(R_(f-f0))*r;df1=abs(R_(f1-f))*r;k=0
    for d,a,w in((ds,f*.16+s0*3,.13),(df0,s*2.3+f0,.12),(df1,s*2.3+f1+1,.05)):k=max(k,(.52+.20*n(a,s0))*math.exp(-max(0,d)/(w*(1+.45*n(a*.7,f0*.1))**2+.02)))
    low=.16*max(0,abs(((f+180)%360)-180)-70)/60;return max(.30,1-max(0,k)-low)
def skin(s0,s1,f0,f1,h,m,tint,ns,nf,inside=False):  # one sheet between four seams, cut by the keyhole
    b.tint=tint;ou,ov=rng.uniform(0,6),rng.uniform(0,6);rr_=sta((s0+s1)/2)[6]
    P=box(*(min(fs(s0,f0)[0],fs(s1,f1)[0]),min(fs(s0,f0)[1],fs(s1,f1)[1])),*(max(fs(s0,f0)[0],fs(s1,f1)[0]),max(fs(s0,f0)[1],fs(s1,f1)[1])))
    if KEY.intersects(P) and s0<3.2:
        for i in range(ns):
            for j in range(nf):
                a,c=s0+(s1-s0)*i/ns,s0+(s1-s0)*(i+1)/ns;d,e=f0+(f1-f0)*j/nf,f0+(f1-f0)*(j+1)/nf;q=box(fs(a,d)[0],fs(a,d)[1],fs(c,e)[0],fs(c,e)[1]).difference(KEY)
                for g in polys(q):
                    for t in tri(g):
                        V_=[at(*sf(p),h) for p in t];U=[(p[0]+ou,p[1]+ov) for p in t];n=(V_[1]-V_[0]).cross(V_[2]-V_[0]);o=nrm(*sf(t[0]))
                        if (n.dot(o)>0)==inside:V_=V_[::-1];U=U[::-1]
                        b.add(m,V_,[(0,1,2)],U,True)
                        if m=='patina' and not inside:scorch(3,[sf(p) for p in (t if not ((n.dot(o)>0)==inside) else t[::-1])],s0,s1,f0,f1)
        return
    G=[];U=[]
    for i in range(ns+1):
        s=s0+(s1-s0)*i/ns;G.append([at(s,f0+(f1-f0)*j/nf,h) for j in range(nf+1)]);U.append([(s+ou,R_(f0+(f1-f0)*j/nf)*rr_+ov) for j in range(nf+1)])
    b.grid(m,G,U,flip=not inside,mask=lambda i,j:max(G[i+e][j+q].z for e in(0,1) for q in(0,1))>LOW)
    if m=='patina' and not inside:scorch((ns+1)*(nf+1),[(s0+(s1-s0)*i/ns,f0+(f1-f0)*j/nf) for i in range(ns+1) for j in range(nf+1)],s0,s1,f0,f1)
def scorch(n,SF,s0,s1,f0,f1):
    T=b.t['patina'];o=len(T)-n
    for i,(s,f) in enumerate(SF):
        k=burn(s,f,s0,s1,f0,f1);c=T[o+i];T[o+i]=(c[0]*k,c[1]*k**1.18,c[2]*k**1.05)
COP=((.54,.205,.080),(.46,.172,.070),(.60,.245,.110),(.38,.142,.064),(.56,.220,.100),(.66,.30,.165),(.33,.122,.060))
# ---- copper sheets: each field between ribs is made of three strips, joined a little unevenly
def field(s0,s1,f0,f1,strips,ns,nf,pal=COP):
    c=[f0+(f1-f0)*(k/strips+(rng.uniform(-.06,.06) if 0<k<strips else 0)) for k in range(strips+1)];base=rng.uniform(.85,1.12)
    for k in range(strips):
        t=vary(rng.choice(pal),.10);fm=abs((c[k]+c[k+1])/2);top=1+.20*max(0,1-abs(((fm+180)%360)-180)/70)
        skin(s0,s1,c[k],c[k+1],rng.uniform(-.003,.003) if HQ else 0,'patina',tuple(v*base*w for v,w in zip(t,(top*.95,top*1.03,top*1.15))),ns,nf)
bd=RIBS+FR+[10.2]
for s0,s1 in zip(bd,bd[1:]):
    st=s1<5 ;n=pick(3 if st else 1,1,1);ns=max(1,round((s1-s0)/pick(.10,.20,.5)));r=sta((s0+s1)/2)[6];nf=max(1,round(r*R_(36)/n/pick(.10,.22,.9)))
    for f in LON:
        if min(at(s0,f+18).z,at(s1,f+18).z)>-1.3:field(s0,s1,f,f+36,n,ns,nf)
# ---- frame: ribs round it and bars along it, bolted
BR=(.205,.118,.072)
def strap(P,N,w,t,tint,m='iron',sides=True):  # flat bar over a path
    b.tint=tint;k=len(P);R=[];L=0;U=[]
    for i,(p,n) in enumerate(zip(P,N)):
        d=(P[min(i+1,k-1)]-P[max(i-1,0)]).normalized();y=n.cross(d).normalized()
        if i:L+=(p-P[i-1]).length
        R.append([p-y*w/2-n*.02,p-y*w/2+n*t,p+y*w/2+n*t,p+y*w/2-n*.02]);U.append([(L,0),(L,t),(L,t+w),(L,2*t+w)])
    for j in range(3):
        if FARL and j!=1:continue
        b.grid(m,[[r[j],r[j+1]] for r in R],[[u[j],u[j+1]] for u in U],smooth=False,flip=True)
def ring(s,w,t,tint,inner=0):
    n=pick(90,36,14);F=[-180+360*i/n for i in range(n+1)];seg=[];
    for f in F+[None]:
        ok=f is not None and at(s,f).z>-.25 and not(1.0<s<3.1 and KEY.buffer(.05).contains(Point(fs(s,f))))
        if ok:seg.append(f)
        elif len(seg)>1:
            P=[at(s,f,(lambda s:-inner(s)) if callable(inner) else -inner) for f in seg];N=[nrm(s,f)*(-1 if inner else 1) for f in seg];strap(P,N,w,t,tint);seg=[]
        else:seg=[]
for s in RIBS[1:]:ring(s,.055,.050,vary(BR,.12))
for s in FR:ring(s,.045,.035,vary(BR,.12))
def bars(s0,s1,f,w,t,inner=0,tint=BR):
    n=max(2,round((s1-s0)/pick(.12,.30,.9)));seg=[]
    for i in range(n+2):
        s=s0+(s1-s0)*i/n if i<=n else None;ok=s is not None and at(s,f,(lambda s:-inner(s)) if callable(inner) else -inner).z>-.15 and not KEY.buffer(.05).contains(Point(fs(s,f)))
        if ok:seg.append(s)
        elif len(seg)>1:P=[at(s,f,(lambda s:-inner(s)) if callable(inner) else -inner) for s in seg];N=[nrm(s,f)*(-1 if inner else 1) for s in seg];strap(P,N,w,t,vary(tint,.1));seg=[]
        else:seg=[]
for i,f in enumerate(LON):
    bars(.03,5.7 if i%2 else 10.17,f,.042,.036)
    if HQ:   # bolt heads
        for s in np.arange(.2,5,.27):
            p=at(s,f);
            if p.z>.05 and not KEY.buffer(.08).contains(Point(fs(s,f))):b.tint=(.20,.14,.10);n=nrm(s,f);b.lathe('iron',p+n*.036,n,[(0,.011),(.007,.009),(.009,0)],6)
if HQ:
    for s in RIBS[1:]:
        for f in range(-176,180,8):
            p=at(s,f)
            if p.z>.05 and not KEY.buffer(.08).contains(Point(fs(s,f))):b.tint=(.20,.14,.10);n=nrm(s,f);b.lathe('iron',p+n*.05,n,[(0,.011),(.007,.009),(.009,0)],6)
# ---- inside: sacking stretched between the frame
DS=4.06
def IN(s):return .13 if s<=3.24 else .13+(s-3.24)/(DS-3.24)*(sta(DS)[6]-1.25-.13)
IM=lambda s:-IN(s)
for s0,s1 in zip(RIBS[:4],RIBS[1:4]+[DS]):
    ns=max(1,round((s1-s0)/pick(.2,.5,1.2)));r=sta((s0+s1)/2)[6];nf=max(1,round(r*R_(36)/pick(.2,.5,1.3)))
    for f in LON:skin(s0,s1,f,f+36,IM,'cloth',vary((.37,.265,.145),.06),ns,nf,True)
if not FARL:
    for s in RIBS[1:4]:ring(s,.05,.05,vary((.15,.092,.062),.1),IN)
    for f in LON:bars(.05,DS,f,.042,.045,IN,(.19,.112,.070))
    if HQ:
        for f in LON:
            for s in np.arange(.25,DS,.45):
                for e in(-1,1):
                    p=at(s,f+e*.9,IM)
                    if p.z>.05 and not KEY.buffer(.08).contains(Point(fs(s,f))):b.tint=(.55,.54,.52);n=-nrm(s,f);b.lathe('sheet',p+n*.006,n,[(0,.012),(.006,.010),(.008,0)],6)
# ---- rim: zinc plates with cut-out letters
l=R_(18.3);AX=V((-math.cos(l),0,math.sin(l)));UPv=V((math.sin(l),0,math.cos(l)));RI=V((0,-1,0));RC=V((-X0,0,2.185))+AX*.05
def rimp(f,r,h=0):a=R_(f);return RC+UPv*r*math.cos(a)+RI*r*math.sin(a)+AX*h
ro,ri=3.03,2.70;n=pick(120,54,24);ZN=(.215,.215,.222)
for k in range(10):
    f0,f1=-180+36*k+8.5,-180+36*(k+1)+8.1;t=vary(ZN,.07);m=max(1,round(n/10));F=[f0+(f1-f0)*i/m for i in range(m+1)];F=[f for f in F]
    for (a,ha),(c,hc),q in(((ri,0),(ro,0),1),((ro,0),(ro,-.10),1),((ri,-.10),(ri,0),1)):
        b.tint=t;rows=1 if q!=1 or a!=ri or c!=ro else pick(3,1,1);G=[[rimp(f,a+(c-a)*j/rows,ha+(hc-ha)*j/rows) for j in range(rows+1)] for f in F];b.grid('rimv',G,[[(R_(f)*3,(a+(c-a)*j/rows)+(ha+(hc-ha)*j/rows)) for j in range(rows+1)] for f in F],smooth=True,mask=lambda i,j:max(G[i][j].z,G[i+1][j+1].z)>LOW)
if not FARL:
    font=bpy.data.fonts.load('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf');W0=b.write
    def glyph(t,o,x,y,size,depth,m):
        cu=bpy.data.curves.new('t','FONT');cu.body=t;cu.font=font;cu.size=size;cu.align_x='CENTER';cu.resolution_u=pick(3,1,1);ob=bpy.data.objects.new('t',cu);sc.collection.objects.link(ob);me=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()));w=max([v.co.x for v in me.vertices],default=0)-min([v.co.x for v in me.vertices],default=0);z=x.cross(y)
        for p in me.polygons:b.add(m,[o+x*me.vertices[i].co.x+y*me.vertices[i].co.y+z*depth for i in p.vertices],[tuple(range(len(p.vertices)))],None,False)
        bpy.data.objects.remove(ob);return w
    T="IF YOU DIE BEFORE YOU DIE · YOU WON'T DIE WHEN YOU DIE · ";wd=dict(zip("IFYOUDEBRWNTH'· ",(.42,.66,.74,.82,.78,.78,.68,.70,.74,1.04,.78,.70,.82,.25,.35,.34)));tot=sum(wd[c] for c in T)
    for k in range(3):
        u=0
        for c in T:
            f=-57+120*(k-1)+120*(u+wd[c]/2)/tot+120*0;u+=wd[c];p=rimp(f,2.79,.004)
            if c==' ' or p.z<-.1:continue
            a=R_(f);y=UPv*math.cos(a)+RI*math.sin(a);x=y.cross(AX);b.tint=(.47,.49,.55);glyph(c,p,x,y,.245,.002,'letter')
# ---- keyhole lining: a zinc band with Greek letters
kx=list(KEY.exterior.coords);kp=Polygon(dens(KEY.exterior,pick(.10,.3,9)));c=list(kp.exterior.coords);ccw=kp.exterior.is_ccw;D1=.36
for p,q in zip(c,c[1:]):
    A=[at(*sf(p),.045),at(*sf(q),.045),at(*sf(q),-D1),at(*sf(p),-D1)];mid=at(*sf((kp.representative_point().x,kp.representative_point().y)),-.1);n=(A[1]-A[0]).cross(A[3]-A[0]);b.tint=vary((.24,.19,.16),.06);ce=(A[0]+A[2])/2
    f=(0,1,2,3) if n.dot(mid-ce)>0 else (3,2,1,0);b.add('linv',A,[f],[(0,0),(.2,0),(.2,.4),(0,.4)],False)
    O=[at(*sf(tuple(np.array(v)+0)),.045) for v in(p,q)]
if not FARL:
    o=kp.buffer(.055,join_style=2)
    for t in [t for g in polys(o.difference(kp)) for t in tri(g)]:
        V_=[at(*sf(p),.046) for p in t];n=(V_[1]-V_[0]).cross(V_[2]-V_[0]);b.tint=(.10,.065,.045);b.add('iron',V_ if n.dot(nrm(*sf(t[0])))>0 else V_[::-1],[(0,1,2)],None,False)
    L_=kp.exterior;G_='ΧΑΟΣ ΚΟΣΜΟΣ ';N=int(L_.length/.145)
    for i in range(N):
        g=G_[i%len(G_)]
        if g==' ':continue
        p=L_.interpolate((i+.5)*L_.length/N);q=L_.interpolate(min(L_.length,(i+.5)*L_.length/N+.02));P0,P1=at(*sf((p.x,p.y)),-.235),at(*sf((q.x,q.y)),-.235);x=(P1-P0).normalized();y=nrm(*sf((p.x,p.y)));y=(y-x*y.dot(x)).normalized();z=x.cross(y);mid=at(*sf((kp.representative_point().x,kp.representative_point().y)),-.1)
        if z.dot(mid-P0)<0:x=-x
        b.tint=(.60,.62,.68);glyph(g,P0,x,y,.17,.022,'letter')
# ---- the disc at the end: purple board cut into a swirl, with little crowds behind its windows
_,cx,_y,cz,l_,_t,r_=sta(DS);l=R_(l_);dn=V((-math.cos(l),0,math.sin(l)));du=V((0,-1,0));dv=V((math.sin(l),0,math.cos(l)));DR=1.14;F=F2(V((cx,0,cz)),du,dv);DC=V((cx,0,cz))
F=F2(DC+dn*.0,du,dv);F.n=dn;F=(lambda p,h=0:DC+du*p[0]*DR+dv*p[1]*DR+dn*h)
def put(m,P,h,ti,uv=1.0):
    for g in polys(P):
        T=tri(g);b.tint=ti;V_=[F(p,h) for t in T for p in t];b.add(m,V_,[(3*i,3*i+1,3*i+2) if (V_[3*i+1]-V_[3*i]).cross(V_[3*i+2]-V_[3*i]).dot(dn)>0 else (3*i+2,3*i+1,3*i) for i in range(len(T))],[(p[0]*uv,p[1]*uv) for t in T for p in t],False)
def rimw(m,P,h0,h1,ti,st=.03):
    b.tint=ti
    for g in polys(P):
        for r in [g.exterior]+list(g.interiors):
            c=list(r.coords);s=1 if r.is_ccw==(r is g.exterior) else -1
            for p,q in zip(c,c[1:]):A=[F(p,h0),F(q,h0),F(q,h1),F(p,h1)];n=(A[1]-A[0]).cross(A[3]-A[0]);e=F(((p[0]+q[0])/2+(q[1]-p[1])*.1*(1 if r.is_ccw else -1)*(1 if r is g.exterior else 1),(p[1]+q[1])/2-(q[0]-p[0])*.1*(1 if r.is_ccw else -1)),h0)-A[0];b.add(m,A if n.dot(e)*(1 if r is g.exterior else -1)>0 else A[::-1],[(0,1,2,3)],None,False)
circ=lambda r:Point(0,0).buffer(r,pick(24,10,4))
put('cloth',circ(1.36/DR).difference(circ(.98)),-.03,(.50,.27,.11));b.tint=(.215,.165,.42)
rimw('ink',circ(1.0),-.03,.12,(.20,.15,.40));put('ink',circ(1.0).difference(circ(.965)),.12,(.25,.19,.50));
if not FARL:rimw('ink',circ(.965),.03,.12,(.13,.10,.27)) if 0 else [b.add('ink',[F((.965*math.cos(t),.965*math.sin(t)),.03),F((.965*math.cos(u),.965*math.sin(u)),.03),F((.965*math.cos(u),.965*math.sin(u)),.12),F((.965*math.cos(t),.965*math.sin(t)),.12)],[(0,1,2,3),(3,2,1,0)] if 0 else [(3,2,1,0)],None,True) for t,u in [(2*pi*i/pick(72,30,8),2*pi*(i+1)/pick(72,30,8)) for i in range(pick(72,30,8))]]
def W(*P):return Polygon([((x-862)/600,(570-y)/600) for x,y in [tuple(p) for p in cat([(x,y) for x,y in P]+[P[0]],pick(5,2,1))]]).buffer(0)
WIN=[W((560,142),(600,150),(590,240),(570,275),(535,215),(515,175)),W((500,232),(550,260),(560,330),(530,390),(480,370),(452,310),(462,250)),W((700,290),(740,310),(735,350),(690,390),(650,455),(632,430),(645,340)),W((720,400),(770,415),(770,480),(725,480),(700,520),(685,545),(655,490),(675,420)),W((780,210),(815,212),(835,270),(870,325),(830,342),(775,310),(752,250)),W((900,140),(980,122),(1040,160),(1030,230),(960,280),(900,295),(850,240),(828,190)),W((1060,240),(1110,232),(1127,262),(1100,285),(1045,290)),W((1160,185),(1215,182),(1290,262),(1225,275),(1150,255),(1142,215)),W((1150,350),(1230,345),(1330,390),(1400,480),(1412,560),(1370,605),(1280,610),(1190,550),(1150,460),(1130,390)),W((900,410),(960,390),(988,430),(950,442),(885,445)),W((1000,348),(1090,346),(1103,380),(1085,440),(1040,445),(990,395)),W((1260,625),(1390,630),(1418,690),(1400,765),(1350,775),(1300,720)),W((1090,538),(1140,560),(1170,620),(1160,670),(1110,692),(1060,655),(1045,580)),W((1160,680),(1210,680),(1260,740),(1280,820),(1200,790),(1110,730),(1095,705)),W((930,530),(990,535),(1015,570),(985,590),(935,580),(918,550)),W((960,662),(1000,690),(995,740),(950,735),(940,700)),W((940,745),(1015,745),(1025,780),(985,808),(945,790)),W((1040,782),(1050,830),(1020,890),(970,850),(965,822)),W((910,755),(930,830),(1005,920),(960,985),(905,995),(900,880)),W((880,778),(880,860),(850,892),(790,895),(765,850),(820,810)),W((760,900),(830,925),(830,980),(780,1025),(700,1030),(672,975),(690,915)),W((560,920),(668,910),(668,990),(685,1052),(590,1050),(510,1000),(478,950)),W((1170,832),(1240,845),(1270,920),(1250,1000),(1180,1050),(1112,1085),(1105,1000),(1130,880)),W((350,428),(400,460),(440,555),(350,545),(312,520),(325,450)),W((480,418),(540,450),(575,510),(550,555),(490,545),(448,480)),W((310,575),(350,570),(440,650),(485,740),(450,800),(390,820),(330,760),(305,660)),W((380,558),(460,580),(520,650),(525,735),(480,670)),W((540,575),(600,562),(665,630),(660,678),(590,660),(530,600)),W((675,625),(740,635),(770,662),(700,665)),W((545,690),(610,700),(600,745),(560,750),(540,720)),W((640,710),(700,735),(740,760),(720,795),(640,800),(565,775),(620,750)),W((720,722),(790,718),(812,745),(770,762),(715,745)),W((370,835),(480,830),(560,815),(560,880),(480,885),(400,870)),W((590,832),(660,835),(670,855),(620,880),(580,862))]
WU=shapely.unary_union(WIN)
plate_=circ(.97).difference(WU);put('ink',plate_,.055,(.050,.040,.085))
if not FARL:
    for w in WIN:rimw('ink',w,.055,.0,(.030,.024,.050)) if 0 else None
    SK=((.62,.38,.24),(.48,.28,.17),(.28,.15,.09),(.70,.47,.33),(.20,.42,.60),(.25,.45,.18));CL=((.55,.08,.06),(.70,.42,.08),(.60,.52,.40),(.10,.09,.12),(.42,.12,.45),(.10,.22,.50),(.66,.60,.54),(.55,.25,.08),(.16,.34,.20),(.48,.36,.22))
    for w in WIN:
        x0,y0,x1,y1=w.bounds;put('ink',w,.012,(.10,.040,.14));
        if HQ:   # rows of people, those in front lower
            st=.046;y=y1
            while y>y0-st:
                x=x0+rng.uniform(0,st*.6)
                while x<x1:
                    p=(x,y+rng.uniform(-.010,.010));k=rng.uniform(.8,1.15)
                    body=Polygon([(p[0]-.021*k,p[1]-.085),(p[0]+.021*k,p[1]-.085),(p[0]+.019*k,p[1]-.020),(p[0]+.008,p[1]-.010),(p[0]-.008,p[1]-.010),(p[0]-.019*k,p[1]-.020)]);hd=Point(p).buffer(.0095*k,2);hr=Point(p[0],p[1]+.004).buffer(.0125*k,2);h=.014+(y1-y)*.012
                    for g,c_,dh in((body,rng.choice(CL),0),(hr,rng.choice(((.05,.03,.02),(.25,.13,.05),(.55,.40,.18),(.40,.10,.04),(.60,.58,.55))),.0008),(hd,rng.choice(SK),.0016)):
                        g=g.intersection(w)
                        if g.area>2e-5:put('ink',g,h+dh,vary(c_,.25))
                    if rng.random()<.5:c_=Polygon([(p[0]+.016,p[1]-.022),(p[0]+.026,p[1]-.022),(p[0]+.028,p[1]-.006),(p[0]+.014,p[1]-.006)]).intersection(w);put('ink',c_,h+.002,(.72,.48,.12)) if c_.area>2e-5 else None
                    x+=st*rng.uniform(.62,.9)
                y-=st*1.05
        else:
            for _ in range(int(w.area/.0042)):
                p=(rng.uniform(x0,x1),rng.uniform(y0,y1));g=Point(p).buffer(.030,1).intersection(w);put('ink',g,.016+rng.uniform(0,.006),vary(rng.choice(CL+SK),.2)) if g.area>1e-4 else None
        e=w.buffer(pick(.009,.012,.01),3).difference(w);put('ink',e,.064,(.020,.017,.036));rimw('ink',w,.012,.064,(.022,.018,.04)) if HQ else None
    KEEP=circ(.955).difference(shapely.unary_union([w.buffer(.016) for w in WIN]))
    o=((848-862)/600,(570-625)/600)
    for i in range(12 if HQ else 9):
        for j in range(pick(4,1,1)):
            f0=2*pi*i/(12 if HQ else 9)+j*.085+rng.uniform(-.03,.03);P=[]
            for q in range(pick(40,16,1)):
                t=q/(pick(40,16,2)-1);r=.045*(1.06/.045)**t;f=f0+.92*math.log(r/.045)+.05*math.sin(t*7+i);P.append((o[0]+r*math.sin(f),o[1]+r*math.cos(f)))
            k=LineString(P).buffer(rng.uniform(.0035,.0075),2,cap_style=2).intersection(KEEP)
            for g in polys(k):
                if g.area>3e-4:put('ink',g,.072,(.016,.014,.030));rimw('ink',g,.055,.072,(.018,.015,.033)) if HQ else None
# ---- the underside of the foot: a meander band in relief round two doors
EC,ey,ex,en,r_=axes(10.2);ex=-ex
def E(p,h=0):return EC+ex*p[0]+ey*p[1]+en*h
def putE(m,P,h,ti):
    for g in polys(P):
        T=tri(g);b.tint=ti;V_=[E(p,h) for t in T for p in t];b.add(m,V_,[(3*i,3*i+1,3*i+2) if (V_[3*i+1]-V_[3*i]).cross(V_[3*i+2]-V_[3*i]).dot(en)>0 else (3*i+2,3*i+1,3*i) for i in range(len(T))],[p for t in T for p in t],False)
def edgeE(m,P,h0,h1,ti):
    b.tint=ti
    for g in polys(P):
        for r in [g.exterior]+list(g.interiors):
            c=list(r.coords);cc=r.is_ccw==(r is g.exterior)
            for p,q in zip(c,c[1:]):
                A=[E(p,h0),E(q,h0),E(q,h1),E(p,h1)];n=(A[1]-A[0]).cross(A[3]-A[0]);o_=ex*(q[1]-p[1])-ey*(q[0]-p[0]);o_=o_ if r.is_ccw else -o_;o_=o_ if r is g.exterior else -o_;b.add(m,A if n.dot(o_)>0 else A[::-1],[(0,1,2,3)],None,False)
half=box(-3,-.15,3,3);cE=lambda r:Point(0,0).buffer(r,pick(24,10,5)).intersection(half)
putE('iron',cE(r_+.02).difference(cE(1.06)),.0,(.17,.088,.050));putE('patina',cE(1.06).difference(box(-.012,-1,.012,2)),-.02,(.30,.125,.055));putE('ink',box(-.02,-.1,.02,1.06),-.03,(.01,.008,.007))
if not FARL:
    for a,c_ in((r_+.02,r_-.07),(1.14,1.06)):g=cE(a).difference(cE(c_));putE('iron',g,.045,(.075,.048,.036));edgeE('iron',g,0,.045,(.06,.04,.03))
    nk=9
    for i in range(nk):
        w_=180/nk;L_=LineString([(.02,.03),(.02,.97),(.80,.97),(.80,.20),(.34,.20),(.34,.66),(.56,.66)]).buffer(.062,cap_style=2,join_style=2);P=Polygon(dens(L_.exterior,pick(.12,.35,1)));r0,r1=1.17,r_-.10
        m_=lambda p:((r0+(r1-r0)*p[1])*math.cos(R_(180-w_*(i+.08+p[0]*.98))),(r0+(r1-r0)*p[1])*math.sin(R_(180-w_*(i+.08+p[0]*.98))));g=Polygon([m_(p) for p in P.exterior.coords]).buffer(0);putE('iron',g,.045,vary((.070,.045,.034),.1));edgeE('iron',g,0,.045,(.06,.04,.03)) if HQ else None
    b.tint=(.13,.08,.05);b.bar('iron',E((-.03,.02),.0),E((-.03,1.03),.0),.035,.03)
    if HQ:
        for i in range(44):
            a=pi*(i+.5)/44;b.tint=(.15,.09,.06);b.lathe('iron',E((1.02*math.cos(a),1.02*math.sin(a)),-.02),en,[(0,.011),(.007,.008),(.009,0)],6)
# ---- white box that carries the sign
c=V((5.44-X0,-5.0,0));S0=[c+V((x*.50,y*.34,0)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))];S1=[c+V((x*.42,y*.24,.42+(.03 if y>0 else -.03))) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]
for i in range(4):j=(i+1)%4;b.tint=vary((.62,.56,.46),.04);b.add('ink',[S0[i],S0[j],S1[j],S1[i]],[(0,1,2,3)],None,False)
b.tint=(.64,.59,.50);b.add('ink',S1,[(0,1,2,3)],None,False)
save('chalice',(b,'body'))
