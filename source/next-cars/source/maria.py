# Maria del Camino (Bruce Tomb, 2010): a hand-perforated 1959 El Camino on the tracks of a Komatsu excavator, lifted by an arm. +x forward, +y left, +z up, metres.
# Car from factory drawings (d = metres behind the front bumper line, drawing heights), machine sizes from two side photos (94.8 px a metre from the car's 5.36 m length).
from lib2 import *
from mgeo import *
class B3(B2): # turned parts keep crisp edges; bright trim takes its colour from the bright strip of the picture
    al=False
    def add(s,m,verts,faces,uv=None,smooth=True):
        if m=='marpan' and (s.al or uv is None):
            tr=lambda x,p:abs((x/p)%2-1); uv=uv or [(v[0]*.8+v[1]*.8,v[2]*.8) for v in verts]; uv=[((4.46+1.0*tr(a,1.0))/5.5,1-(2.36+.60*tr(b_,.6))/5.5) for a,b_ in uv]
        super().add(m,verts,faces,uv,smooth)
    def lathe(s,m,o,ax,prof,n=24,ref=None):
        cut=[0]
        for i in range(1,len(prof)-1):
            a=V((prof[i][0]-prof[i-1][0],prof[i][1]-prof[i-1][1],0)); c_=V((prof[i+1][0]-prof[i][0],prof[i+1][1]-prof[i][1],0))
            if a.length>1e-6 and c_.length>1e-6 and a.angle(c_)>.6: cut.append(i)
        cut.append(len(prof)-1); q,s.al=s.al,True
        for i,j in zip(cut,cut[1:]): super().lathe(m,o,ax,prof[i:j+1],n,ref)
        s.al=q
    def tube(s,*a,**k): q,s.al=s.al,True; super().tube(*a,**k); s.al=q
    def box(s,*a,**k): q,s.al=s.al,True; super().box(*a,**k); s.al=q
    def rivet(s,*a,**k): q,s.al=s.al,True; super().rivet(*a,**k); s.al=q
random.seed(8); W1=(1,1,1); HM=5.5
M.update(marhide=mat('marhide',tex='marhide_c.jpg',rough=.58,metal=.18),marpan=mat('marpan',tex='marhide_c.jpg',rough=.36,metal=.60),marface=mat('marface',tex='marface_c.png',rough=.58,metal=.18),marfib=mat('marfib',tex='marfib_c.jpg',rough=.62),marrust=mat('marrust',tex='marrust_c.jpg',rough=.6,metal=.45),marroof=mat('marroof',tex='marrust_c.jpg',rough=.6,metal=.45),mardust=mat('mardust',tex='mardust_c.jpg',rough=.8,metal=.1),marlug=mat('marlug',(1,1,1),.88,0),marlamp=mat('marlamp',(.72,.74,.74),.08,.25,emit=(1,1,1)),marred=mat('marred',(.62,.03,.02),.35,0,emit=(1,.04,.02)),marpnt=mat('marpnt',(1,1,1),.46,0),marpod=mat('marpod',tex='marpod_c.jpg',rough=.5,metal=0),markit=mat('markit',(.78,.79,.77),.5,0))
XF,LZ=1.13,1.15; C=lambda d,y,z:V((XF-d,y,z+LZ)); it=np.interp
A0=V((.73,0,.72)); PC=C(3.23,0,.33); car=B3(); ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
# ------------------------------------------------ skin
def inside(P,x,y): # signed distance to a closed outline and the nearest point on it
    P=np.array(P); A=P; B=np.roll(P,-1,0); D=B-A; t=np.clip(((x-A[:,0])*D[:,0]+(y-A[:,1])*D[:,1])/(D**2).sum(1),0,1); Q=A+D*t[:,None]; d=np.hypot(Q[:,0]-x,Q[:,1]-y); k=int(d.argmin()); c=((A[:,1]>y)!=(B[:,1]>y))&(x<(B[:,0]-A[:,0])*(y-A[:,1])/(B[:,1]-A[:,1]+1e-12)+A[:,0]); return (-1 if c.sum()%2 else 1)*d[k],Q[k]
def opening(P,X,Z,snap): # returns moved grid coordinates and the mask of cells to keep
    G=[];S=np.zeros((len(Z),len(X)))
    for i,z in enumerate(Z):
        r=[]
        for j,x in enumerate(X):
            sg=1 if x>=0 else -1; d,q=inside(P,abs(x),z); S[i,j]=d
            if abs(d)<snap: r.append((sg*q[0],q[1])); S[i,j]=0
            else: r.append((x,z))
        G.append(r)
    return G,lambda i,j:not(min(S[i,j],S[i+1,j],S[i,j+1],S[i+1,j+1])<-1e-6 or max(S[i,j],S[i+1,j],S[i,j+1],S[i+1,j+1])<1e-6)
FR=[(.86,.995),(.93,.965),(1.01,.92),(1.06,.885),(1.085,.858),(1.068,.82),(1.047,.785),(1.055,.74),(1.068,.68),(1.062,.61),(1.04,.54),(1.01,.46),(.975,.36),(.94,.25),(.93,.20)]
MD=[(.88,.985),(.95,.975),(1.02,.94),(1.055,.90),(1.07,.862),(1.066,.82),(1.060,.785),(1.062,.74),(1.066,.68),(1.060,.61),(1.045,.54),(1.02,.46),(.985,.36),(.95,.25),(.94,.20)]
RR=[(.80,1.035),(.95,1.040),(1.10,1.030),(1.03,.995),(.97,.955),(.955,.915),(.985,.865),(1.05,.81),(1.085,.735),(1.055,.665),(1.01,.61),(1.0,.54),(1.0,.46),(1.0,.38),(.97,.31)]
def sec(d):
    a=np.array(FR); m=np.array(MD); r=np.array(RR); k=ss(d,.6,2.0); q=a*(1-k)+m*k; k=ss(d,2.75,5.15); q=q*(1-k)+r*k
    q[:4,1]+=(it(d,[0,.2,.45,1.0,1.4,3,6],[-.09,-.045,-.015,0,0,0,0])*np.array([1,.9,.6,.3])); 
    if d<.25: q[:,0]-=.045*(1-d/.25)**2.2
    return q*np.array([W,1])
def tail(y,z):
    a=abs(y)/W; yo=it(-z,-np.array(RR)[2:,1],np.array(RR)[2:,0]); prof=it(z,[.50,.54,.62,.69,.81,.90,.97,1.03],[5.22,5.215,5.185,5.225,5.225,5.12,5.16,5.24]); mid=it(z,[.5,.8,1.03],[5.20,5.17,5.12]); k=ss(a,.55,1.0); return C(mid*(1-k)+prof*k-.0,y,z)
def side(sd,d0,d1,lo,nd=None,hi=None): # one panel from the shoulder down to lo(d)
    nd=nd or max(3,int((d1-d0)/.14)+1); P=[];U=[]
    for d in np.linspace(d0,d1,nd):
        q=sec(d); s=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; z=lo(d) if callable(lo) else lo; z=max(z,q[-1,1]+1e-3); t=it(-z,-q[4:,1],s[4:]); t0=0
        if hi is not None: t0=it(-hi,-q[4:,1],s[4:])
        T_=np.unique(np.r_[s[(s>t0)&(s<t-.01)],t0,t]); T_=it(np.linspace(0,1,15),np.linspace(0,1,len(T_)),T_)
        P.append([C(d,sd*it(x,s,q[:,0]),it(x,s,q[:,1])) for x in T_]); U.append([(d/HM,1-((.04 if sd>0 else 1.19)+x)/HM) for x in T_])
    car.grid('marhide',P,U,flip=sd>0); return P
