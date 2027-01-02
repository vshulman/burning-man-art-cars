# Petaled Portal (David Oliver, 2022): a mosaic ring, and behind it nine mosaic petals on ten steel plates with teeth that step back 27 feet. From one spot in front they close to a flower.
# Places solved from four photos (pp/solve.py). One unit there is the outer radius of the ring, R. x right, y away, z up
from geo2 import *
random.seed(22);R=1.87
L_=lambda r,g,b:tuple(((v/255+.055)/1.055)**2.4 if v>10 else v/3294 for v in(r,g,b))
MEAN.update(glass=(.5,.5,.5),glassr=(.5,.5,.5),hammer=(.42,.42,.42),zinc=(.544,.531,.506),shell=(0.451,0.428,0.415),dark=(.092,.099,.105),pearl=(.5,.5,.5),lens=(1,1,1),grout=(.79,.79,.79))
for k_ in MEAN:
    if k_ not in M:mm(k_,(1,1,1),.15 if k_[:2] in('gl','ha','pe') else .55,.7 if k_=='hammer' else 0)
b=K();_add=b.add
def _sat(m,*q,**k):  # the noon photos show deeper glass than the eye-picked tile colours give under the game's sky
    t=b.tint
    if m in('glass','glassr','hammer'):g=.3*t[0]+.55*t[1]+.15*t[2];b.tint=tuple(max(.004,(g+(c-g)*1.62)*.70) for c in t)
    _add(m,*q,**k);b.tint=t
b.add=_sat
ZN=(.150,.150,.150);ZL=(.30,.295,.285);ZB=(.118,.117,.115);GROUT=(.60,.52,.47);RIM=.016;TH=.10
# ---- one tile: a little slab of glass, never quite level
def tile(f,P,h,col,kind,inset=None,uvs=1):
    if P.area<2.2e-4:return
    if LOD<2:P=P.buffer(-.0030 if HQ else -.0018,join_style=2)
    if P.is_empty:return
    for p in polys(P):
        p=p.simplify(.0006 if HQ else .004);cx,cy=p.centroid.coords[0];g=(random.gauss(0,.014),random.gauss(0,.014)) if LOD<2 else(0,0);ou,ov=random.random()*5,random.random()*5
        c=vary(col,.10);b.tint=c;m=kind;z=lambda q,e=0:h-e+(q[0]-cx)*g[0]+(q[1]-cy)*g[1]
        # streaks run along the longest side of the tile
        mr=p.minimum_rotated_rectangle
        if mr.geom_type!='Polygon':continue
        e=list(mr.exterior.coords);d=max(((e[i+1][0]-e[i][0],e[i+1][1]-e[i][1]) for i in range(2)),key=lambda v:v[0]**2+v[1]**2);a=math.atan2(d[1],d[0])+random.choice((0,0,0,pi/2))*(1 if kind=='glass' else 0);ca,sa=math.cos(a),math.sin(a);U=lambda q:((q[0]*ca+q[1]*sa)*uvs+ou,(-q[0]*sa+q[1]*ca)*uvs+ov)
        ho=[]
        if inset and HQ:
            x0,x1,y0,y1=[f_(v) for v in((e[0][0],e[2][0]),(e[0][1],e[2][1])) for f_ in(min,max)]
            q=mr.centroid;s=.50;i_=affine_transform(mr,[s,0,0,s,q.x*(1-s),q.y*(1-s)]).intersection(p)
            if i_.geom_type=='Polygon' and i_.area>1e-4:ho=[i_]
        pp=p.difference(ho[0].buffer(.0012,join_style=2)) if ho else p
        for q in polys(pp):
            T=tri(q);ix={};vs=[];fs=[]
            for t in T:
                r=[]
                for v in t:
                    k=(round(v[0],5),round(v[1],5))
                    if k not in ix:ix[k]=len(vs);vs.append(v)
                    r.append(ix[k])
                fs.append(tuple(r))
            b.add(m,[f(v,z(v)) for v in vs],fs,[U(v) for v in vs],False)
        if HQ:  # the cut edges
            o=list(p.exterior.coords);o=o if p.exterior.is_ccw else o[::-1];n=len(o)-1;vs=[];fs=[]
            for i in range(n):
                v,w=o[i],o[i+1];dx,dy=w[0]-v[0],w[1]-v[1];l=math.hypot(dx,dy) or 1;ex,ey=dy/l*.0016,-dx/l*.0016;k=len(vs);vs+=[f((v[0]+ex,v[1]+ey),h-.0032),f((w[0]+ex,w[1]+ey),h-.0032),f(w,z(w)),f(v,z(v))];fs.append((k,k+1,k+2,k+3))
            b.tint=tuple(v*.8 for v in c);b.add(m,vs,fs,[(0,0),(.01,0),(.01,.003),(0,.003)]*n,False)
        for i_ in ho:
            b.tint=vary(inset,.12);cs=list(i_.exterior.coords)[:-1];cs=cs if i_.exterior.is_ccw else cs[::-1];b.add('glass',[f(v,z(v)+.0015) for v in cs],[tuple(range(len(cs)))],[U(v) for v in cs],False)
        if inset and NEAR:
            q=mr.centroid;cs=[((v[0]-q.x)*.46+q.x,(v[1]-q.y)*.46+q.y) for v in e[:4]];cs=cs if Polygon(cs).exterior.is_ccw else cs[::-1];b.tint=vary(inset,.12);b.add('glass',[f(v,z(v)+.003) for v in cs],[(0,1,2,3)],[U(v) for v in cs],False)
