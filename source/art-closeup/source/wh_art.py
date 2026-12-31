# The glass of the Space Whale: every piece drawn from the photos (playa 2016, close ones of 2017 for the face), laid out flat. Output: wh/col.png (glass colours), wh/sdf.png (r: distance to the steel, g: screws, b: how near the tube behind is)
import numpy as np,math,random,sys
from wh_shape import *
from shapely.geometry import Polygon,LineString,Point,MultiPolygon,box
from shapely.ops import unary_union
from shapely import affinity
from scipy.spatial import Voronoi
from scipy.ndimage import binary_opening,distance_transform_edt as E,gaussian_filter as G,map_coordinates
from PIL import Image,ImageDraw
Q=2;N=2048*Q;PM=2048/SC*.996*Q;BW=int(LEN*PM)+8;BH=800*Q;R=random.Random(11)
ss=np.linspace(0,LEN,300);HC=np.array([max(.12,hc(s)) for s in ss]);hcf=lambda s:np.interp(s,ss,HC)
PC=[]  # polygon in metres (s,t), colour, kind of glass
def geoms(g):
    if g.is_empty:return[]
    return [x for x in (g.geoms if hasattr(g,'geoms') else [g]) if x.geom_type=='Polygon' and x.area>2e-4]
def dens(g,m=.12):return g.segmentize(m)
def put(g,c,k='op',over=True,gap=.011):  # a new piece; what lies below gives way
    global PC
    g=g.buffer(0)
    if over:
        b=g.bounds;n=[]
        for p,cc,kk in PC:
            q=p.bounds
            if q[2]<b[0] or q[0]>b[2] or q[3]<b[1] or q[1]>b[3]:n.append((p,cc,kk));continue
            for x in geoms(p.difference(g)):n.append((x,cc,kk))
        PC=n
    for x in geoms(g):PC.append((x,c,k))
U=lambda s,u:(s,u*hcf(s))
def poly(P):return Polygon(P)
def strip(us,ue,a,b,n=30):  # zone between two lines u(s)
    f=us if callable(us) else lambda s:us;g=ue if callable(ue) else lambda s:ue;S=np.linspace(a,b,n);return Polygon([U(s,f(s)) for s in S]+[U(s,g(s)) for s in S[::-1]]).buffer(0)
def vor(pts,zone):
    x0,y0,x1,y1=zone.bounds;d=3;P=np.array(list(pts)+[(x0-d,y0-d),(x1+d,y0-d),(x0-d,y1+d),(x1+d,y1+d),((x0+x1)/2,y0-2*d),((x0+x1)/2,y1+2*d)]);v=Voronoi(P);o=[]
    for i in range(len(pts)):
        r=v.regions[v.point_region[i]];o.append(None if -1 in r or not r else Polygon(v.vertices[r]).intersection(zone))
    return o
def vorc(pts,zone):return [g if g is not None and not g.is_empty and zone.contains(g.centroid) else None for g in vor(pts,full.buffer(.001))]  # whole pieces whose middle lies in the zone, so that zones meet along the lead
rnd=lambda g,r:g.buffer(-r).buffer(r*.98)
ch=lambda L:R.choice(L)
WHITE=[(232,228,222),(222,222,232),(236,232,214),(214,220,230)];CREAM=[(236,226,190),(228,222,200),(240,234,212)];PINK=[(226,150,164),(214,128,148),(236,190,196)];GREEN=[(16,112,66),(24,132,78),(12,92,60)]
TEAL=[(10,120,130),(18,146,150),(8,96,118),(30,160,170)];CYAN=[(30,152,214),(52,178,226),(16,124,196)];BLUE=[(18,44,170),(24,66,190),(20,30,128)];SMOKE=[(34,37,46),(44,47,56),(26,29,40),(52,55,62),(38,44,62)]
ORANGE=[(236,96,20),(244,128,24),(226,72,16)];RED=[(206,34,18),(220,52,22),(176,22,20)];AMBER=[(238,166,30),(246,190,52),(214,138,30)];SAGE=[(130,176,120),(164,196,140),(96,150,104)];INDIGO=[(40,20,150),(56,28,168),(24,18,110)];GOLD=[(150,112,34),(170,128,44)];MAUVE=[(98,50,78),(116,60,92)]
full=Polygon([U(s,0) for s in np.linspace(0,LEN,80)]+[U(s,1) for s in np.linspace(LEN,0,80)])
FL=lambda s:np.interp(s,[5.4,6.2,7.2,8.2,9.2,10.0],[.50,.545,.565,.57,.56,.50])  # the red line along the side
# back: one dark pane in every plate
PAN=body()
def tri_m(sph):return Polygon([(s,(1-ph/pi)*hcf(s)) for s,ph in sph])
for P,uv,sph in PAN:
    g=tri_m(sph);s,t=g.centroid.x,g.centroid.y;u=t/hcf(s)
    if s<5.0:continue
    w=sm(8.2,5.2,s) if s<8.2 else 0
    c=ch(SMOKE) if R.random()>.16+.5*w else ch(TEAL+BLUE+[(20,60,84)] if s<9 else INDIGO+[(26,54,80),(92,96,112)])
    if s>13.1:c=ch(WHITE+[(176,170,206),(150,160,190)])
    if w>.4 and R.random()<.4:  # plates near the neck are cut in two or three
        q=[np.array(x) for x in list(g.exterior.coords)[:3]];m=q[0]*.45+q[1]*.55;put(Polygon([q[0],m,q[2]]),c);put(Polygon([m,q[1],q[2]]),ch(TEAL+CYAN+BLUE+WHITE))
    else:put(g,c,'sm' if c in SMOKE else 'op')
