# Walter the Bus (Kirk Strawn and Walter Tribe, Phoenix). Metres, +x forward, +y left, +z up.
# Sizes: published 9.35 x 2.53 x 4.02 m, shape solved from six photos together (see wgeo.py). The back wall is in no photo and stays plain.
from lib2 import *
from wgeo import PC,PS,SR,SEND,surf,lean
I=np.interp; D=math.radians; W1=(1,1,1); Z1=2.66
M.update(walbody=mat('walbody',tex='walbody_c.jpg',rough=.42),walblue=mat('walblue',tex='walblue_c.jpg',rough=.40,metal=.15),walled=mat('walled',(.45,.45,.45),.35,0,emit=(1,1,1)),wallamp=mat('wallamp',(.95,.95,.92),.12,.1,emit=(1,1,1)),walamb=mat('walamb',(1,.42,.05),.3,0,emit=(1,.4,.05)),
 alu=mat('walalu',tex='walalu_c.jpg',rough=.36,metal=.6),wallens=mat('wallens',(.62,.64,.65),.10,.5),grey=mat('walgrey',(.42,.42,.40),.6,.2),bam=mat('bam',(.62,.44,.22),.5,0),flag=mat('flag',(.62,.03,.03),.8,0),flagy=mat('flagy',(.85,.62,.08),.8,0))
b=B2(); XS=lambda s:float(I(s,PS,PC[:,0])); SX=lambda x:float(I(-x,-PC[::-1][::-1][:-3,0],PS[:-3]))
def P(s,z,o=0): # point on the body, signed s: + left, - right; o metres off the surface
    a=abs(s); sd=1 if s>=0 else -1; p=V(surf(np.array(a),np.array(float(z)),sd)); 
    if o: p+=N(s,z)*o
    return p
def N(s,z):
    e=.01; a=V(surf(np.array(max(abs(s)-e,0)),np.array(float(z)),1)); c=V(surf(np.array(abs(s)+e),np.array(float(z)),1)); d=V(surf(np.array(abs(s)),np.array(z+e),1))-V(surf(np.array(abs(s)),np.array(z-e),1))
    n=(c-a).cross(d).normalized(); 
    if abs(s)<1e-6: n=V((n.x,0,n.z)).normalized()
    if n.dot(V((1 if abs(s)<2 else 0,1,0)))<0 and abs(s)<SR: n=-n
    return n if s>=0 else V((n.x,-n.y,n.z))
# ---------------------------------------------------------------- lower body, with the wheel arches cut out
def zb(x):
    if 1.5<x<3.2: return .59+.87*math.sqrt(max(0,1-((x-2.35)/.85)**2))
    if -3.29<x<-1.65: 
        a=min(x+3.29,-1.65-x); return .83+.32*math.sqrt(max(0,1-((.34-a)/.34)**2)) if a<.34 else 1.15
    return .59
ss=set(np.round(np.r_[np.linspace(0,1.8,30),np.linspace(1.8,SEND,64)],4))
for x in list(2.35+.85*np.sin(np.linspace(-pi/2,pi/2,37)))+[1.4995,3.2005]+list(-3.29+.34*(1-np.cos(np.linspace(0,pi/2,9))))+list(-1.65-.34*(1-np.cos(np.linspace(0,pi/2,9))))+[-3.2905,-1.6495]: ss.add(round(SX(x),4))
ss=np.array(sorted(ss)); NZ=26; S1=10.24
for sd in(1,-1):
    G=[];U=[]
    for s in ss:
        z0=zb(XS(s)) if s<SR else .59; r=[];u=[]
        for t in np.linspace(0,1,NZ): z=z0+(Z1-z0)*t; r.append(P(s*sd,z) if s>1e-6 else V(surf(np.array(0.),np.array(z)))); u.append((min(s,10.2)/S1,((z-.56)/2.2)*.5+(.5 if sd>0 else 0)))
        G.append(r);U.append(u)
    b.grid('walbody',G,U,flip=sd<0)
# arch linings and lips
def sp(q): return SX(q)
for sd in(1,-1):
    for x0,x1 in((1.5,3.2),(-3.29,-1.65)):
        xs=[x for x in map(XS,ss) if x0-.001<=x<=x1+.001]; xs=sorted(xs); L=[(x,sd*1.22,zb(x)) for x in xs]
        b.tint=(.05,.05,.05); b.grid('dark',[[V(p),V((p[0],sd*.62,p[2]))] for p in L],flip=sd>0); b.tint=(.8,.8,.8); b.tube('alu',[V((x0,sd*1.225,.59))]+[V(p)+V((0,sd*.008,0)) for p in L]+[V((x1,sd*1.225,.59))],.013,6)
        b.tint=(.03,.03,.03); b.box('dark',((x0+x1)/2,sd*.61,1.0),(x1-x0,.02,.9))
b.tint=(.05,.05,.05); b.box('dark',(.2,0,.66),(7.6,1.2,.10)); b.box('dark',(-.08,0,.63),(3.1,2.36,.05)); b.box('dark',(-3.66,0,.63),(.72,2.36,.05)); b.box('dark',(3.75,0,.63),(1.1,2.2,.05))
# lower edge trim
b.tint=(.75,.75,.75)
for sd in(1,-1):
    for a,c in((-1.65,1.5),(-4.0,-3.29)): b.tube('alu',[V((x,sd*1.225,.59)) for x in np.linspace(a,c,4)],.012,6)