AL=lambda a,b:(4.45+a%1.0,1-0)and((4.45+(a%1.0))/HM,1-(2.36+(b%.62))/HM); DKU=lambda a,b:((3.45+(a%2.0))/HM,1-(3.15+(b%2.3))/HM)
ends=[]
ARC=lambda d,a,b,z0,z1:z0+(z1-z0)*max(0,1-((d-a)/(b-a))**2)**.5 if d<b else z0
for sd in(1,-1):
    if sd>0: L=((.06,.42,lambda d:.545+.03*ss(d,.25,.42)),(.42,1.06,.66),(1.06,1.62,.548),(1.62,2.80,lambda d:.235+(.20*max(0,1-((d-1.62)/.34)**2)**.5 if d<1.96 else 0)),(2.80,3.30,.235),(3.30,3.60,lambda d:.595),(3.60,4.55,.595),(4.55,5.08,lambda d:it(d,[4.55,4.75,5.16],[.36,.36,.40])))
    else: L=((.06,.30,.565),(.30,1.05,.742),(1.05,1.62,.548),(1.62,2.26,lambda d:.548-(.23)*ss(d,1.66,2.26)**1.3),(2.26,2.76,.318),(2.76,3.30,.235),(3.30,4.58,.597),(4.58,5.08,lambda d:it(d,[4.55,4.75,5.16],[.29,.29,.36])))
    for d0,d1,lo in L:
        P=side(sd,d0,d1,lo); car.tint=(.42,.38,.35); car.tube('marrust',[r[-1] for r in P],.0055,5); car.tint=W1
        for w_,r in((d0,P[0]),(d1,P[-1])):
            zt={.42:.67,.30:.745,1.06:.67,1.05:.745,3.30:.60,4.58:.60,4.55:.60}.get(round(w_,2)); rr_=[p for p in r if zt and p.z-LZ<zt]
            if len(rr_)>1: car.tint=(.42,.38,.35); car.tube('marrust',rr_,.0055,5); car.tint=W1
    d=5.08; q=sec(d); lo=.36 if sd<0 else .40; s_=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; t_=it(-lo,-q[4:,1],s_[4:]); X=np.linspace(0,t_,24); A=[C(d,sd*it(x,s_,q[:,0]),it(x,s_,q[:,1])) for x in X]; B=[(lambda p:p)(tail(sd*it(x,s_,q[:,0]),max(.50,it(x,s_,q[:,1]))) if it(x,s_,q[:,1])>.50 else C(5.215,sd*it(x,s_,q[:,0]),it(x,s_,q[:,1]))) for x in X]
    u0=(.04 if sd>0 else 1.19); car.grid('marhide',[A,B],[[(dd/HM,1-(u0+x)/HM) for x in X] for dd in(5.08,5.20)],flip=sd>0)
    if sd<0: # bare strip under the blue door, set back a little
        car.grid('marpan',[[C(d,-(1.0-.02)*W,.40),C(d,-(1.0-.03)*W,.24)] for d in np.linspace(2.0,2.76,5)],[[DKU(d,.1),DKU(d,.3)] for d in np.linspace(2.0,2.76,5)],flip=False)
        car.tint=(.95,.94,.90); car.tube('marpan',[C(d,-.94*W,z) for d,z in((1.70,.50),(1.92,.455),(2.10,.38),(2.18,.32),(2.02,.30),(1.75,.30))],.016,6); car.tint=W1
    # flat lip on top of the fin, thin and bright at the edge
    car.tint=(.62,.61,.60); car.tube('marpan',[C(d,sd*max(sec(d)[:4,0]),float(sec(d)[int(np.argmax(sec(d)[:4,0])),1])-.001) for d in np.linspace(4.45,5.2,8)]+[C(5.235,sd*1.03,1.032)],[.002]+[.008]*7+[.004],6); car.tint=W1
    # long crease from the fender back to the eye
# hood, fender tops and the front face, one sheet: u along the skin from the windscreen, v across
ZC=lambda d:it(d,[.12,.20,.40,.60,1.0,1.42],[.905,.945,.985,1.0,1.022,1.040])
def top(y,q): # q metres of skin from the windscreen
    a=abs(y)/W; xl=.05+.055*(a/1.08)**4+.0*a # front line in plan
    if q<=1.25: d=1.42-q; e=sec(d); z0=ZC(d); z1=e[0,1]; ye=e[0,0]; z=z0-(z0-z1)*(abs(y)/ye)**2 if abs(y)<=ye else it(abs(y),e[:5,0],e[:5,1]); return C(d,y,z)
    d=.17; e=sec(d); z1=e[0,1]; ye=e[0,0]; zt=ZC(d)-(ZC(d)-z1)*(abs(y)/ye)**2 if abs(y)<=ye else it(abs(y),e[:5,0],e[:5,1])
    if q<=NOSE+.03: # roll over
        t=(q-1.25)/(NOSE+.03-1.25); zf=.915-.03-.035*max(0,(a-.8)/.28); return C(.17+(xl-.17)*math.sin(t*pi/2),y,zt+(zf-zt)*(1-math.cos(t*pi/2)))
    z=.915-(q-NOSE); lo=.735; z=max(z,lo); k=(.885-z)/(.885-lo); return C(xl+.055*max(0,k)**1.5,y,min(z,.885-.035*max(0,(a-.8)/.28)*(1-k)))
Y=np.unique(np.round(np.r_[np.linspace(-1.0,1.0,51),-.76,.76,1.012,-1.012,.93,-.93],4)); Qs=np.r_[0,.06,np.linspace(.12,1.22,12),1.25,1.285,1.32,1.355,1.385,np.linspace(1.40,1.52,13),1.55,1.58]
HG=[];HU=[];HK=np.zeros((len(Qs),len(Y)))
for i,q in enumerate(Qs):
    r=[]
    for j,y in enumerate(Y):
        d,n_=inside(BROW,abs(y),q); HK[i,j]=d; p=(y,q)
        if abs(d)<.0068: p=((1 if y>=0 else -1)*n_[0],n_[1]); HK[i,j]=0
        r.append(p)
    r=[((1 if p[0]>0 else -1)*min(abs(p[0]),1.012-.052*ss(p[1],1.30,1.42)),p[1]) for p in r]
    HG.append([top(*p) for p in r]); HU.append([(p[1]/HM,1-(3.42+p[0])/HM) for p in r])
car.grid('marhide',HG,HU,flip=False,mask=lambda i,j:not(.11<Qs[i]<1.21 and -.77<Y[j]<.75) and max(HK[i,j],HK[i+1,j],HK[i,j+1],HK[i+1,j+1])>1e-6)
car.grid('marface',[[top(y,q) for y in Y if abs(y)<.77] for q in Qs if .11<q<1.23],[[((q-.12)/1.10,1-(y+.76)/1.52) for y in Y if abs(y)<.77] for q in Qs if .11<q<1.23],flip=False)
car.tint=(.92,.92,.90)
for s in(1,-1):
    car.tube('marpan',[top(s*y,FZ(z))+V((.012,0,0)) for y,z in BROWZ],.0165,8,closed=True); car.tint=(.13,.12,.12); car.grid('marrust',[[top(s*y,FZ(z))-V((.05,0,0)) for z in(.888,.853,.818)] for y in np.linspace(.12,.92,9)],flip=s>0); car.tint=(.30,.29,.28)
    for z in(.835,.853,.871): car.tube('marrust',[top(s*y,FZ(z))-V((.012,0,0)) for y in np.linspace(.15,.80,9)],.0035,5)
    car.tint=(.92,.92,.90); car.box('marpan',top(s*.70,FZ(.853))+V((.004,0,0)),(.02,.028,.062)); 
    for q in(.42,.45): car.tint=(.05,.05,.05); car.tube('rubber',[top(s*(q+.01*k),FZ(z))+V((o,0,0)) for k,(z,o) in enumerate(((.905,.012),(.885,.034),(.853,.03),(.82,.032),(.80,.008)))],.0045,5)
    car.tint=(.92,.92,.90)
car.tint=(.20,.18,.17); car.tube('marrust',[top(y,1.58) for y in Y],.010,5); car.tint=W1
# cowl
car.tint=(.55,.42,.34); car.tube('marrust',[top(y,0)+V((-.01,0,.004)) for y in np.linspace(-.82,.82,15)],.016,6); car.tint=W1
# tail: curved panel with the two eyes, V trim, bumper
VT=lambda y:it(abs(y)/W,[0,.12,.5,.88,1.02,1.12],[.812,.835,.925,1.012,1.028,1.034])
G=[];U=[]; Zt=np.r_[np.linspace(1.035,.83,9),np.linspace(.815,.68,11),np.linspace(.66,.52,7)]; Tt=np.linspace(-1,1,61); uvt=lambda y,q:(lambda p:(p[0]/HM,1-p[1]/HM))(tg_uv(y,q)); KEEP=np.zeros((len(Zt),len(Tt)))
for i,z in enumerate(Zt):
    yo=it(-z,-np.array(RR)[2:,1],np.array(RR)[2:,0])*W; r=[]
    for j,t in enumerate(Tt):
        y=yo*t; q=min(z,VT(y)); d,n_=inside(EYE,abs(y),q); KEEP[i,j]=d
        if abs(d)<.0085: y,q=(1 if y>=0 else -1)*n_[0],n_[1]; KEEP[i,j]=0
        r.append((y,q))
    G.append([tail(*p) for p in r]); U.append([uvt(*p) for p in r])