# neck and shoulder: kites and rounded white cells
z=strip(.0,.62,4.6,6.6,30);pts=[(R.uniform(4.3,6.9),R.uniform(0,.72)*4.9) for _ in range(150)]
for g in vorc(pts,z):
    if g is None or g.is_empty:continue
    u=g.centroid.y/hcf(g.centroid.x);c=ch(CYAN+TEAL+BLUE+WHITE) if u>.3 else ch(GREEN+TEAL+[(20,70,60),(210,60,24)]+SMOKE);put(g,c)
# head: long rounded cells in rows along the jaw
rows=[(.05,.46,WHITE+CREAM+PINK[2:]),(.145,.50,WHITE+[(96,150,190),(60,120,170)]),(.24,.50,CREAM+WHITE+PINK[2:]),(.34,.95,CYAN+CYAN+TEAL),(.44,.52,WHITE+CREAM),(.53,.56,CREAM+WHITE+[(180,186,214)]),(.635,1.1,GREEN),(.74,.48,PINK),(.84,.52,[(150,172,190),(120,150,176),(190,196,206)]),(.945,.6,[(92,104,120),(120,130,146),(76,96,116)])]
zone=strip(0,1,.0,5.5,60);pts=[];cl=[]
for j,(u,L,c) in enumerate(rows):
    s=.06+L*(.5 if j%2 else .12)*.5
    while s<5.7:
        l=L*(.35+.65*sm(0,1.6,s));pts.append((s+R.uniform(-.05,.05)*l,(u+R.uniform(-.008,.008))*hcf(s)));cl.append(c);s+=l
CELL=[]
for g,c in zip(vor(pts,zone),cl):
    if g is None or g.is_empty:continue
    e=5.0+.35*math.sin(g.centroid.y*3.1)
    if g.centroid.x>e:continue
    CELL.append((g,ch(c)))
put(unary_union([g for g,_ in CELL]),(0,0,0),'x');PC=[p for p in PC if p[2]!='x']
for g,c in CELL:put(rnd(g.buffer(-.012),min(.07,.3*math.sqrt(g.area))),c,'ow' if c in PINK or c in WHITE else 'op',False)
# the eye of the whale: low behind the corner of the mouth, dark ring (seen in the side photo only as darker cells)
# belly: kites cut along lines, in green, cream, sky blue and orange
z=strip(0,lambda s:FL(s)-.012,6.5,10.1,40);k=[]
def fan(cx,cy,r0,r1,a0,a1,n,cols,jit=.25,kind='op',skew=0):
    a=[a0+(a1-a0)*i/n+(R.uniform(-jit,jit)*(a1-a0)/n if 0<i<n else 0) for i in range(n+1)]
    for i in range(n):
        q=r1*R.uniform(.8,1.08);f=lambda r,x:(cx+r*math.cos(x),cy+r*math.sin(x));g=Polygon([f(r0,a[i]),f(q,a[i]+skew),f(q*R.uniform(.92,1.08),a[i+1]+skew),f(r0,a[i+1])])
        g=g.intersection(full)
        if not g.is_empty:put(g,cols[i%len(cols)] if isinstance(cols[0],tuple) else ch(cols[i%len(cols)]),kind)