# ---------------------------------------------------------------- aluminium belt: straight along the sides, down to a point on the nose
VC=[(0,1.10),(.05,1.165),(.13,1.32),(.28,1.61),(.5,1.92),(.75,2.20),(1.0,2.42),(1.22,2.555),(1.48,2.63),(1.78,2.655)]
half=[tuple(q) for q in cat(VC,7)]+[(s,2.655) for s in np.linspace(2.0,SR,20)]
path=[(-s,z) for s,z in half[::-1]]+half[1:]
def sweep(m,path,prof,flip=False):
    L=[];U=[];l=0
    for i,(s,z) in enumerate(path):
        p=P(s,z); t=(P(*path[min(i+1,len(path)-1)])-P(*path[max(i-1,0)])).normalized(); n=N(s,z); w=n.cross(t).normalized(); 
        if i: l+=(p-pp).length
        pp=p; L.append([p+w*a+n*h for a,h in prof]); U.append([(l,a) for a,h in prof])
    b.grid(m,L,U,flip=flip,smooth=False); return L
hw=.078; PR=[(-hw,-.01),(-hw,.022),(-hw+.012,.034),(-.028,.034),(-.020,.016),(-.006,.016),(0,.024),(.006,.016),(.020,.016),(.028,.034),(hw-.012,.034),(hw,.022),(hw,-.01)]
b.tint=(.86,.86,.85); sweep('alu',path,PR)
# carried round the back, where only its end is seen in photos
b.tint=(.8,.8,.8); BK=[(PC[i,0],PC[i,1]) for i in range(len(PC)) if PS[i]>=SR]
for sd in(1,-1): b.grid('alu',[[V((x-(.034 if i>1 else 0),sd*(y+(.034 if i<2 else .02 if i<3 else 0)),z)) for z in(2.58,2.735)] for i,(x,y) in enumerate(BK)],flip=sd<0)
b.grid('alu',[[V((-4.095,y,2.735)),V((-3.98,y,2.735))] for y in(-1.1,1.1)],flip=True)
# ledge on top of the body: sides, and the blue lip under the windscreen
ed=[s for s in ss if s<=SR]; zt=2.735
for sd in(1,-1):
    b.tint=(.8,.8,.8); L=[[P(s*sd,zt if s>1.25 else 2.72,.034 if s>1.3 else .006),P(s*sd,zt if s>1.25 else 2.72,-.12)] for s in ed]; b.grid('alu',L,flip=sd<0)
    f=[s for s in ed if s<1.45]; b.grid('walblue',[[P(s*sd,2.64),P(s*sd,2.72,.006)] for s in f],[[(s,2.64),(s,2.72)] for s in f],flip=sd<0)
    b.tint=(.86,.86,.85); b.tube('alu',[P(s*sd,2.725,.004) for s in f],.020,8)
b.tint=W1
# ---------------------------------------------------------------- upper body: posts, window frames and curved roof sides with skylights
AR=[(1.165,2.735),(1.135,3.05),(1.115,3.40),(1.10,3.50),(1.07,3.60),(1.015,3.70),(.93,3.79),(.82,3.86),(.72,3.90),(.62,3.925)]
AC=cat(AR,8); AL=np.r_[0,np.cumsum(np.hypot(*np.diff(AC,axis=0).T))]; AT=AL[-1]
tz=lambda z: float(I(z,AC[:,1],AL))
def Q(x,t,sd,o=0): # o inwards
    y,z=I(t,AL,AC[:,0]),I(t,AL,AC[:,1]); e=.01; dy,dz=I(t+e,AL,AC[:,0])-I(t-e,AL,AC[:,0]),I(t+e,AL,AC[:,1])-I(t-e,AL,AC[:,1]); l=math.hypot(dy,dz); return V((x,sd*(y-o*dz/l),z+o*dy/l))
def rrect(a,c,e,f,r,n=6): # rounded rectangle, counter-clockwise from the bottom left
    o=[]
    for cx,cy,q in((c-r,e+r,-pi/2),(c-r,f-r,0),(a+r,f-r,pi/2),(a+r,e+r,pi)): o+=[(cx+r*math.cos(q+pi/2*i/n),cy+r*math.sin(q+pi/2*i/n)) for i in range(n+1)]
    return o
def holed(sd,X0,X1,T0,T1,h,r=.09):
    a,c,e,f=h; I0=rrect(a,c,e,f,r)
    # denser points along the long edges, so the curve of the roof is followed
    H_=[]
    for i,p in enumerate(I0):
        q=I0[(i+1)%len(I0)]; H_.append(p); d=math.hypot(q[0]-p[0],q[1]-p[1]); k=int(d/.12)
        H_+=[(p[0]+(q[0]-p[0])*j/(k+1),p[1]+(q[1]-p[1])*j/(k+1)) for j in range(1,k+1)]
    O_=[]
    cx,cy=(a+c)/2,(e+f)/2
    for x,t in H_:
        dx,dy=(x-cx)/((c-a)/2),(t-cy)/((f-e)/2); m=max(abs(dx),abs(dy)); u,v=dx/m,dy/m; O_.append((I(u,[-1,1],[X0,X1]) if True else 0,I(v,[-1,1],[T0,T1])))
    for o,fl in((0,False),(.055,True)):
        R=[[O_[i],((O_[i][0]+H_[i][0])/2,(O_[i][1]+H_[i][1])/2),H_[i]] for i in range(len(H_))]
        m='walblue' if o==0 else 'bam' if T0>tz(3.3) else 'walblue'; b.tint=W1
        b.grid(m,[[Q(x,t,sd,o) for x,t in r_] for r_ in R],[[(x,t) for x,t in r_] for r_ in R],close_u=True,flip=(sd<0)!=fl)
    b.tint=(.86,.86,.85); b.grid('alu',[[Q(x,t,sd,-.012),Q(x,t,sd,.06)] for x,t in H_],close_u=True,flip=sd>0); C=((a+c)/2,(e+f)/2)
    b.grid('alu',[[Q(x+(x-C[0])*.03/abs((c-a)/2),t+(t-C[1])*.03/abs((f-e)/2),sd,-.006),Q(x,t,sd,-.012)] for x,t in H_],close_u=True,flip=sd>0)
    return H_