car.grid('marhide',G,U,flip=True,mask=lambda i,j:max(KEEP[i,j],KEEP[i+1,j],KEEP[i,j+1],KEEP[i+1,j+1])>1e-6)
# the deck slopes up and forward from the V to the back edge of the tub
Y_=np.linspace(-.94,.94,25); car.tint=(.62,.61,.62); car.grid('marhide',[[tail(y,VT(y)).lerp(C(4.93,y*.86,1.012),t) for y in Y_] for t in(0,.33,.66,1)],[[(lambda p:(p[0]/HM,1-p[1]/HM))(tg_uv(y,.98-.16*t)) for y in Y_] for t in(0,.33,.66,1)],flip=False); car.tint=W1
for s in(1,-1):
    car.tint=(.50,.50,.51); car.tube('marpan',[tail(s*y,z)-V((.010,0,0)) for y,z in EYE],.0175,8,closed=True); car.tint=(.38,.38,.38); car.tube('marpan',[tail(s*(.73*W+(y-.73*W)*.88),.742+(z-.742)*.80)-V((.006,0,0)) for y,z in EYE],.008,6,closed=True)
    car.tint=(.50,.50,.50); car.box('marpan',tail(s*.74*W,.742),(.02,.026,.105)); car.tint=(.10,.09,.09); car.box('dark',tail(s*.56,.585)-V((.004,0,0)),(.02,.085,.050)); car.tint=(.6,.6,.6); [car.box('marpan',tail(s*.56+q*.021,.585)-V((.016,0,0)),(.006,.008,.044)) for q in(-1.4,0,1.4)]
    # what shows inside an eye: a drilled plate, a lamp holder
    car.tint=(.16,.15,.15); car.grid('marhide',[[C(5.02,s*y,z) for y in(.28,.86)] for z in(.58,.90)],[[DKU(y,z) for y in(.36,.98)] for z in(.66,.86)],flip=s>0); car.tint=(.55,.05,.04); car.lathe('marpnt',C(5.03,s*.86*W,.745),(-1,0,0),[(0,.034),(.05,.030),(.075,.018),(.08,0)],14); car.tint=(.45,.44,.42); car.lathe('marrust',C(5.03,s*.60*W,.735),(-1,0,0),[(0,.022),(.03,.022),(.032,0)],10)
V_=[(1.06,1.031),(.88,1.012),(.5,.925),(.12,.835),(0,.812)]; vt=[(y*W,z) for y,z in V_]+[(-y*W,z) for y,z in V_[-2::-1]]
car.tint=(.36,.35,.36); car.grid('marpan',[[tail(y,z+.012)-V((.002,0,0)),tail(y,z+.008)-V((.016,0,0)),tail(y,z-.008)-V((.016,0,0)),tail(y,z-.014)-V((.002,0,0))] for y,z in vt],flip=False)
car.tint=(.72,.72,.72); car.grid('marpan',[[tail(y,z+.012)-V((.016,0,0)),tail(y,z+.010)-V((.034,0,0)),tail(y,z-.012)-V((.034,0,0)),tail(y,z-.016)-V((.010,0,0))] for y,z in((.115,.822),(.085,.812),(.0,.785),(-.085,.812),(-.115,.822))],flip=False); car.tint=(.09,.09,.09); car.box('dark',tail(0,.775)-V((.010,0,0)),(.03,.12,.050)); car.tint=(.55,.54,.54); car.tube('marpan',[tail(y,z)-V((.014,0,0)) for y,z in((-.10,.79),(-.075,.745),(.075,.745),(.10,.79))],.008,6)
car.tint=(.80,.79,.78); car.grid('marhide',[[tail(y,z)-V((.007,0,0)) for y in(-.13,0,.13)] for z in(.725,.655,.585)],[[(lambda p:(p[0]/HM+.12,1-p[1]/HM-.02))(tg_uv(y,z)) for y in(-.13,0,.13)] for z in(.725,.655,.585)],flip=True)
car.tint=W1; o=C(4.99,.05,.985); car.lathe('marred',o,(-.35,0,1),[(0,.044),(.030,.044),(.045,.036),(.052,.018),(.054,0)],20)
# bumper: worn bright bar between the corners, hollow brown ends that run forward under the fenders
prof=[(.420,.02),(.415,.055),(.430,.085),(.455,.092),(.475,.070),(.498,.082),(.530,.066),(.552,.022)]
bx=lambda y:.085*max(0,abs(y)/.97-.72)**1.4/.28**1.4
R=[[C(5.27+o-bx(y),y,z) for z,o in prof] for y in np.linspace(-.97,.97,25)]; car.tint=(.62,.60,.60); car.grid('marpan',R,[[AL(y*.5+1,q*.05) for q in range(len(prof))] for y in np.linspace(-.97,.97,25)],flip=False)
for sd in(1,-1):
    e=[]
    for d,k,o in((5.255,1.0,.0),(5.20,1.12,.045),(5.06,1.10,.075),(4.88,.98,.060),(4.70,.80,.030),(4.58,.62,.0)):
        e.append([C(d,sd*(.955+o+math.cos(a)*.050*k),.468+math.sin(a)*.088*k-.02*(k-1)) for a in np.linspace(0,2*pi,14,endpoint=False)])
    car.tint=(.55,.50,.48); car.grid('marpan',e,[[DKU(i*.2,j*.05) for j in range(14)] for i in range(len(e))],close_v=True,flip=sd>0); car.tint=(.12,.09,.08); car.grid('marrust',[[p+V((.06,0,0)) for p in e[0]],[C(5.18,sd*.955,.468)]*14],close_v=True,flip=sd>0); car.tint=(.30,.22,.19); car.grid('marrust',[e[0],[p+V((.06,0,0)) for p in e[0]]],close_v=True,flip=sd>0)
# drilled cross rail under the tail with a hanging hose
car.tint=(.55,.48,.44); car.box('marrust',C(5.04,0,.37),(.05,1.55,.10)); car.tint=(.02,.02,.02); [car.lathe('dark',C(5.066,y,.37),(-1,0,0),[(0,.019),(.002,0)],10) for y in np.linspace(-.68,.68,13)]
car.tint=(.04,.04,.04); car.tube('rubber',[C(5.05,y,z) for y,z in cat([(-.20,.33),(-.16,.27),(-.02,.225),(.14,.25),(.22,.33)],5)],.007,6)
# headlight pods: chrome peanut round two lamps, tapered back
def disc(b_,m,o,R,dome,n=28,sx=1):
    G=[];U=[]
    for r in(1,.85,.6,.35,.12,0): G.append([V((o.x+dome*(1-r*r),o.y+math.cos(a)*R*r*sx,o.z+math.sin(a)*R*r)) for a in np.linspace(0,2*pi,n,endpoint=False)]); U.append([(.5+.5*r*math.cos(a),.5+.5*r*math.sin(a)) for a in np.linspace(0,2*pi,n,endpoint=False)])
    b_.grid(m,G,U,close_v=True,flip=False)
