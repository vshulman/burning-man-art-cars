# Moth (Vitalii Kusaiko, 2024 to 2026): a stainless steel figure with three arms, wire fur, rod wings and a mesh train.
# Sizes: seven photo cameras solved together (solve.py), the wings traced rod by rod (wing.py). Faces -y, its right hand at -x
from nwlib import *
import json
random.seed(11);b=K();TAU=2*pi;Z=V((0,0,1));W_=json.load(open('wing.json'))
for k_,c_ in dict(plate=(.598,.582,.555),rod=(1,1,1),bead=(1,1,1),fili=(.52,.508,.484),eye=(1,1,1),bulb=(1,1,1),inn=(1,1,1),base=(.598,.582,.555)).items():MEAN[k_]=c_;mm(k_,(1,1,1),.3,.9)
ST=(.60,.585,.555);DK=(.36,.345,.32);RD=(.29,.28,.262);BD=(.25,.24,.22);FU=(.36,.35,.33)
S_=lambda e0,e1,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-e0)/(e1-e0))))
def crv(P,n):  # n+1 points at even steps on a smooth curve through P, any number of values
    k=pick(8,4,2);q=np.array(cat(P,k));m=min(3,q.shape[1]);L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q[:,:m],axis=0),axis=1))]);return np.stack([np.interp(np.linspace(0,L[-1],n+1),L,q[:,i]) for i in range(q.shape[1])],1)
C0=[0]
def cnt(k):
    t=sum(sum(len(f)-2 for f in v[1]) for v in b.p.values());print('  PART before',k,t-C0[0]);C0[0]=t