# ---- palettes: (weight, colour, kind, colour of a small inset or None)
G,Hm='glass','hammer'
def PAL(*a):return a
P1=PAL((.40,L_(243,120,18),G,None),(.10,L_(240,128,30),G,L_(244,150,60)),(.16,L_(188,18,16),G,None),(.09,L_(120,8,12),G,L_(220,90,30)),(.10,L_(214,160,60),Hm,None),(.07,L_(120,84,78),Hm,None),(.05,L_(250,208,30),G,None),(.05,L_(176,110,40),G,None))
P2=PAL((.26,L_(226,62,28),G,None),(.16,L_(238,160,140),G,None),(.16,L_(178,18,26),G,None),(.10,L_(244,122,34),G,None),(.10,L_(110,14,24),G,L_(235,110,40)),(.08,L_(214,150,90),Hm,None),(.10,L_(150,50,58),G,L_(200,60,40)),(.05,L_(104,34,44),G,None))
P3=PAL((.28,L_(170,22,40),G,None),(.20,L_(196,86,120),G,None),(.15,L_(232,190,200),G,None),(.12,L_(118,16,30),G,L_(200,60,70)),(.10,L_(240,150,100),Hm,None),(.08,L_(214,50,40),G,None),(.08,L_(80,30,44),G,L_(150,60,80)))
P4=PAL((.28,L_(158,20,42),G,None),(.19,L_(150,178,236),G,None),(.14,L_(22,40,120),G,None),(.12,L_(150,130,246),Hm,None),(.09,L_(40,70,170),Hm,None),(.08,L_(190,180,230),G,L_(110,140,230)),(.06,L_(30,16,40),G,L_(214,30,40)),(.05,L_(120,60,110),G,None))
P5=PAL((.20,L_(18,128,134),G,None),(.20,L_(18,40,176),G,None),(.14,L_(70,204,226),G,None),(.13,L_(40,186,150),Hm,None),(.11,L_(120,196,176),G,L_(70,140,220)),(.07,L_(90,150,100),G,L_(40,90,160)),(.06,L_(12,80,84),G,L_(110,140,90)),(.05,L_(104,104,120),G,None),(.05,L_(100,214,190),G,None))
P6=PAL((.25,L_(14,122,118),G,None),(.18,L_(14,98,34),G,None),(.16,L_(216,212,234),G,None),(.11,L_(70,206,150),Hm,None),(.08,L_(190,150,120),Hm,None),(.09,L_(28,52,170),G,None),(.08,L_(100,160,150),G,L_(60,130,210)),(.06,L_(120,150,40),G,None))
P7=PAL((.30,L_(14,92,28),G,None),(.20,L_(110,150,24),G,None),(.13,L_(70,190,110),Hm,None),(.12,L_(178,196,30),G,None),(.09,L_(14,60,40),G,L_(120,170,60)),(.07,L_(150,190,140),G,L_(40,120,60)),(.06,L_(8,40,34),G,None),(.05,L_(220,210,60),G,None))
P8=PAL((.26,L_(150,186,40),G,None),(.18,L_(20,84,44),G,None),(.17,L_(196,216,120),G,None),(.12,L_(120,200,120),Hm,None),(.10,L_(206,200,40),G,None),(.09,L_(14,60,50),G,L_(150,190,70)),(.08,L_(70,130,60),G,None))
P9=PAL((.30,L_(232,186,24),G,None),(.16,L_(122,62,14),G,None),(.14,L_(240,140,22),G,None),(.12,L_(206,160,70),Hm,None),(.11,L_(130,130,24),G,None),(.09,L_(104,40,10),G,L_(230,170,40)),(.08,L_(246,222,120),G,None))
def pick_(P):
    x=random.random()*sum(p[0] for p in P)
    for p in P:
        x-=p[0]
        if x<=0:return p
    return P[-1]
def avg(P,k=3):
    w=[pick_(P) for _ in range(k)];return tuple(sum(p[1][i] for p in w)/k for i in range(3))