for sd in(1,-1):
    cy,cz=sd*.868*W,.655; n=40
    def ring(g,gz=None): # capsule outline
        gz=gz or g; o=[]
        for a in np.linspace(0,2*pi,n,endpoint=False): c_,s_=math.cos(a),math.sin(a); o.append((math.copysign(max(0,abs(c_)**.75),c_)*.084*g+c_*.103*gz,s_*.113*gz*(1-.05*math.exp(-(c_/.22)**2))))
        return o
    R_=[(d,ring(g)) for d,g in((.052,.90),(.040,.93),(.036,.97),(.044,1.02),(.075,1.045),(.120,1.04))]; car.tint=(.93,.93,.91); car.grid('marpan',[[C(d,cy+y,cz+z) for y,z in r] for d,r in R_],[[AL(j*.02,i*.03) for j in range(n)] for i in range(len(R_))],close_v=True,flip=True)
    R_=[(d,ring(g)) for d,g in((.120,1.02),(.20,.99),(.27,.90),(.34,.74),(.39,.52),(.40,.0))]; car.tint=(.42,.42,.42); car.grid('chrome',[[C(d,cy+y,cz+z) for y,z in r] for d,r in R_],close_v=True,flip=True)
    car.tint=(.80,.80,.78); car.grid('marpan',[[C(.055,cy+y*g,cz+z*g) for y,z in ring(.92)] for g in(1,.02)],[[AL(y+.5,z+.3) for y,z in ring(.92)] for g in(1,.02)],close_v=True,flip=False)
    for q in(-1,1):
        o=C(.058,cy+q*.094*W,cz); car.tint=(.92,.92,.90); car.lathe('chrome',o,(1,0,0),[(0,.080),(.012,.081),(.018,.077),(.018,.072),(.008,.069)],32); car.tint=(.06,.06,.06); car.lathe('dark',o,(1,0,0),[(.003,.0835),(.004,.080)],32); car.tint=W1; disc(car,'marlamp',o+V((.008,0,0)),.070,.016)
        for a in(.8,2.35,3.95,5.5): car.tint=(.5,.5,.5); car.rivet('chrome',(o.x+.012,o.y+.0795*math.cos(a),o.z+.0795*math.sin(a)),(1,0,0),.005)
    empty('head_'+('L' if sd>0 else 'R'),C(.05,cy,cz)); car.tint=(.30,.25,.22); car.box('marrust',C(.36,cy-sd*.02,.76),(.42,.10,.05)); car.box('marrust',C(.34,cy-sd*.10,.56),(.36,.07,.07))
# ------------------------------------------------ roof on its two front posts
def roof(u,v): # u 0 front .. 1 back, v -1..1
    d=1.86+(1.10-.10*v*v)*u; z=it(u,[0,.1,.35,.7,1],[1.440,1.456,1.464,1.440,1.385])-.030*abs(v)**4-.020*u*abs(v)**2; hw=(.80-.05*u)*W; return C(d-.05*(1-abs(v)**2)*(1-u),v*hw,z)
car.tint=W1; R=[[roof(u,v) for v in np.linspace(-1,1,15)] for u in np.linspace(0,1,11)]; car.grid('marhide',R,[[((2.17+1.14*u)/HM,1-(3.95+.82*v)/HM) for v in np.linspace(-1,1,15)] for u in np.linspace(0,1,11)],flip=True)
H_=[]
half=[(1.92,.895,.975),(1.872,.880,1.06),(1.838,.862,1.16),(1.832,.842,1.26),(1.846,.818,1.335),(1.868,.780,1.385),(1.880,.715,1.412),(1.872,.60,1.423),(1.858,.40,1.430),(1.850,.0,1.434)]
P_=half+[(d,-y,z) for d,y,z in half[-2::-1]]; Q=cat([(1.13-d,y*W,z+LZ) for d,y,z in P_],4); Q=[V(q) for q in Q]
for i,q in enumerate(Q):
    tg=(Q[min(i+1,len(Q)-1)]-Q[max(i-1,0)]).normalized(); ou=V((1,0,0)); no=tg.cross(ou).normalized(); no=no if no.dot(q-C(1.86,0,1.0))>0 else -no; H_.append([q+ou*a+no*b_ for a,b_ in((.062,.0),(.052,.026),(.0,.040),(-.060,.036),(-.072,.0),(-.060,-.030),(.0,-.034),(.045,-.026))])
car.tint=(.95,.80,.70); car.grid('marroof',H_,close_v=True,flip=True); car.tint=(.66,.64,.62); car.grid('marpan',[[h[7]+(h[7]-h[3])*.03,h[0]+V((.004,0,0)),h[0]*.5+h[1]*.5+V((.005,0,0))] for h in H_],[[AL(i*.05,j*.03) for j in range(3)] for i in range(len(H_))],flip=False)
car.tint=(.42,.33,.28)
car.tint=W1; car.grid('marhide',[[p-V((0,0,.045*(1-i/10)**.6+.004)) for p in r] for i,r in enumerate(R)],[[((2.17+1.14*u)/HM,1-(3.95+.82*v)/HM) for v in np.linspace(-1,1,15)] for u in np.linspace(0,1,11)],flip=False); car.tint=(.70,.58,.50)
for v in(-1,1): car.tube('marroof',[roof(u,v)-V((0,0,.022*(1-u)+.002)) for u in np.linspace(0,1,10)],[.034,.034,.032,.030,.027,.023,.019,.015,.011,.008],8)
car.tube('marroof',[roof(1,v)-V((0,0,.004)) for v in np.linspace(-1,1,13)],.013,6)
# ------------------------------------------------ one-piece fibreglass tub: cabin and bed
def tub(o=0):
    H=[]; n=72; DD=lambda k:None
    rims=[(0,1.0,0),(.02,.98,-.02),(.05,.95,-.12),(.085,.90,-.30),(.13,.84,-.42),(.22,.74,-.475),(.5,.40,-.485),(1,0,-.485)]
    for w,sc_,dz in rims:
        r=[]
        for a in np.linspace(0,2*pi,n,endpoint=False):
            c_,s_=math.cos(a),math.sin(a); e=5.5; x=math.copysign(abs(c_)**(2/e),c_); y=math.copysign(abs(s_)**(2/e),s_); d=3.19-1.75*x; hw=.80*W
            s2=sc_ if sc_<.7 else 1-(1-sc_)*1.0; lx=1.75; 
            if sc_>=.7: ox=w*1.1; d=3.19-(lx-ox)*x; yy=(hw-w*.75)*y
            else: d=3.19-(lx-.24)*x*sc_/.74; yy=(hw-.165)*y*sc_/.74
            z=1.0+dz+(0.04*ss(d,2.3,2.9) if dz<-.2 else 0); r.append(C(d,yy,z-o))
        H.append(r)
    return H
T_=tub(); uv=[[((p.x)*.9,(p.y+p.z)*.9) for p in r] for r in T_]; car.tint=W1; car.grid('marfib',T_,uv,close_v=True,flip=False); T2=tub(.012); car.tint=(.96,.94,.9); car.grid('marfib',T2,uv,close_v=True,flip=True)
car.tint=(.62,.52,.42); car.tube('marfib',T_[0][::2],.018,6,closed=True)
# deck strip between tub and fins, dark
for sd in(1,-1): car.tint=(.45,.42,.40); car.grid('marrust',[[C(d,sd*.79*W,1.0),C(d,sd*(sec(d)[0,0]+.01),sec(d)[0,1]-.004)] for d in np.linspace(1.6,5.0,14)],flip=sd>0)
car.tint=(1.25,1.25,1.3); car.grid('marrust',[[C(4.93,y,1.0),C(5.03,y,1.015),C(5.13,y,1.03)] for y in np.linspace(-.80,.80,7)],flip=False)
# seat cushions, levers and the console at the driver's place in the bed
car.tint=(.10,.42,.46)
for y in(-.36,.36): car.box('leather',C(4.62,y,.60),(.42,.52,.13),bev=.05)
car.tint=(.14,.14,.14); car.box('dark',C(3.92,.12,.62),(.13,.17,.18),bev=.02); car.tube('dark',[C(3.95,.12,.55),C(3.95,.12,.80)],.022,8); car.tube('dark',[C(4.0,.02,.86),C(3.96,.12,.82),C(4.0,.22,.86)],.014,7); car.tube('dark',[C(4.0,.02,.86),C(4.09,.02,.92)],.018,7); car.tube('dark',[C(4.0,.22,.86),C(4.09,.22,.92)],.018,7)
for d,y in((3.62,-.05),(3.62,.03),(3.45,-.36)): car.tube('dark',[C(d,y,.52),C(d+.02,y,.80),C(d-.04,y,1.02)],.008,6); car.lathe('dark',C(d-.04,y,1.02),(0,0,1),[(-.02,0),(-.015,.018),(.01,.022),(.03,.012),(.033,0)],10)
empty('steer',C(3.95,.12,.84),parent=None)
# ------------------------------------------------ frame below: X member, side rails, inner arches, tilt cylinders
car.tint=(.62,.55,.50)
for sd in(1,-1):
    X=cat([(1.13-d,sd*y,z+LZ,w) for d,y,z,w in((1.42,.17,.40,.062),(1.66,.165,.36,.062),(1.84,.20,.33,.062),(2.04,.215,.32,.06),(2.24,.16,.32,.06),(2.45,.065,.31,.058),(2.75,.05,.31,.05),(3.0,.075,.31,.05),(3.3,.24,.32,.045),(3.65,.36,.35,.045),(4.2,.40,.42,.045),(5.05,.45,.45,.045))],5); car.grid('marrust',[[V(q[:3])+V((0,y_*q[3],z_)) for y_,z_ in((-1,-.045),(-.6,-.062),(.6,-.062),(1,-.045),(1,.05),(-1,.05))] for q in X],close_v=True,flip=False,smooth=False)
    car.tint=(.34,.29,.27); car.box('marrust',C(2.62,sd*.90*W,.285),(1.25,.10,.09)); car.box('marrust',C(.95,sd*.83,.82),(1.1,.06,.09)); car.box('marrust',C(1.75,sd*.84*W,.45),(.55,.07,.13)); car.tint=(.62,.55,.50)
    # rear arch and the dark box above it
    car.tint=(.30,.25,.23); car.grid('marrust',[[C(d,sd*.985*W,it(d,[3.26,3.6,4.2,4.57],[.52,.63,.62,.55])),C(d,sd*.62,it(d,[3.26,3.6,4.2,4.57],[.52,.63,.62,.55]))] for d in np.linspace(3.26,4.57,9)],flip=sd<0); car.grid('marrust',[[C(d,sd*.62,.62),C(d,sd*.62,.40)] for d in np.linspace(3.26,4.57,5)],flip=sd<0)
    # front inner wings
    car.tint=(.55,.48,.44)
    for f in(0,1): car.grid('marhide',[[C(d,sd*(.90-.004*f),.78),C(d,sd*(.80-.004*f),.70),C(d,sd*(.78-.004*f),.545)] for d in np.linspace(.36,1.50,7)],[[DKU(d,z) for z in(0,.15,.3)] for d in np.linspace(.36,1.50,7)],flip=(sd>0)^(f==1))
    a,c_=C(3.36,sd*.80,.27),C(4.22,sd*.80,.52); car.tint=(.10,.28,.44); car.tube('paint',[a.lerp(c_,.34),c_],.050,12); car.tint=(.8,.8,.8); car.tube('chrome',[a,a.lerp(c_,.36)],.026,10); car.tint=(.4,.33,.3); car.lathe('marrust',a-V((0,.05,0)),(0,1,0),[(0,0),(0,.055),(.10,.055),(.10,0)],14)