pts=[(R.uniform(6.3,10.3),R.uniform(-.1,3.1)) for _ in range(150)]
for g in vorc(pts,z):
    if g is None or g.is_empty:continue
    s,t=g.centroid.x,g.centroid.y;c=ch(CYAN+[(70,160,200)]+TEAL+CREAM+RED[:1]) if s<7 else ch(SAGE+CREAM+TEAL+GREEN+SMOKE+[(238,130,30)]);g=g.intersection(full)
    b=list(g.convex_hull.exterior.coords)[:-1];i=max(range(len(b)),key=lambda q:math.dist(b[q],(s,t)));l=LineString([b[i],(2*s-b[i][0]+.1,2*t-b[i][1])]).buffer(.0005)
    p=geoms(g.difference(l))
    for h in p:put(h,c if h is p[0] else tuple(int(x*.72) for x in ch(SAGE+CREAM+GREEN)) )
fan(8.55,1.75,.02,.78,-2.6,2.6,9,[SAGE,CREAM,GREEN,CREAM]);fan(9.35,2.0,.02,.6,1.2,4.9,7,[CREAM,SAGE,TEAL,CREAM])
# the sun: white and red ring on the belly with orange rays
fan(7.35,0,.54,1.75,.30,pi-.30,17,[ORANGE,AMBER,ORANGE,RED,ORANGE,[(120,30,16)]],.3);fan(7.35,0,.54,1.15,-.05,.30,3,[CYAN,BLUE,TEAL]);fan(7.35,0,.54,1.0,pi-.30,pi+.05,3,[CYAN,CREAM,BLUE])
for r1,r0,c,n in((.53,.345,CREAM,12),(.325,.17,RED,8)):
    for i in range(n):
        a=lambda x,r:(7.35+r*math.cos(x),r*math.sin(x));x0,x1=2*pi*i/n,2*pi*(i+1)/n;q=[a(x0+(x1-x0)*w/5,r1) for w in range(6)]+[a(x1-(x1-x0)*w/5,r0) for w in range(6)];put(Polygon(q).intersection(full),ch(c))
put(Point(7.35,0).buffer(.16).intersection(full),(120,14,18))
# feather: teal stripes near the belly, and the chain of small white hexagons
for i in range(13):
    s=8.35+i*.115;L=.62*math.sin(pi*(i+1.5)/15)+.12;put(Polygon([(s,.34),(s+.07,.34),(s+.07+L*.42,.34+L),(s+L*.42-.005,.34+L)]).intersection(full),ch(TEAL+[(60,150,130)]) if i%4 else ch(SMOKE))
for i in range(6):  # the blue breast under the face
    a,c=8.22+i*.30,8.22+(i+1)*.30;w=lambda s:.10+.24*(s-8.2)/1.8
    for t0,t1 in((-.1,.42),(.45,1.)):put(Polygon([(a,max(0,t0)*w(a)*1.0),(c,max(0,t0)*w(c)),(c,t1*w(c)),(a,t1*w(a))]).intersection(full),ch(CYAN+BLUE+[(90,170,214)]))
hexa=lambda x,y,r,a=0:Polygon([(x+r*math.cos(a+pi*k/3),y+r*math.sin(a+pi*k/3)) for k in range(6)])
def chain(P,r,d,c,back=(26,26,30)):
    l=LineString(P);l=LineString([l.interpolate(x) for x in np.linspace(0,l.length,60)])
    put(l.buffer(r*1.9).intersection(full),(0,0,0),'x');global PC;PC=[p for p in PC if p[2]!='x']
    for i in range(int(l.length/d)):
        p=l.interpolate((i+.5)*d);h=hexa(p.x,p.y,r,.5).intersection(full);put(h,ch(c) if isinstance(c,list) else c,'op',False)