# ---- rows of tiles that follow a line. path: points; side: +1 when the rows lie to its left
def rows(path,off,rh,n,ln,side=1,start=0):
    path=LineString(path);o=[];L=path.length
    def strip(d):
        return None
    N_=lambda s:(lambda a,q:(-(q.y-a.y),q.x-a.x))(path.interpolate(max(0,s-.012)),path.interpolate(min(L,s+.012)))
    def at(s,d):
        p=path.interpolate(s);nx,ny=N_(s);l=math.hypot(nx,ny) or 1;return(p.x+nx/l*d*side,p.y+ny/l*d*side)
    for r in range(n):
        d0=off+r*rh;d1=d0+rh;s=-random.random()*ln if LOD<2 else 0;
        while s<L:
            l=ln*random.choice((.72,1,1,1,1.28)) if LOD<2 else ln;a,e=max(0,s),min(L,s+l);s+=l
            if e-a<.012:continue
            k=max(1,int((e-a)/(.028 if HQ else .06 if NEAR else .25)));S=[a+(e-a)*i/k for i in range(k+1)];q=Polygon([at(t,d0) for t in S]+[at(t,d1) for t in reversed(S)])
            if not q.is_valid:q=q.buffer(0)
            if q.area>0:o.append(q)
    return o
def circ(x,y,r,n=None):
    n=n or pick(72,40,16);return [(x+r*math.cos(2*pi*i/n),y+r*math.sin(2*pi*i/n)) for i in range(n+1)]