def orient(v,F,R,nc,close,cen,flip):  # front sides out
    if close or cen is not None:
        if isinstance(cen,Limb):ax=[V(p[:3]) for p in cen.q[::6]]
        rc=[sum((V(p) for p in r),V((0,0,0)))/len(r) for r in R] if close and cen is None else None;s=0
        for f in F[::max(1,len(F)//60)]:
            a,b_,c,d=[v[i] for i in f];m=(a+b_+c+d)/4;n=(c-a).cross(d-b_)
            if rc:i=f[0]//nc;o=(rc[i]+rc[min(i+1,len(rc)-1)])/2
            elif isinstance(cen,Limb):o=min(ax,key=lambda p:(p-m).length_squared)
            else:o=V(cen)
            s+=n.dot((m-o).normalized())
        if s<0:F=[f[::-1] for f in F]
    return [f[::-1] for f in F] if flip else F
def sheet(m,R,c,uv=None,close=False,flip=False,two=False,uvs=1,cen=None):  # cen: a point (or a limb) the sheet turns its back to
     # rows of points
    nr,nc=len(R),len(R[0]);v=[V(p) for r in R for p in r];L=[0];H=[0];mi,mj=nr//2,nc//2
    for j in range(1,nc+1):L.append(L[-1]+(V(R[mi][j%nc])-V(R[mi][j-1])).length)
    for i in range(1,nr):H.append(H[-1]+(V(R[i][mj])-V(R[i-1][mj])).length)
    ou,ov=rr(0,3),rr(0,3);b.tint=c
    if close:  # a doubled seam, so that the picture on it does not run backwards
        v=[V(r[j%nc]) for r in R for j in range(nc+1)];nc+=1
    F=[(i*nc+j,i*nc+j+1,(i+1)*nc+j+1,(i+1)*nc+j) for i in range(nr-1) for j in range(nc-1)];F=orient(v,F,R,nc,close,cen,flip);U=[(L[j]*uvs+ou,H[i]*uvs+ov) for i in range(nr) for j in range(nc)]
    def back(k):
        N=[V((0,0,0)) for _ in v]
        for f in F:
            n_=(v[f[2]]-v[f[0]]).cross(v[f[3]]-v[f[1]])
            for i in f:N[i]+=n_
        return [p+n.normalized()*k for p,n in zip(v,N)]
    b.add(m,back(.002) if m=='inn' else v,F,U,True)
    if two:b.add(m,back(-.0015),[f[::-1] for f in F],U,True)
def rods(m,Q,r,c,n=3):  # thin wire, no ends
    if len(Q)<2:return
    b.tint=c;B.tube(b,m,[V(p) for p in Q],r,n,cap=False)
from mathutils import noise as NZ
def dent(p,k=1.):return ((NZ.noise(p*6.3)*.0075+NZ.noise(p*15+V((7,1,3)))*.0034)*k) if not FARL else 0.
def ridge(m,R,c,cut,cen=None,close=False,m2=None):  # rows from the body out to the lip (row cut) and back under it, with a sharp edge there
    sheet(m,R[:cut+1],c,cen=cen,close=close)if cen is not None or not close else sheet(m,R[:cut+1],c,close=True,cen=cen)
    if FARL:return
    sheet(m2 or m,R[cut:],c,cen=cen,close=close,flip=False)
class Limb:  # a body part along a curved line: rows x,y,z,ra,rb; ref: which way angle 0 looks; shape: extra radius at (t,a)
    def __init__(s,rows,ref,shape=None,pw=2,dn=0):
        s.dn=dn
        s.q=np.array(cat(rows,12),float);d=np.linalg.norm(np.diff(s.q[:,:3],axis=0),axis=1);s.l=np.concatenate([[0],np.cumsum(d)]);s.L=s.l[-1];s.ref=V(ref).normalized();s.shape=shape;s.pw=pw
    def at(s,t):x=min(max(t,0),1)*s.L;return np.array([np.interp(x,s.l,s.q[:,i]) for i in range(s.q.shape[1])])
    def fr(s,t):
        q=s.at(t);d=V(s.at(min(1,t+.02))[:3]-s.at(max(0,t-.02))[:3]).normalized();u=(s.ref-d*s.ref.dot(d)).normalized();return V(q[:3]),d,u,d.cross(u),q
    def p(s,t,a,o=0):
        c,d,u,w,q=s.fr(t);ca,sa=math.cos(a),math.sin(a);k=1+(s.shape(t,a) if s.shape else 0)
        if s.pw!=2:e=2/s.pw;ca,sa=math.copysign(abs(ca)**e,ca),math.copysign(abs(sa)**e,sa)
        x=u*ca*q[3]*k+w*sa*q[4]*k;n=(u*ca/q[3]+w*sa/q[4]).normalized();return c+x+n*(o+(dent(c+x,s.dn) if s.dn else 0))
    def n(s,t,a):
        e=.01;x=s.p(t,a+e)-s.p(t,a-e);y=s.p(min(1,t+e),a)-s.p(max(0,t-e),a);n=x.cross(y).normalized();return n if n.dot(s.p(t,a)-s.fr(t)[0])>0 else -n
    def skin(s,m,c,t0=0,t1=1,nt=20,na=24,o=0,a0=0,a1=TAU,flip=False,dn=0):
        nt=max(2,round(nt*pick(1,.5,.25)));na=max(5,round(na*pick(1,.5,.3)));full=abs(a1-a0-TAU)<1e-6;of0=o if callable(o) else (lambda t,a:o);of=(lambda t,a:of0(t,a)+dent(s.p(t,a),dn)) if dn else of0
        R=[[s.p(t,a,of(t,a)) for a in [a0+(a1-a0)*j/na for j in range(na if full else na+1)]] for t in [t0+(t1-t0)*i/nt for i in range(nt+1)]];sheet(m,R,c,close=full,flip=flip,cen=s)
    def line(s,pts,o=0,n=12):  # curve through (t,a) pairs lying on the skin
        return [s.p(q[0],q[1],o) for q in crv(pts,max(2,n))]
def tube_on(L,pts,r,c=BD,m='bead',n=12,o=None,k=3):
    if FARL:return
    rods(m,L.line(pts,r*.35 if o is None else o,max(2,n if HQ else n//3)),r,c,k)
def horn(p,d,up,l,w,th,bend=.5,c=ST,n=8,m='plate',bead=True):  # curved blade-like spike. up: which way it bends; w: width at the root across, th: thickness
    p,d=V(p),V(d).normalized();up=V(up);up=(up-d*up.dot(d)).normalized();sd=d.cross(up);k=pick(n,4,2);e=pick(8,5,3);R=[]
    for i in range(k+1):
        t=i/k;q=p+d*l*(t-.12*bend*t*t)+up*l*bend*t*t*.62;dd=(d+up*bend*1.2*t).normalized();uu=sd.cross(dd).normalized();h=(1-t)**.85+.03
        R.append([q+uu*w/2*h*math.cos(TAU*j/e)+sd*th/2*h*math.sin(TAU*j/e) for j in range(e)])
    sheet(m,R,c,close=True)
    if HQ and bead:
        for j in(0,e//2):rods('bead',[r[j] for r in R],.0045,BD)
def scroll(f,x,y,s,a,turn=1,c=BD,r=.0042,tail=1.3,ball=True):  # one rolled-up wire with a knob. f(x,y,lift) lays it on a surface; metres
    if not HQ:return
    P=[];N=14
    for i in range(N+1):
        t=i/N;q=s*(.16+.84*t**1.15);g=a+turn*(1-t)*TAU*1.15;P.append(f(x+q*math.cos(g),y+q*math.sin(g),r*.4))
    if tail:
        g=a+turn*pi/2
        for i in(1,2,3,4):t=i/4;P.append(f(x+s*math.cos(a)+math.cos(g)*s*tail*t+math.cos(a)*s*.35*t*t,y+s*math.sin(a)+math.sin(g)*s*tail*t+math.sin(a)*s*.35*t*t,r*.4))
    rods('bead',P,r,c)
    if ball:b.tint=c;b.grid('bead',[[V(P[0])+V((math.sin(pi*i/3)*math.cos(TAU*j/5),math.sin(pi*i/3)*math.sin(TAU*j/5),math.cos(pi*i/3)))*r*1.9 for j in range(5)] for i in range(4)],[[(j*.1,i*.1) for j in range(5)] for i in range(4)],close_v=True)
def patch(L,t0,a0):  # a flat drawing board on a limb: x around, y along, in metres
    q=L.at(t0);r=(q[3]+q[4])/2;return lambda x,y,o:L.p(min(1,max(0,t0+y/L.L)),a0+x/r,o)
def filig(L,t,a,w,h,n=None,s=.022,seed=0,rim=True,o=.0035,dn=1.):
    if FARL:return
    f=patch(L,t,a);nx,ny=max(2,int(w/pick(.022,.05,1))),max(2,int(h/pick(.022,.05,1)));R=[[f((i/nx-.5)*w,(j/ny-.5)*h,o) for i in range(nx+1)] for j in range(ny+1)]
    sheet('fili',R,ST,cen=L)
    if HQ and rim:rods('bead',R[0]+[r[-1] for r in R[1:]]+R[-1][::-1][1:]+[r[0] for r in R[::-1][1:]],.0036,BD)
def weld(Q,r=.005,c=BD):
    if HQ:rods('bead',[V(p)+V((rr(-1,1),rr(-1,1),rr(-1,1)))*r*.25 for p in Q],[r*rr(.75,1.25) for _ in Q],c,4)
def band(L,t,h,o=.0035):
    if not FARL:L.skin('fili',ST,t-h/2/L.L,t+h/2/L.L,pick(max(3,int(h/.022)),4,1),pick(26,20,6),o=o)
def collar(L,t,h=.016,tilt=0,a0=0,lean=.35,c=ST,na=34,seed=None):
    na=pick(na,14,7);R=[[],[],[],[]];k=rr(0,9)
    for j in range(na):
        a=TAU*j/na;tt=min(1,max(0,t+tilt*math.cos(a-a0)));p=L.p(tt,a,.001);n=L.n(tt,a);d=L.fr(tt)[1];q=h*(.72+.55*max(0,math.sin(a*2+k))**3+.45*max(0,math.sin(a*3.0+k*2.3))**4)*1.5
        R[0].append(p-d*.022+n*.001);R[1].append(p-d*.006+n*q*.35);R[2].append(p+n*q+d*q*lean);R[3].append(p+d*.008-n*.002)
    ridge('plate',R,c,2,close=True)
def strand(P,N,r,c):  # one piece of fur wire lying on the body: a ridge with two sides
    k=len(P);v=[];f=[];b.tint=c
    for i,(p,n) in enumerate(zip(P,N)):
        d=(P[min(i+1,k-1)]-P[max(i-1,0)]).normalized();w=d.cross(n).normalized();q=r*(1 if i<k-1 else .55);v+=[p-w*q*1.1-n*q*1.7,p+n*q,p+w*q*1.1-n*q*1.7]
    for i in range(k-1):
        for j in(0,1):f.append((i*3+j,i*3+j+1,i*3+j+4,i*3+j+3))
    b.add('rod',v,f,[(.0,i*.02) for i in range(k) for _ in range(3)],True)
# ================= trunk: hips, waist, chest and the hooded head, one smooth body
TR=Limb([(0,-.02,1.86,.325,.235),(0,-.035,2.02,.305,.240),(0,-.08,2.15,.245,.205),(0,-.125,2.27,.186,.172),(0,-.16,2.38,.178,.176),(0,-.18,2.48,.203,.196),(0,-.195,2.58,.262,.235),(0,-.205,2.70,.335,.262),(0,-.20,2.84,.372,.276),(0,-.175,2.96,.368,.270),(0,-.14,3.06,.325,.266),(0,-.125,3.16,.268,.262),(0,-.12,3.26,.218,.244),(0,-.12,3.36,.170,.206),(0,-.125,3.44,.112,.145),(0,-.13,3.495,.034,.045)],(1,0,0),pw=2.25,dn=1.5)
def tz(z):  # where along the trunk a height is
    lo,hi=0,1
    for _ in range(24):
        m=(lo+hi)/2
        if TR.at(m)[2]<z:lo=m
        else:hi=m
    return lo
FR=-pi/2  # angle that looks forward... the second axis is d x u: up x right = +y, so forward is minus a quarter turn
TR.skin('plate',ST,tz(2.10),tz(3.0),44,52)
TR.skin('rod',(.10,.095,.09) if HQ else (.26,.25,.235),tz(2.97),1,18,36,o=.004)
FV=lambda x:2.665+.265*(abs(x)/.36)**.9  # lower edge of the fur: a V from the shoulders to the breastbone
if not FARL:
    n=pick(40,18,0);sheet('rod',[[TR.p(tz(FV(.372*(2*j/n-1))+.006+(3.04-FV(.372*(2*j/n-1)))*q),FR+math.asin((2*j/n-1)*.999),.008+.010*min(1,q*5)) for j in range(n+1)] for q in(0,.1,.3,.6,1)],(.10,.095,.09) if HQ else (.26,.25,.235),cen=TR)
tp=lambda x,z,o=0:(lambda t:TR.p(t,FR+math.asin(max(-1,min(1,x/TR.at(t)[3]*.93))),o))(tz(z))  # a point on the front, by x and height
ta=lambda x,z:(tz(z),FR+math.asin(max(-1,min(1,x/TR.at(tz(z))[3]*.93))))
tb=lambda x,z:(tz(z),-FR-math.asin(max(-1,min(1,x/TR.at(tz(z))[3]*.93))))
def front(P,n,o=0):q=crv([(x,0,z) for x,z in P],n);return [tp(x,z,o) for x,_,z in q]
# dents and seams of the breast plates
if HQ:
    for P in([(-.36,2.72),(-.22,2.60),(-.10,2.66)],[(.34,2.86),(.22,2.78),(.14,2.72)],[(.30,2.66),(.24,2.76),(.33,2.84)],[(-.33,2.90),(-.24,2.80),(-.13,2.70)],[(.10,2.47),(.20,2.60),(.27,2.70)]):weld(front(P,16,.0005),.0022,(.34,.32,.29))
# under the breast: a pointed yoke, its rim rises to the sides; then the corset rim and the belt, each a V
def vrim(zs,zm,w=.055,out=.03,lim=1.45,c=ST,n=40,pow=1.1,tip=.0,fil=0):  # plate edge that dips to a point in front; tip: how far it sticks out at the sides
    n=pick(n,18,8);R=[[],[],[],[]]
    for j in range(n+1):
        a=-pi/2+lim*(2*j/n-1);u=abs(a+pi/2)/(pi/2);z=zm+(zs-zm)*min(1.15,u)**pow;e=math.exp(-((u-.97)/.13)**2)*tip;q=out*(.75+.25*math.sin(a*7)*.3)+.010*math.exp(-(u/.10)**2)
        for i,(dz,o) in enumerate(((w,.002),(w*.45,q*.38+e*.35),(-.004+e*.35,q+e),(-.012,.001))):R[i].append(TR.p(tz(z+dz),a,o))
    ridge('plate',R,c,2,cen=TR);HQ and rods('bead',R[2],.0032,BD)
    if fil:
        k=pick(30,14,2);Q=[[TR.p(tz((zm+(zs-zm)*abs(2*j/k-1)**pow)+w+.004+fil*q*(1-.25*abs(2*j/k-1))),FR+1.36*(2*j/k-1),.0045) for j in range(k+1)] for q in(0,.5,1)];sheet('fili',Q,ST,cen=TR);HQ and rods('bead',Q[2],.0042,BD)
vrim(2.60,2.425,out=.022,w=.03,fil=0)
if not FARL:
    k=pick(34,14,2);Q=[[TR.p(tz((2.425+.175*abs(2*j/k-1)**1.1)-.012-q*(.075+.030*(1-abs(2*j/k-1)))),FR+1.40*(2*j/k-1),.0035) for j in range(k+1)] for q in(0,.35,.7,1)];sheet('fili',Q,ST,cen=TR)
vrim(2.445,2.290,out=.036,w=.045,lim=2.3,tip=.030);vrim(2.235,2.070,out=.030,w=.055,lim=2.4,tip=.018)
for s in(-1,1):  # two more belt plates at each hip, tapering towards the front point, their ends stick out
    for z0,z1,o,e_ in((2.300,2.205,.030,.040),(2.262,2.165,.044,.034),(2.195,2.110,.050,.022)):
        k=pick(22,10,4);R=[[],[],[],[]]
        for i in range(k+1):
            t=i/k;u=.16+1.05*t;a=-pi/2+s*u*pi/2;z=z1-.045+(z0-z1+.045)*min(1,t*1.15)**.9;g=S_(0,.3,t);e=e_*math.exp(-((u-.98)/.13)**2)
            for q,(dz,oo) in enumerate(((.040,.003),(.018,(o*.40+e*.4)*g+.003),(-.006+e*.35,(o+e)*g+.004),(-.016,.001))):R[q].append(TR.p(tz(z+dz*(.3+.7*g)),a,oo))
        ridge('plate',R,ST,2,cen=TR);HQ and rods('bead',R[2],.0032,BD)
# the oval of scrolls below the fur
if HQ:
    OV=[(.085*math.sin(TAU*i/28)*(1-.15*math.cos(TAU*i/28)),2.600+.105*math.cos(TAU*i/28)) for i in range(29)];rods('bead',[tp(x,z,.004) for x,z in OV],.005,BD);rods('bead',[tp(x*.90,2.600+(z-2.600)*.90,.006) for x,z in OV],.003,BD)
    fo=lambda x,y,o:tp(x,2.595+y,o)
    sheet('fili',[[tp(x*q,2.600+(z-2.600)*q,.005) for x,z in OV[:-1]] for q in(.04,.5,1)],ST,close=False,cen=V((0,0,2.6)),uvs=.9)
cnt('== fur of wire')
# ================= fur of wire
def fur_row(P,A,l,r=.0036,lift=.016,cs=FU,jit=.25):  # P: (t,a) feet; A: direction (da,dt) in metres around/along
    for (t,a),(x,y) in zip(P,A):
        q=TR.at(t);R_=max(.05,(q[3]+q[4])/2);k=pick(2,2,1);l_=l*rr(.8,1.2);x+=rr(-jit,jit)*.3;PP=[];NN=[]
        for i in range(k+1):
            u=i/k;bend=.25*u*u;tt=min(.999,max(0,t+(y*u)*l_/TR.L));aa=a+(x*u+bend*x)*l_/R_;PP.append(TR.p(tt,aa,.002+lift*math.sin(u*2.0)*.9+rr(0,.002)));NN.append(TR.n(tt,aa))
        strand(PP,NN,r,vary(cs,.22))
dens=pick(1,.22,.07)
EYE=[(V((-.108,-.335,3.245)),V((-.42,-.90,.04)).normalized()),(V((.158,-.272,3.245)),V((.84,-.53,.04)).normalized())]
def inside_eye(p,k=1.0):return any((V(p)-c).length<.083*math.sqrt(k) for c,_ in EYE)
def tq(p):t=tz(p[2]);q=TR.at(t);return t,math.atan2((p[1]-q[1])/q[4],(p[0]-q[0])/q[3])
if not FARL:
    wr=.0031 if HQ else .0085
    # the bib: tiers of strands that run down and towards the middle
    tiers=pick(13,9,1);hs=.455/tiers
    for i in range(tiers):
        h=.030+i*hs;n=int(200*dens*(1-.25*(i>tiers*.7)))
        for j in range(n):
            x=(2*(j+rr(.1,.9))/n-1)*.372;z=FV(x)*(1-i/tiers*.35)+2.665*(i/tiers*.35)+h+rr(-.006,.006)
            if z>3.17 or inside_eye(TR.p(*ta(x,z)),1.35):continue
            fur_row([ta(x,z)],[(-min(.20+.75*math.exp(-abs(x)/.09),abs(x)/.050)*(1 if x>0 else -1),-1)],.070 if HQ else .075,wr,lift=.020,jit=.12)
    # shoulders and back: straight down in tiers, ending at the shoulder blades
    for i in range(pick(12,8,1)):
        z=3.34-i*pick(.041,.06,1);t=tz(z);n=int(130*dens*TR.at(t)[3]/.33)
        for j in range(n):
            a=rr(.02,pi-.02);fur_row([(t,a)],[(rr(-.15,.15),-1)],.066,wr*1.05,lift=.018)
    # the head: strands stream away from the brow over the crown, and ring the eyes
    for i in range(int(900*dens)):
        a=rr(0,TAU) if i%3 else rr(-2.5,-.6);z=3.12+.35*rr(0,1)**.8;t=tz(z);p=TR.p(t,a)
        if inside_eye(p,1.25):continue
        f=-math.sin(a);x=math.cos(a)
        if f>.3:d=(.75*math.copysign(1,x),.55 if z>3.27 else -.5)
        else:d=(.35*math.copysign(1,x) if f>-.2 else 0,-1)
        fur_row([(t,a)],[d],.060,wr*.95,lift=.014)
    for i in range(int(210*dens)):x=.018+rr(-.05,.05);z=rr(3.17,3.47);fur_row([ta(x,z)],[((x-.018)*9,-1)],.055,wr*.95,lift=.016,jit=.1)
    for c,e in EYE:
        u=e.cross(Z).normalized();w=u.cross(e)
        for i in range(int(70*dens)):  # lashes around each eye
            g=TAU*i/max(1,int(70*dens));p=c+u*.070*math.cos(g)+w*.088*math.sin(g);q=p+(u*math.cos(g)+w*math.sin(g))*.02;(t,a),(t2,a2)=tq(p),tq(q);d=V(((a2-a)*.24,(t2-t)*TR.L)).normalized();fur_row([(t,a)],[(d.x*.8+.2,d.y*.85-.2)],.045,wr*.9,lift=.010)
    for s in(-1,1):
        for i in range(int(50*dens)):  # brow ridge down to the beak
            u=i/max(1,int(50*dens));x=.018+s*(.004+.034*abs(u-.35));z=3.42-.27*u;fur_row([ta(x,z)],[(s*.5,-.75)],.05,wr*.95,lift=.014)
cnt(' beak and eyes')
# beak and eyes
horn((.018,-.398,3.185),(.05,-.30,-1),(0,-1,0),.105,.050,.042,-.2,DK)
for c,e in EYE:
    u=e.cross(Z).normalized();w=u.cross(e);n=pick(16,10,6);R=[]
    for i in range(n//2+1):
        g=pi/2*i/(n//2);R.append([c+e*.058*math.cos(g)+(u*math.cos(TAU*j/n)*.068+w*math.sin(TAU*j/n)*.086)*math.sin(g) for j in range(n)])
    sheet('eye',R,(.62,.62,.61),close=True);HQ and rods('bead',R[-1]+R[-1][:1],.006,DK,4)
cnt('===== antennae')
# ================= antennae: a midrib and two rows of swept wires
def antenna(s,tip):
    a=V((s*.095,-.215,3.44));tip=V(tip);d=tip-a;n=V((.25 if s<0 else .32,-1,.16));n=(n-d.normalized()*n.dot(d.normalized())).normalized();w=d.cross(n).normalized();L=d.length;bk=V((0,1,0))
    mid=lambda t:a+d*t+bk*.10*(t*t-t)+w*(-s*.02)*math.sin(pi*t);k=pick(14,6,3);rods('rod',[mid(i/k) for i in range(k+1)],[.0085*(1-.6*i/k) for i in range(k+1)] if HQ else .012,RD,5 if HQ else 3)
    N=pick(58,26,0)
    for q in(-1,1):
        for i in range(N):
            t=.03+.94*i/(N-1);hw=.205*(math.sin(pi*min(1,t**.72))**.80)*(1 if q*s>0 else .94)+.004;k=pick(4,2,1);P=[]
            for j in range(k+1):
                u=j/k;P.append(mid(min(1,t))+w*q*hw*u+d.normalized()*(hw*(.52*u-.50*u*u+.30*u**3))+bk*(.05*u*u))
            rods('rod',P,.0031 if HQ else .0065,RD)
    if FARL:
        P=[mid(i/5) for i in range(6)];hw=[.205*(math.sin(pi*min(1,(i/5)**.72))**.8)*.5 for i in range(6)];sheet('flat',[[p-w*h for p,h in zip(P,hw)],[p+w*h for p,h in zip(P,hw)]],(.10,.10,.10),two=True)
antenna(1,(.49,.06,4.33));antenna(-1,(-.49,-.10,4.36))
cnt('========= arms')
# ================= arms
def arm(rows,ref,cols,c=ST,nt=46,na=22,steps=True):  # cols: collars (t, lip)
    L=Limb(rows,ref,dn=.8);cs=sorted(q[0] for q in cols)
    def o(t,a):  # every piece flares a little towards the next collar
        i=max([j for j,x in enumerate([0]+cs) if x<=t]);lo=([0]+cs)[i];hi=(cs+[1.0])[i];return -.006+.012*((t-lo)/max(.01,hi-lo))
    L.skin('plate',c,0,1,nt,na,o=o)
    for q in cols:collar(L,*q)
    return L
UP=V((0,0,1))
# raised right arm
RA=arm([(-.33,-.24,2.985,0.157,0.157),(-.43,-.37,3.10,0.148,0.148),(-.55,-.55,3.28,0.123,0.123),(-.66,-.73,3.46,0.105,0.105),(-.755,-.88,3.61,0.099,0.099),(-.83,-1.00,3.74,0.078,0.078),(-.872,-1.075,3.83,0.060,0.060),(-.89,-1.12,3.885,0.050,0.050)],(0,-.72,.70),[(t,h,.016,pi) for t,h in((.22,.018),(.31,.018),(.40,.014),(.48,.014),(.565,.014),(.645,.018),(.74,.016),(.83,.014),(.90,.014),(.955,.010))],nt=50)
for t,l,w in((.245,.215,.115),(.335,.125,.075),(.415,.06,.05),(.495,.06,.05),(.58,.115,.07),(.655,.155,.085),(.75,.055,.05),(.825,.13,.07)):  # thorns below it, pointing down and forward
    p,d,u,w_,q=RA.fr(t);g=(-UP*1.0-d*.15+V((-.25,-.45,0))*.6).normalized();g=(g-d*g.dot(d)*.7).normalized();horn(p+g*(q[3]*.62),g,-d,l+q[3]*.4,w,w*.55,-.35)
    g2=(u*.9+d*.5).normalized();horn(p+u*q[3]*.9,g2,d,.048,.030,.02,.2)
p,d,u,w_,q=RA.fr(.90)
for s in(-.28,.28):g=(V((-.55,-.85,.02))+w_*s).normalized();horn(p+g*.03,g,UP,.145,.036,.028,.12)
for t,h in((.265,.085),(.355,.07),(.445,.06),(.605,.07),(.695,.075)):
    band(RA,t,h)
# flare that wraps the root of the raised arm, and the dome of its shoulder piece behind
FL=Limb([(-.30,-.20,2.95,.155,.165),(-.37,-.29,3.04,.165,.175),(-.405,-.335,3.085,.166,.172),(-.425,-.36,3.108,.186,.192)],(0,-.72,.70),shape=lambda t,a:.42*t*t*max(0,math.cos(a-.45))**3)
FL.skin('plate',ST,0,1,8,30);FL.skin('inn',(.16,.15,.14),.1,1,6,30,o=-.004,flip=True);HQ and rods('bead',FL.line([(1,TAU*i/28) for i in range(29)],0,56),.006,BD,4)
c=V((-.50,-.10,2.93));ax=V((-.62,.42,-.45)).normalized();u=ax.orthogonal().normalized();w=ax.cross(u);R=[[c+ax*(.12*math.cos(g)-.06)+(u*math.cos(TAU*j/pick(26,12,6))+w*math.sin(TAU*j/pick(26,12,6)))*.215*math.sin(g) for j in range(pick(26,12,6))] for g in [.02+1.5*i/pick(8,4,2) for i in range(pick(9,5,3))]]
sheet('plate',R,ST,close=True);sheet('inn',R,(.10,.095,.09),close=True,flip=True);HQ and rods('bead',R[-1]+R[-1][:1],.006,BD,4)
# lower right arm: ribbed upper part, then the forearm that carries the book
LU=Limb([(-.40,-.16,2.90,.100,.110),(-.49,-.27,2.78,.105,.120),(-.55,-.40,2.60,.090,.100),(-.58,-.50,2.47,.074,.080),(-.60,-.545,2.415,.060,.064)],(-.6,-.4,.5),shape=lambda t,a:.07*abs(math.cos(a*2.5))-.05,dn=.7)
LU.skin('plate',ST,0,1,18,40);collar(LU,.93,.014)
if HQ:
    for j in range(5):
        a=TAU*(j+.5)/5+pi/5*0
        for i in range(6):t=.12+.15*i;weld(LU.line([(t,a-.32),(t,a+.32)],.001,5),.003,(.25,.24,.22))
LF=arm([(-.575,-.50,2.44,0.071,0.076),(-.66,-.62,2.375,0.081,0.083),(-.74,-.74,2.335,0.076,0.074),(-.83,-.86,2.31,0.069,0.064),(-.90,-.955,2.30,0.060,0.048),(-.945,-1.015,2.305,0.041,0.032)],(0,0,1),[(.20,.010),(.36,.014),(.52,.014),(.80,.010)],nt=30,na=18)
for t,l,w in((.27,.27,.145),(.47,.125,.095),(.60,.115,.09),(.84,.065,.06)):p,d,u,w_,q=LF.fr(t);horn(p-UP*q[3]*.45,(-UP*1.0-d*.28),d,l,w,w*.45,.30)
for t,h in((.28,.055),(.44,.055),(.66,.06)):
    band(LF,t,h)
# left arm, hanging, with the long curved blades
LA=arm([(.455,.05,2.90,.098,.098),(.53,.095,2.76,.092,.092),(.61,.125,2.60,.084,.084),(.675,.14,2.45,.082,.082),(.735,.13,2.31,.080,.080),(.785,.10,2.18,.076,.076),(.825,.072,2.05,.070,.070),(.85,.05,1.935,.060,.060),(.855,.035,1.86,.062,.062)],(.75,.62,.0),[(.185,.012,.05,pi),(.36,.016),(.66,.014),(.815,.016),(.90,.016),(.985,.018)],nt=50)
OUT=V((.80,.55,.0)).normalized()
def blade(t,l,rise,w,a=0.,c=ST):  # leaves the back of the arm, sweeps out and up
    p,d,u,w_,q=LA.fr(t);g=(OUT+w_*a).normalized();horn(p+g*q[3]*.35,(g*1+UP*rise*.35).normalized(),UP,l,w,w*.36,rise,c,10)
blade(.49,.205,.75,.085,-.35);blade(.535,.345,.85,.150,.12);blade(.625,.165,.35,.075,-.25);blade(.665,.325,.62,.135,.15);blade(.685,.145,.15,.05);blade(.83,.195,.5,.09)
for i,(t,tl,a0,h) in enumerate(((.43,.030,2.6,.020),(.495,.050,.3,.034),(.555,.022,2.2,.018),(.60,.045,-.5,.030),(.645,.030,.4,.036),(.705,.022,2.9,.018))):  # folded plates the blades grow out of
    k=pick(30,12,6);R=[[],[],[],[]]
    for j in range(k):
        a=TAU*j/k;e=.5+.5*math.cos(a);tt=min(1,t+tl*math.cos(a-a0));n=LA.n(tt,a);p=LA.p(tt,a);d=LA.fr(tt)[1];q=.008+h*e*(1+.25*math.sin(a*3+i))
        R[0].append(p-d*.055+n*.001);R[1].append(p-d*.022+n*q*.45);R[2].append(p+n*q-d*(.012*e));R[3].append(p+d*.012-n*.002)
    ridge('plate',R,ST if i%2 else vary(ST,.1),2,close=True);HQ and rods('bead',R[2]+R[2][:1],.0032,BD)
for t,h in((.275,.15),(.745,.11)):
    band(LA,t,h)
# left shoulder piece: a dome with scrolls, its flaring hem, and a brim above it that ends in a point
PC=V((.475,.055,2.93));ox=V((.80,.33,.50)).normalized()
def pau(g,a,r,zs=1.0,o=0):  # g: 0 at the top .. 1 at the hem; a: around, 0 = outward
    x=V((.86,.36,0)).normalized();y=V((-.36,.86,0)).normalized();q=r*math.sin(min(1.0,g)*1.45)*(1+.0);return PC+V((-.02,0,.0))+x*math.cos(a)*q+y*math.sin(a)*q*1.08+UP*(r*1.12*math.cos(g*1.45)*zs-.118+o)+x*.05*g
na=pick(36,18,8);gg=[.02,.5,1.04] if FARL else [.02,.2,.4,.6,.8,.95,1.04];nn=len(gg)-1
R=[[pau(g,TAU*j/na,.205+(.050 if i==nn else 0)+(.016 if i==nn-1 else 0)) for j in range(na)] for i,g in enumerate(gg)]
sheet('fili',R,ST,close=True,uvs=.85);sheet('inn',R[1:],(.07,.065,.06),close=True,flip=True);HQ and rods('bead',R[-1]+R[-1][:1],.006,BD,4)
k=pick(20,10,5);ce=lambda P,n:[V(p) for p in crv(P,n)]
I_=ce([(.345,-.190,2.90),(.335,-.10,3.005),(.325,.03,3.055),(.335,.16,3.03),(.37,.27,2.94)],k);O_=ce([(.415,-.215,2.855),(.475,-.13,2.965),(.560,.03,3.085),(.665,.215,3.215),(.560,.265,3.08),(.47,.335,2.90)],k)
R=[[a.lerp(c_,q)+UP*(.055*math.sin(pi*q)*(.6+.4*math.sin(pi*i/k))-.018*q*q*(1-q)) for i,(a,c_) in enumerate(zip(I_,O_))] for q in(0,.2,.4,.6,.8,1)]
sheet('plate',R,(.56,.55,.53),cen=V((.45,.06,2.75)));sheet('inn',R,(.20,.195,.185),cen=V((.45,.06,2.75)),flip=True);HQ and rods('bead',R[-1],.0055,BD,4)
# the long pointed tab that hangs from the shoulder
def tab(top,tip,w,n,c=ST):
    top,tip,n=V(top),V(tip),V(n).normalized();d=tip-top;x=d.cross(n).normalized();k=pick(10,5,3);e=pick(6,4,2);R=[]
    for i in range(k+1):t=i/k;h=w*(1-.25*t)*(1-t**3.2)+.003;R.append([top+d*t+x*h*(j/e-.5)*2*.5+n*(.030*(1-((j/e-.5)*2)**2)*(1-.6*t)) for j in range(e+1)])
    sheet('plate',R,c,two=True)
    if HQ:
        for j in(0,e):rods('bead',[r[j] for r in R],.0048,BD)
        for s in(-.45,.45):rods('bead',[r[e//2]*(1-abs(s))+r[0 if s<0 else e]*abs(s)+n*.006 for r in R[:-2]],.004,BD)
tab((.43,-.085,2.80),(.435,-.055,2.33),.175,(-.15,-1,.0))
cnt('======== wings')
# ================= wings
LO=W_['L'];oL,uL,vL,nL=[V(LO[k]) for k in 'ouvn'];RR=Matrix(W_['Rm']['R']);RT=V(W_['Rm']['T'])
WL=lambda p:oL+uL*p[0]+vL*p[1]
WR=lambda p:RR@V((-(q:=WL(p))[0],q[1],q[2]))+RT
def wline(P,step):P=np.array(P);n=max(2,int(np.linalg.norm(np.diff(P,axis=0),axis=1).sum()/step));return crv([(x,y) for x,y in P],n)
def nrm2(Q):d=np.gradient(Q,axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;return np.stack([-d[:,1],d[:,0]],1)
def ribbon(W,Q,w,c,m):  # far version: a flat strip, both sides
    N=nrm2(Q);sheet(m,[[W(q-n*w/2) for q,n in zip(Q,N)],[W(q+n*w/2) for q,n in zip(Q,N)]],c,two=True)
RH=.0041 if HQ else .0068;hub=np.array(W_['hub'])
SEG=[(np.array(p),np.array(q)) for v in W_['V'] if v[0] in('out','vein','ring') for w_ in [wline(v[1]+(v[1][:1] if v[0]=='ring' else []),.05)] for p,q in zip(w_,w_[1:])]
def trimmed(P):
    Q=wline(P,.03);L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]);T=L[-1];X=[]
    d0=Q[0]-Q[1];d1=Q[-1]-Q[-2];E=np.concatenate([[Q[0]+d0/np.linalg.norm(d0)*.03],Q,[Q[-1]+d1/np.linalg.norm(d1)*.03]]);LE=np.concatenate([[-.03],L,[T+.03]])
    for i in range(len(E)-1):
        p,r=E[i],E[i+1]-E[i]
        for a,c in SEG:
            q=c-a;k=r[0]*q[1]-r[1]*q[0]
            if abs(k)<1e-12:continue
            t=((a-p)[0]*q[1]-(a-p)[1]*q[0])/k;u=((a-p)[0]*r[1]-(a-p)[1]*r[0])/k
            if 0<=t<=1 and 0<=u<=1:X.append(LE[i]+t*(LE[i+1]-LE[i]))
    lo=min([x for x in X if x<T*.4],default=-.0);hi=max([x for x in X if x>T*.6],default=T);f=lambda x:[float(np.interp(x,LE,E[:,0])),float(np.interp(x,LE,E[:,1]))]
    return [f(lo+(hi-lo)*i/6) for i in range(7)]
def wing(W):
    c=RD;st=pick(.075,.17,.30)
    for v in W_['V']:
        kd,P=v[0],v[1]
        if FARL and kd in('tri','edge'):continue
        closed=kd=='ring';P=P+P[:1] if closed else P
        if kd=='tri':P=trimmed(P)
        Q=wline(P,pick(dict(tri=.034,ring=.036,scal=.036,lad=.06,vein=.11,out=.085,edge=.10)[kd],dict(tri=.07,ring=.075,scal=.07).get(kd,.17),.30));N=nrm2(Q)
        if closed:N[0]=N[-1]=(N[0]+N[-1])/2
        L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]);at=lambda x:(np.array([np.interp(x,L,Q[:,0]),np.interp(x,L,Q[:,1])]),np.array([np.interp(x,L,N[:,0]),np.interp(x,L,N[:,1])]))
        dh=lambda q:min(1,.22+np.hypot(*(q-hub))/.75)   # the veins run together at the back
        if FARL:ribbon(W,Q,dict(out=.016,vein=.020,lad=.024,ring=.022,scal=.036)[kd],(.085,.082,.078),'flat');continue
        if kd=='tri':
            for o in((-.0095,0,.0095) if HQ else (0,)):rods('rod',[W(q+n*o) for q,n in zip(Q,N)],.0031 if HQ else .0062,c)
            continue
        if kd=='out':
            rods('rod',[W(q) for q in Q],RH*1.35,c,4 if HQ else 3)
            if HQ:
                rods('rod',[W(q-n*.015) for q,n in zip(Q,N)],RH,c)
                for x in np.arange(.03,L[-1],.075):q,n=at(x);rods('rod',[W(q),W(q-n*.015)],RH*.9,c)
            continue
        if kd=='edge':
            s=-1;rods('rod',[W(q+n*s*.040*dh(q)) for q,n in zip(Q,N)],RH,c)
            for x in np.arange(.10,L[-1],.0235 if HQ else .07):
                q,n=at(x);q2,n2=at(min(L[-1],x+.020));rods('rod',[W(q+n*s*.040*dh(q)),W(q2+n2*s*.015*dh(q))],RH*.9,c)
            continue
        h=dict(vein=.0195,lad=.025,ring=.02,scal=.036)[kd];h=v[2]/2 if len(v)>2 else h;sp=dict(vein=.0225,lad=.0195,ring=.0235,scal=.021)[kd]*pick(1,3.0,1)
        g=(lambda q:dh(q)) if kd=='vein' else (lambda q:1);rails=(-1,0,1) if kd in('vein','scal') else (-1,1)
        for o in rails:rods('rod',[W(q+n*o*h*g(q)) for q,n in zip(Q,N)],RH,c)
        x0=.16 if kd=='vein' and np.hypot(*(Q[0]-hub))<.2 else .008
        for x in np.arange(x0,L[-1]-.01,sp):
            q,n=at(x)
            if kd=='vein':
                q2,n2=at(min(L[-1],x+.017))
                for o in(-1,1):rods('rod',[W(q+n*o*h*g(q)),W(q2)],RH*.9,c)
            else:rods('rod',[W(q-n*h),W(q+n*h)],RH*.9,c)
wing(WL);wing(WR)
for W in(WL,WR):  # where the veins are bolted to the back
    p=W(hub);c=V((0,.02,2.86));b.tint=DK;B.tube(b,'plate',[p+(p-c).normalized()*.03,p*.5+c*.5,c],[.030,.045,.05],pick(10,6,3),cap=False);HQ and b.ball('plate',p,.045,10,(1,1,1.9))
cnt('========= legs')
# ================= legs
def furleg(rows,ref,n,turns=7):  # bands of wire, each bulging over the one below
    L=Limb(rows,ref,shape=lambda t,a:.10*(1-((t*turns)%1))**1.0*(t<.98)-.03);L.skin('rod',(.13,.125,.118) if HQ else (.30,.29,.27),0,1,21,18,o=-.012)
    if FARL:return L
    for i in range(turns):
        k=int(n*pick(1,.30,1)*(.45+.55*L.at((i+.5)/turns)[3]/.13))
        for j in range(k):
            a=TAU*(j+rr(0,.6))/k;t0=i/turns;sl=.35;P=[];N=[];m=pick(3,2,1)
            for q in range(m+1):
                u=q/m;t=min(.995,t0+(.02+u*1.12)/turns);aa=a+sl*(u-.3)+rr(-.03,.03);o=.022*math.sin(min(1,u*1.05+.10)*pi)**.8-.004;r=L.at(t)[3];P.append(L.fr(t)[0]+(L.p(t0+.5/turns,aa)-L.fr(t0+.5/turns)[0]).normalized()*(r+o));N.append((P[-1]-L.fr(t)[0]).normalized())
            strand(P,N,.0040 if HQ else .0095,vary(FU,.22))
    return L
def foot(a,tip,r):
    a,tip=V(a),V(tip);L=Limb([(*a,r,r),(*(a.lerp(tip,.35)+V((0,-.012,.012))),r*.78,r*.82),(*(a.lerp(tip,.7)),r*.42,r*.46),(*tip,r*.10,r*.12)],(1,0,0));L.skin('plate',(.44,.425,.40),0,1,10,16)
    if HQ:
        for i in range(46):t,g=rr(.02,.8),rr(0,TAU);weld(L.line([(t,g),(t+rr(.03,.08),g+rr(-.5,.5))],.001,3),.004,vary(BD,.2))
def trim(L,t0,t1,a0,a1,w=.05,o=.016,c=ST,m='fili'):  # a plate edge that winds around the thigh: a band of scrolls that stands up at its lower side
    k=pick(28,12,5);R=[[],[],[],[]]
    for i in range(k+1):
        u=i/k;t=t0+(t1-t0)*u;a=a0+(a1-a0)*u;dt=w/2/L.L;e=S_(0,.12,u)*S_(0,.12,1-u)
        for q,(d,oo) in enumerate(((-1,.003),(.0,.004+o*.45*e),(.9,.004+o*e),(1.06,.001))):R[q].append(L.p(min(1,max(0,t+d*dt)),a,oo))
    ridge(m,R,c,2,cen=L,m2='plate');HQ and [rods('bead',R[q],.0042,BD) for q in(0,2)]
def leg(th,sh,ft,ref=(1,0,0),s=1):
    T_=Limb(th,ref,dn=1.5);T_.skin('plate',ST,0,1,40,34);F=furleg(sh,ref,98);foot(F.at(.985)[:3],ft,F.at(.985)[3]*1.02);return T_,F
TL,SL=leg([(.165,-.045,2.02,.150,.190),(.185,-.065,1.85,.158,.185),(.215,-.085,1.62,.155,.170),(.245,-.095,1.40,.145,.155),(.268,-.085,1.20,.128,.138),(.285,-.06,1.02,.106,.115),(.295,-.045,.90,.096,.102)],[(.295,-.045,.93,.098,.104),(.305,-.065,.80,.136,.142),(.320,-.115,.66,.142,.146),(.345,-.205,.50,.132,.134),(.368,-.305,.36,.120,.120),(.385,-.40,.24,.104,.100),(.395,-.47,.165,.078,.072)],(.405,-.645,.012))
TD,SR=leg([(-.165,-.015,2.02,.150,.190),(-.195,.02,1.85,.160,.190),(-.235,.10,1.62,.155,.175),(-.265,.205,1.40,.142,.160),(-.285,.325,1.20,.126,.142),(-.300,.425,1.04,.110,.120),(-.305,.49,.93,.102,.108)],[(-.305,.47,.95,.108,.112),(-.312,.535,.84,.140,.144),(-.320,.565,.69,.142,.146),(-.328,.55,.53,.130,.132),(-.334,.50,.38,.116,.116),(-.340,.43,.25,.098,.096),(-.345,.37,.165,.074,.070)],(-.35,.235,.012),s=-1)
# wound strips and scrolls of the thighs; angle 0 = the figure's left, -90 degrees = forward
for L,m,sd in((TL,1,7),(TD,-1,17)):
    f=pi/2;m=-m
    for t0,t1,a0,a1,w in((.05,.50,f+.95*m,f-1.05*m,.125),(.30,.70,f+1.7*m,f-1.1*m,.060),(.70,.86,f+1.5*m,f-1.5*m,.052),(.81,.93,f+1.6*m,f-1.5*m,.050),(.90,.985,f+1.6*m,f-1.5*m,.046)):trim(L,t0,t1,a0,a1,w,.018)
    filig(L,.955,f+.2*m,.16,.055)
    HQ and weld(L.line([(.48,f+.1*m),(.62,f-.05*m)],.001,18),.0045)
    for a in(f+1.7*m,f+2.6*m,f-2*m):  # long seams at the back of the thigh
        HQ and weld(L.line([(.3,a),(.95,a+.2)],.0005,30),.0026,(.34,.32,.29))
cnt('=== wire cloth')
# ================= wire cloth over the hips, the train behind, the tongue in front. Squares with both diagonals
def net(f,nu,nv,r=.0031,keep=None,c=RD,border=True,diag=True):  # f(u,v) 0..1 -> point
    nu,nv=(nu,nv) if HQ else (max(2,int(nu*.6)),max(2,int(nv*.6)));r=r if HQ else .0062;G=[[V(f(i/nu,j/nv)) for j in range(nv+1)] for i in range(nu+1)];ok=lambda i,j:keep is None or keep(i/nu,j/nv);b.tint=c
    def e(p,q,i,j,k=1.):
        if ok(i,j):rods('rod',[p,q],r*k,c)
    for i in range(nu+1):
        for j in range(nv+1):
            if i<nu:e(G[i][j],G[i+1][j],i+.5,j,1.9 if border and j in(0,nv) else 1)
            if j<nv:e(G[i][j],G[i][j+1],i,j+.5,1.9 if border and i in(0,nu) else 1)
            if i<nu and j<nv and diag:
                if HQ or (i+j)%2==0:e(G[i][j],G[i+1][j+1],i+.5,j+.5)
                if HQ:e(G[i+1][j],G[i][j+1],i+.5,j+.5)
def netfar(f,nu,nv,c=(.16,.155,.148),two=True):sheet('flat',[[f(i/nu,j/nv) for j in range(nv+1)] for i in range(nu+1)],c,two=two)
# hips: hangs from the belt over the front and the sides down to mid-thigh, longer at the figure's right
HI=Limb([(0,-.03,2.13,.300,.245),(0,-.015,1.98,.335,.265),(0,0,1.80,.352,.275),(0,.03,1.62,.375,.290),(0,.06,1.45,.395,.315)],(1,0,0),pw=2.3)
def hipf(u,v):  # u: around from the back right over the front to the back left; v: down
    a=pi*1.02+(TAU-.04*pi)*u*.98*.5+0;s=-math.cos(a);return a
def hip(u,v):
    a=pi/2-(u*2-1)*2.0;x=(u*2-1);ln=.46+.26*max(0,-x)+.16*abs(x)+.04*math.sin(x*7);return HI.p(min(1,v*ln/HI.L*1.15),a,.004)
if FARL:netfar(hip,10,3,(.24,.232,.22),False)
else:net(hip,28,12)
# train: a trough from the small of the back to the ground and up again into two curled tips
TC=crv([(0,.16,2.10,.315,.20),(-.01,.24,1.80,.345,.16),(-.02,.35,1.45,.35,.07),(-.02,.50,1.08,.34,-.05),(.01,.68,.70,.335,-.11),(.07,.88,.36,.335,-.16),(.15,1.08,.12,.325,-.19),(.235,1.28,.018,.305,-.21),(.315,1.46,.07,.28,-.20),(.375,1.57,.24,.235,-.15),(.405,1.62,.46,.165,-.08),(.395,1.63,.68,.115,-.04),(.345,1.60,.88,.065,-.01),(.255,1.53,1.01,.006,0)],60)
def tc(v):x=v*60;i=min(59,int(x));return TC[i]*(1-(x-i))+TC[i+1]*(x-i)
def train(u,v,o=0):
    q=tc(v);d=V(tc(min(1,v+.02))[:3]-tc(max(0,v-.02))[:3]).normalized();x=V((1,0,0));x=(x-d*x.dot(d)).normalized();n=d.cross(x);s=u*2-1;e=q[4]
    return V(q[:3])+x*q[3]*math.sin(s*1.25)/math.sin(1.25)*(1+.05*math.sin(v*23+s*3))+n*(-e)*-(1-math.cos(s*1.45))*1.25
nside=1
if FARL:netfar(train,5,14)
else:net(lambda u,v:train(u,v*.80),11,36);net(lambda u,v:train(u,.80+v*.20),5,11)
def horned(root,mid,tip,w,nx=3,nv=10):  # a tapering strip of the same wire, curled at its end
    P=crv([(*root,w),(*mid,w*.72),(*tip,.008)],nv)
    def f(u,v):x=v*nv;i=min(nv-1,int(x));q=P[i]*(1-(x-i))+P[i+1]*(x-i);return q
    def g(u,v):q=f(u,v);d=V(f(0,min(1,v+.05))[:3]-f(0,max(0,v-.05))[:3]).normalized();x=V((.85,-.5,0));x=(x-d*x.dot(d)).normalized();n=d.cross(x);s=u*2-1;return V(q[:3])+x*s*q[3]+n*(.35*q[3]*s*s)
    net(g,nx,nv) if not FARL else netfar(g,1,4)
p_=V(train(.13,.70));horned(p_,p_.lerp(V((.16,1.50,.60)),.55)+V((-.03,.06,0)),(.21,1.42,.83),.10,4,12)
if not FARL:p_=V(train(.97,.70));rods('rod',crv([p_,p_.lerp(V((.77,1.63,.55)),.6)+V((.0,0,-.03)),(.79,1.65,.56)],8),[.007*(1-.07*i) for i in range(9)],RD,4)
def tong(u,v):q=V((-.305,-.25,1.72)).lerp(V((-.29,-.20,.86)),v);w=.075*(1-v)**.75+.008;return q+V((1,-.12,0)).normalized()*w*(u*2-1)+V((0,-.02*math.sin(v*3),0))
net(tong,2,17) if not FARL else netfar(tong,1,3)
cnt('======== hands')
# ================= hands of bent wire
def wirefinger(P,r,n=5,c=RD,turns=5,wr=.0036):  # long wires around a curved finger, tied by loops
    Q=crv([(*p,1) for p in P],pick(9,4,2));L=Limb([(*q[:3],r*(1-.35*i/len(Q)),r*(1-.35*i/len(Q))) for i,q in enumerate(Q)],(.3,.5,.8))
    if FARL:L.skin('flat',(.12,.118,.11),0,1,4,5);return
    n=n if HQ else 3;wr=wr if HQ else .008
    for j in range(n):rods('rod',[L.p(t,TAU*j/n+.9*t*math.sin(j*2.1),rr(-.002,.003)) for t in np.linspace(0,1,pick(9,4,2))],wr,vary(c,.15))
    if HQ:
        for j in range(turns):t=(j+.5)/turns;rods('rod',[L.p(min(1,max(0,t+.05*math.sin(TAU*i/7+j))),TAU*i/7,.002) for i in range(8)],wr*.9,vary(c,.15))
# the raised one: bent over at the wrist like a hook
for s,l in((-.042,.94),(-.014,1.0),(.016,.98),(.044,.88)):
    w=V((-.80,.60,0))*s*-1;f=lambda x,y,z:V((x,y,z))+w
    wirefinger([f(-.888,-1.115,3.87),f(-.905,-1.17,3.955),f(-.918,-1.255,3.992),f(-.930,-1.335,3.95),f(-.938,-1.385,3.83+.06*(1-l)*8)],.020,6,turns=8)
wirefinger([(-.90,-1.12,3.87),(-.86,-1.19,3.91),(-.845,-1.25,3.87)],.017)
HB=Limb([(-.885,-1.105,3.855,.048,.048),(-.90,-1.15,3.93,.056,.044),(-.915,-1.22,3.975,.052,.036)],(-.8,.6,0))
if HQ:
    for i in range(60):t,a=rr(0,.9),rr(0,TAU);rods('rod',HB.line([(t,a),(min(1,t+rr(.1,.4)),a+rr(-1.2,1.2)),(min(1,max(0,t+rr(-.1,.4))),a+rr(-2,2))],.003,6),.0034,vary(RD,.2))
# the open one under the book, and the fist on the sword
for s in(-.060,-.022,.018,.056):
    w=V((.80,-.60,0))*s;f=lambda x,y,z:V((x,y,z))+w;wirefinger([f(-.90,-.95,2.305),f(-.985,-1.065,2.315),f(-1.035,-1.135,2.345),f(-1.065,-1.175,2.435)],.0155,5)
wirefinger([(-.84,-.90,2.33),(-.80,-.99,2.345),(-.83,-1.07,2.40)],.015)
if HQ:
    for i in range(26):p=V((-.90,-.96,2.315))+V((rr(-.07,.07),rr(-.08,.08),rr(-.018,.012)));rods('rod',crv([(*p,),(*(p+V((rr(-.05,.05),rr(-.05,.05),-.014))),),(*(p+V((rr(-.09,.09),rr(-.09,.09),.004))),)],4),.0034,vary(RD,.2))
FC=V((.852,.018,1.775));SD=V((.97,.22,-.005))
cnt('======== sword')
# ================= sword: straight grip, long blade with a slight curve; the edge looks down
pm=V((1.0,.225,1.79));tpS=V((.03,-1.43,1.535));dS=(tpS-pm).normalized();upS=(UP-dS*UP.dot(dS)).normalized();sS=dS.cross(upS)
b.tint=ST;b.lathe('plate',pm,dS,[(0,0),(.002,.014),(.012,.021),(.05,.021),(.052,.0225),(.056,.021),(.33,.0205)],pick(16,8,4))
k=pick(22,8,3);R=[[],[],[],[]];Ls=(tpS-pm).length
for i in range(k+1):
    t=i/k;x=.27+(Ls-.27)*t;cv=-.035*math.sin(pi*t)*1;h=.040*(1-.15*t);tp_=max(0,(t-.95)/.05);p=pm+dS*x-upS*cv*-1
    R[0].append(p+upS*h*(1-tp_*1.6));R[1].append(p+sS*.006+upS*h*.35*(1-tp_));R[2].append(p-upS*h*1.0);R[3].append(p-sS*.006+upS*h*.35*(1-tp_))
c_=pm.lerp(tpS,.6);[sheet('eye',[R[i],R[(i+1)%4]],(.62,.60,.56),cen=c_) for i in range(4)]
for i,x in enumerate((-.040,-.013,.014,.041)):
    c=pm+dS*(.245+x);P=[c+(sS*math.cos(g)*.030+upS*math.sin(g)*.040)*(1+.05*math.sin(i)) for g in np.linspace(-.6,5.2,8)];wirefinger(P,.0135,5,turns=7)
wirefinger([FC+V((0,0,.03)),pm+dS*.19+upS*.045,pm+dS*.31+upS*.030],.014)
if HQ:
    HF=Limb([(.855,.030,1.90,.050,.050),(.855,.022,1.84,.060,.060),(.852,.018,1.785,.052,.060)],(1,0,0))
    for i in range(54):t,a=rr(0,.9),rr(0,TAU);rods('rod',HF.line([(t,a),(min(1,t+rr(.1,.5)),a+rr(-1,1)),(min(1,t+rr(.2,.8)),a+rr(-1.6,1.6))],.003,5),.0034,vary(RD,.2))
# ================= book: open, two thick halves of steel pages
bc=V((-.852,-.882,2.390));bx=V((-.52,-.84,-.085)).normalized();by=UP.cross(bx).normalized();bz=bx.cross(by)
bz=bz if bz.z>0 else -bz
for s in(-1,1):
    k=pick(10,5,2);R=[]
    for i in range(k+1):
        t=i/k;x=.275*t;z=.022*math.sin(pi*min(1,t*1.1+.12))*(1-.5*t)-.012*t-.006;R.append((x,z))
    hT=.042;W2=.165
    top=[[bc+bx*s*x+bz*(z+hT/2)+by*y for x,z in R] for y in(-W2,W2)];bot=[[bc+bx*s*x+bz*(z*.5-hT/2)+by*y for x,z in R] for y in(-W2,W2)]
    sheet('plate',top,ST,cen=bc+bx*s*.14);sheet('plate',bot,ST,cen=bc+bx*s*.14)
    for y,(a_,c_) in enumerate(zip(top,bot)):
        sheet('plate',[a_,c_],DK,cen=bc+bx*s*.14)
        if HQ:
            for q in range(1,9):rods('bead',[p.lerp(r,q/9)+by*(-1,1)[y]*.0006 for p,r in zip(a_,c_)],.0013,(.16,.155,.15))
    e_=[[top[0][-1],top[1][-1]],[bot[0][-1],bot[1][-1]]];sheet('plate',e_,DK,cen=bc+bx*s*.14)
    if HQ:
        for q in range(1,9):rods('bead',[e_[0][0].lerp(e_[1][0],q/9)+bx*s*.0006,e_[0][1].lerp(e_[1][1],q/9)+bx*s*.0006],.0013,(.16,.155,.15))
cnt(' storm lantern')
# ================= storm lantern, hung from the wire hand
LK=.86;LB=V((-.855,-1.265,2.900));lz=lambda z:LB+UP*z*LK;n=pick(36,16,8);b.tint=ST
b.lathe('plate',LB,UP,[(x_*LK,y_*LK) for x_,y_ in [(0,.238),(.006,.240),(.050,.208),(.056,.208),(.060,.203),(.150,.203),(.156,.198),(.160,.100),(.215,.098),(.222,.085),(.222,0)]],n)
def cone(m,pts,c,cen):sheet(m,[[lz(z)+V((math.cos(TAU*i/n)*r*LK,math.sin(TAU*i/n)*r*LK,0)) for i in range(n)] for z,r in pts],c,close=True,cen=lz(cen))
cone('inn',[(.056,.004),(.052,.203),(.002,.232)],(.10,.095,.09),.4)
if HQ:
    for i in range(14):a=TAU*i/14;rods('bead',[lz(.035)+V((math.cos(a)*.06,math.sin(a)*.06,0)),lz(.006)+V((math.cos(a)*.20,math.sin(a)*.20,0))],.004,DK)
    b.ring('bead',lz(.035),UP,.06,.004,18,4);b.ring('bead',lz(.002),UP,.239*LK,.005,40,5)
b.tint=ST;b.lathe('plate',lz(0),UP,[(x_*LK,y_*LK) for x_,y_ in [(.505,.118),(.512,.118),(.555,.080),(.572,.080),(.585,.124),(.590,.127),(.705,.127),(.710,.122),(.722,.072),(.742,.070),(.800,.106),(.803,.104)]],n)
cone('inn',[(.800,.102),(.740,.066),(.738,.003)],(.20,.19,.17),.3);cone('inn',[(.507,.116),(.550,.076),(.552,.003)],(.16,.15,.14),.9)
if not FARL:
    for a in(.35,.35+pi):  # the two air tubes
        x=V((math.cos(a),math.sin(a),0));rods('plate',[lz(z)+x*r*LK for r,z in map(lambda q:(q[0],q[1]),crv([(.095,.175),(.150,.190),(.185,.250),(.178,.345),(.158,.470),(.140,.580),(.131,.660)],pick(18,8,3)))],.0105 if HQ else .012,ST,pick(8,4,3))
        rods('rod',[lz(z)+x*r*LK for r,z in crv([(.131,.690),(.142,.80),(.118,.94),(.060,1.12),(.0,1.17)],pick(12,5,2))],.0042 if HQ else .006,RD,pick(5,3,3))
    m=pick(8,4,0)
    for i in range(m):  # cage of the globe, crossed wires
        a=TAU*i/m;P=[]
        for j in range(pick(10,5,2)+1):t=j/pick(10,5,2);r=.088+.050*math.sin(pi*t)**.8;g=a+(1.15 if i%2 else -.35)*t;P.append(lz(.222+.31*t)+V((math.cos(g)*r*LK,math.sin(g)*r*LK,0)))
        rods('rod',P,.0034 if HQ else .005,RD,pick(4,3,3))
b.tint=(.5,.48,.45);b.lathe('plate',lz(.222),UP,[(x_*LK,y_*LK) for x_,y_ in [(0,.045),(.045,.040),(.05,.022),(.075,.022)]],pick(14,8,4))
b.tint=(.80,.74,.62);bl=pick(14,10,6);b.grid('bulb',[[lz(.345)+V((math.sin(pi*i/bl)*math.cos(TAU*j/bl)*.045,math.sin(pi*i/bl)*math.sin(TAU*j/bl)*.045,math.cos(pi*i/bl)*.056)) for j in range(bl)] for i in range(bl+1)],[[(j/bl,i/bl) for j in range(bl)] for i in range(bl+1)],close_v=True)
# the figure stands on the plate, whose top is high enough to stay clear of the game's ground shade
for q_ in b.p.values():q_[0][:]=[(v[0],v[1],v[2]+.03) for v in q_[0]]
# ================= ground plate with its two bolts
pc=[V((-.86,-.70,0)),V((.37,-1.145,0)),V((.63,.06,0)),V((-.64,.46,0))]
b.tint=(.15,.14,.12);t_=V((0,0,.05));b.add('base',[p+t_ for p in pc]+pc,[(i,i+4,(i+1)%4+4,(i+1)%4) for i in range(4)],[(p.x,p.y) for p in pc]*2,False)
pn=pick(14,8,2);pg=[(pc[0].lerp(pc[1],i/pn)).lerp(pc[3].lerp(pc[2],i/pn),j/pn)+t_ for j in range(pn+1) for i in range(pn+1)];b.add('base',pg,[(j*(pn+1)+i,j*(pn+1)+i+1,(j+1)*(pn+1)+i+1,(j+1)*(pn+1)+i) for j in range(pn) for i in range(pn)],[(p.x,p.y) for p in pg],False)
if not FARL:
    for x,y in((-.735,-.625),(.46,-.03)):
        c=V((x,y,.048));b.tint=(.42,.40,.36)
        b.lathe('base',c,UP,[(0,.034),(.055,.034),(.058,.056),(.070,.056),(.072,.026),(.125,.026),(.127,0)],pick(12,6,4))
# ================= the floodlight on the dust (night photo): a small black box on a stand, tipped up towards the figure
c=V((-2.62,-1.22,.13));d=(V((0,0,1.9))-c).normalized();sx=V((-d.y,d.x,0)).normalized();R_=Matrix((sx,d,sx.cross(d))).transposed();b.tint=(.007,.007,.008);b.box('inn',c,(.24,.11,.19),R_)
if not FARL:
    b.tint=(.05,.05,.055);b.box('inn',c+R_@V((0,.057,0)),(.20,.008,.15),R_);b.tint=(.01,.01,.01);g=c+sx*.135;h=c-sx*.135
    B.tube(b,'inn',[g,V((g.x,g.y,.012)),V((h.x,h.y,.012)),h],.010,6)
print('PARTS',{k:sum(len(f)-2 for f in v[1]) for k,v in b.p.items()});save('moth',(b,'body'))