car.tint=(.42,.36,.33); car.box('marrust',C(3.23,0,.33),(.12,1.62,.12)); car.box('marrust',C(4.6,0,.45),(.10,1.5,.10)); car.box('marrust',C(.36,0,.72),(.09,1.75,.10)); car.box('marrust',C(1.42,0,.70),(.07,1.55,.22)); car.box('marrust',C(5.05,0,.50),(.08,1.7,.14))
car.tint=(.20,.19,.19); car.grid('marrust',[[C(1.40,y,z) for y in np.linspace(-.80,.80,7)] for z in(.98,.85,.72,.60)],flip=True); car.grid('marrust',[[C(1.42,y,z) for y in np.linspace(-.80,.80,7)] for z in(.98,.85,.72,.60)],flip=False)
car.tint=(.85,.78,.62); car.lathe('marfib',C(1.36,.10,.70),(1,0,0),[(0,.10),(.05,.10),(.09,.07),(.10,0)],18)
# little red flags that hang under the tail
car.tint=(.7,.06,.05); car.box('red',C(5.30,.35,.40),(.01,.05,.07),bev=.002) if False else None
# ------------------------------------------------ lift arm: two box beams and the crosspiece near their foot
arm=B3(); arm.tint=(.78,.70,.62); dirv=(V((PC.x,0,PC.z))-A0); L_=dirv.length; e1=dirv.normalized(); e2=V((-e1.z,0,e1.x)); e2=e2 if e2.z>0 else -e2
AP=lambda s,h,y:A0+e1*s+e2*h+V((0,y,0))
AY=lambda s:it(s,[0,.62,.80,1.40,1.55,L_],[.572,.576,.590,.672,.688,.69])
for sd in(1,-1):
    prof=[(-.05,-.085,.115),(.03,-.11,.13),(.35,-.14,.14),(.72,-.14,.14),(.80,-.14,.14),(1.10,-.135,.135),(1.40,-.13,.13),(1.55,-.125,.125),(2.2,-.105,.105),(L_-.1,-.085,.085),(L_+.10,-.05,.05)]; y=lambda s:sd*AY(s); hw=.075
    J=[[AP(s,h0,y(s)-hw),AP(s,h0,y(s)+hw),AP(s,h1,y(s)+hw),AP(s,h1,y(s)-hw)] for s,h0,h1 in prof]; UV=[(0,.15),(.15,.43),(.43,.58),(.58,.86)]
    for k in range(4): arm.grid('marrust',[[r[k],r[(k+1)%4]] for r in J],[[(s*.7+k*.37,UV[k][0]),(s*.7+k*.37,UV[k][1])] for s,_,_ in prof],flip=False,smooth=False)
    # flanges along the edges, open front end, welds, bolts
    arm.tint=(.72,.60,.52)
    for k in range(4): arm.tube('marrust',[r[k] for r in J],.011,5)
    arm.tint=(.10,.09,.085); q=J[0]; arm.add('marrust',[p+e1*.05 for p in q],[(0,1,2,3),(3,2,1,0)],smooth=False); arm.tint=(.78,.70,.62)
    for a_,b_ in((0,1),(1,2),(2,3),(3,0)): m0,m1=q[a_],q[b_]; mc=(q[0]+q[1]+q[2]+q[3])/4; i0,i1=m0.lerp(mc,.16),m1.lerp(mc,.16); arm.add('marrust',[m0,m1,i1-e1*.0,i0-e1*.0,i1+e1*.05,i0+e1*.05],[(0,1,2,3),(3,2,1,0),(3,2,4,5),(5,4,2,3)],smooth=False)
    arm.tint=(.95,.78,.62)
    for s in(.30,.80,1.40,2.0): arm.tube('marrust',[AP(s,h,y(s)+sd*(hw+.001)) for h in(-.13,.0,.13)],.0055,5)
    arm.tint=(.50,.44,.40)
    for s in(0,L_): arm.lathe('marrust',AP(s,0,y(s)-.10),(0,1,0),[(0,0),(0,.065),(.20,.065),(.20,0)],16)
    for s in np.linspace(.42,.70,3): arm.rivet('marrust',tuple(AP(s,.05,y(s)+sd*hw)),(0,sd,0),.014)
    arm.tint=(.78,.70,.62)
    # side plates that carry the box
    g_=[V((x,0,z)) for x,z in((.42,.90),(.30,1.06),(.27,1.17),(-.05,1.17),(-.12,1.06),(-.34,1.00),(-.30,.93))]
    for o in(.52,.62): arm.add('marrust',[p+V((0,sd*o,0)) for p in g_],[tuple(range(7)) if (sd*(o-.57)>0) else tuple(range(6,-1,-1))],smooth=False)
    arm.grid('marrust',[[p+V((0,sd*o,0)) for p in g_] for o in(.52,.62)],close_v=True,flip=sd<0,smooth=False)