RH=pick(.049,.049,.20);TL=pick(.098,.098,.42)
def sm(P,k):return [tuple(p[:2]) for p in cat(P,k)]
def petal(kind,tip,cen,y,L,pal,spine,tips,ground=False,hypR=1,inR=.1):
    """kind C: three circles, L: leaf. Flat drawing: u across, v down from the tip, metres; flipped so that the tip looks up"""
    k=L/(1.29 if kind=='C' else 1.03)*R
    d=V((cen[0]-tip[0],0,cen[1]-tip[1])).normalized()
    f=F2((tip[0]*R,y*R,tip[1]*R),(-d.z*1,0,d.x),(-d.x,0,-d.z))   # local y points outwards to the tip, origin at the tip
    c1=1/912*k;c2=1/889*k;WX=1.0 if kind=='C' else 1.10
    if kind=='C':
        ro=[(0,0),(36,75),(76,155),(116,235),(196,375),(276,495),(366,605),(436,695),(476,775),(491,850),(486,935),(461,1015),(411,1100),(345,1160),(240,1190),(120,1196),(0,1198)]
        S=[(x*c1,-v_*c1) for x,v_ in ro];side=[S[0]]+sm(S[1:],pick(5,3,1));Pt=Polygon(side+[(-x,v_) for x,v_ in side[-2:0:-1]]).buffer(0)
        ri=[(150,505),(216,595),(296,685),(351,745),(378,825),(381,895),(366,965),(326,1035),(262,1088),(205,1095)]
        H=sm([(x*c1,-v_*c1) for x,v_ in ri],pick(4,2,1));C=[(0,-441*c1,70*c1,138*c1),(0,-685*c1,92*c1,168*c1),(0,-975*c1,113*c1,188*c1)]
        disc=so_.unary_union([Point(x,v_).buffer(q,pick(24,12,4)) for x,v_,_,q in C])
        side_h=Polygon(H+[(0,-1095*c1),(0,-441*c1)]).difference(disc);side_h=max(polys(side_h),key=lambda p:p.area)
        holes=[side_h,shapely.affinity.scale(side_h,-1,1,origin=(0,0))]+[Point(x,v_).buffer(q,pick(18,10,3)) for x,v_,q,_ in C]
        holes=[h.buffer(-.012).buffer(.012) if LOD<2 else h for h in holes]
        outl=side;tl=280*c1;te=225*c1;sp=[(0,368),(545,595),(790,865),(1160,1196)];sw=21*c1;Sf=c1
    else:
        ro=[(0,0),(22,50),(57,110),(98,175),(145,212+20),(195,280),(227,330),(268,395),(292,450),(318,545),(328,640),(318,730),(282,820),(215,905),(130,950),(0,960)]
        S=[(x*c2*WX,-v_*c2) for x,v_ in ro];side=[S[0]]+sm(S[1:],pick(5,3,1));Pt=Polygon(side+[(-x,v_) for x,v_ in side[-2:0:-1]]).buffer(0)
        ho=[(106,237),(157,327),(200,395),(227,460),(262,560),(266,640),(262,695),(232,775),(180,845)];hi=[(150,838),(140,703),(141,591),(116,459),(85,362),(44,266)]
        h=Polygon(sm([(x*c2*WX,-v_*c2) for x,v_ in ho],pick(4,2,1))+sm([(x*c2*WX,-v_*c2) for x,v_ in hi],pick(4,2,1)))
        inn=[(0,322),(45,404),(70,503),(96,613),(100,700),(104,800),(88,872),(0,890)];n_=sm([(x*c2*WX,-v_*c2) for x,v_ in inn[:-1]],pick(4,2,1))+[(0,-890*c2)];I=Polygon(n_+[(-x,v_) for x,v_ in n_[-2:0:-1]]).buffer(0)
        bars=[box(-1,-(v_+23)*c2,1,-(v_-23)*c2) for v_ in(473,679)];I3=[p for p in polys(I.difference(so_.unary_union(bars)))]
        holes=[h,shapely.affinity.scale(h,-1,1,origin=(0,0))]+I3;holes=[q.buffer(-.01).buffer(.01) if LOD<2 else q for q in holes]
        outl=side;tl=250*c2;te=180*c2;sp=[(0,318)];sw=22*c2;Sf=c2
    full=Pt.difference(so_.unary_union(holes))
    if ground:  # cut off at the ground, a hand deep
        q=[(-9,-9),(9,-9),(9,9),(-9,9)];w=f.o.z;gx,gy=f.x.z,f.y.z
        # keep points with o.z+u*gx+v*gy>-.05
        nv=V((gx,gy)).normalized();d0=(-.05-w)/math.hypot(gx,gy);p0=nv*d0;t=V((-nv.y,nv.x));cut=Polygon([tuple(p0+t*9),tuple(p0-t*9),tuple(p0-t*9+nv*18),tuple(p0+t*9+nv*18)]);full=full.intersection(cut)
    full=full.difference(Point(0,-hypR).buffer(inR,pick(40,24,10)))   # what would stick into the tunnel is cut away
    till=full.buffer(-RIM,join_style=2) if LOD<2 else full
    # the steel box
    b.tint=ZN
    if FARL:
        b.tint=ZB;face(b,'zinc',f,full.simplify(.03),-TH,True)
        out_=max(polys(full),key=lambda p:p.area)
        walls(b,'zinc',f,Polygon(out_.simplify(.05).exterior),-TH,0,9)
    else:
        face(b,'zinc',f,full,-TH,True,1,pick(.16,0,0));walls(b,'zinc',f,full,-TH,.006,pick(.14,.4,9));b.tint=ZL;face(b,'zinc',f,full.difference(till),.006);walls(b,'zinc',f,Polygon([(0,0),(1e-3,0),(0,1e-3)]),0,0) if 0 else None
        b.tint=GROUT;face(b,'grout',f,till,.0)
    h=.0045
    # where the tip is one sheet of glass, where the double strip of glitter runs
    strips=so_.unary_union([box(-sw-.003,-v1*Sf,sw+.003,-v0*Sf) for v0,v1 in sp]);tipz=Polygon([(0,1),(1,1),(1,-te),(te*.47,-te),(0,-tl),(-te*.47,-te),(-1,-te),(-1,1)])
    free=till.difference(strips);tz=free.intersection(tipz);free=free.difference(tipz)
    for p in polys(tz):tile(f,p,h,tips[0],tips[1] if len(tips)>1 else 'pearl')
    for v0,v1 in sp:
        for s in(-1,1):
            q=box(min(s*.004,s*sw),-v1*Sf,max(s*.004,s*sw),-v0*Sf).intersection(till)
            for p in polys(q):
                n=max(1,int((p.bounds[3]-p.bounds[1])/.35)) if LOD<2 else 1;y0,y1=p.bounds[1],p.bounds[3]
                for i in range(n):tile(f,p.intersection(box(-1,y0+(y1-y0)*i/n,1,y0+(y1-y0)*(i+1)/n)),h,spine,'hammer')
        if HQ:  # the two halves are bolted together along the middle
            n=max(1,int((v1-v0)*Sf/.16))
            for i in range(n+1):
                v_=-(v0+(v1-v0)*(.06+.88*i/max(1,n)))*Sf
                if till.contains(Point(0,v_)):b.tint=ZL;b.lathe('zinc',f((0,v_),.004),f.n,[(0,.008),(.005,.008),(.005,0)],6)
    def lay(Q,reg,rnd=None):
        rg=shapely.prepare(reg) or reg
        for q in Q:
            p=q if reg.contains(q) else q.intersection(reg)
            for p in polys(p):
                if FARL:tile(f,p.simplify(.05),h,avg(pal,3),'glass')
                else:_,c,m,i=pick_(pal);tile(f,p,h,c,m,i if p.area>RH*TL*.55 else None)
    # inwards from the outline, both halves
    oth=[(-x,v_) for x,v_ in outl]
    if kind=='C':
        ring=[Point(x,v_).buffer(q-RIM*.3,24) for x,v_,_,q in C];U=so_.unary_union(ring);half=box(0,-9,9,9);om=free.difference(U)
        nr=8 if LOD<2 else 2
        lay(rows(outl,RIM if LOD<2 else 0,RH,nr,TL,-1),om.intersection(half));lay(rows(oth,RIM if LOD<2 else 0,RH,nr,TL,1),om.intersection(shapely.affinity.scale(half,-1,1,origin=(0,0))))
        Q=[]
        for (x,v_,r0,r1) in C:
            r0+=RIM if LOD<2 else 0;r1-=RIM*.3 if LOD<2 else 0;n=3 if LOD<2 else 1;Q.append(rows(circ(x,v_,r1),0,(r1-r0)/n,n,TL if LOD<2 else .5,1))
        for i in range(3):
            lay(Q[i],free.intersection(ring[i]).difference(so_.unary_union([ring[j] for j in range(3) if j!=i])))
            if i<2:
                lens=ring[i].intersection(ring[i+1]).intersection(free)
                if LOD<2:
                    A_=[q.intersection(lens) for q in Q[i] if q.intersects(lens)];B_=[q.intersection(lens) for q in Q[i+1] if q.intersects(lens)];lay([p for a in A_ for c in B_ for p in polys(a.intersection(c)) if p.area>2e-4],lens)
                else:lay([lens],lens)
    else:
        half=box(0,-9,9,9);mh=shapely.affinity.scale(half,-1,1,origin=(0,0));I_=Polygon(Polygon(n_+[(-x,v_) for x,v_ in n_[-2:0:-1]]).buffer(0).exterior);bw=3*RH;inb=I_.buffer(bw+RIM*.5) if LOD<2 else I_.buffer(.16)
        ub=so_.unary_union(bars).intersection(I_);outz=Pt.difference(Pt.buffer(-(3*RH+RIM*1.6))) if LOD<2 else Pt.difference(Pt.buffer(-.16))
        nr=3 if LOD<2 else 1;o0=RIM if LOD<2 else 0
        lay(rows(outl,o0,RH,nr+1,TL,-1),free.intersection(half).intersection(outz));lay(rows(oth,o0,RH,nr+1,TL,1),free.intersection(mh).intersection(outz))
        rest=free.difference(outz);lv=-300*c2
        nn=[(0,-262*c2)]+[q for q in n_];nn=n_;ring_=rest.intersection(inb.difference(I_)).intersection(box(-9,-9,9,-290*c2))
        lay(rows(nn,o0,RH,nr+1,TL,1),ring_.intersection(half));lay(rows([(-x,v_) for x,v_ in nn],o0,RH,nr+1,TL,-1),ring_.intersection(mh))
        # shoulders: short rows across
        sh=rest.difference(ring_).difference(I_)
        for s in(1,-1):lay(rows([(s*.0,-322*c2+.0),(s*.0+s*.34*k/R,-322*c2+.0+(.10*k/R))],-.0,RH,5 if LOD<2 else 1,TL,s),sh.intersection(half if s>0 else mh))
        for v_ in(473,679):
            q=rest.intersection(I_).intersection(box(-9,-(v_+30)*c2,9,-(v_-30)*c2));s=.0
            lay(rows([(-.5,-(v_-23)*c2-o0),(.5,-(v_-23)*c2-o0)],0,(46*c2-2*o0)/(2 if LOD<2 else 1),2 if LOD<2 else 1,TL,-1),q)
            if HQ:b.tint=ZL;b.bx('zinc',f((0,-v_*c2),.006),(.008,.008,46*c2*.9),frame((0,0,0),f.x,f.y).to_3x3())
    # a flat bar behind, from the tip down to the plate
    if LOD<2:
        b.tint=(.060,.060,.062);e=f((0,-L*R-.25),-TH-.05);s0=f((0,-.30),-TH-.03)
        if not ground:b.bar('dark',s0,e,.045,.05,up=f.n)
    return f