W_=[(.09,1.29),(-1.24,-.06),(-2.57,-1.39),(-3.90,-2.73)]; TW0,TW1=tz(2.77),tz(3.50); TS0,TS1=tz(3.63),tz(3.86); TM=tz(3.565)
SK=[(1.52,2.62),(.14,1.34),(-1.19,-.01),(-2.52,-1.34)]; CUT=[2.70,1.43,.015,-1.315,-2.65,-3.98]
outl=[] # LED outlines: (points, side)
for sd in(1,-1):
    for i,(a,c) in enumerate(W_): H_=holed(sd,CUT[i+2],CUT[i+1] if i else 1.43,0,TM,(a,c,TW0,TW1)); outl.append([Q(x,t,sd,-.024) for x,t in H_])
    for i,(a,c) in enumerate(SK): H_=holed(sd,CUT[i+1],CUT[i],TM,AT,(a,c,TS0,TS1),.055); outl.append([Q(x,t,sd,-.024) for x,t in H_])
    # plain roof at the back of the last skylight
    for o,fl in((0,False),(.055,True)):
        G=[[Q(x,t,sd,o) for t in np.linspace(TM,AT,14)] for x in np.linspace(-3.98,-2.65,8)]; b.tint=W1; b.grid('walblue' if o==0 else 'bam',G,[[(x,t) for t in np.linspace(TM,AT,14)] for x in np.linspace(-3.98,-2.65,8)],flip=(sd>0)!=fl)
    # above the big side opening beside the driver
    G=[[Q(x,t,sd) for t in np.linspace(tz(3.52),TM,4)] for x in np.linspace(1.43,3.0,6)]; b.grid('walblue',G,[[(x,t) for t in np.linspace(tz(3.52),TM,4)] for x in np.linspace(1.43,3.0,6)],flip=sd>0)
    b.tint=(.86,.86,.85); b.tube('alu',[Q(1.43,tz(3.515),sd),Q(3.0,tz(3.515),sd)],.018,6)
    b.tube('alu',[Q(1.40,tz(2.75),sd),Q(1.40,tz(3.5),sd)],.018,6)
    # two rails across every opening
    for a,c in W_+[(1.42,3.18)]:
        for z in(3.00,3.25): c_=c if c<3 else (3.17 if z<3.1 else 3.09); b.tube('steel',[Q(a,tz(z),sd,.03),Q(c_,tz(z),sd,.03)],.014,6)
    # bamboo: poles along the inside of the roof, thick poles inside the window posts
    random.seed(8)
    for k,t in enumerate(np.linspace(TM-.03,TS0-.04,3)): b.tint=(rr(.9,1.15),rr(.88,1.1),rr(.8,1.0)); b.tube('bam',[Q(x,t,sd,.09) for x in(1.38,-1.2,-3.9)],.034,8)
    for i,x in enumerate((.015,-1.315,-2.65)):
        b.tint=(1.1,1.05,.95); b.tube('bam',[Q(x,tz(z),sd,.12) for z in(2.62,3.05,3.5)],[.058,.052,.055],10)
        for t in np.linspace(TS0,TS1,6): b.tint=(rr(.85,1.15),)*3; b.tube('bam',[Q(x-.09,t,sd,.085),Q(x+.09,t,sd,.085)],.028,7)
    # mahogany fascia along the open roof
    b.tint=(.42,.17,.10); q0=Q(0,AT,sd); b.box('wood',(-.62,sd*.60,3.865),(4.1,.045,.14))
b.tint=W1
# ---- the roof over the cab: one closed dome with a rounded front
def rim(t): # plan of its lower edge, t 0 front .. 1 where it meets the sides
    a=t*pi/2; e=.62; return (3.0+1.22*math.cos(a)**e, 1.105*math.sin(a)**.72)
TT=np.linspace(0,1,17)
prof=[(1.0,3.50),(1.008,3.55),(1.0,3.63),(.972,3.72),(.915,3.80),(.825,3.868),(.69,3.915),(.50,3.943),(.25,3.957),(0,3.96)]
for sd in(1,-1):
    G=[]
    for t in TT:
        x,y=rim(t); r=[]
        for q,z in prof: r.append(V((2.2+(x-2.2)*(q if q<1 else q),sd*y*q,z)))
        G.append(r)
    b.grid('walblue',G,[[(g.x,abs(g.y)+g.z) for g in r] for r in G],flip=sd>0); 
    # middle roof from the cab back to where it opens, following the same arch as the sides
    ys=[(I(t,AL,AC[:,0]),I(t,AL,AC[:,1])) for t in np.linspace(AT,TM,12)]
    xs=np.linspace(3.0,1.40,8); full=[(0,3.96),(.25,3.955),(.45,3.945),(.62,3.925)]
    b.grid('walblue',[[V((x,sd*y,z)) for y,z in full] for x in xs],[[(x,y) for y,z in full] for x in xs],flip=sd>0)
    # the side arch in front of the first skylight, eased into the dome
    end=[V((2.2+(rim(1)[0]-2.2)*q,sd*rim(1)[1]*q,z)) for q,z in prof]
    a0=[Q(2.70,t,sd) for t in np.linspace(TM-.02,AT,10)]+[V((2.70,sd*.3,3.955)),V((2.70,0,3.96))]
    G=[[p.lerp(V((3.0,p.y,p.z)),k) for p in a0] for k in np.linspace(0,1,5)]; b.grid('walblue',G,[[(p.x,abs(p.y)+p.z) for p in r] for r in G],flip=sd<0)
    c0=[V((3.0,p.y,p.z)) for p in a0]; c1=[]
    for p in c0: c1.append(p)