def curve(P,n=8):return [tuple(x) for x in cat(P,n)]
chain(curve([(7.95,1.0),(8.5,1.28),(9.1,1.16),(9.7,1.20),(10.15,1.0)]),.040,.104,WHITE)
chain(curve([(6.35,.55),(6.6,1.1),(7.1,1.85),(7.8,2.3)]),.036,.10,WHITE)
# the red line along the side
S=np.linspace(5.55,9.95,14)
for a,b in zip(S,S[1:]):
    w=lambda s:.105*math.sin(pi*min(1,max(0,(s-5.35)/4.8)))**.5
    g=Polygon([(a,FL(a)*hcf(a)-w(a)),(b,FL(b)*hcf(b)-w(b)),(b,FL(b)*hcf(b)+w(b)),(a,FL(a)*hcf(a)+w(a))]);put(g,ch(RED+ORANGE[:1]),'op')
# blue scales under the chin, then the face. It looks at whoever stands before the belly; its middle is the belly line
F0=10.25
z=strip(0,.62,9.95,13.2,40);pts=[(R.uniform(9.5,13.7),R.uniform(0,2.5)) for _ in range(125)]
for g in vorc(pts,z):
    if g is None or g.is_empty:continue
    s=g.centroid.x;put(g,ch(MAUVE+GOLD+ORANGE+SMOKE+[(150,60,40),(98,64,44)]) if s<12.1 else ch(SMOKE+MAUVE+GOLD+WHITE+RED[:1]),'op')
def shape(P,c,k='op',n=6):  # closed soft outline through points given from the middle of the mouth: (up the face, sideways)
    P=[(F0+.33+a*1.12,b*1.12) for a,b in P];q=cat(P+P[:1],n) if n>1 else P;g=Polygon([tuple(x) for x in q]).buffer(0).intersection(full);put(g,c,k)
skin=[(-.42,0),(-.38,.28),(-.1,.60),(.45,.74),(1.0,.72),(1.45,.52),(1.62,0)]
g=Polygon([(F0+.33+a*1.12,b*1.12) for a,b in curve(skin)]+[(F0+.33+1.62*1.12,-.3),(F0+.33-.42*1.12,-.3)]).buffer(0).intersection(full);put(g,(0,0,0),'x');PC=[p for p in PC if p[2]!='x']
sk=[p for p in vor([(R.uniform(F0-.2,F0+2.2),R.uniform(0,.85)) for _ in range(26)],g) if p is not None and not p.is_empty]
for p in sk:put(p,ch(PINK+[(236,206,204),(228,190,196),(206,150,176),(240,222,214)]),'ow',False)
for i in range(9):  # blue necklace
    a=.15+i*.17;q=lambda r,x:(F0+.62-r*math.cos(x),r*math.sin(x));put(Polygon([q(.80,a-.15),q(.80,a),q(1.02,a+.01),q(1.02,a-.13)]).intersection(full),ch(CYAN+BLUE));put(Point(q(1.10,a-.07)).buffer(.045).intersection(full),ch(WHITE))
for i in range(5):
    for j in range(4):put(hexa(F0-.45+i*.105,1.05+j*.122+(i%2)*.061,.055),ch(CYAN+[(110,190,230)]))
shape([(.02,0),(.02,.12),(.06,.21),(.10,.23),(.135,.13),(.115,.05),(.10,0)],(214,34,24));shape([(-.10,0),(-.085,.10),(0,.20),(.055,.21),(.005,.11),(-.015,0)],(196,26,22))
shape([(.28,0),(.27,.09),(.33,.13),(.40,.09),(.62,.06),(.85,.05),(.85,0)],(184,140,56),'go');shape([(.30,.15),(.36,.17),(.40,.13),(.35,.11)],(230,170,170))
shape([(.12,.34),(.22,.50),(.42,.55),(.52,.44),(.44,.28),(.28,.24)],(232,164,176),'ow');shape([(-.02,.36),(.10,.52),(.20,.56),(.12,.42)],(210,110,130),'ow')
EY=lambda a,b:(.70+a,.33+b)
shape([EY(-.10,-.24),EY(-.10,.0),EY(-.05,.20),EY(.01,.31),EY(.06,.17),EY(.10,0),EY(.07,-.15)],(238,232,214))
shape([EY(.105*math.sin(x)-.005,.115*math.cos(x)) for x in np.linspace(0,2*pi,9)[:-1]],(14,96,64),'op');shape([EY(.045*math.sin(x),.05*math.cos(x)) for x in np.linspace(0,2*pi,9)[:-1]],(16,14,20),'sm');shape([EY(.03+.026*math.sin(x),.03+.03*math.cos(x)) for x in np.linspace(0,2*pi,9)[:-1]],(110,206,240))
shape([EY(-.16,-.14),EY(-.17,.05),EY(-.10,.24),EY(-.125,.06),EY(-.125,-.12)],(232,196,204),'ow')
shape([EY(.13,-.20),EY(.175,.02),EY(.12,.24),EY(.155,.27),EY(.235,.02),EY(.17,-.22)],(196,84,130))
for i in range(8):
    b=-.17+i*.052;a=.265-1.6*(b-.02)**2;shape([EY(a,b-.017),EY(a,b+.017),EY(a+.065,b+.024),EY(a+.065,b-.010)],(240,238,230),'op',1)