# ---- where the nine petals stand (units of R), averaged over both sides because the photos agree that they match
# everything grows with the distance from one spot 27 feet in front, S(d), so that from there all petals look the same size and the tunnel hides behind the ring (fits the photos to a few pixels)
S_=lambda d:1+d/4.94;E_=.72;cz=lambda d:E_+(.675-E_)*S_(d);Ro=lambda d:.975*S_(d)
D=[.38+.355*i for i in range(9)];T0=[(-1.83,None),(-1.86,.84),(-1.73,1.86),(-.91,2.33),(0,2.80),(.91,2.33),(1.73,1.86),(1.86,.84),(1.62,None)]
T=[(x*S_(d),.01 if z is None else E_+(z-E_)*S_(d)) for (x,z),d in zip(T0,D)];DL=D[-1]+.42
SP=[L_(112,86,24),L_(120,30,40),L_(130,40,62),L_(128,48,92),L_(128,62,130),L_(16,112,100),L_(140,80,120),L_(30,80,50),L_(120,86,20)]
TP=[(L_(216,214,236),),(L_(150,180,200),),(L_(70,120,90),),(L_(50,84,30),'hammer'),(L_(242,222,186),),(L_(248,214,150),),(L_(232,196,216),),(L_(60,84,92),),(L_(226,200,140),)]
for i in range(9):
    d=D[i];r=math.hypot(T[i][0],T[i][1]-cz(d));L=r-Ro(d)+.03*S_(d);petal('C' if i%2==0 else 'L',T[i],(0,cz(d)),d,L*(1.0 if i%2==0 else 1.0),[P1,P2,P3,P4,P5,P6,P7,P8,P9][i],SP[i],TP[i],ground=i in(0,8),hypR=r*R,inR=.90*Ro(d)*R)