b.tint=(.55,.50,.42); G=[[V((x,y,3.52)) for y in(-1.06,0,1.06)] for x in(1.42,3.0)]; b.grid('bam',G)   # underside of the cab roof
R_=[V((*rim(t),3.50)) for t in TT]; R_=[V((p.x,-p.y,p.z)) for p in R_[::-1]]+R_[1:]; b.tint=(.5,.46,.4); b.add('bam',[V((3.0,0,3.51))]+R_,[(0,i+2,i+1) for i in range(len(R_)-1)],smooth=False)
b.tint=(.86,.86,.85); b.tube('alu',R_,.020,8); RIM=R_
# back of the roof: rounded over, blue; the corner posts stay, the opening between them is seen from the side
b.tint=W1
for o,fl in((0,False),(.055,True)):
    G=[]
    A2=[(I(t,AL,AC[:,0]),I(t,AL,AC[:,1])) for t in np.linspace(TM,AT,14)]+[(.3,3.93),(0,3.935)]
    for a in np.linspace(0,1,7):
        q=a*pi/2; dx=math.sin(q)*.17; G.append([V((-3.98-dx*(1-.0*z),y*(1-.035*(1-math.cos(q))),3.55+(z-3.55)*(math.cos(q)**.8 if q<1.57 else 0))) for y,z in A2])
    for sd in(1,-1): b.grid('walblue' if o==0 else 'bam',[[V((p.x+o,p.y*sd,p.z-o)) for p in r] for r in G],[[(p.x*2,p.y+p.z) for p in r] for r in G],flip=(sd<0)!=fl)
for sd in(1,-1):
    G=[[V((x,sd*y,z)) for x,y in((-3.95,1.165-.085*(z-2.735)),(-4.05,1.155-.085*(z-2.735)),(-4.10,1.10-.085*(z-2.735)),(-4.11,1.00-.085*(z-2.735)))] for z in(2.735,3.15,3.56)]; b.tint=W1; b.grid('walblue',G,[[(p.x*3+p.y,p.z) for p in r] for r in G],flip=sd<0); b.grid('walblue',[[p+V((.05,-sd*.05,0)) for p in r] for r in G],[[(p.x*3+p.y,p.z) for p in r] for r in G],flip=sd>0)
    b.tint=(.86,.86,.85); b.tube('alu',[V((-4.11,sd*1.0,2.74)),V((-4.11,sd*.93,3.55))],.016,6)
for z in(3.0,3.25): b.tint=(.8,.8,.8); b.tube('steel',[V((-4.09,-1.0,z)),V((-4.09,1.0,z))],.014,6)
b.tube('alu',[V((-4.13,-1.05,3.55)),V((-4.15,0,3.55)),V((-4.13,1.05,3.55))],.016,6)
# roof between the sides at the very back is closed; from there to the cab it is open to the sky
b.tint=W1; G=[[V((x,y,3.925+.012*(1-abs(y)/.62))) for y in np.linspace(-.63,.63,7)] for x in(-3.99,-2.68)]; b.grid('walblue',G,[[(p.x,p.y) for p in r] for r in G]); b.tint=(.7,.6,.5); b.grid('bam',[[p-V((0,0,.05)) for p in r] for r in G],flip=True); b.tint=(.42,.17,.10); b.box('wood',(-2.68,0,3.865),(.045,1.2,.14))
# ---- deck, bulkhead, stairwell
def planks(x0,x1,y0,y1,z,n):
    w=(y1-y0)/n
    for i in range(n): b.tint=(rr(1.0,1.25),rr(.72,.9),rr(.40,.52)); b.box('wood',((x0+x1)/2,y0+w*(i+.5),z),(x1-x0,w-.005,.03),bev=.003)
random.seed(2); planks(-2.0,1.36,-1.06,1.06,2.60,14); planks(-3.95,-2.0,.45,1.06,2.60,4); planks(-3.95,-2.0,-1.06,-.45,2.60,4)
b.tint=(1.1,.75,.45); b.box('wood',(1.38,0,3.22),(.05,2.1,1.24)); b.tint=W1; b.box('walblue',(1.41,0,3.22),(.02,2.12,1.26)); b.tint=(.05,.05,.05); b.box('dark',(1.352,.0,3.20),(.012,.75,.24),bev=.08); b.tint=(.8,.8,.8)
b.tube('alu',[V((1.345,y*.385,3.20+z*.13)) for y,z in rrect(-1,1,-1,1,.35)],.012,6,closed=True)
for y in(-.72,.72): b.tint=(.04,.04,.04); b.lathe('dark',(1.35,y,3.55),(-1,0,0),[(0,.11),(.02,.11),(.024,.095),(.008,.03),(.02,.02),(.022,0)],20)
for i in range(8): # steps up from the door at the back right
    b.tint=(.95,.62,.36); b.box('wood',(-3.75+i*.235,0,.85+.235*i),(.25,.86,.04)); b.box('wood',(-3.63+i*.235,0,.74+.235*i),(.02,.86,.22))
b.tint=(.30,.18,.11)
for sd in(1,-1): b.box('wood',(-2.98,sd*.45,1.65),(1.95,.03,1.9))
b.tint=(.82,.82,.82)
for sd in(1,-1):
    y=sd*.47; b.tube('steel',[V((-1.95,y,2.6)),V((-1.95,y,3.45)),V((-3.0,y,3.10)),V((-3.0,y,2.6))],.022,8); b.tube('steel',[V((-1.95,y,3.42)),V((-1.95,sd*1.05,3.42))],.022,8); b.tube('steel',[V((-1.95,y,2.98)),V((-1.95,sd*1.05,2.98))],.018,8)
    b.lathe('steel',(-1.95,y,2.612),(0,0,1),[(0,.05),(.012,.05),(.014,.02)],12)