# the box across: slanted front with bolts, bevelled top corners, open behind with an arched plate
bx=[(.30,.90),(.36,1.06),(.27,1.185),(-.04,1.185),(-.10,1.10),(-.02,.92)]; ys=[(-.665,-.055),(-.60,0),(.60,0),(.665,-.055)]
arm.tint=(.66,.58,.52); BX=[[V((x,y*(.86 if z<1 else 1),min(z,1.185+dz))) for x,z in bx] for y,dz in ys]
arm.grid('marrust',[[BX[i][k] for k in range(5)] for i in range(4)],[[(i*.45,k*.17) for k in range(5)] for i in range(4)],flip=False,smooth=False)
for k,f in((0,False),(3,True)): arm.add('marrust',BX[k],[tuple(range(6)) if not f else tuple(range(5,-1,-1)),tuple(range(6)) if f else tuple(range(5,-1,-1))],smooth=False)
arm.tint=(.34,.30,.28); arm.grid('marrust',[[BX[i][k]+V((-.012,0,-.012)) for k in range(5)] for i in range(4)],flip=True,smooth=False)
arm.tint=(.95,.72,.55)
for y in np.linspace(-.50,.50,10): arm.rivet('marrust',(.335,y,.985),(1,0,-.35),.017)
arm.tint=(.80,.68,.60); arm.tube('marrust',[BX[i][1]+V((.003,0,0)) for i in range(4)],.007,5); arm.tube('marrust',[BX[i][2]+V((.003,0,.002)) for i in range(4)],.007,5)
# arched plate behind it
arm.tint=(.30,.27,.26); N_=17; top_=[(y,1.16) for y in np.linspace(-.50,.50,N_)]; bot=[(y,.70+.27*(1-(abs(y)/.50)**3.2)) for y in np.linspace(-.50,.50,N_)]
for x,f in((-.10,True),(-.085,False)): arm.grid('marrust',[[V((x,y,z)) for y,z in r] for r in(top_,bot)],[[(y+.5,z) for y,z in r] for r in(top_,bot)],flip=f)
# ------------------------------------------------ the machine
b=B3(); TX,TR,TG_=.97,.240,.78; SW=.40; ZT=.279; RW=random.Random(5)
def path(n): # belt outline in the side plane, counted from the front bottom going round; returns point and outward normal
    s=2*TX; a=pi*TR; per=2*s+2*a; o=[]
    for i in range(n):
        q=per*i/n
        if q<s: p=(TX-q,ZT-TR); nn=(0,-1)
        elif q<s+a: t=(q-s)/TR; p=(-TX-math.sin(t)*TR,ZT-math.cos(t)*TR); nn=(-math.sin(t),-math.cos(t))
        elif q<2*s+a: x=-TX+(q-s-a); p=(x,ZT+TR-.018*math.sin(pi*(x+TX)/s)); nn=(0,1)
        else: t=(q-2*s-a)/TR; p=(TX+math.sin(t)*TR,ZT+math.cos(t)*TR); nn=(math.sin(t),math.cos(t))
        o.append((p,nn))
    return o,per
def lug(m_,p,n,yc,w,sg,c1): # one rubber block: dark foot, dusty worn face with cut corners
    t=(n[1],-n[0]); P=[]; 
    out=lambda a,y,h:V((p[0]+t[0]*a+n[0]*h,yc+y,p[1]+t[1]*a+n[1]*h))
    base=[(-.062,-w/2),(.062,-w/2),(.062,w/2),(-.062,w/2)]; b8=[(-.062,-w/2*.6),(-.045,-w/2),(.045,-w/2),(.062,-w/2*.6),(.062,w/2*.6),(.045,w/2),(-.045,w/2),(-.062,w/2*.6)]; t8=[(a*.70,y*.90) for a,y in b8]
    L0=[out(a,y,0) for a,y in b8]; L1=[out(a,y,.036) for a,y in t8]; n0=len(m_.t.get('marlug',[])); m_.tint=(.05,.047,.042); m_.add('marlug',L0+L1,[(k,(k+1)%8,8+(k+1)%8,8+k) for k in range(8)],smooth=False); m_.t['marlug'][n0+8:n0+16]=[tuple(v*.45 for v in c1)]*8
    m_.tint=c1; m_.add('marlug',L1,[tuple(range(8))],smooth=False)
for sd in(1,-1):
    o,per=path(112); y0=sd*TG_
    ringp=lambda off,y:[V((p[0]+n[0]*off,y,p[1]+n[1]*off)) for p,n in o]
    rows=[(-.030,-SW/2),(.0,-SW/2),(.006,-SW/2+.012),(.006,-.022),(-.010,-.014),(-.010,.014),(.006,.022),(.006,SW/2-.012),(.0,SW/2),(-.030,SW/2)]; b.tint=(.060,.057,.052); b.grid('marlug',[ringp(f,y0+y) for f,y in rows],close_v=True,flip=True); b.tint=(.07,.065,.06); b.grid('marlug',[ringp(-.030,y0-SW/2),ringp(-.030,y0+SW/2)],close_v=True,flip=False)
    b.tint=(.20,.185,.16); [b.grid('marlug',[ringp(-.027,y0+q*(SW/2+.0015)),ringp(-.002,y0+q*(SW/2+.0015))],close_v=True,flip=q>0) for q in(1,-1)]
    lg=B2(); nl=34; o2,_=path(nl)
    for p,n in o2:
        for q in(-1,1): k=RW.uniform(.85,1.12); lug(lg,(p[0]+n[0]*.004,p[1]+n[1]*.004),n,y0+q*.106,.176,q,(.46*k,.41*k,.335*k))
    lg.make('trk_'+('L' if sd>0 else 'R'))
    b.tint=(.02,.02,.02) # slots where the drive teeth show
    for p,n in path(68)[0]: b.box('dark',(p[0]-n[0]*.006,y0,p[1]-n[1]*.006),(.034,.016,.010),Matrix.Rotation(math.atan2(n[0],n[1]),3,'Y'))
    # frame: a long rusty box with a cover plate, slots, bolts, rollers under it
    Y=lambda o_:y0+sd*o_
    b.tint=(.55,.45,.38); b.box('marrust',(.0,y0,.285),(1.56,.24,.24),bev=.03); b.tint=(1.0,.80,.66); b.box('marrust',(.0,Y(.137),.262),(1.60,.014,.262),bev=.004); b.tint=(.70,.56,.46); b.box('marrust',(.0,Y(.146),.388),(1.60,.012,.018)); b.box('marrust',(.0,Y(.146),.138),(1.60,.012,.018))
    b.tint=(.02,.02,.02); [b.box('dark',(x,Y(.1455),.335),(w_,.004,.038)) for x,w_ in((-.46,.085),(-.355,.05),(.52,.06))]; b.tint=(.60,.50,.42); [b.rivet('marrust',(x,Y(.144),z),(0,sd,0),.012) for x in np.linspace(-.64,.60,8) for z in(.20,.36)]
    for x in np.linspace(-.66,.66,6):
        b.tint=(.42,.36,.32); b.lathe('marrust',(x,y0-.14,.112),(0,1,0),[(0,0),(0,.040),(.02,.058),(.10,.058),(.11,.042),(.17,.042),(.18,.058),(.26,.058),(.28,.040),(.28,0)],18); b.tint=(.30,.26,.23); b.box('marrust',(x,Y(.150),.130),(.075,.022,.075),bev=.006)
    for x in(-.35,.35): b.tint=(.40,.34,.30); b.lathe('marrust',(x,y0-.07,.455),(0,1,0),[(0,0),(0,.042),(.14,.042),(.14,0)],14)
    # drive sprocket at the front, idler at the back
    st=[(0,0),(0,.205),(.04,.205),(.05,.17),(.085,.165),(.095,.125),(.135,.12),(.145,.06),(.155,.055),(.158,0)]
    for x in(TX,-TX): b.tint=(.42,.36,.32); b.lathe('marrust',(x,Y(-.02),ZT),(0,sd,0),st,30); b.lathe('marrust',(x,Y(-.02),ZT),(0,-sd,0),st,24)
    for k in range(18): a=2*pi*k/18; b.tint=(.34,.30,.27); b.box('marrust',(TX+math.cos(a)*.205,y0,ZT+math.sin(a)*.205),(.045,.05,.028),Matrix.Rotation(-a,3,'Y'))
    for k in range(9): a=2*pi*k/9; b.tint=(.62,.52,.44); b.rivet('marrust',(TX+math.cos(a)*.095,Y(.115),ZT+math.sin(a)*.095),(0,sd,0),.013)
    b.tint=(.45,.38,.33); b.box('marrust',(-.78,y0,ZT),(.36,.10,.11),bev=.01); b.box('marrust',(.78,y0,ZT),(.36,.10,.11),bev=.01)
    b.tint=(.32,.27,.24); b.box('marrust',(.0,sd*.50,.33),(.95,.32,.13),bev=.01)
# rear beam and its arms, the two worn round pads
b.tint=(1.45,1.40,1.32); b.box('mardust',(-1.62,0,.225),(.095,1.86,.150),bev=.010); b.tint=(.05,.045,.04); [b.box('dark',(-1.62,q*.9285,.225),(.066,.006,.118)) for q in(1,-1)]
for sd in(1,-1):
    b.tint=(.42,.36,.32); b.box('marrust',(-1.27,sd*.47,.255),(.66,.075,.10),bev=.008); b.tube('marrust',[V((-.62,sd*.18,.42)),V((-.95,sd*.20,.38)),V((-1.18,sd*.22,.36))],.026,8)
    b.tint=(1.35,1.32,1.26); b.lathe('mardust',(-1.24,sd*.22,.375),(-.30,0,1),[(-.02,0),(-.02,.06),(0,.13),(.012,.160),(.026,.162),(.040,.135),(.048,.05),(.049,0)],30)