# ---- the ring in front
RI=.768*R;cen=.675*R;f=F2((0,0,cen),(1,0,0),(0,0,1));foot=box(-9,-cen-.06,9,9)
n=pick(160,90,28);ann=Polygon(circ(0,0,R,n),[circ(0,0,RI,n)[::-1]]).intersection(foot)
if FARL:b.tint=ZB;face(b,'zinc',f,ann,-.14,True);walls(b,'zinc',f,ann,-.14,0,9)
else:
    in_=Polygon(circ(0,0,R-RIM*1.2,n),[circ(0,0,RI+RIM*1.2,n)[::-1]]).intersection(foot)
    b.tint=ZN;face(b,'zinc',f,ann,-.14,True,1,.2);walls(b,'zinc',f,ann,-.14,.008,pick(.12,.3,9));b.tint=ZL;face(b,'zinc',f,ann.difference(in_),.008);b.tint=GROUT;face(b,'grout',f,in_,0)
# colours from the seam at the top down to each foot: (place 0..1, colour); marks: (place, parity, colour, kind, inset)
Z0=[(0,(64,70,122)),(.10,(60,66,124)),(.115,(30,60,186)),(.215,(28,64,184)),(.235,(134,186,178)),(.33,(118,188,180)),(.35,(24,118,138)),(.455,(18,106,122)),(.475,(96,130,30)),(.575,(110,142,30)),(.59,(14,108,36)),(.70,(18,112,36)),(.715,(84,134,34)),(.79,(100,140,32)),(.81,(140,172,30)),(.885,(160,184,34)),(.90,(244,208,24)),(1.0,(248,214,30))]
Z1=[(0,(58,42,62)),(.11,(56,38,54)),(.13,(168,52,98)),(.225,(176,60,104)),(.245,(92,38,58)),(.315,(80,30,46)),(.335,(108,14,30)),(.425,(116,14,26)),(.445,(196,16,16)),(.545,(206,20,14)),(.56,(246,126,10)),(.725,(244,132,12)),(.745,(200,174,20)),(.855,(212,184,26)),(.87,(250,208,20)),(1.0,(250,206,18))]
I=None;M0=[(2,1,(30,26,40),G,(40,110,226)),(4,0,(36,30,46),G,(44,116,230)),(6,1,(80,140,236),Hm,I),(7,0,(90,190,180),Hm,I),(10,0,(24,34,26),G,(110,130,112)),(12,1,(24,34,26),G,(120,138,116)),(14,0,(84,214,150),Hm,I),(15,1,(222,186,84),Hm,I),(18,0,(16,76,66),G,(8,28,28)),(20,1,(18,78,70),G,(8,30,28)),(22,0,(54,204,184),Hm,I),(23,1,(112,190,232),G,I),(26,0,(18,120,120),G,(66,134,84)),(28,1,(16,110,120),G,(70,140,90)),(30,0,(78,210,130),Hm,I),(31,1,(206,198,236),G,I),(34,0,(20,126,130),G,(106,140,40)),(36,1,(10,84,90),G,(10,40,50)),(38,0,(204,150,118),Hm,I),(39,1,(110,120,60),Hm,I),(42,0,(70,180,150),G,(150,180,40)),(44,1,(60,170,140),G,(120,170,40)),(46,0,(80,206,190),Hm,I),(47,1,(60,70,60),Hm,I),(49,0,(8,22,14),G,(150,180,50)),(51,1,(10,26,18),G,(140,176,50)),(53,0,(180,140,110),Hm,I),(54,1,(246,196,130),G,I),(56,0,(60,130,60),G,(100,150,60)),(58,1,(66,136,60),G,(110,156,60)),(59,0,(226,160,50),Hm,I),(60,1,(26,80,70),G,I),(62,0,(110,160,40),G,(240,210,60)),(64,1,(110,160,40),G,(240,210,60)),(66,0,(246,238,224),G,I),(67,1,(220,170,90),G,I),(69,0,(240,196,110),G,(250,226,150))]
M1=[(1,0,(84,226,150),Hm,I),(3,0,(36,104,226),G,(110,90,120)),(5,1,(34,100,222),G,(120,90,120)),(7,0,(170,140,226),Hm,I),(8,1,(150,70,140),Hm,I),(11,0,(40,16,24),G,(150,110,126)),(13,1,(44,18,26),G,(150,116,130)),(15,0,(228,196,204),G,I),(16,1,(146,118,240),Hm,I),(18,0,(230,190,178),G,(200,24,24)),(20,1,(226,186,176),G,(196,24,24)),(22,0,(150,70,100),Hm,I),(25,0,(248,110,18),G,(120,16,24)),(27,1,(248,110,18),G,(110,16,24)),(28,0,(46,20,84),G,I),(30,0,(200,126,74),Hm,I),(33,0,(60,8,10),G,(200,20,16)),(35,1,(64,8,10),G,(206,20,16)),(37,0,(236,216,240),G,I),(38,1,(120,76,54),Hm,I),(41,0,(206,32,18),G,(120,10,12)),(43,1,(206,32,18),G,(116,10,12)),(45,0,(242,202,96),G,I),(46,1,(112,62,40),Hm,I),(49,0,(250,202,112),G,(206,26,20)),(51,1,(250,202,112),G,(206,26,20)),(52,0,(246,200,190),G,I),(54,0,(120,74,50),Hm,I),(56,1,(248,110,22),G,(200,26,20)),(58,0,(248,110,22),G,(200,26,20)),(59,1,(238,190,160),G,I),(60,0,(228,164,50),Hm,I),(62,1,(204,200,24),G,(250,216,60)),(64,0,(204,200,24),G,(250,216,60)),(65,1,(250,246,230),G,I),(67,0,(250,246,230),G,I),(69,1,(250,222,140),G,(250,206,50))]
NC=71;A1=math.pi/2+math.asin(.67)+.02;NR=pick(9,9,1);r0=RI+RIM*1.2;r1=R-RIM*1.2
def col(Z,t):
    for (a,c),(e,d) in zip(Z,Z[1:]):
        if t<=e:k=(t-a)/(e-a);return L_(*(c[i]+(d[i]-c[i])*k for i in range(3)))
    return L_(*Z[-1][1])