for x,y in((.95,.78),(.1,-.75),(-1.4,.75),(-1.1,-.75)): b.tint=(.10,.08,.07); b.box('dark',(x,y,2.67),(.62,.46,.11),bev=.045)
# ---- cab: seat, wheel, dash, grey cabinet
b.tint=W1; b.box('grey',(1.75,-.45,3.05),(.55,1.1,.85)); b.box('grey',(1.75,.75,2.95),(.5,.5,.6)); b.tint=(.10,.09,.08); b.box('leather',(2.75,.42,2.80),(.5,.52,.14),bev=.05); b.box('leather',(2.50,.42,3.08),(.12,.52,.56),Matrix.Rotation(-.12,3,'Y'),bev=.05); b.box('leather',(2.75,-.45,2.80),(.5,.9,.14),bev=.05)
planks(1.42,3.9,-1.0,1.0,2.62,10); b.tint=W1; b.box('grey',(4.02,0,2.70),(.5,1.7,.10),bev=.03)
b.tint=(.06,.06,.06); b.tube('steel',[V((3.75,.42,2.65)),V((3.38,.42,3.02))],.03,8); b.torus('rubber',(3.36,.42,3.04),(-.72,0,.70),.26,.018,28,7)
for a in(0,2.1,4.2): c=V((3.36,.42,3.04)); u=V((.70,0,.72)); b.tube('steel',[c,c+(u*math.sin(a)+V((0,1,0))*math.cos(a))*.25],.012,5)
c=V((4.22,.35,2.80)); b.tint=(.8,.8,.8); b.tube('chrome',[c-V((0,0,.05)),c+V((0,0,.12))],.03,8); b.tint=W1; b.lathe('walamb',V((4.32,.62,2.75)),(0,0,1),[(0,.075),(.08,.07),(.10,.05),(.105,0)],14)
c=V((4.12,.1,3.08)); b.tint=(1.6,.12,.10); b.lathe('paint',c,(1,0,0),[(.10,.13),(.09,.165),(.0,.165),(-.10,.14),(-.16,.09),(-.18,0)],20); b.tint=W1; b.lathe('red',c+V((.09,0,0)),(1,0,0),[(0,.14),(.012,.08),(.016,0)],18); b.tint=(.8,.8,.8); b.tube('steel',[c-V((0,0,.16)),V((4.12,.1,2.72))],.02,6); b.torus('steel',c+V((0,0,.20)),(0,1,0),.05,.012,12,5)
# windscreen posts (it has no glass), and the two front frames swung up
pt=lambda x,y,z:V((x,y,z)); b.tint=(.86,.86,.85)
for a,c in((pt(4.52,0,2.73),pt(4.12,0,3.53)),): b.tube('alu',[a+V((0,.05,0)),c+V((0,.05,0))],.022,8); b.tube('alu',[a-V((0,.05,0)),c-V((0,.05,0))],.022,8)
for sd in(1,-1):
    b.tube('alu',[pt(4.08,sd*1.04,2.73),pt(3.66,sd*1.08,3.54)],.026,8); b.tube('alu',[pt(3.25,sd*1.14,2.74),pt(3.00,sd*1.10,3.54)],.026,8); b.tube('alu',[pt(4.0,sd*1.05,2.76),pt(3.27,sd*1.13,2.76)],.016,6)
    h0,h1=pt(4.22,sd*.07,3.52),pt(3.72,sd*1.07,3.54); o0,o1=pt(4.99,sd*.27,3.62),pt(4.41,sd*1.30,3.62); b.tube('alu',[h0,o0,o1,h1],.020,8,closed=True); b.tube('alu',[pt(4.28,sd*.06,3.25),h0.lerp(o0,.35)],.012,6)
    # round mirrors on their arms
    m=pt(3.60,sd*1.29,3.10); b.tube('alu',[pt(3.58,sd*1.20,2.74),pt(3.58,sd*1.25,3.08)],.016,6); b.lathe('chrome',m,(-1,sd*.12,0),[(-.02,0),(-.018,.10),(.004,.165),(.012,.165),(.013,0)],24); 