# turntable and floor
b.tint=(.34,.29,.26); b.box('marrust',(-.10,0,.385),(1.5,.92,.13),bev=.01); b.lathe('marrust',(0,0,.44),(0,0,1),[(0,.42),(.05,.42),(.05,.44),(.09,.44),(.09,.40),(.10,0)],36); b.box('marrust',(.20,0,.560),(1.25,.86,.045),bev=.006); [b.rivet('marrust',(math.cos(a)*.415,math.sin(a)*.415,.53),(0,0,1),.013) for a in np.linspace(0,2*pi,20,endpoint=False)]
b.box('marrust',(-.10,0,.66),(.03,.80,.18))
# valve banks: black coils, blue bodies, silver pairs, and the hoses
hose=lambda P,r=.0105,c=(.045,.043,.042):(setattr(b,'tint',c),b.tube('rubber',cat([tuple(p) for p in P],5) if False else P,r,6))
b.tint=(.30,.27,.25); b.box('marrust',(-.50,0,.605),(.30,.84,.03))
for i in range(5):
    y=.12+.062*i; b.tint=(.05,.05,.055); b.lathe('rubber',(-.52,y,.62),(0,0,1),[(0,.0),(0,.027),(.13,.027),(.135,.018),(.17,.018),(.175,0)],12); b.tint=(.03,.10,.30) if i%2 else (.10,.09,.20); b.box('paint',(-.60,y,.71),(.055,.050,.075),bev=.006); b.tint=(.05,.05,.05); b.box('rubber',(-.60,y,.655),(.06,.052,.04)); b.tint=(.75,.75,.74); b.lathe('chrome',(-.46,y,.79),(0,0,1),[(0,.014),(.03,.014),(.032,0)],10)
for i in range(2): b.tint=(.06,.20,.42); b.box('paint',(-.61,-.02,.655+.055*i),(.06,.12,.026),bev=.005); b.tint=(.62,.64,.68); b.box('chrome',(-.61,-.02,.683+.055*i),(.055,.12,.022),bev=.004)
for i in range(6):
    y=-.12-.05*i; b.tint=(.34,.31,.27); b.box('mardust',(-.52,y,.685),(.13,.040,.14),bev=.006); b.tint=(.55,.50,.42); b.lathe('mardust',(-.585,y,.72),(-1,0,0),[(0,.017),(.035,.017),(.04,.011),(.07,.011),(.072,0)],10); b.lathe('mardust',(-.585,y,.655),(-1,0,0),[(0,.017),(.03,.017),(.032,0)],10)
R_=random.Random(3)
for i in range(16):
    y=-.40+.052*i; s_=R_.uniform(-.05,.05); h=R_.uniform(.72,.86); b.tint=(.05,.048,.046); b.tube('rubber',[V(q) for q in cat([(-.46,y,.70),(-.36,y+s_,h),(-.18,y*.8+s_,h-.02),(.02,y*.6-.08,.72),(.18,y*.5-.1,.62)],4)],.0115,6)
for i in range(9):
    y=-.32+.075*i; s_=R_.uniform(-.06,.06); b.tint=(.045,.043,.042); b.tube('rubber',[V(q) for q in cat([(-.62,y,.66),(-.72,y+s_*.5,.62),(-.78,y*.8+s_,.50),(-.72,y*.6+s_,.40),(-.55,y*.5,.36)],4)],.010,6)
for sd in(1,-1): b.tint=(.45,.42,.38); b.tube('mardust',[V((-.05,sd*.05,.60)),V((.10,sd*.05,1.10))],.030,10); b.tint=(.90,.90,.90); b.tube('chrome',[V((-.16,sd*.032-.02,.62)),V((-.02,sd*.032-.02,1.12))],.011,8)
# engine block behind the pod, radiator with cap, pipes, orange drum
b.tint=(.62,.56,.50); b.box('mardust',(.50,-.12,.735),(.40,.36,.30),bev=.02); b.tint=(.36,.32,.29); b.box('marrust',(.52,-.02,.905),(.34,.30,.05),bev=.01); [b.lathe('marrust',(.40+.12*k,-.02,.93),(0,0,1),[(0,.030),(.03,.030),(.035,.02),(.05,.0)],12) for k in range(3)]; b.tint=(.05,.05,.05); b.box('rubber',(.60,.05,.955),(.12,.17,.05),bev=.015); b.lathe('rubber',(.60,.05,.98),(0,0,1),[(0,.035),(.02,.035),(.022,0)],14)
RX,RY=.62,.375; rq=lambda *P:[V((RX+x,RY+y,z)) for x,y,z in cat([tuple(p) for p in P],5)]
b.tint=(1.0,.92,.82); b.box('mardust',(RX,RY,.745),(.17,.20,.36),bev=.012); b.tint=(.80,.74,.66); b.box('mardust',(RX,RY,.94),(.13,.16,.05),bev=.02); b.lathe('mardust',(RX,RY,.965),(0,0,1),[(0,.05),(.015,.05),(.018,.030),(.035,.030),(.038,0)],18); b.box('mardust',(RX,RY,1.005),(.012,.13,.010)); [b.box('mardust',(RX+.087,RY-.07+.02*k,.74),(.008,.006,.30)) for k in range(8)]
b.tint=(.85,.80,.72); b.tube('mardust',rq((-.16,-.20,.80),(-.08,-.18,.92),(-.06,-.14,.965),(-.04,-.07,.955)),.026,10); b.tube('mardust',rq((.03,-.17,.60),(.07,-.15,.70),(.10,-.11,.80),(.08,-.07,.84)),.020,10); b.lathe('mardust',(RX+.07,RY-.15,.78),(1,0,0),[(0,.045),(.03,.045),(.04,.02),(.042,0)],16)
b.tint=(.95,.42,.10); b.lathe('paint',(.80,-.34,.835),(0,1,0),[(0,0),(0,.060),(.01,.072),(.10,.072),(.104,.076),(.116,.076),(.12,.072),(.30,.072),(.304,.076),(.316,.076),(.32,.072),(.40,.072),(.41,.05),(.41,0)],24); b.tint=(.70,.36,.12); b.box('paint',(.72,-.10,.80),(.12,.42,.06),bev=.01)
b.tint=(.55,.46,.12); b.lathe('paint',(1.06,-.44,.80),(0,0,1),[(0,.058),(.012,.062),(.028,.062),(.032,.05),(.045,.02),(.05,0)],20); b.tint=(.10,.34,.27); b.lathe('marpnt',(1.06,-.44,.62),(0,0,1),[(0,.052),(.18,.052)],20)
# pod: narrow folded cover, green over blue, yellowed edges and middle seam; the green tank behind it
PY=.045; px=lambda x,y,z:V((x,y+PY,z)); F=[(1.06,.795),(1.36,.785),(1.79,.475),(1.88,.300)]; hw=[.200,.205,.222,.228]
def quadgrid(m,P0,P1,P2,P3,k,t,u0=0): # bilinear patch so the paint can vary a little
    b.tint=t; b.grid(m,[[(P0.lerp(P1,a)).lerp(P3.lerp(P2,a),c_) for a in np.linspace(0,1,5)] for c_ in np.linspace(0,1,5)],[[(u0+a*k,c_*k) for a in np.linspace(0,1,5)] for c_ in np.linspace(0,1,5)],flip=False,smooth=False)
grn=[(.85,.74,.50),(.030,.36,.30),(.010,.085,.36)]
for i in range(3):
    (x0,za),(x1,zb)=F[i],F[i+1]; h0,h1=hw[i],hw[i+1]
    for s in(1,-1):
        A,B_,C_,D_=px(x0,0,za+.014),px(x1,0,zb+.014),px(x1,s*h1,zb),px(x0,s*h0,za)
        if s>0: quadgrid('marpod',A,B_,C_,D_,.30,grn[i],i*.33)
        else: quadgrid('marpod',D_,C_,B_,A,.30,grn[i],i*.33+.1)
        # folded sides
        E_,F_=px(x0,s*(h0+.085),max(.34,za-.20)),px(x1,s*(h1+.050),max(.29,zb-.14)); t=(.02,.25,.21) if i<2 else (.02,.23,.19)
        if s>0: quadgrid('marpod',D_,C_,F_,E_,.25,t,.5)
        else: quadgrid('marpod',E_,F_,C_,D_,.25,t,.55)