for s,Z,Mk in((-1,Z0,M0),(1,Z1,M1)):
    a0=.022
    pt=lambda a,r:(s*math.sin(a)*r,math.cos(a)*r)
    for r in range(NR):
        ra,rb=r0+(r1-r0)*r/NR,r0+(r1-r0)*(r+1)/NR
        if FARL:
            n=29
            for i in range(n):a,e=A1*i/22,A1*(i+1)/22;t=min(1,(i+.5)/22);c=col(Z,t);q=[pt(a,ra),pt(e,ra),pt(e,rb),pt(a,rb)];tile(f,Polygon(q).buffer(0).intersection(foot),.01,tuple(v*.92 for v in c),'glass')
            continue
        par=r%2
        for i in range(-1,NC+22):
            x0=i+.5*par;a,e=a0+(A1-a0)*max(0,x0)/NC,a0+(A1-a0)*(x0+1)/NC
            if e<=a:continue
            mk=next((m for m in Mk if m[0]==i and m[1]==par),None);k=3
            A_=[a+(e-a)*j/k for j in range(k+1)];q=Polygon([pt(v,ra) for v in A_]+[pt(v,rb) for v in reversed(A_)]).buffer(0).intersection(foot)
            if mk:tile(f,q,.0055,L_(*mk[2]),mk[3],L_(*mk[4]) if mk[4] else None)
            else:
                t=(i+.5)/NC;c=col(Z,t);c=tuple(v*random.uniform(.80,1.2) for v in c);tile(f,q,.0055,c,'glass')
if LOD<2:
    for s in(-1,1):
        for i in range(3):q=box(min(s*.006,s*.034),r0+(r1-r0)*i/3,max(s*.006,s*.034),r0+(r1-r0)*(i+1)/3);tile(f,q,.0055,L_(70,110,210),'hammer')
    b.tint=ZL;b.bx('zinc',(0,.0-.004,cen+(r0+r1)/2),(.010,.012,r1-r0),None)
    if HQ:
        for i in range(5):b.lathe('zinc',(0,-.010,cen+r0+(r1-r0)*(.1+.2*i)),(0,-1,0),[(0,.011),(.007,.011),(.007,0)],6)
# ---- the plates: round sheets with teeth on the inside, each a little larger than the one before, and the curved skins between them
TN=50
def plate(d,ri,ro,cz_,last=False,ph=0):
    nt=pick(12,4,1.5);n=int(TN*nt);ins=[];c=cz_*R
    for i in range(n):
        a=2*pi*i/n;
        w=math.tanh(2.3*math.sin(TN*a+ph))/.98 if LOD<2 else 0
        r=ri*(1+.022*(1-w))*R if LOD<2 else ri*R;ins.append((r*math.cos(a),r*math.sin(a)))
    P=Polygon(circ(0,0,ro*R,pick(140,70,20)),[ins[::-1]]).intersection(box(-9,-c-.05,9,9));g=F2((0,d*R,c),(1,0,0),(0,0,1));t=.012 if not last else .03
    b.tint=vary(ZB if not last else ZN,.06)
    if FARL:face(b,'shell',g,P,0);face(b,'shell',g,P,-.02,True);return
    mid=LineString(circ(0,0,(ri+ro)/2*R,90)).buffer(.001,cap_style=2)
    for p in polys(P):
        # two rings of corners so that the shade between the plates can fall off
        o=Polygon(circ(0,0,(ri+.06)*R,pick(160,80,20)));face(b,'shell',g,p.intersection(o),0);face(b,'shell',g,p.intersection(o),-t,True);face(b,'shell',g,p.difference(o),0);face(b,'shell',g,p.difference(o),-t,True)
    walls(b,'shell',g,P,-t,0,.2)