shape([EY(.36,-.24),EY(.42,.0),EY(.33,.27),EY(.36,.32),EY(.50,.04),EY(.43,-.24)],(24,132,150))
for i in range(5):b=.10+i*.10;shape([(1.18+.05*(i%2),b-.05),(1.34+.05*(i%2),b),(1.18+.05*(i%2),b+.05),(1.22,b)],ch(CYAN+[(90,190,200)]),'op',1)
shape([(1.10,0),(1.22,.10),(1.40,0)],(172,130,44),'go',1);shape([(1.44,0),(1.52,.13),(1.72,0)],(210,40,24),'op',1)
for i in range(5):
    a=.16+i*.30;q=lambda r,x:(F0+.33+.95+r*math.cos(x)*.92,r*math.sin(x)*1.0);put(Polygon([q(.98,a-.11),q(1.22,a),q(.98,a+.11)]).intersection(full),ch(ORANGE+AMBER+RED[:1]));put(Polygon([q(.86,a-.02),q(.94,a+.07),q(.94,a-.11)]).intersection(full),ch(CREAM))
chain([ (F0+1.28+1.36*math.cos(x),1.28*math.sin(x)) for x in np.linspace(0,1.45,20)],.036,.098,WHITE);chain(curve([(12.75,.12),(13.05,.35),(13.3,.62)]),.03,.085,WHITE)
for i in range(5):  # curls of hair beside the face
    c=(F0+.6+i*.33,1.02+.06*math.sin(i*2));put(Point(c).buffer(.13).difference(Point(c[0]+.03,c[1]+.02).buffer(.075)).intersection(full),ch(AMBER+CREAM+RED));put(Point(c[0]+.03,c[1]+.02).buffer(.055),ch(CYAN+CREAM))
# ---- paint. Metres to picture: along at PM, round the body in shares of its half width
def topx(g,oy=0):return [(x*PM,y/hcf(x)*BH+oy) for x,y in g.segmentize(.06).exterior.coords]
def paint(pieces,mapf,w,h,panels,gap=.0095):
    idx=Image.new('I',(w,h),0);d=ImageDraw.Draw(idx);TI=[]
    for g,c,k in pieces:
        for x in geoms(g.buffer(-gap,join_style='mitre',mitre_limit=2)):TI.append((c,k));d.polygon(mapf(x),fill=len(TI))
    pm=Image.new('L',(w,h),0);dp=ImageDraw.Draw(pm);pid=Image.new('I',(w,h),0);di=ImageDraw.Draw(pid);sc_=Image.new('L',(w,h),0);ds=ImageDraw.Draw(sc_);near=np.zeros((h,w),np.float32)
    for n,(P,q) in enumerate(panels):
        P=np.array(P);q=np.array(q);e=[np.linalg.norm(P[(i+1)%3]-P[(i+2)%3]) for i in range(3)];A=np.linalg.norm(np.cross(P[1]-P[0],P[2]-P[0]));hh=[A/x for x in e]  # height over each side
        def ins(m):
            k=[m/x for x in hh];t=1-sum(k)
            return None if t<.03 else [tuple(sum((k[j]+(t if j==i else 0))*q[j] for j in range(3))) for i in range(3)]
        di.polygon([tuple(x) for x in q],fill=n+1);a=ins(.0175)
        if a:dp.polygon(a,fill=255)
        # screws: near each corner, one in the middle of long sides
        J=np.linalg.pinv(np.array([P[1]-P[0],P[2]-P[0]]).T);M=np.array([q[1]-q[0],q[2]-q[0]]).T@J  # metres to picture
        bis=[];u1=nz(P[1]-P[0]);u2=nz(np.cross(np.cross(P[1]-P[0],P[2]-P[0]),u1))
        for i in range(3):
            v=nz(nz(P[(i+1)%3]-P[i])+nz(P[(i+2)%3]-P[i]));si=np.linalg.norm(np.cross(v,nz(P[(i+1)%3]-P[i])));bis.append(P[i]+v*min(.085,.024/max(.2,si)))
        for i in range(3):
            if e[i]>.55:m=(P[(i+1)%3]+P[(i+2)%3])/2;bis.append(m+nz(P[i]-m-nz(P[(i+2)%3]-P[(i+1)%3])*((P[i]-m)@nz(P[(i+2)%3]-P[(i+1)%3])))*.013)
        for j,c in enumerate(bis):
            qq=P[j] if j<3 else c;rr=np.linalg.norm(c-qq)+.024 if j<3 else .026
            dp.polygon([tuple(q[0]+M@(qq+(u1*math.cos(x)+u2*math.sin(x))*rr-P[0])) for x in np.linspace(0,2*pi,17)[:-1]],fill=0)
            for r,v in((.0125,90),(.0105,150),(.008,210),(.005,255)):
                ds.polygon([tuple(q[0]+M@(c+(u1*math.cos(x)+u2*math.sin(x))*r-P[0])) for x in np.linspace(0,2*pi,13)[:-1]],fill=v)
    return np.array(idx),TI,np.array(pm)>127,np.array(pid),np.array(sc_)