for s in(1,0,-1): b.tint=(.40,.31,.13) if s else (.46,.37,.18); b.tube('marpod',[px(F[k][0],s*hw[k],F[k][1]+(.016 if s==0 else .002)) for k in(range(4) if s==0 else range(3))],.0055,5)
b.tint=(.045,.30,.24); b.box('marpod',(.99,.02,.66),(.16,.62,.27),bev=.006); b.tint=(.62,.52,.30); b.box('marpod',(.99,.02,.803),(.185,.65,.016),bev=.004); [b.lathe('marpod',(.99,y,.81),(0,0,1),[(0,.03),(.012,.03),(.014,0)],14) for y in(-.12,.05)]
# rusty wedge under the cover
b.tint=(.80,.62,.50); BL=[(1.02,.30),(1.25,.16),(1.66,.125),(1.90,.235),(1.905,.292),(1.05,.335)]
b.grid('marrust',[[V((x,y+PY,z)) for x,z in BL] for y in(-.27,-.09,.09,.27)],[[(y,k*.25) for k in range(6)] for y in(0,.2,.4,.6)],close_v=True,flip=True,smooth=False)
for y,f in((-.27,True),(.27,False)): b.add('marrust',[V((x,y+PY,z)) for x,z in BL],[tuple(range(6)) if f else tuple(range(5,-1,-1))],smooth=False)
b.tint=(.24,.21,.19); b.box('marrust',(1.10,.05,.45),(.30,.80,.26))
# control box with the big red button, second box, battery case
b.tint=(.050,.050,.055)
def slab(m,P,y0_,y1_): # side outline (x,z) pushed across y
    n=len(P); b.grid(m,[[V((x,y,z)) for x,z in P] for y in(y0_,y1_)],close_v=True,flip=True,smooth=False); b.add(m,[V((x,y0_,z)) for x,z in P],[tuple(range(n))],smooth=False); b.add(m,[V((x,y1_,z)) for x,z in P],[tuple(range(n-1,-1,-1))],smooth=False)
slab('marpod',[(1.30,.28),(1.50,.28),(1.50,.50),(1.70,.555),(1.70,.655),(1.30,.665)],.295,.535)
b.tint=(.085,.085,.09); b.box('marpod',(1.50,.415,.672),(.42,.262,.018),bev=.005); b.tint=(.06,.06,.065); b.box('marpod',(1.17,.50,.60),(.24,.25,.20),bev=.012); b.tint=(.075,.075,.08); b.box('marpod',(1.17,.50,.715),(.26,.27,.045),bev=.018); [b.box('marpod',(1.17,.42+.08*k,.742),(.18,.045,.012),bev=.004) for k in range(3)]; b.tint=(.045,.045,.05); b.box('marpod',(1.17,.50,.47),(.28,.28,.05),bev=.004); b.box('marpod',(1.40,.42,.35),(.30,.22,.16),bev=.006)
btn=lambda o,ax,r:(setattr(b,'tint',(.10,.10,.10)),b.lathe('rubber',o,ax,[(0,r*.8),(.008,r*.8),(.010,r*.55)],20),setattr(b,'tint',(1,1,1)),b.lathe('marred',o,ax,[(.008,r*.55),(.018,r*.62),(.020,r*.95),(.030,r),(.040,r*.93),(.045,r*.6),(.046,0)],24))
btn(V((1.70,.36,.606)),(1,0,0),.044); btn(V((1.535,.536,.60)),(0,1,0),.020); btn(V((1.44,.536,.585)),(0,1,0),.026); b.tint=(.62,.62,.60); b.lathe('chrome',(1.44,.5365,.585),(0,1,0),[(0,.034),(.006,.034),(.007,.026)],22)
b.tint=(.30,.32,.36); b.lathe('markit',(1.60,.536,.575),(0,1,0),[(0,.022),(.004,.022),(.004,0)],16); b.tint=(.6,.6,.58); [b.rivet('chrome',(x,.536,z),(0,1,0),.005) for x in(1.33,1.66) for z in(.63,.53)]
b.tint=(.03,.03,.03); b.box('rubber',(1.38,.55,.655),(.05,.025,.03),bev=.006); b.lathe('rubber',(1.36,.40,.68),(0,0,1),[(0,.020),(.02,.022),(.035,.012),(.04,0)],12)
# white box, grey case with latches, tag
b.tint=(1.05,1.05,1.02); b.box('markit',(1.93,.41,.295),(.075,.185,.215),bev=.016); b.tint=(.95,.95,.92); b.box('markit',(1.975,.41,.295),(.022,.200,.230),bev=.010); b.tint=(.50,.50,.49); b.box('markit',(1.93,.41,.400),(.05,.05,.012),bev=.004)
b.tint=(.19,.175,.165); b.box('marpod',(1.80,-.285,.325),(.20,.115,.31),bev=.018); b.tint=(.13,.12,.115); b.box('marpod',(1.80,-.285,.325),(.215,.018,.325),bev=.006); [b.box('marpod',(1.905,-.285,z),(.022,.06,.035),bev=.005) for z in(.23,.41)]; b.tint=(.60,.05,.28); b.tube('red',[V((1.86,-.29,.165)),V((1.86,-.29,.12))],.002,4); b.box('red',(1.86,-.29,.105),(.018,.014,.03),bev=.005)
# two black rubber hoops
for x,y in((1.70,-.30),(1.40,-.33)): b.tint=(.035,.035,.036); b.tube('rubber',[V((x+a,y,z-.045)) for a,z in((.075,.38),(.075,.60),(.072,.78),(.058,.825),(.030,.855),(.0,.866),(-.030,.855),(-.058,.825),(-.072,.78),(-.075,.60),(-.075,.45))],.0235,10); b.tint=(.06,.06,.06); b.lathe('rubber',(x+.075,y,.64),(0,0,1),[(0,.024),(0,.029),(.035,.029),(.035,.024)],14)
# coils of cable, loose wires
for k in range(8): b.tint=[(.05,.05,.05),(.42,.40,.38),(.07,.07,.07),(.30,.29,.28)][k%4]; b.torus('rubber',(1.24+.008*k,.63+.006*(k%3),.335+.004*(k%2)),(.25,1,.05),.078-.0045*k,.0065,26,5)
for k in range(11): b.tint=[(.05,.05,.05),(.50,.05,.05),(.55,.53,.50),(.42,.10,.12)][k%4]; y=.545+.006*(k%5); z0_=R_.uniform(.36,.44); b.tube('rubber',[V(q) for q in cat([(1.42,.50,.45),(1.42-.02*k,y+.03,z0_),(1.36-.012*k,y+.05,z0_-.12+R_.uniform(-.03,.03)),(1.24,y+.02,.30)],4)],.0048,5)
for k in range(5): b.tint=[(.55,.53,.50),(.45,.05,.05)][k%2]; b.tube('rubber',[V(q) for q in cat([(1.72,.33+.01*k,.55),(1.78,.34+.012*k,.50-.012*k),(1.80,.35+.01*k,.43),(1.90,.41,.40)],4)],.004,5)
b.tint=(.05,.05,.05); b.tube('dark',[V((1.28,.20,.70)),V((1.28,.20,.93)),V((1.20,.10,1.00)),V((1.10,.02,1.02))],.010,7)
for sd in(1,-1): b.tint=(.60,.50,.43); b.box('marrust',(A0.x,sd*.462,.62),(.24,.04,.24),bev=.012); b.box('marrust',(A0.x,sd*.38,.545),(.30,.30,.05),bev=.008); b.rivet('marrust',(A0.x,sd*.646,.72),(0,sd,0),.034)
empty('lift_car',tuple(PC)); empty('lift_arm',tuple(A0)); O=bpy.data.objects
car.make('car',parent=O['lift_car'],origin=tuple(PC)); arm.make('arm',parent=O['lift_arm'],origin=tuple(A0)); b.make('body')
for n in('head_L','head_R','steer'): e=O[n]; e.parent=O['lift_car']; e.location=e.location-V(PC)
for n,x,y in(('FL',TX,TG_),('FR',TX,-TG_),('RL',-TX,TG_),('RR',-TX,-TG_)): empty('wheel_'+n,(x,y,.28))
t={}
for o in sc.objects:
    if o.type=='MESH': o.data.calc_loop_triangles(); k=o.data.materials[0].name; t[k]=t.get(k,0)+len(o.data.loop_triangles)
print('TRIS',sum(t.values()),t); bpy.ops.wm.save_as_mainfile(filepath='out/maria_raw.blend')