DP=[.16]+[d+.035 for d in D]+[DL]
for i,d in enumerate(DP):
    last=i==len(DP)-1;plate(d,(.818 if not last else .835)*Ro(d),Ro(d),cz(d),last,i*.9)
    if last:break
    # the skin from this plate towards the next: a band of sheet that widens and narrows around the circle, overlapping straps with bolts, and open gaps
    e=DP[i+1];c0,c1=cz(d),cz(e);ns=pick(64,32,10);a0=-math.asin(min(.99,(c0*R+.04)/(Ro(d)*R)));a1=pi-a0;P=[];U=[]
    for s_ in(0,1):
        if FARL and s_:continue
        for k in range(ns+1):
            a=a0+(a1-a0)*k/ns;w=.46+.17*math.sin(a*1.0+i*1.1)
            for t in((0,.34,.67,1) if HQ else(0,1)):
                v=(d+(e-d)*w*t)*R;r=(Ro(d+(e-d)*w*t)-(.004 if t else 0))*R-(.006 if s_ else 0);z=cz(d+(e-d)*w*t)*R;P.append((r*math.cos(a),v,z+r*math.sin(a)));U.append((a*r,v))
        q=4 if HQ else 2;F=[]
        for k in range(ns):
            for t in range(q-1):o=k*q+t;F.append((o,o+q,o+q+1,o+1) if s_ else(o,o+1,o+q+1,o+q))
        b.tint=vary(ZB,.10);b.add('shell',P,F,U,True);P=[];U=[]
    if FARL:continue
    for k,a in enumerate((.25,.95,1.45,2.05,2.75)):  # flat bars that hold the plates apart
        a+=.16*((i*3+k)%3-1);p=V((Ro(d)*.955*math.cos(a)*R,d*R,(c0+Ro(d)*.955*math.sin(a))*R));q=V((Ro(e)*.955*math.cos(a+.05)*R,e*R,(c1+Ro(e)*.955*math.sin(a+.05))*R))
        b.tint=ZB;b.bar('shell',p,q,.05,.010,up=(math.cos(a),0,math.sin(a)))
        if HQ:
            u=V((math.cos(a),0,math.sin(a)));v=V((Ro(d)*math.cos(a)*R,(d+.10)*R,(c0+Ro(d+.1)*math.sin(a))*R))
            for o_ in(0,.07):b.tint=(.42,.41,.40);b.lathe('shell',v+V((0,o_,0))+u*.002,u,[(0,.016),(.006,.014),(.009,.006),(.0091,0)],8)
# bolts round the last plate
if HQ:
    for k in range(7):
        a=.1+k*.49
        for o_ in(-.03,.03):b.tint=(.40,.39,.38);b.lathe('shell',V((Ro(DL)*.94*R*math.cos(a+o_),DL*R+.03,(cz(DL)+Ro(DL)*.94*math.sin(a+o_))*R)),(0,1,0),[(0,.018),(.010,.016),(.013,.006),(.0131,0)],8)
# ---- two caged floodlights in front of the feet
for s in(-1,1):
    o=V((s*1.0*R,-.50,0));look=V((-s*.10,1,.42)).normalized();c=o+V((0,0,.12))
    if FARL:continue
    Rm=frame((0,0,0),V((1,0,0)),look).to_3x3();b.tint=(.03,.03,.03);b.bx('dark',c-look*.03,(.17,.12,.05),Rm);b.tint=(1,.90,.74);b.bx('lens',c,(.145,.09,.008),Rm)
    b.tint=(.5,.49,.47)
    X=.12;q=[(-X,-.10),(X,-.10),(X,.10),(-X,.10)]
    for z in(.0,.21):
        for (x0,y0),(x1,y1) in zip(q,q[1:]+q[:1]):b.tube('dark',[o+V((x0,y0,z+.01)),o+V((x1,y1,z+.01))],.005,pick(5,3,3))
    for x0,y0 in q:b.tube('dark',[o+V((x0,y0,-.02)),o+V((x0,y0,.22))],.005,pick(5,3,3))
    if HQ:
        for k in range(1,7):
            x=-X+2*X*k/7
            for y0 in(-.10,.10):b.tube('dark',[o+V((x,y0,.01)),o+V((x,y0,.22))],.003,4)
            b.tube('dark',[o+V((x,-.10,.22)),o+V((x,.10,.22))],.003,4)
save('portal',(b,'body'))