# ---- VW badge: a cut-out ring standing off the panel, white light behind it
def badge():
    zc=2.215; C=V(surf(np.array(0.),np.array(zc))); n=N(0,zc); up=(V((0,0,1))-n*n.z).normalized(); rt=V((0,1,0))
    def bar(p,q,w,h=.03):
        d=(q-p); L=math.hypot(*d); u=d/L; v=np.array([-u[1],u[0]])*w/2; cs=[p-v,q-v,q+v,p+v]; vs=[C+rt*float(a[0])+up*float(a[1])+n*(.055+k) for k in(0,h) for a in cs]
        f=[(4,5,6,7),(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]; cc=sum(vs,V())/8; F=[]
        for q_ in f: a_=[vs[i] for i in q_]; nn=(a_[1]-a_[0]).cross(a_[2]-a_[0]); F.append(q_ if nn.dot(sum(a_,V())/4-cc)>0 else q_[::-1])
        b.add('alu',vs,F,smooth=False)
    A=np.array; R=.265
    for s in(1,-1):
        bar(A([s*.105,.243]),A([0,.018]),.045); bar(A([s*.228,.135]),A([s*.105,-.243]),.045); bar(A([s*.105,-.243]),A([0,-.012]),.045)
    ring=[C+(rt*math.cos(t)+up*math.sin(t))*r+n*h for t in np.linspace(0,2*pi,48,endpoint=False) for r,h in((.255,.055),(.255,.085),(.305,.085),(.305,.055))]
    b.grid('alu',[ring[i*4:i*4+4] for i in range(48)],close_u=True,close_v=True,flip=True,smooth=False)
    for t in np.linspace(0,2*pi,6,endpoint=False): q=C+(rt*math.cos(t)+up*math.sin(t))*.28; b.tube('steel',[q-n*.01,q+n*.06],.01,5)
    return [C+(rt*math.cos(t)+up*math.sin(t))*.272+n*.04 for t in np.linspace(0,2*pi,40,endpoint=False)],[[C+rt*float(x)+up*float(y)+n*.045 for x,y in q] for q in(((-.10,.235),(0,.02),(.10,.235)),((-.22,.13),(-.10,-.235),(0,-.02),(.10,-.235),(.22,.13)))]
b.tint=(.84,.84,.83); BADGE,BARS=badge()
# ---- headlights with their eyelids, amber markers
HL=[]
for sd in(1,-1):
    s0=float(I(.86,PC[:60,1],PS[:60])); n=V((.965,sd*.26,0)).normalized(); c=P(s0*sd,1.41); f=c+n*.15; b.tint=(1.05,1.05,1.05); b.lathe('walblue',f,n,[(-.36,.17),(-.20,.215),(-.02,.225),(0,.222)],32); b.tint=(.88,.88,.87)
    b.lathe('chrome',f,n,[(-.01,.226),(.012,.226),(.016,.212),(.0,.198),(-.05,.150),(-.055,.118),(-.03,.112)],32); b.tint=W1; b.lathe('wallamp',f-n*.03,n,[(0,.112),(.018,.085),(.026,.04),(.028,0)],24)
    sdv=V((0,0,1)).cross(n).normalized(); L=[]
    for a in np.linspace(D(25),D(155),15): e=sdv*math.cos(a)+V((0,0,1))*math.sin(a); k=math.sin((a-D(25))/D(130)*pi); L.append([f+e*.228-n*.03,f+e*(.236-.004*k)+n*(.012+.06*k),f+e*(.232-.035*k)+n*(.014+.125*k),f+e*(.228-.095*k)+n*(.016+.165*k)])
    b.tint=(.80,.80,.80); b.grid('alu',L,flip=sd*0<1); b.grid('alu',[[p+V((0,0,-.006)) for p in r] for r in L],flip=False)
    HL.append([f+(sdv*math.cos(t)+V((0,0,1))*math.sin(t))*.17+n*.0 for t in np.linspace(0,2*pi,36,endpoint=False)]); empty('head_'+('L' if sd>0 else 'R'),f+n*.02)
    s1=float(I(.93,PC[:70,1],PS[:70])); c=P(s1*sd,2.0,.0); n2=N(s1*sd,2.0); b.tint=(.85,.85,.85); b.lathe('alu',c,n2,[(0,.072),(.012,.072),(.014,.052),(.008,.05)],22); b.tint=W1; b.lathe('walamb',c+n2*.008,n2,[(0,.05),(.012,.035),(.016,0)],18)
# ---- bumpers
BP=[(3.40,1.33),(3.75,1.325),(4.05,1.28),(4.35,1.17),(4.60,.98),(4.78,.72),(4.89,.42),(4.94,.0)]; h_=[tuple(q) for q in cat(BP,6)]; BPL=h_+[(x,-y) for x,y in h_[::-1][1:]]
def bn(i): a=V((*BPL[max(i-1,0)],0)); c=V((*BPL[min(i+1,len(BPL)-1)],0)); d=(c-a).normalized(); return V((d.y,-d.x,0))*-1 if False else V((-d.y,d.x,0))
L=[]
for i,(x,y) in enumerate(BPL): n=bn(i); q=V((x,y,0)); L.append([q-n*.10+V((0,0,.945)),q-n*.01+V((0,0,.95)),q+V((0,0,.94)),q+n*.012+V((0,0,.81)),q+V((0,0,.68)),q-n*.01+V((0,0,.67)),q-n*.10+V((0,0,.675))])
if (L[1][3]-L[0][3]).cross(L[0][4]-L[0][3]).dot(bn(0))<0: fl=True
else: fl=False
b.tint=(.80,.80,.80); b.grid('alu',L,flip=fl); 
for r in(L[0],L[-1]): b.add('alu',r,[tuple(range(7)),tuple(range(6,-1,-1))],smooth=False)
BUT=[V((x,y,.957)) for x,y in BPL]; BUB=[V((x,y,.662)) for x,y in BPL]
def onb(y): i=min(range(len(BPL)),key=lambda k:abs(BPL[k][1]-y)); return V((*BPL[i],0)),bn(i)
rail=[]
for sd in(1,-1):
    q,n=onb(sd*.60); b.box('alu',q+n*.022+V((0,0,.955)),(.045,.075,.60),Matrix.Rotation(math.atan2(n.y,n.x),3,'Z'),.006)
ys=[y for x,y in h_ if y<=1.17]; top=[V((*q,0)) for q in BPL if abs(q[1])<=1.14]; top=[p+V((0,0,1.235)) for p in top]; e0,e1=top[0],top[-1]
R_=[e0+V((-.10,.03,-.29)),e0+V((-.09,.03,-.10)),e0+V((-.05,.015,-.02))]+top+[e1+V((-.05,-.015,-.02)),e1+V((-.09,-.03,-.10)),e1+V((-.10,-.03,-.29))]; b.tube('alu',R_,.021,8)
# rear bumper: only its corners are seen in photos, a plain bar joins them
b.tint=(.72,.72,.72); b.box('alu',(-4.33,0,.80),(.10,2.56,.30),bev=.02)
for sd in(1,-1): b.box('alu',(-4.20,sd*1.25,.80),(.36,.10,.30),bev=.02); b.tint=(.8,.8,.8); b.tube('alu',[V((-4.18,sd*1.27,.94)),V((-4.20,sd*1.27,1.17)),V((-4.30,sd*1.27,1.22)),V((-4.36,sd*1.1,1.22))],.019,7); b.tint=(.72,.72,.72)
# ---- the row of round speakers hanging under the body
SPK=[]
def can(c,d,r=.125,l=.26):
    c=V(c); d=V(d).normalized(); b.tint=(.055,.055,.058); b.lathe('paint',c,d,[(-l,0),(-l,r*.7),(-l*.75,r*.9),(-.01,r),(.0,r),(.006,r*.93)],20); b.tint=(.10,.10,.105); b.lathe('dark',c+d*.004,d,[(0,r*.93),(-.01,r*.80),(-.035,r*.38),(-.030,r*.30),(-.018,r*.2),(-.012,0)],20)
    b.tint=(.45,.45,.45); b.torus('steel',c+d*.004,d,r*.9,.006,20,5); b.tube('steel',[c-d*l*.4+V((0,0,r*.9)),c-d*l*.4+V((0,0,.27))],.014,5)
pc=np.array(BPL)*1.0; cl=np.r_[0,np.cumsum(np.hypot(*np.diff(pc,axis=0).T))]
for k,l in enumerate(np.linspace(.12,cl[-1]-.12,16)): i=int(np.argmin(abs(cl-l))); x,y=I(l,cl,pc[:,0]),I(l,cl,pc[:,1]); n=bn(i); can(V((x,y,.445))-n*.16,n,.138 if k in(5,10) else .122)
for sd in(1,-1):
    for x in np.linspace(1.17,-1.05,9): can((x,sd*1.13,.44),(0,sd,0),.118,.24)
    b.tint=(.35,.33,.31); b.tube('steel',[V((1.45,sd*1.05,.57)),V((-1.3,sd*1.05,.57))],.028,8)
# ---- on the roof: bar with six chrome spotlights, four long speakers, the flag
b.tint=(.84,.84,.83); BAR=[V((2.68,-1.14,3.50)),V((2.70,-1.13,3.80)),V((2.80,-.98,4.03)),V((2.86,-.80,4.05)),V((2.86,.80,4.05)),V((2.80,.98,4.03)),V((2.70,1.13,3.80)),V((2.68,1.14,3.50))]; b.tube('alu',BAR,.036,10)
for y,z in((-1.29,4.02),(-.74,4.19),(-.40,4.20),(.29,4.20),(.61,4.20),(1.24,4.02)):
    c=V((2.80,y,z)); n=V((1,0,-.04)).normalized(); b.tint=W1; b.lathe('chrome',c,n,[(-.24,0),(-.21,.045),(-.13,.09),(-.02,.118),(.03,.121),(.04,.112)],24); b.lathe('wallens',c+n*.036,n,[(0,.112),(.016,.07),(.022,0)],20); b.tint=(.84,.84,.83); b.tube('alu',[c-V((.03,0,.11)),V((2.84,max(-1.0,min(1.0,y)),4.05 if abs(y)<1 else 3.96))],.018,6)
for y,z in((0,0),): pass
for i in range(4): c=V((-2.86-i*.42,.38,4.06)); b.tint=(.07,.085,.095); b.lathe('paint',c+V((0,.16,0)),V((.10,1,.02)),[(-.42,0),(-.42,.09),(-.38,.115),(-.01,.122),(.0,.118)],20); b.tint=(.12,.12,.12); b.lathe('dark',c+V((0,.162,0)),V((.10,1,.02)),[(0,.115),(-.03,.05),(-.02,.03),(-.01,0)],18); b.tint=(.3,.3,.3); b.tube('steel',[c-V((0,0,.11)),c-V((0,0,.16))],.02,6)
fp=V((-4.30,.62,3.45)); b.tint=(.7,.7,.68); b.tube('steel',[V((-4.10,.62,3.40)),fp,V((-4.46,.62,6.02))],.018,8); b.make('body')
fl=B2(); F0=V((-4.455,.62,5.92)); nu,nv=30,11; H0=1.32
def fpt(u,v): # flies backwards
    h=H0*(1-.68*u**1.1); return F0+V((-2.55*u,.16*math.sin(u*7.5)*u**.5+.05*math.sin(u*13+v*2)*u,-.10*u-.20*u*u-v*h-.10*u))
G=[[fpt(i/(nu-1),j/(nv-1)) for j in range(nv)] for i in range(nu)]; fl.grid('flag',G); fl.grid('flag',G,flip=True)
def patch(poly,m='flagy'): # letters: strokes in flag space (u along, v down), laid on both faces
    for o in(1,-1):
        for (u0,v0),(u1,v1) in poly:
            d=np.array([(u1-u0)*2.55,(v1-v0)*1.1]); l=np.hypot(*d); w=np.array([-d[1],d[0]])/l*.034; K=[]
            for k in np.linspace(0,1,5): u=u0+(u1-u0)*k; v=v0+(v1-v0)*k; K.append([fpt(u+w[0]/2.55*q,v+w[1]/1.1*q)+V((0,o*.006,0)) for q in(-1,1)])
            f_=(K[1][0]-K[0][0]).cross(K[0][1]-K[0][0]).y*o<0; fl.grid(m,K,flip=f_)
LT={'W':[((0,0),(.25,1)),((.25,1),(.5,.3)),((.5,.3),(.75,1)),((.75,1),(1,0))],'A':[((0,1),(.5,0)),((.5,0),(1,1)),((.25,.6),(.75,.6))],'L':[((0,0),(0,1)),((0,1),(.8,1))],'T':[((0,0),(1,0)),((.5,0),(.5,1))],'E':[((0,0),(0,1)),((0,0),(.8,0)),((0,.5),(.7,.5)),((0,1),(.8,1))],'R':[((0,0),(0,1)),((0,0),(.7,.05)),((.7,.05),(.7,.45)),((.7,.45),(0,.5)),((.3,.5),(.8,1))]}
# WALTER runs up the hoist side, as on the photo
P_=[]
v0=.94
for k,ch in enumerate('WALTER'):
    v0-=0 if k==0 else (.165,.140,.118,.135,.125)[k-1]
    for (a,c),(e,f) in LT[ch]: P_.append(((.04+c*.11,v0-a*.115),(.04+f*.11,v0-e*.115)))
patch(P_)
C_=[(.40+.115*math.cos(t),.50+.34*math.sin(t)) for t in np.linspace(0,2*pi,17)]; M['flagd']=mat('flagd',(.05,.015,.02),.8,0); patch(list(zip(C_,C_[1:])),'flagd'); patch([((.34,.38),(.37,.66)),((.37,.66),(.40,.48)),((.40,.48),(.43,.66)),((.43,.66),(.46,.38))],'flagd'); fl.make('body2')
# ---------------------------------------------------------------- LED lines. Slim diffused tubes; their colour is worked out on the page from where they are
g=B2(); g.tint=W1; LR=.014
def led(pts,closed=False,r=LR): g.tube('walled',pts,r,5,closed=closed)
VO=[(s,z) for s,z in half]; 
for q in(1,-1):
    e=[]
    for i,(s,z) in enumerate(path):
        p=P(s,z); t=(P(*path[min(i+1,len(path)-1)])-P(*path[max(i-1,0)])).normalized(); n=N(s,z); w=n.cross(t).normalized(); 
        if q<0 and abs(s)>1.35: 
            if e: pass
        e.append((s,p+w*q*(hw+.012)+n*.016))
    # which side is up? the inner line only outlines the blue panel, the lower one runs the whole way back
    up=e[len(e)//2][1].z>P(0,1.10).z
    if up: led([p for s,p in e if abs(s)<1.32])
    else: led([p for s,p in e])
led([p+V((0,0,.012)) for p in BUT]); led([p-V((0,0,.004)) for p in BUB])
for o in outl: led(o,True)
led(BADGE,True,.010)
for q in BARS: led(q,False,.007)
for q in HL: led(q,True,.009)
led([p+V((0,0,-.022))*1 for p in RIM])
for sd in(1,-1):
    xs=sorted(x for x in map(XS,ss) if 1.5<=x<=3.2); led([V((x,sd*1.243,zb(x)+.012)) for x in xs]); xs=sorted(x for x in map(XS,ss) if -3.29<=x<=-1.65); led([V((x,sd*1.243,zb(x)+.012)) for x in xs])
    led([V((x,sd*1.243,.60)) for x in(1.48,0,-1.63)]); led([V((x,sd*1.243,.60)) for x in(-3.31,-3.95)])
    led([V((3.21,sd*1.13,2.77)),V((2.97,sd*1.095,3.50)),V((1.45,sd*1.10,3.50)),V((1.45,sd*1.16,2.77))])
    h0,h1=pt(4.22,sd*.07,3.54),pt(3.72,sd*1.07,3.56); o0,o1=pt(4.99,sd*.27,3.645),pt(4.41,sd*1.30,3.645); led([h0,o0,o1,h1],True,.009)
g.make('leds')
for n_,x,s in(('FL',2.35,1),('FR',2.35,-1),('RL',-2.35,1),('RR',-2.35,-1)):
    R,W=.70,.42; y=s*1.0; e=empty('wheel_'+n_,(x,y,R)); w=B2(); a=(0,s,0); h=W/2
    w.tint=(1.2,1.15,1.1); w.lathe('rubber',(0,0,0),a,[(-h*.8,R*.60),(-h,R*.70),(-h*1.04,R*.82),(-h*.92,R*.94),(-h*.7,R*.985),(h*.7,R*.985),(h*.92,R*.94),(h*1.04,R*.82),(h,R*.70),(h*.8,R*.60)],48)
    for i in range(52):
        t=2*pi*i/52
        for q in(-1,1): w.box('rubber',(math.cos(t+q*.04)*R*.984,q*W*.25,math.sin(t+q*.04)*R*.984),(.022,W*.42,.052),Matrix.Rotation(-t-q*.04,3,'Y')@Matrix.Rotation(q*.30,3,'X'),.005)
    w.tint=W1; w.lathe('dark',(0,0,0),a,[(h*.82,R*.61),(h*.9,R*.585),(h*.72,R*.56),(h*.6,R*.50),(h*.55,R*.42)],36); w.tint=(.95,.95,.95); w.lathe('chrome',(0,0,0),a,[(h*.58,R*.425),(h*.80,R*.42),(h*1.0,R*.375),(h*1.18,R*.27),(h*1.28,R*.14),(h*1.31,0)],36)
    w.make('wheel_'+n_,parent=e)
b2=B2(); b2.tint=(.06,.055,.05)
for x in(2.35,-2.35): b2.tube('steel',[V((x,-.85,.70)),V((x,.85,.70))],.09,10); b2.lathe('steel',(x,.1,.70),(1,0,0),[(-.28,0),(-.26,.16),(0,.25),(.26,.16),(.28,0)],16)
for s in(1,-1): b2.box('dark',(0,s*.48,.80),(8.2,.10,.20))
b2.make('chassis'); empty('steer',(3.36,.42,3.04))
t={}
for o in sc.objects:
    if o.type=='MESH': o.data.calc_loop_triangles(); k=o.data.materials[0].name; t[k]=t.get(k,0)+len(o.data.loop_triangles)
print('TRIS',sum(t.values()),t); bpy.ops.wm.save_as_mainfile(filepath='out/walter_raw.blend')