def noise(h,w,a,b,seed):
    r=np.random.RandomState(seed);n=G(r.randn(h//4,w//4).astype(np.float32),(a/4,b/4),mode='wrap');n=(n-n.mean())/n.std();return np.asarray(Image.fromarray(n).resize((w,h),Image.BICUBIC))
def finish(idx,TI,pm,pid,sc_,seed):
    h,w=idx.shape;gl=G((binary_opening((idx>0)&pm,iterations=3)).astype(np.float32),1.6)>.5;r=np.random.RandomState(seed);T=len(TI)+1
    C=np.zeros((T,3),np.float32);K=np.zeros(T,int);kinds={'op':0,'ow':1,'go':2,'sm':3}
    for i,(c,k) in enumerate(TI):C[i+1]=(np.array(c)/255.)**2.2;K[i+1]=kinds[k]
    near=E(~gl,return_distances=False,return_indices=True);I=idx[near[0],near[1]];Pn=pid[near[0],near[1]]
    # sheets of glass: soft clouds, long streaks, hammered gold, smoke
    y,x=np.mgrid[0:h,0:w].astype(np.float32);n1,n2,n3,n4=[noise(h,w,*a) for a in((26,60,1),(70,18,2),(9,11,3),(5,30,4))];wv=noise(h,w,40,40,5)
    pr=r.rand(int(pid.max())+1,3).astype(np.float32);var=(I*7+Pn*3)%2;st=np.where(var==0,n1,n2);c=C[I]*(.78+.44*pr[Pn][...,:1])
    s1=np.clip(.5+.42*st+.18*n4,0,1)[...,None];wh=np.array([.86,.84,.80],np.float32);k=K[I][...,None]
    c=np.where(k==0,c*(.62+.62*s1)+wh*np.clip(s1-.78,0,1)*.5*c.max(-1,keepdims=True),c)
    s2=np.clip(.5+.6*np.sin(st*2.6+n4*.6+wv),0,1)[...,None];c=np.where(k==1,c*(1.05-.45*s2)+wh*.5*s2*(.4+c.max(-1,keepdims=True)*.6),c)
    s3=np.clip(.5+.5*n3+.3*wv,0,1)[...,None];c=np.where(k==2,c*(.45+1.1*s3)+np.array([.02,.10,.02])*(np.clip(wv,0,2)[...,None]),c)
    c=np.where(k==3,c*(.6+.8*s1),c)
    d=G(np.where(gl,-(E(gl)-.5),E(~gl)-.5).astype(np.float32),1.5)/Q
    # steel is above .5; the tube behind the edge of every plate darkens the glass
    e=E(pm)/Q;return np.clip(c,0,1)**(1/2.2),d,sc_/255.,e
def down(a):return a.reshape(a.shape[0]//Q,Q,a.shape[1]//Q,Q,*a.shape[2:]).mean((1,3))
OUT=np.zeros((2048,2048,3),np.float32);SD=np.full((2048,2048),30.,np.float32);SW=np.zeros((2048,2048),np.float32);ED=np.zeros((2048,2048),np.float32)
bw=BW+(-BW)%(2*Q);pan=[(P,[(s*PM,(1-ph/pi)*BH) for s,ph in sph]) for P,uv,sph in PAN]
c,d,w_,e=finish(*paint(PC,topx,bw,BH,pan),21);c,d,w_,e=[down(x) for x in(c,d,w_,e)]
for band,s0 in((0,0),(1,SPL)):  # cut the long picture into its two bands
    xs=(np.arange(2048)+.5)/2048;s=s0+(xs-.002)/.996*SC;X=s*PM/Q-.5;ys=(np.arange(800)+.5)/800;Yy=np.clip((ys-.004)/.992,0,1)*800-.5;gy,gx=np.meshgrid(Yy,X,indexing='ij');sl=slice(band*800,band*800+800)
    for A,o in((d,SD),(w_,SW),(e,ED)):o[sl]=map_coordinates(A,[gy,gx],order=1,mode='nearest')
    for k in range(3):OUT[sl,:,k]=map_coordinates(c[...,k],[gy,gx],order=1,mode='nearest')
# the tail blades and the flipper: drawn in picture metres (x along, y across) at 448 px for their greatest depth
bl=[x for x in flukes()[1][1] if x[2]>0]+[x for x in flipper() if x[2]>0];bp=[(P,[(a*N,b*N) for a,b in uv]) for P,uv,_ in bl];BS_=N/3.9;y0=1600*Q
bp=[(P,[(a,b-y0) for a,b in q]) for P,q in bp];mp=lambda g:[(x*BS_,y*448*Q) for x,y in g.segmentize(.05).exterior.coords];PC=[]
fx=850/2048*3.9
for g in vor([(R.uniform(0,fx),R.uniform(0,1)) for _ in range(150)],box(0,0,fx,1)):
    if g is None:continue
    x,y=g.centroid.x/fx,g.centroid.y;c=ch(GREEN+AMBER+GOLD+SAGE+[(120,60,20)]) if x<.42 else ch(SMOKE+TEAL+INDIGO) if x<.6 else ch(INDIGO+BLUE+[(70,40,170)]);c=ch(CYAN+TEAL) if y>.78 and x>.45 else c;put(g,c,'op',False)
for i in range(9):  # the web of curved lines near the tip
    x=fx*(.60+.045*i);put(LineString([(x+.10*math.sin(q*pi)-.05*q,q) for q in np.linspace(0,1,12)]).buffer(.006),(0,0,0),'x');PC=[p for p in PC if p[2]!='x']
for i in range(70):
    x,y=R.uniform(.03,.62)*fx,R.uniform(.05,.95);r=R.choice([.012,.018,.026]);p=affinity.scale(hexa(x,y,r,.5),1,1.9);put(p.buffer(.004),(0,0,0),'x');PC=[q for q in PC if q[2]!='x'];put(p,ch(CREAM+AMBER+SAGE),'op',False)
L=3.9-fx
for g in vor([(R.uniform(fx,3.9),R.uniform(0,1)) for _ in range(95)],box(fx+.005,0,3.9,1)):
    if g is None:continue
    x=(g.centroid.x-fx)/L;c=ch(TEAL+CYAN+BLUE+WHITE) if x<.16 else ch(SMOKE+SMOKE+[(150,156,164),(120,128,138)]+[(150,52,26),(168,60,28)]+TEAL[:1]);put(g,c,'op',False)
put(Polygon([(fx+.10,.35),(fx+.26,.45),(fx+.13,.62)]),(248,190,30))
c,d,w_,e=finish(*paint(PC,mp,N,448*Q,bp,.0045),22);SD[1600:]=down(d);SW[1600:]=down(w_);ED[1600:]=down(e);OUT[1600:]=down(c)
Image.fromarray((OUT*255).round().astype(np.uint8)).save('wh/col.png')
sd=np.stack([np.clip(127.5+SD/6*127.5,0,255),SW*255,np.clip(ED/48*255,0,255)],-1).round().astype(np.uint8);Image.fromarray(sd).save('wh/sdf.png')
v=OUT*(np.clip(.5-SD,0,1)[...,None])+.12*(1-np.clip(.5-SD,0,1)[...,None])+SW[...,None]*.6;Image.fromarray((np.clip(v,0,1)*255).astype(np.uint8)).save('wh/view.png');print('pieces ok')
