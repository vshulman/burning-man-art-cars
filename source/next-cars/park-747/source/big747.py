# Big Imagination's Boeing 747 (1985 747-300), as towed over the playa in 2018. Shape measured from photos (jetshape.py). Written in the plane's own level (x forward, 0 = first cabin window), G() sets it on its wheels.
from kit import *
from jetshape import *
import jetshape as JS; random.seed(47)
for n_,kw in dict(jethull=dict(rough=.38),jetgrey=dict(rough=.42),jetpaint=dict(rough=.45),jetprim=dict(rough=.6),jetalu=dict(rough=.28,metal=.9),jetsteel=dict(rough=.5,metal=.6),jetblk=dict(rough=.7),jetgril=dict(rough=.8),jetglass=dict(rough=.08),jetwin=dict(rough=.12),jetrub=dict(rough=.9),jetyel=dict(rough=.5),jetled=dict(rough=.4),jetrib=dict(rough=.4),jetcarp=dict(rough=.95),jetfloor=dict(rough=.8),jetsign=dict(rough=.5),jetcock=dict(rough=.7),jetlamp=dict(rough=.3)).items(): M[n_]=mat(n_,(1,1,1),**kw)
WHT=(.87,.86,.83); GRY=(.40,.415,.41); RAIL=(.82,.82,.80); PRM=(.50,.52,.30); BLK=(.022,.022,.024); DRK=(.07,.07,.075)
class J(H):
    def __init__(s): super().__init__(); s.n={}; s.tilt=True
    def add(s,m,verts,faces,uv=None,smooth=True,nor=None):
        if uv is None: uv=[(v[0]*.8+v[1]*.8,v[2]*.8) for v in verts]
        if s.tilt: verts=[(v[0]+SH,v[1],v[2]-TH*v[0]) for v in verts]
        super().add(m,verts,faces,uv,smooth); L=s.n.setdefault(m,[]); L+=[tuple(q) for q in nor] if nor is not None else [None]*len(verts)
    def make(s,name,parent=None,origin=(0,0,0)):
        obs=super().make(name,parent,origin)
        for ob,m in zip(obs,s.p):
            L=s.n[m]
            if not any(q is not None for q in L): continue
            me=ob.data; vi=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',vi); cn=np.empty(len(me.loops)*3,np.float32); me.corner_normals.foreach_get('vector',cn); cn=cn.reshape(-1,3)
            for k,i in enumerate(vi):
                if L[i] is not None: cn[k]=L[i]
            me.normals_split_custom_set(cn.tolist())
        return obs
b=J(); LED=[]; Z_=V((0,0,1)); m2=lambda p,s:(p[0],p[1]*s,p[2])
# ================================================================ hull
WNOSE=[.44,-.17,-.72,-1.27,-1.79,-2.31,-2.80,-3.30,-3.79,-4.29,-4.77,-5.26,-5.76]
WI=[17,18,19,21,22,23,24,25,26,27,28,29,30,35,36,37,38,39,40,41,44,45,46,50,52,53]+list(range(61,74))
import json,os
if os.path.exists('jetnose.json'): WNOSE=json.load(open('jetnose.json'))
WIN=[(x,.508) for x in WNOSE]+[(-.508*i,.508) for i in WI]
D3=(-28.96,-27.94); CUT=(-17.53,-8.0); ZD,ZU=4.96,7.80
XB=-.508*71-.254; xb=set([1.65,CUT[0],CUT[1],D3[0],D3[1],XB])
for x,w in WIN:
    for e in(x-w/2,x+w/2):
        if not any(abs(e-q)<.02 for q in xb): xb.add(e)
xb=sorted(xb)
xs=[xb[0]]
for q in xb[1:]:
    g=q-xs[-1]; k=max(1,round(g/.52)); xs+=[xs[-1]+g*(i+1)/k for i in range(k)]
xs=[x for x in xs if x>=XB-.001]
LV=[4.96,5.30,5.65,5.83,6.01,6.19,6.37,6.72,7.07,7.44,7.80]; NU,ND=13,13
def rows(x):
    T,B,w,zc,hu=params(x); ku=min(1,max(.05,(T-6.55)/2.4)); kd=min(1,max(.05,(5.5-B)/2.2)); L=[6.37+(z-6.37)*ku if z>6.37 else 5.65-(5.65-z)*kd if z<5.65 else z for z in LV]
    a=[Az(x,z) for z in L]; h=math.pi/2; return [-h+(a[0]+h)*i/ND for i in range(ND)]+a+[a[-1]+(h-a[-1])*(i+1)/NU for i in range(NU)]
i0=ND; iz=lambda z:ND+LV.index(z)
def sheet(X,R,mask=None,off=0,m='jethull',tint=WHT,flip=False,nor=True,uvs=1,r0=0,r1=None): # R[k] = ray angles for column k; X may be a function of the row
    r1=r1 or len(R[0])
    for sd in(1,-1):
        G_=[];Nn=[]
        for k,x in enumerate(X):
            for j in range(r0,r1):
                xx=x[j] if hasattr(x,'__len__') else x; p=P(xx,R[k][j]); n=N(xx,R[k][j]); p=p+n*off; G_.append(m2(p,sd)); q=m2(n,sd); Nn.append(q if not flip else tuple(-c for c in q))
        nv=r1-r0; F=[]
        for k in range(len(X)-1):
            for j in range(nv-1):
                if mask and mask(k,j+r0,sd): continue
                q=(k*nv+j,(k+1)*nv+j,(k+1)*nv+j+1,k*nv+j+1); F.append(q)
        t=0
        for q in F[::7]: p=[V(G_[c]) for c in q]; t+=(p[2]-p[0]).cross(p[3]-p[1]).dot(V(Nn[q[0]]))
        if t<0: F=[q[::-1] for q in F]
        b.tint=tint; b.add(m,G_,F,[(p[0],p[2]) for p in G_],nor=Nn if nor else None)
R_=[rows(x) for x in xs]; W0,W1=iz(5.65),iz(6.37)
wcell={}
for x,w in WIN:
    if x<XB: continue
    k=min(range(len(xs)-1),key=lambda k:abs((xs[k]+xs[k+1])/2-x)); wcell[k]=x
def hm(k,j,sd):
    xm=(xs[k]+xs[k+1])/2
    if k in wcell and W0<=j<W1: return True
    if D3[0]<xm<D3[1] and iz(4.96)<=j<iz(7.07): return True
    return CUT[0]<xm<CUT[1] and j>=iz(7.80)
sheet(xs,R_,hm)
# windows: a rounded hole in its own cell, the edge going in, and the pane
def rrect(w,h,r,n=5): return [(sx*(w/2-r)+r*math.cos(t),sz*(h/2-r)+r*math.sin(t)) for sx,sz,t0 in((1,1,0),(-1,1,.5),(-1,-1,1),(1,-1,1.5)) for t in [pi*(t0+.5*i/n) for i in range(n+1)]]
def window(k,xw,sd):
    x0,x1=xs[k],xs[k+1]; h=lambda x,z:(lambda a:(P(x,a),N(x,a)))(Az(x,z)); O=[]; O+=[(1,j) for j in range(W0,W1+1)]; O+=[(0,j) for j in range(W1,W0-1,-1)]
    out=[(P(xs[k+q],R_[k+q][j]),N(xs[k+q],R_[k+q][j])) for q,j in O]; ino=rrect(.285,.395,.10); zc=6.03; inn=[h(xw+a,zc+c) for a,c in ino]
    vs=[m2(p,sd) for p,_ in out]+[m2(p,sd) for p,_ in inn]; nn=[m2(n,sd) for _,n in out]+[m2(n,sd) for _,n in inn]; A=[math.atan2((p[2]-zc)/.36,(p[0]-xw)/.26)%(2*pi) for p,_ in out]; I=[math.atan2(c/.36,a/.26)%(2*pi) for a,c in ino]
    no,ni=len(out),len(inn); so=sorted(range(no),key=lambda i:A[i]); si=sorted(range(ni),key=lambda i:I[i]); F=[]; i=j=0
    while i<no or j<ni:
        a=A[so[i]] if i<no else 9; c=I[si[j]] if j<ni else 9
        if a<=c: F.append((so[i-1],so[i],no+si[j-1])); i+=1
        else: F.append((so[i-1],no+si[j],no+si[j-1])); j+=1
    F=[f for f in F if len(set(f))==3]; G_=[]
    for f in F:
        p,q,r=[V(vs[c]) for c in f]; G_.append(f if (q-p).cross(r-p).dot(V(nn[f[0]]))>0 else f[::-1])
    b.tint=WHT; b.add('jethull',vs,G_,nor=nn)
    e=[(V(m2(p,sd)),V(m2(n,sd))) for p,n in inn]; K=len(e); fr=[p for p,_ in e]+[p-n*.035 for p,n in e]; c=sum((p for p,_ in e),V())/K; F=[]
    for i in range(K): f=(i,(i+1)%K,K+(i+1)%K,K+i); p,q,r=[fr[t] for t in f[:3]]; F.append(f if (q-p).cross(r-p).dot(c-p)>0 else f[::-1])
    b.tint=(.42,.42,.40); b.add('jetpaint',fr,F); b.tint=tuple(c*rr(.6,1.5) for c in (.045,.055,.065)); pn=[p-n*.030 for p,n in e]; nn_=sum((n for _,n in e),V()).normalized(); f=tuple(range(K)); f=f if (pn[5]-pn[0]).cross(pn[11]-pn[0]).dot(nn_)>0 else f[::-1]; b.add('jetwin',pn,[f],[(xw,0)]*K,smooth=False)
for k,x in wcell.items():
    for sd in(1,-1): window(k,x,sd)
# radome: same rows, a dark joint in front of the hull
rx=[1.665,1.8,1.98,2.16,2.32,2.46,2.58,2.68,2.75,2.785,2.798]; ra=R_[-1]; sheet(rx,[ra]*len(rx),tint=(.82,.81,.785)); b.tint=(.07,.07,.07)
for sd in(1,-1): b.tube('jetblk',[m2(P(1.657,a)-N(1.657,a)*.012,sd) for a in ra],.020,6)
for t in range(8): # strips that lead lightning away
    a=pi/8+t*pi/4; 
    def rp(r): 
        x=float(np.interp(-r,[-1.26,-.76,-.36,0],[1.65,2.45,2.72,2.8])); s_=1 if math.cos(a)>0 else -1; an=math.atan2(math.sin(a),abs(math.cos(a))); return V(m2(P(x,an)+N(x,an)*.004,s_))
    b.tint=(.36,.36,.35); b.tube('jetsteel',[rp(r) for r in np.linspace(.42,1.12,7)],.008,4)
# rear end: the lower lobe ends in one plane, the walls are cut back above the cabin floor, the roof reaches out over it
XE=lambda z:float(np.interp(z,[4.96,6.0,6.8,7.33,7.62,7.9,8.08,8.22,8.36],[-38.5,-38.5,-38.41,-38.32,-38.52,-38.95,-39.45,-40.05,-40.42]))
rr_=R_[0]; S_=np.linspace(0,1,10); Zr=[P(-36,a)[2] for a in rr_]
RA=[rr_[:i0]+rr_[i0:iz(7.44)+1]+[Az(-36,z) for z in(7.6,7.76,7.9,8.02,8.12,8.22,8.32,8.44)]]; a8=RA[0][-1]; RA=RA[0]+[a8+(pi/2-a8)*(i+1)/11 for i in range(11)]; ZA=[P(-36,a)[2] for a in RA]
# rows above 7.80 differ between body and rear end: the last body column is rebuilt with the finer rows
up=[[XB+s*(XE(z)-XB) for z in ZA] for s in S_]; lo=[[XB+s*(-40.48-XB) for z in ZA] for s in S_]
def wrear(k,j,sd): return j>=i0 and W0<=j<W1 and False
WR=[x for x,_ in WIN if x<XB]
sheet(up,[RA]*10,r0=i0); sheet(lo,[RA]*10,r1=i0+1)
for x in WR: # the last windows sit on the skin
    for sd in(1,-1):
        for m,s_,o,t in(('jetpaint',1.12,.003,(.45,.45,.43)),('jetwin',1,.006,(.05,.06,.07))): 
            q=[(lambda a_:m2(P(x+u*s_,a_)+N(x+u*s_,a_)*o,sd))(Az(x+u*s_,6.03+w*s_)) for u,w in rrect(.285,.395,.10)]; b.tint=t; b.fan(m,q,(x,0,6.03),uv=[(x,0)]*len(q))
# inside of the shell: green primer, frames every 20 inches, stringers between, light strips on every other frame
def edge(pts,nin,t=.13,m='jetprim',tint=(.55,.57,.33)): # cut face between outer and inner skin
    for sd in(1,-1):
        A=[V(m2(p,sd)) for p in pts]; B_=[V(m2(p-n*t,sd)) for p,n in zip(pts,nin)]; b.tint=tint
        for f in(0,1): b.add(m,[q for pr in zip(A,B_) for q in pr],[(2*i,2*i+1,2*i+3,2*i+2)[::1 if f else -1] for i in range(len(A)-1)],smooth=False)
eu=[(XE(z),a) for a,z in zip(RA[i0:],ZA[i0:])]; edge([P(x,a) for x,a in eu],[N(x,a) for x,a in eu])
el=[(-40.48,a) for a in RA[:i0+1]]; edge([P(x,a) for x,a in el],[N(x,a) for x,a in el])
XI=-26.4; sD=[0,(D3[1]-XI)/(-38.5-XI),(D3[0]-XI)/(-38.5-XI)]+list(np.linspace(.3,1,10)); inx=[[XI+s*((XE(z) if j>=i0 and s>.25 else -38.5)-XI) for j,z in enumerate(ZA)] for s in sD]
sheet(inx,[RA]*13,lambda k,j,sd:k==1 and i0<=j<iz(7.07),off=-.125,m='jetprim',tint=PRM,flip=True,r0=i0,nor=True)
sheet([[-36.8-s*3.68 for _ in RA] for s in(0,.5,1)],[RA]*3,off=-.125,m='jetprim',tint=PRM,flip=True,r1=i0+1)
def frame(x,a0,a1,t=.09,w=.028,n=20,led=0,m='jetprim',off=.125,lz=None):
    for sd in(1,-1):
        A=np.linspace(a0,a1,n); o=[V(m2(P(x,a)-N(x,a)*off,sd)) for a in A]; i=[V(m2(P(x,a)-N(x,a)*(off+t),sd)) for a in A]; b.tint=(.44,.46,.26); e=V((w/2,0,0)); vs=[]
        for p,q in zip(o,i): vs+=[p+e,q+e,q-e,p-e]
        F=[]
        for k in range(n-1):
            for c in range(3): f=(4*k+c,4*k+c+1,4*k+c+5,4*k+c+4); F.append(f if sd<0 else f[::-1])
        b.add(m,vs,F,smooth=False)
        if led:
            b.tint=(1,1,1); q=[V(m2(P(x,a)-N(x,a)*(off+t+.012),sd)) for a in A]; h=V((.013,0,0)); vs=[]; uv=[]
            for k,p in enumerate(q): vs+=[p+h,p-h]; uv+=[(x,A[k]*2.6*sd)]*2
            b.add('jetrib',vs,[(2*k,2*k+1,2*k+3,2*k+2)[::1 if sd<0 else -1] for k in range(n-1)],uv); LED.extend([(*p,1.) for p in q[::3]])
afl=Az(-36,ZD+.02)
k=0; x=-40.36
while x<XI:
    if x<-38.55: z0=min((z for z in np.arange(7.7,8.5,.02) if XE(z)<x-.02),default=8.4); a0=Az(-36,z0)
    else: a0=afl if not D3[0]-.05<x<D3[1]+.05 else Az(-36,7.1)
    frame(x,a0,pi/2,led=(k%2==1 or x<-37.5),n=22 if x<-33 else 14); x+=.508; k+=1
for j,a in enumerate(np.linspace(Az(-36,6.6),pi/2,15)[:-1]): # stringers
    for sd in(1,-1):
        z=P(-36,a)[2]; xe=XE(z)+.05; q0=V(m2(P(xe,a)-N(xe,a)*.150,sd)); q1=V(m2(P(-30.,a)-N(-30,a)*.150,sd)); b.tint=(.40,.42,.24); b.bar(q0,q1,.045,.03,'jetprim',up=tuple(m2(N(-36,a),sd)),bev=.001)
# cabin floor, partition near the back door, white panels and lower room at the open end
def slab(m,poly,z,t,tint,edge_t=None,em='jetpaint'):
    Q=[V((x,y,z)) for x,y in poly]; b.tint=tint; b.fan(m,Q,(poly[0][0],0,z-50)); b.tint=edge_t or tint; b.fan(em,[p-V((0,0,t)) for p in Q],(poly[0][0],0,z+50)); c=sum(Q,V())/len(Q)
    for i in range(len(Q)): b.fan(em,[Q[i],Q[(i+1)%len(Q)],Q[(i+1)%len(Q)]-V((0,0,t)),Q[i]-V((0,0,t))],c)
yf=Y(-36,ZD)-.13
slab('jetfloor',[(XI,-yf),(-38.9,-yf),(-38.9,yf),(XI,yf)],ZD,.05,(.24,.23,.22))
XR=-40.44; NG=.62 # notch between the two platforms where the stairs come up
for sd in(1,-1):
    slab('jetpaint',[(-38.85,sd*yf),(-38.85,sd*1.42),(XR,sd*1.42),(XR,sd*yf)],ZD+.01,.05,(.70,.70,.68))
    b.tint=(.52,.54,.32); b.bar((XR+.03,sd*1.44,ZD-.17),(XR+.03,sd*(yf-.02),ZD-.17),.05,.22,'jetprim')
    for y in np.arange(1.5,yf,.13): b.tint=(.40,.42,.25); b.box('jetprim',(XR-.002,sd*y,ZD-.17),(.02,.03,.21),None,.002)
b.tint=(.60,.60,.58); b.bar((-38.9,-1.42,ZD-.17),(-38.9,1.42,ZD-.17),.05,.22,'jetpaint')
ZL=2.95; yl=Y(-38,ZL)-.12
slab('jetfloor',[(-36.9,-yl),(XR,-yl),(XR,yl),(-36.9,yl)],ZL,.05,(.40,.40,.39))
b.tint=(.50,.52,.31); b.bar((XR+.02,-yl+.02,ZL-.22),(XR+.02,yl-.02,ZL-.22),.05,.36,'jetprim')
kp=[V((XR+.30,m2(P(XR,a)-N(XR,a)*.02,sd)[1],P(XR,a)[2]+.02)) for sd in(1,-1) for a in (np.linspace(Az(XR,ZL-.1),-pi/2,14) if sd>0 else np.linspace(-pi/2,Az(XR,ZL-.1),14))]; b.tint=(.15,.16,.10); b.fan('jetprim',kp,(-30,0,2.5))
for y in np.arange(-yl+.1,yl,.16): b.tint=(.38,.40,.24); b.box('jetprim',(XR-.008,y,ZL-.22),(.02,.035,.35),None,.002)
b.tint=(.74,.75,.75) # bright sheet metal walls of the lower room
b.fan('jetalu',[V((-36.95,-yl,ZL)),V((-36.95,yl,ZL)),V((-36.95,yf,ZD-.05)),V((-36.95,-yf,ZD-.05))],(-30,0,4)); 
for sd in(1,-1):
    b.tint=(.80,.80,.79); q=[(XR+.08,sd*1.95,ZL),(XR+.08,sd*(yl-.05),ZL),(XR+.08,sd*(yf-.05),ZD-.29),(XR+.08,sd*1.95,ZD-.29)]; b.fan('jetpaint',q,(-30,0,4)); b.tint=(.62,.62,.61); b.fan('jetpaint',[(-36.95,sd*1.95,ZL),(XR+.08,sd*1.95,ZL),(XR+.08,sd*1.95,ZD-.06),(-36.95,sd*1.95,ZD-.06)],(-38,sd*9,4))
Xp=-35.9; sec_=[P(Xp,a)-N(Xp,a)*.14 for a in np.linspace(afl,pi/2,16)]
b.tint=(.10,.105,.12); b.fan('jetblk',[V((Xp,y,z)) for y,z in[(p[1],p[2]) for p in sec_ if p[1]>.46]+[(.45,sec_[-1][2]),(.45,ZD)]],(-20,0,6)); b.tint=(.085,.12,.105); b.fan('jetfloor',[V((Xp,-p[1],p[2])) for p in sec_ if p[1]>.76]+[V((Xp,-.75,sec_[-1][2])),V((Xp,-.75,ZD))],(-20,0,6))
b.tint=(.02,.03,.06); b.box('jetblk',(Xp-.35,.72,6.25),(.6,.55,2.5),None,.02)
b.tint=(.02,.02,.022); sf=[P(XI,a)-N(XI,a)*.13 for a in np.linspace(afl,pi/2,14)]; b.fan('jetblk',[V((XI,p[1],p[2])) for p in sf]+[V((XI,-p[1],p[2])) for p in sf[::-1]],(0,0,6))
# ================================================================ open deck where the roof was
yu=Y(-13,7.72); sill=[(x,Y(x,ZU)) for x in xs if CUT[0]-.01<=x<=CUT[1]+.01]
slab('jetcarp',[(x,y-.1) for x,y in sill]+[(x,-y+.1) for x,y in sill[::-1]],7.72,.06,(1,1,1))
i_=len(b.p['jetcarp'][2]); b.p['jetcarp'][2][-len(sill)*2:]=[(v[0]/2.4,v[1]/2.4) for v in b.p['jetcarp'][0][-len(sill)*2:]]
for sd in(1,-1): # capped edge along both sides
    P_=[(x,sd*(y-.045),ZU+.012) for x,y in sill]; b.tint=RAIL; b.bar(P_[0],P_[-1],.15,.045,'jetpaint')
def cave(xc,dirn,L): # the two halves of the fuselage that stay closed: a green rim, ribs with lights, dark behind
    A=np.linspace(Az(xc,7.74),pi/2,18); edge([P(xc,a) for a in A],[N(xc,a) for a in A]); X=[xc+dirn*L*s for s in np.linspace(0,1,6)]
    for sd in(1,-1):
        G_=[];Nn=[]
        for x in X:
            a0=Az(x,7.74)
            for t in np.linspace(0,1,14): a=a0+(pi/2-a0)*t; n=N(x,a); G_.append(m2(P(x,a)-n*.10,sd)); Nn.append(tuple(-c for c in m2(n,sd)))
        F=[]
        for k in range(5):
            for j in range(13):
                f=(k*14+j,(k+1)*14+j,(k+1)*14+j+1,k*14+j+1); F.append(f if (sd>0)==(dirn<0) else f[::-1])
        F=[f if (V(G_[f[1]])-V(G_[f[0]])).cross(V(G_[f[3]])-V(G_[f[0]])).dot(V(Nn[f[0]]))>0 else f[::-1] for f in F]; b.tint=(.34,.35,.24); b.add('jetprim',G_,F,nor=Nn)
    x=xc+dirn*.16; k=0
    while abs(x-xc)<L-.1: frame(x,Az(x,7.76),pi/2,t=.07,led=k%2==0,off=.10,n=16); x+=dirn*.508; k+=1
    xe=X[-1]; q=[P(xe,a)-N(xe,a)*.11 for a in np.linspace(Az(xe,7.74),pi/2,12)]; b.tint=(.035,.035,.04); b.fan('jetblk',[V((xe,p[1],p[2])) for p in q]+[V((xe,-p[1],p[2])) for p in q[::-1]],(xe+dirn*9,0,8.5)); w=Y(xc,7.74)-.12; w2=Y(xe,7.74)-.12; slab('jetfloor',sorted([(xc,-w),(xc,w),(xe,w2),(xe,-w2)],key=lambda p:math.atan2(p[1],p[0]-(xc+xe)/2)),7.72,.04,(.12,.12,.13))
cave(CUT[1],1,2.4); cave(CUT[0],-1,3.6)
def post(p,h,lean=(0,0),m='jetpaint',w=.13): # aluminium rail post with holes
    p=V(p); 
    top=p+V((lean[0],lean[1],h)); d=(top-p).normalized(); return p,top,d
def ribpost(p,h,out,W=.20,t=.022,n=9,bend=.10,tint=RAIL): # a rib of the plane used as a post: wide at the foot, curved, round holes
    p=V(p); o=V(out).normalized(); C=[p+Z_*(h*u)+o*(bend*4*u*(1-u)) for u in np.linspace(0,1,n)]; w=[W*(.5+.5*math.sin(pi*(.15+.7*u)))*(1-.25*u) for u in np.linspace(0,1,n)]; s=o.cross(Z_)
    vs=[]; 
    for c,q in zip(C,w): vs+=[c-o*q/2+s*t/2,c+o*q/2+s*t/2,c+o*q/2-s*t/2,c-o*q/2-s*t/2]
    F=[]
    for i in range(n-1):
        for k in range(4): F.append((4*i+k,4*i+(k+1)%4,4*i+4+(k+1)%4,4*i+4+k))
    F.append((4*n-4,4*n-3,4*n-2,4*n-1)); c0=sum((V(v) for v in vs),V())/len(vs)
    G_=[]
    for f in F:
        q=[V(vs[i]) for i in f]; ce=sum(q,V())/4; ax=C[min(n-1,f[0]//4)]; G_.append(f if (q[1]-q[0]).cross(q[2]-q[0]).dot(ce-(C[f[0]//4]+C[min(n-1,f[0]//4+1)])/2)>0 else f[::-1])
    b.tint=tint; b.add('jetpaint',vs,G_,smooth=False); b.tint=(.10,.10,.10)
    for u in(.22,.45,.68):
        c=p+Z_*(h*u)+o*(bend*4*u*(1-u)); [b.lathe('jetblk',c+s*(q*(t/2+.002)),s*q,[(0,.036),(.0015,0)],10) for q in(1,-1)]
    return C[-1]
ZR=7.83; HP=1.13
for sd in(1,-1): # rails of the open deck, white tubes through ribs
    X=np.linspace(-17.35,-8.25,8); T=[]
    for x in X: T.append(ribpost((x,sd*(Y(x,ZR)+.03),ZR-.02),HP,(0,sd,0),W=.16,bend=.05))
    b.tint=RAIL
    for h,r in((HP,.026),(.62,.020),(.30,.020)): b.rod([(CUT[0]-.05,sd*(Y(CUT[0],ZR)+.0),ZR+h)]+[(x,sd*(Y(x,ZR)+.05),ZR+h) for x in X]+[(CUT[1]+.05,sd*(Y(CUT[1],ZR)+.0),ZR+h)],r,m='jetpaint',n=7)
# speakers
def cab(c,w,d,h,R=None,horns=2,tint=BLK,face=(0,-1)): # box with grille and horns, front = -y in its own axes
    R=R or Matrix.Identity(3); c=V(c); f=lambda x,y,z:c+R@V((x,y,z)); b.tint=tint; b.box('jetblk',c,(w,d,h),R,.015); b.tint=(.04,.04,.043); b.box('jetgril',f(0,-d/2-.004,0),(w*.90,.012,h*.90),R,.004); b.tint=(.012,.012,.013)
    for i in range(horns):
        z=h*((i+.5)/horns-.5)*.86; b.lathe('jetblk',f(0,-d/2-.0115,z),R@V((0,-1,0)),[(0,min(w,h/horns)*.36),(.002,min(w,h/horns)*.33),(-.006,min(w,h/horns)*.12),(.0,0)],18)
    b.tint=(.25,.25,.26)
    for q in(-1,1): b.box('jetsteel',f(q*w/2,0,h*.25),(.012,.16,.05),R,.003)
rz=lambda a:Matrix.Rotation(a,3,'Z')
for sd in(1,-1): # stacks at the four corners of the deck, facing in
    for xc,q in((-8.75,1),(-16.85,-1)):
        for i in range(4): cab((xc-q*(.06 if i==3 else 0),sd*(1.98-.05*i),7.74+.37+i*.735),.92,.78,.72,rz(-pi/2 if q>0 else pi/2),2 if i in(1,3) else 1)
# the letters 747 made of green structural parts, on the rail of the left side
def digit(c,L,ox,o,sc,z0,nrm=(0,1,0)):
    for a,d in L: b.tint=tuple(q*rr(.93,1.07) for q in (.42,.50,.22)); b.bar(o+c*(ox+a[0]*sc)+Z_*(z0+a[1]*sc),o+c*(ox+d[0]*sc)+Z_*(z0+d[1]*sc),.05,.19*sc/1.,'jetprim',up=(0,0,1),bev=.004) if abs(a[1]-d[1])<.05 else b.bar(o+c*(ox+a[0]*sc)+Z_*(z0+a[1]*sc),o+c*(ox+d[0]*sc)+Z_*(z0+d[1]*sc),.05,.19*sc,'jetprim',up=nrm,bev=.004)
def bigsign(o,c,sc,z0,nrm):
    seven=[((0,1),(1.0,1)),((.92,1),(.30,0))]; four=[((.62,1),(.02,.42)),((.0,.40),(1.0,.40)),((.72,.98),(.72,0))]; mir_=[((0,1),(1.0,1)),((.08,1),(.70,0))]
    for L,x in((seven,0),(four,.95),(mir_,1.95)):
        for q_,(a,d) in enumerate(L):
            A=o+c*((x+a[0])*sc)+Z_*(z0+a[1]*sc); D=o+c*((x+d[0])*sc)+Z_*(z0+d[1]*sc); b.tint=tuple(q*rr(.93,1.07) for q in(.42,.50,.22)); dd=(D-A).normalized(); n=V(nrm); A=A+n*.012*q_; D=D+n*.012*q_; b.box('jetprim',(A+D)/2,((D-A).length+.12,.045,.20*sc),Matrix((dd,n,dd.cross(n))).transposed(),.004)
            b.tint=(.05,.06,.03)
            for i in range(int((D-A).length/.17)): p=A+dd*(.08+i*.17); b.lathe('jetblk',p+n*.024,n,[(0,.040*sc),(.0015,0)],8)
bigsign(V((-11.4,Y(-13,ZR)+.14,ZR+.10)),V((-1,0,0)),1.12,0,(0,1,0))
# ================================================================ windscreen, vents and small things on the skin
def patch(m,q,off,tint,nu=6,nv=4,both=(1,-1),uv=None): # four corners as (x,z) on the side of the hull
    Q=[(x,Az(x,z)) for x,z in q]
    for sd in both:
        G_=[[None]*(nv+1) for _ in range(nu+1)]; Nn=[]
        for i in range(nu+1):
            for j in range(nv+1): u,w=i/nu,j/nv; x=(Q[0][0]*(1-u)+Q[1][0]*u)*(1-w)+(Q[3][0]*(1-u)+Q[2][0]*u)*w; a=(Q[0][1]*(1-u)+Q[1][1]*u)*(1-w)+(Q[3][1]*(1-u)+Q[2][1]*u)*w; n=N(x,a); G_[i][j]=V(m2(P(x,a)+n*off,sd)); Nn.append(m2(n,sd))
        vs=[p for r in G_ for p in r]; F=[]
        for i in range(nu):
            for j in range(nv): f=(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1); F.append(f if (vs[f[1]]-vs[f[0]]).cross(vs[f[3]]-vs[f[0]]).dot(V(Nn[f[0]]))>0 else f[::-1])
        b.tint=tint; b.add(m,vs,F,uv,nor=Nn)
def onhull(y,z): # x where the front of the hull reaches (y,z)
    lo,hi=-6.,1.6
    for _ in range(40):
        mid=(lo+hi)/2; T=float(JS.T_(mid)); ok=z<T and Y(mid,z)>=y; lo,hi=(mid,hi) if ok else (lo,mid)
    return lo
# ================================================================ windscreen
FR=(.30,.30,.29)
def pane(q,both=(1,-1),o=.012,g=.045): # glass a little inside its dark frame
    c=(sum(p[0] for p in q)/4,sum(p[1] for p in q)/4); patch('jetglass',q,.004,FR,5,3,both); qi=[(p[0]+(c[0]-p[0])*g*1.6,p[1]+(c[1]-p[1])*g*2) for p in q]; patch('jetglass',qi,o,(.05,.065,.075),5,3,both)
pane([(-2.56,8.97),(-2.73,9.38),(-3.01,9.38),(-3.13,8.91)][::1]); pane([(-3.19,8.89),(-3.1,9.40),(-3.51,9.41),(-3.72,8.86)])
for sd in(1,-1): # front pane: corners on the hull given by height and distance from the middle
    def fp(y,z): x=onhull(y,z); a=Az(x,z); return x,a
    for m,g,o,t in(('jetglass',0,.004,FR),('jetglass',.05,.016,(.05,.065,.075))):
        G_=[];Nn=[]; nu,nv=12,6
        for i in range(nu+1):
            for j in range(nv+1):
                u,w=g+(1-2*g)*i/nu,g*1.2+(1-2.4*g)*j/nv; y=lerp(.035,lerp(1.62,1.42,w),u); z=lerp(lerp(8.90,8.86,u),lerp(9.53,9.50,u),w); x,a=fp(y,z); n=N(x,a); G_.append(m2(P(x,a)+n*o,sd)); Nn.append(m2(n,sd))
        F=[]
        for i in range(nu):
            for j in range(nv): f=(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1); F.append(f if (V(G_[f[1]])-V(G_[f[0]])).cross(V(G_[f[3]])-V(G_[f[0]])).dot(V(Nn[f[0]]))>0 else f[::-1])
        b.tint=t; b.add(m,G_,F,nor=Nn)
    b.tint=(.05,.05,.05); b.rod([V(m2(P(*fp(.10,8.865))+np.array([.03,0,.01]),sd)),V(m2(P(*fp(.62,9.16))+np.array([.05,0,.035]),sd))],.010,m='jetblk',n=4)
for x in(-7.29,-7.79): # the two upper windows left in front of the open deck
    for sd in(1,-1):
        for m,s_,o,t in(('jetpaint',1.12,.003,(.45,.45,.43)),('jetwin',1,.006,(.05,.06,.07))):
            q=[(lambda a_:m2(P(x+u*s_,a_)+N(x+u*s_,a_)*o,sd))(Az(x+u*s_,8.92+w*s_)) for u,w in rrect(.27,.37,.10)]; b.tint=t; b.fan(m,q,(x,0,8.92),uv=[(x,0)]*len(q))
# lines of light above and below the windows, straight along both sides
for z in(6.405,5.645):
    for sd in(1,-1):
        X=[x for x in np.arange(-38.3,1.4,.62)]+[1.4]; vs=[];nn=[]; uv=[]
        for x in X:
            for d in(-.016,.016): a=Az(x,z+d); vs.append(m2(P(x,a)+N(x,a)*.02,sd)); nn.append(m2(N(x,a),sd)); uv.append((x,.25 if z>6 else .75))
        F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(X)-1) if not(D3[0]<(X[i]+X[i+1])/2<D3[1]) or 1]; q=[V(vs[c]) for c in F[0]]; F=F if (q[1]-q[0]).cross(q[3]-q[0]).dot(V(nn[0]))>0 else [f[::-1] for f in F]; b.tint=(1,1,1); b.add('jetled',vs,F,uv,nor=nn); LED+=[V(vs[2*i]) for i in range(0,len(X),2)]
for sd in(1,-1): # portholes, clips, vents, blades
    for x,z in((-15.2,4.33),(-15.2,3.95)):
        a=Az(x,z); n=V(m2(N(x,a),sd)); p=V(m2(P(x,a),sd)); b.tint=(.3,.3,.3); b.lathe('jetpaint',p+n*.002,n,[(0,.135),(.004,.115),(.004,0)],16); b.tint=(.01,.01,.01); b.lathe('jetblk',p+n*.007,n,[(0,.115),(.001,0)],16)
    for x in np.arange(-33.5,-18,3.1): # lifting eyes along the roof
        a=Az(x,8.15); n=V(m2(N(x,a),sd)); p=V(m2(P(x,a),sd)); b.tint=(.35,.35,.33); b.lathe('jetsteel',p,n,[(.006,.05),(.012,.03),(.012,0)],8)
    for x,z in((-3.6,4.55),(-3.75,4.15),(-4.0,4.35),(-10.2,4.6),(-36.6,4.3)): a=Az(x,z); n=V(m2(N(x,a),sd)); p=V(m2(P(x,a),sd)); b.tint=(.10,.10,.10); b.lathe('jetblk',p,n,[(.004,.045),(.005,0)],8)
b.tint=(.78,.78,.76); b.sh('jetpaint',[[(-28.70+.10*k,y,z) for y,z in((0,9.47),(.03,9.47),(0,9.47))] if 0 else [(-28.6-t*.32,0.035*w*(1-t*.6),9.46+t*.46) for t in(0,.5,1)] for w,k in((1,0),(-1,1))],(-28.3,0,9.6)); b.fan('jetpaint',[(-28.4,.0,9.46),(-28.95,0,9.46),(-29.02,0,9.92),(-28.86,0,9.92)],(-28.6,-5,9.7),two=True)
# ================================================================ doors: panel lines are drawn by the page; the one over the wing stands open on both sides
for sd in(1,-1):
    x0,x1=D3; pts=[P(x0,Az(x0,z)) for z in(4.96,5.65,6.37,7.07)]+[P(x1,Az(x1,z)) for z in(7.07,6.37,5.65,4.96)]; nn=[N(p[0],Az(p[0],p[2])) for p in pts]; c=V((-28.45,sd*3.1,6)); A=[V(m2(p,sd)) for p in pts]; B_=[V(m2(p-n*.16,sd)) for p,n in zip(pts,nn)]; b.tint=(.46,.48,.27)
    for i in range(8): b.fan('jetprim',[A[i],A[(i+1)%8],B_[(i+1)%8],B_[i]],(A[i]+A[(i+1)%8])*1-c)
    b.tint=(.02,.02,.022); b.fan('jetblk',[(D3[0]-.6,sd*2.4,4.9),(D3[1]+.6,sd*2.4,4.9),(D3[1]+.6,sd*2.4,7.3),(D3[0]-.6,sd*2.4,7.3)],(-28.4,-sd*9,6))
    o=V((D3[1]+.10,sd*(Y(-27.8,6)+.30),4.98)); W_d,H_d=1.02,2.05; b.tint=(.42,.45,.24) # door leaf turned inside out, in front of the opening
    b.box('jetprim',o+V((W_d/2,0,H_d/2)),(W_d,.10,H_d),None,.03); fy=sd*.052
    for i in range(6):
        for j in range(11):
            if (i in(2,3) and j in(4,5,6)): continue
            b.tint=(.045,.05,.03); b.lathe('jetblk',o+V((.11+i*.16,fy,.13+j*.178)),(0,sd,0),[(0,.055),(.002,0)],10)
    b.tint=(.36,.38,.22); b.box('jetprim',o+V((.51,fy*1.4,1.02)),(.30,.06,.50),None,.02); b.tint=(.75,.75,.72); b.rod([o+V((.40,fy*2.2,.86)),o+V((.62,fy*2.2,1.16))],.018,m='jetsteel')
# ================================================================ wings, cut short
def wsec(t): # t 0 at the hull, 1 at the cut: points from the rear spar over the top to the leading edge and back below
    c=[0,.012,.05,.12,.24,.42,.62,.82,1]; rx=lambda q:-18.42-10.5*q; tx=lambda q:-25.46-4.47*q
    ru=np.interp(c,[0,.012,.05,.12,.24,.42,.62,.82,1],[4.02,4.38,4.72,4.97,5.13,5.17,5.08,4.87,4.60]); rl=np.interp(c,[0,.012,.05,.12,.24,.42,.62,.82,1],[4.02,3.66,3.36,3.09,2.84,2.70,2.72,2.84,3.02]); tu=[4.44,4.56,4.68,4.78,4.85,4.86,4.77,4.63,4.48]; tl=[4.44,4.36,4.26,4.16,4.05,3.96,3.88,3.81,3.75]
    U=[((1-t)*rx(q)+t*tx(q),(1-t)*a+t*d) for q,a,d in zip(c,ru,tu)]; Lw=[((1-t)*rx(q)+t*tx(q),(1-t)*a+t*d) for q,a,d in zip(c,rl,tl)]; return U,Lw
Y0,Y1=2.9,10.3; yt=lambda t:3.25+(Y1-3.25)*t; TS=[-.05]+list(np.linspace(0,1,9)[1:]); ref=lambda sd:(-25,sd*6,4.1)
wz=lambda x,y:(lambda U:float(np.interp(-x,[-p[0] for p in U],[p[1] for p in U])))(wsec((y-3.25)/(Y1-3.25))[0])
for sd in(1,-1):
    S=[(yt(t),)+wsec(t) for t in TS]
    for m,r,ti in(('jetalu',(0,4),(.62,.64,.66)),('jetpaint',(3,9),(.56,.58,.60))): b.tint=ti; b.sh(m,[[(x,sd*y,z) for x,z in U[r[0]:r[1]]] for y,U,_ in S],ref(sd))
    for m,r,ti in(('jetalu',(0,3),(.56,.58,.60)),('jetgrey',(2,9),(.52,.535,.52))): b.tint=ti; b.sh(m,[[(x,sd*y,z) for x,z in L_[r[0]:r[1]]] for y,_,L_ in S],ref(sd))
    U,L_=wsec(1); b.tint=(.80,.80,.78); b.fan('jetpaint',[(x,sd*Y1,z) for x,z in U]+[(x,sd*Y1,z) for x,z in L_[:0:-1]],(-27,0,4.3)) # white end plate
    for q in np.linspace(.06,.94,12): 
        x=-25.46-4.47*q; zu=float(np.interp(q,[0,.012,.05,.12,.24,.42,.62,.82,1],[p[1] for p in U])); zl=float(np.interp(q,[0,.012,.05,.12,.24,.42,.62,.82,1],[p[1] for p in L_])); b.tint=(.42,.42,.41); [b.rivet('jetsteel',(x,sd*(Y1+.001),z),(0,sd,0),.016) for z in(zu-.05,zl+.05)]
    # rear spar: brown web with uprights, flanges above and below
    A=[];
    for t in np.linspace(-.02,1,3): U,L_=wsec(t); A.append([(U[-1][0]-.01,sd*yt(t),U[-1][1]),(L_[-1][0]-.01,sd*yt(t),L_[-1][1])])
    b.tint=(.30,.18,.11); b.sh('jetpaint',A,(-20,sd*6,4)); BR=(.36,.24,.16)
    a0,a1,b0,b1=[V(p) for p in(A[0][0],A[-1][0],A[0][1],A[-1][1])]; b.tint=(.42,.33,.22); b.bar(a0,a1,.10,.09,'jetpaint'); b.bar(b0,b1,.10,.09,'jetpaint')
    for i in range(15): t=(i+.6)/15.2; p,q=a0.lerp(a1,t),b0.lerp(b1,t); b.tint=tuple(c*rr(.75,1.25) for c in BR); b.bar(p-V((.04,0,.05)),q-V((.04,0,-.05)),.045,.075,'jetpaint',up=(1,0,0))
    b.tint=(.44,.46,.42); b.bar(a0.lerp(a1,.02)-V((.09,0,.16)),a0.lerp(a1,.96)-V((.09,0,.14)),.05,.05,'jetpaint')
    # lamps in the leading edge and the hatch left open below it
    for x,z in((-20.75,4.22),(-21.65,4.30)):
        t=.27 if x>-21 else .40; U,L_=wsec(t); p=V((U[1][0]*.5+U[2][0]*.5+.02,sd*yt(t),(U[1][1]+U[2][1])/2+.02)); n=V((.80,sd*.42,.42)).normalized(); u=n.cross(Z_).normalized(); w=u.cross(n); p=p+n*.045; q=[p+u*(.26*math.cos(k*pi/8))+w*(.15*math.sin(k*pi/8)) for k in range(16)]; b.tint=(.03,.035,.045); b.fan('jetglass',q,p-n); b.tint=(.45,.45,.46); b.tube('jetsteel',q,.016,5,closed=True)
    cs=[0,.012,.05,.12,.24,.42,.62,.82,1]
    def low(t,c,o=.012): L_=wsec(t)[1]; return V((np.interp(c,cs,[p[0] for p in L_]),sd*yt(t),np.interp(c,cs,[p[1] for p in L_])-o))
    b.tint=(.012,.012,.013); b.sh('jetblk',[[low(lerp(.18,.36,i/6),lerp(.13,.30,j/6)) for j in range(7)] for i in range(7)],ref(sd)); b.tint=(.40,.41,.40); b.tube('jetsteel',[low(lerp(.18,.36,i/6),.13) for i in range(7)]+[low(.36,lerp(.13,.30,i/6)) for i in range(1,7)]+[low(lerp(.36,.18,i/6),.30) for i in range(1,7)]+[low(.18,lerp(.30,.13,i/6)) for i in range(1,6)],.018,4,closed=True)
    # the walkway and its railing: curved ribs with holes along the front spar and round the end, dark tubes between
    fx=lambda y:np.interp(y,[3.4,10.0],[-21.15,-26.75]); W_=[(fx(y),y) for y in np.linspace(4.0,9.98,8)]; back=[(-28.0,10.05),(-29.35,10.02)]; side_=[(-29.75,9.2),(-29.6,7.9),(-29.45,6.7)]
    b.tint=(.30,.31,.32); nd=9; b.sh('jetfloor',[[(fx(y)-.06,sd*y,wz(fx(y)-.06,y)+.035),(lerp(fx(y),-29.4,.5),sd*y,wz(lerp(fx(y),-29.4,.5),y)+.035),(-29.0-.8*(y-3.3)/7,sd*y,wz(-29.0-.8*(y-3.3)/7,y)+.03)] for y in np.linspace(3.3,10.1,nd)],(-26,sd*6,0))
    P_=W_+back+side_; tops=[]
    for i,(x,y) in enumerate(P_):
        a,c=P_[max(0,i-1)],P_[min(len(P_)-1,i+1)]; d=V((c[0]-a[0],sd*(c[1]-a[1]),0)).normalized(); o=V((d.y,-d.x,0)); o=o if o.dot(V((x+26.5,sd*(y-6),0)))>0 else -o; tops.append((V((x,sd*y,wz(x,y)+.02)),o)); ribpost(tops[-1][0],1.10,o,W=.17,bend=.07)
    st=V((-20.55,sd*3.38,wz(-21,3.4)+.02)); en=V((-29.55,sd*5.35,5.0))
    for h,q in((1.05,.026),(.55,.017)): b.tint=(.09,.09,.095); b.rod([st+Z_*(h)]+[p+Z_*h+o*(.02+.05*(h<1)) for p,o in tops]+[en+Z_*h],q,m='jetsteel',n=6)
    b.rod([st+Z_*1.05,st+Z_*.3+V((-.5,sd*.35,0))],.02,m='jetsteel',n=5)
    # white landing by the open door
    q=[(-27.0,3.12),(-29.75,3.12),(-29.75,5.35),(-27.0,5.35)]; b.tint=(.42,.42,.41); slab('jetpaint',[(x,sd*y) for x,y in q],4.99,.10,(.60,.60,.58)); b.tint=RAIL
    for x,y in((-29.7,5.3),(-29.7,3.3)): b.bar((x,sd*y,4.9),(x,sd*y,6.05),.06,.06,'jetpaint',up=(1,0,0))
    for h in(5.50,6.05): b.bar((-29.7,sd*3.28,h),(-29.7,sd*5.33,h),.055,.055,'jetpaint'); b.bar((-29.7,sd*5.3,h),(-28.6,sd*5.3,h),.055,.055,'jetpaint')
    b.bar((-28.6,sd*5.3,4.9),(-28.6,sd*5.3,6.05),.055,.055,'jetpaint',up=(1,0,0)); 
    for x in(-29.4,-28.3,-27.2): b.tint=(.30,.18,.11); b.fan('jetpaint',[(x,sd*3.1,4.88),(x,sd*5.2,4.88),(x,sd*5.2,wz(max(x,-28.9),5.2)),(x,sd*3.1,3.6)],(x-3,sd*4,4),two=True)
    # torn patch behind the wing where the rear fairing was
    b.tint=(.10,.11,.12); q=[(-29.2,3.98),(-29.4,4.30),(-31.2,4.12),(-32.5,3.98),(-33.5,3.86),(-33.55,3.62),(-32.3,3.55),(-31.0,3.42),(-30.1,3.62)]; b.fan('jetblk',[m2(P(x,Az(x,z))+N(x,Az(x,z))*.03,sd) for x,z in q],(-31,0,4))
# ================================================================ landing gear. World heights from here on (z on the ground = 0)
b.tilt=False; X=lambda x:x+SH; TYR=(.115,.110,.105); STR=(.42,.42,.41)
def tyre(w,o,sd,R,W,rim=(.40,.40,.39),n=28,gro=4,m='jetrub'):
    a=(0,sd,0); h=W/2; pr=[(-h*.70,R*.52),(-h*.95,R*.62),(-h,R*.76),(-h*.93,R*.89),(-h*.72,R*.965)]
    for i in range(gro+1):
        u=-h*.72+1.44*h*i/gro; v=lambda c:R*(1-.028*(c/h)**2)
        if i: pr+=[(u-.012,v(u)-.013),(u-.008,v(u))] if i<gro else []
        if i<gro: pr+=[(u+.008,v(u)),(u+1.44*h/gro-.016,v(u+1.44*h/gro))]
    pr+=[(h*.72,R*.965),(h*.93,R*.89),(h,R*.76),(h*.95,R*.62),(h*.70,R*.52)]; w.tint=TYR; w.lathe(m,o,a,pr,n)
    w.tint=rim
    for s_,q in((1,sd),(-1,-sd)): w.lathe('jetsteel',o,(0,q,0),[(h*.74,R*.53),(h*.60,R*.50),(h*.38,R*.44),(h*.42,R*.36),(h*.34,R*.22),(h*.78,R*.19),(h*.82,R*.10),(h*.82,0)],18)
    V0=V(o)
    for k in range(8): t=k*pi/4+.2; w.tint=(.03,.03,.03); [w.lathe('jetblk',V0+V((math.cos(t)*R*.40,q*(h*.405),math.sin(t)*R*.40)),(0,q,0),[(.004,R*.045),(.005,0)],6) for q in(1,-1)]
wh={}
def wheelx(name,x,y,sd,R=.62,W=.40,**k):
    e=empty('wheel_'+name,(x,y,R)); key=(R,W,sd,str(k))
    if key in wh:
        for o in wh[key]: c=o.copy(); c.parent=e; c.name=o.name.replace('wheel','wheel'+name); sc.collection.objects.link(c)
    else: w=H(); tyre(w,(0,0,0),sd,R,W,**k); wh[key]=w.make('wheel',parent=e)
def strut(a,c,r,tint=STR,m='jetsteel',n=10): b.tint=tint; b.rod([a,c],r,m=m,n=n)
xn=X(-5.23)
for sd,q in((1,'L'),(-1,'R')): wheelx('F'+q,xn,sd*.45,sd)
strut((xn,-.42,.62),(xn,.42,.62),.075); strut((xn+.02,0,.66),(xn+.16,0,2.95),.12); strut((xn+.02,0,.66),(xn+.10,0,1.65),.085,(.72,.72,.72)); 
for sd in(1,-1): strut((xn+.12,sd*.10,2.1),(xn+1.15,sd*.42,2.85),.055); b.tint=STR; b.bar((xn-.18,sd*.07,.80),(xn-.42,sd*.05,1.22),.05,.09,'jetsteel'); b.bar((xn-.42,sd*.05,1.22),(xn-.10,sd*.07,1.68),.05,.09,'jetsteel'); b.tint=(.50,.51,.50); b.fan('jetgrey',[(xn-1.0,sd*.62,2.62),(xn+.95,sd*.62,2.72),(xn+.85,sd*.74,2.18),(xn-.85,sd*.74,2.10)],(xn,sd*5,2.4),two=True)
b.tint=(.012,.012,.013); b.box('jetblk',(xn,0,2.72),(2.0,1.2,.10),None,.01); b.tint=(.62,.62,.62); b.lathe('jetsteel',(xn+.27,0,1.5),(1,0,0),[(0,.09),(.07,.10),(.075,0)],14)
CG=(.13,.13,.135)
def bogie(name,xc,yc,sd,top,lean=(0,0),brace=()):
    for i,dx in enumerate((.735,-.735)):
        for j,dy in enumerate((.56,-.56)): wheelx('R'+name[1]+(str(i*2+j+(4 if name[0]=='B' else 0)) if i*2+j+(name[0]=='B') else ''),xc+dx,yc+dy,1 if dy>0 else -1,n=24)
        strut((xc+dx,yc-.52,.62),(xc+dx,yc+.52,.62),.07); b.tint=(.30,.30,.30); [b.lathe('jetsteel',(xc+dx,yc+q*.27,.62),(0,q,0),[(-.02,.20),(.10,.20),(.12,.15),(.12,0)],14) for q in(1,-1)]
    b.tint=STR; b.bar((xc-.86,yc,.64),(xc+.86,yc,.64),.17,.24,'jetsteel',bev=.04); T_p=V((xc+lean[0],yc+lean[1],top)); B_p=V((xc,yc,.70)); M_=B_p.lerp(T_p,.40); strut(B_p,M_,.105,(.68,.68,.68),n=14); strut(M_,T_p,.165,n=14); b.tint=(.33,.33,.33); d=(T_p-B_p).normalized(); b.lathe('jetsteel',M_,d,[(-.06,.0),(-.06,.185),(.05,.185),(.07,.165)],14); b.lathe('jetsteel',B_p.lerp(T_p,.72),d,[(-.05,.165),(-.04,.19),(.04,.19),(.05,.165)],14)
    b.tint=STR; k=V((-.42,0,1.18)); [b.bar(B_p+V((-.14,q*.07,.05)),V((xc,yc,0))+k+V((0,q*.05,0)),.05,.10,'jetsteel') for q in(1,-1)]; [b.bar(V((xc,yc,0))+k+V((0,q*.05,0)),M_+V((-.12,q*.07,.05)),.05,.10,'jetsteel') for q in(1,-1)]
    for p,q,r in brace: strut(V((xc,yc,0))+V(p),V((xc,yc,0))+V(q),r)
    b.tint=(.05,.05,.05); b.rod([T_p+V((.18,.05,-.1)),M_+V((.22,.05,.1)),M_+V((.20,.12,-.4)),B_p+V((.4,.10,.18))],.018,m='jetblk',n=5)
    a,c=1.78,1.20 # the cage that keeps people away from the wheels
    cs=[(xc+a,yc+c),(xc-a,yc+c),(xc-a,yc-c),(xc+a,yc-c)]; b.tint=CG
    for z in(.16,.55,.93,1.29):
        for p,q in zip(cs,cs[1:]+cs[:1]): b.bar((p[0],p[1],z),(q[0],q[1],z),.045,.045,'jetsteel')
    for p,q in zip(cs,cs[1:]+cs[:1]):
        for t in(0,.5): b.bar((lerp(p[0],q[0],t),lerp(p[1],q[1],t),.13),(lerp(p[0],q[0],t),lerp(p[1],q[1],t),1.31),.045,.045,'jetsteel',up=(1,0,0))
xw,xb_=X(-30.3),X(-33.37)
for sd,q in((1,'L'),(-1,'R')):
    bogie('R'+q,xw,sd*5.5,sd,4.25,(1.35,sd*-.04),[((.25,-sd*.05,1.9),(1.85,-sd*3.3,3.75),.09),((.85,-sd*.05,3.0),(1.85,-sd*2.6,3.8),.07),((.45,0,2.4),(-.5,-sd*3.6,3.75),.06)])
    bogie('B'+q,xb_,sd*1.92,sd,3.8,(.05,0),[((.0,0,1.6),(1.45,-sd*.3,3.4),.085),((.0,0,1.6),(-1.1,sd*.1,3.5),.07),((.05,0,1.9),(.1,-sd*1.3,2.95),.06)])

# ================================================================ sound: hanging boxes on both sides... the wall under the belly
def tiltz(x,z): return z-TH*x
for sd in(1,-1):
    for x in(-9.2,-18.1):
        zb=tiltz(x,6.96); y0=Y(x,6.96); xc=X(x); b.tint=RAIL; b.box('jetpaint',(xc,sd*(y0+.02),zb),(.22,.10,.42),None,.01); b.bar((xc,sd*(y0),zb+.10),(xc,sd*(y0+1.02),zb+.10),.10,.12,'jetpaint'); b.bar((xc,sd*(y0+.02),zb-.45),(xc,sd*(y0+.62),zb+.06),.06,.06,'jetpaint',up=(1,0,0)); b.tint=(.06,.06,.065); yc=sd*(y0+.94)
        for q in(-.05,.05): b.bar((xc+q,yc,zb+.05),(xc+q,yc,zb-.62),.02,.05,'jetsteel',up=(1,0,0))
        R=Matrix.Rotation(pi if sd>0 else 0,3,'Z')
        for i,(h,t) in enumerate(((.78,.0),(.62,.32))): 
            RR=Matrix.Rotation(sd*0+0,3,'X')@R@Matrix.Rotation(t,3,'X'); cab((xc,yc-sd*.09*i,zb-1.02-.70*i),.92,.62,h,RR,2 if i==0 else 1)
        b.tint=(.05,.05,.05); b.bar((xc-.5,yc,zb-.60),(xc+.5,yc,zb-.60),.10,.04,'jetsteel')
x0,x1=X(-13.9),X(-9.6) # subs: a row of boxes on a frame, two high, facing both sides
for sd in(1,-1):
    for i in range(4):
        for j in range(3): cab((lerp(x0,x1,(i+.5)/4),sd*.62,.62+.545*j),1.05,1.15,.53,Matrix.Rotation(pi if sd>0 else 0,3,'Z'),1)
b.tint=(.16,.16,.165)
for y in(-1.22,0,1.22): b.bar((x0-.1,y,.27),(x1+.1,y,.27),.08,.16,'jetsteel')
for x in np.linspace(x0,x1,5): b.bar((x,-1.25,.20),(x,1.25,.20),.08,.10,'jetsteel')
for x in(x0+.3,x1-.3):
    for sd in(1,-1): b.tint=(.52,.40,.03); b.fan('jetpaint',[(x-.03,sd*1.26,.3),(x+.03,sd*1.26,.3),(x+.33,sd*1.75,2.55),(x+.27,sd*1.75,2.55)],(x,0,1),two=True)
    b.tint=(.14,.14,.145); b.bar((x,-1.2,2.10),(x,1.2,2.10),.08,.08,'jetsteel'); [strut((x,q*.9,2.1),(x,q*.9,2.6),.03,(.2,.2,.2),n=6) for q in(1,-1)]
# ================================================================ stairs at the back (plane level again)
b.tilt=True; WH2=(.80,.80,.785)
def bw(a,c,w=.05,h=None,up=(0,0,1)): b.tint=WH2; b.bar(a,c,w,h or w,'jetpaint',up=up,bev=.004)
def loop(p,d,r=.20,h=.55): # rounded end of a handrail
    p,d=V(p),V(d).normalized(); b.tint=WH2; b.rod([p]+[p+d*(r*1.2*math.sin(t))-Z_*(h/2*(1-math.cos(t))) for t in np.linspace(0,pi,9)[1:]],.024,m='jetpaint',n=6)
RT=ZD+1.13
for sd in(1,-1): # platforms left and right
    y0,y1=1.44,yf-.06; xr=XR+.02; xf=-38.7
    for h in(ZD+.62,RT): bw((xr,sd*y0,h),(xr,sd*y1,h)); bw((xr,sd*y1,h),(xf,sd*(y1+.02),h)); bw((xr if sd>0 else xf-1.0,sd*y0,h),(xf-.15,sd*y0,h))
    for x,y in((xr,y0),(xr,y1),(xf,y1),(xf-.15,y0),(xr,(y0+y1)/2)): bw((x,sd*y,ZD-.1),(x,sd*y,RT),up=(1,0,0))
for h in(ZD+.62,RT): bw((-38.85,-1.44,h),(-38.85,1.44,h))
bw((-38.85,0,ZD),(-38.85,0,RT),up=(1,0,0))
def flight(a,c,wv,n,rail=1.0,sides=(1,-1)): # stairs from a (top) to c (foot); wv = half the width as a vector
    a,c,wv=V(a),V(c),V(wv); d=c-a; f=V((d.x,d.y,0)).normalized()
    for q in(1,-1): b.tint=WH2; b.bar(a+wv*q-Z_*.10,c+wv*q-Z_*.04,.05,.26,'jetpaint')
    for i in range(1,n): p=a.lerp(c,i/n); b.tint=(.62,.62,.61); b.box('jetpaint',p,(.28,2*wv.length-.04,.045),Matrix((f,Z_.cross(f),Z_)).transposed(),.004); b.tint=WH2; b.box('jetpaint',p+f*.13-Z_*.02,(.02,2*wv.length-.04,.07),Matrix((f,Z_.cross(f),Z_)).transposed(),.003)
    for q in sides:
        o=wv*(1.04*q); A,C_=a+o+f*.10,c+o-f*.10; bw(A+Z_*rail,C_+Z_*rail); bw(A+Z_*(rail*.5),C_+Z_*(rail*.5),.04)
        k=max(3,round(d.length/1.15))
        for i in range(k+1): p=A.lerp(C_,i/k); bw(p-Z_*.12,p+Z_*rail,.045,up=tuple(f))
        loop(A+Z_*rail,-f); loop(C_+Z_*rail,f)
flight((-39.95,-1.30,ZD),(-39.95,.95,ZL+.02),(.46,0,0),10)
zg=lambda x:TH*x # the ground in the plane's own level
b.tint=(.60,.60,.59)
flight((XR-.02,1.30,ZL),(-44.15,1.30,zg(-44.15)+.10),(0,.52,0),15)
for sd in(1,-1): # wheels and props of the loose stairs
    for x in(-41.95,-43.05): 
        g=zg(x); y=1.30+sd*.46; bw((x+.12,y,g+.86+(x+43.05)*.95),(x,y,g+.16),.05,up=(1,0,0)); b.tint=(.10,.10,.10); b.lathe('jetrub',(x,y,g+.125),(0,1,0),[(-.035,0),(-.035,.09),(-.025,.125),(.025,.125),(.035,.09),(.035,0)],16); b.tint=(.32,.10,.06); b.lathe('jetpaint',(x,y,g+.125),(0,1,0),[(-.04,0),(-.04,.07),(.04,.07),(.04,0)],12)
    bw((-41.95,1.30+sd*.46,zg(-42)+.35),(-43.05,1.30+sd*.46,zg(-43)+.35),.04)
b.tint=(.50,.03,.02); b.lathe('jetpaint',(-43.0,1.95,zg(-43)+.45),Z_,[(0,0),(0,.07),(.32,.07),(.38,.03),(.42,.03),(.42,0)],12) # fire extinguisher
def text(t,o,u,h,tint,m='jetblk',face=None): # letters cut from Blender's own font
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.align_x='CENTER'; c.align_y='CENTER'; c.size=h; c.resolution_u=2; c.space_line=.95; ob=bpy.data.objects.new('t',c); sc.collection.objects.link(ob); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); o,u=V(o),V(u); vs=[o+u*v.co.x+Z_*v.co.y for v in me.vertices]; F=[tuple(p.vertices) for p in me.polygons]; bpy.data.objects.remove(ob); b.tint=tint; b.add(m,vs,F,smooth=False)
    q=[vs[i] for i in F[0]]; f=face
    if (q[1]-q[0]).cross(q[2]-q[0]).dot(V(f))<0: b.p[m][1][-len(F):]=[g[::-1] for g in b.p[m][1][-len(F):]]
for y,t in((2.12,'Enter At\nOwn Risk'),(-1.92,'You Will\nBe Filmed')): b.tint=(.78,.55,.05); b.box('jetsign',(XR-.03,y,ZD+.86),(.012,.80,.62),None,.003); text(t,(XR-.0375,y,ZD+.86),(0,-1,0),.17,(.02,.02,.02),'jetsign',(-1,0,0))
# ================================================================ the tow tractor in front: its own object, so it can turn
b2=J(); b2.tilt=False; YEL=(.68,.255,.008); bb=b; b=b2
xt=lambda x:x # own zero: middle of its rear axle... metres forward of the tow point
def yb(c,s,R=None,bev=.02,t=YEL,m='jetyel'): b.tint=t; b.box(m,c,s,R,bev)
L0=1.05 # rear end, forward of the nose gear
FX,RX=L0+4.35,L0+1.35
yb((L0+2.55,0,.82),(5.0,1.05,.42),t=(.10,.10,.10),m='jetsteel'); yb((L0+5.42,0,.86),(.24,2.80,.66),bev=.03) # chassis, front plate
for sd in(1,-1):
    prof=[(FX+1.08,.62),(FX+1.08,1.20),(FX+.62,1.62),(FX-.30,1.66),(FX-.72,1.20),(FX-.66,.62)] # wing over the front wheel
    ins=[(FX+.62,.62),(FX+.60,1.02),(FX+.30,1.28),(FX-.30,1.28),(FX-.55,1.02),(FX-.55,.62)]
    for y in(1.36,.72): 
        for k in range(5): b.tint=YEL; b.fan('jetyel',[(prof[k][0],sd*y,prof[k][1]),(prof[k+1][0],sd*y,prof[k+1][1]),(ins[k+1][0],sd*y,ins[k+1][1]),(ins[k][0],sd*y,ins[k][1])],(FX,sd*(0 if y>1 else 9),1))
    for k in range(5): b.tint=(.60,.33,.07) if k==1 else YEL; b.fan('jetyel',[(prof[k][0],sd*.72,prof[k][1]),(prof[k+1][0],sd*.72,prof[k+1][1]),(prof[k+1][0],sd*1.36,prof[k+1][1]),(prof[k][0],sd*1.36,prof[k][1])],(FX,sd,1.)); b.tint=(.05,.045,.04); b.fan('jetblk',[(ins[k][0],sd*.72,ins[k][1]),(ins[k+1][0],sd*.72,ins[k+1][1]),(ins[k+1][0],sd*1.36,ins[k+1][1]),(ins[k][0],sd*1.36,ins[k][1])],(FX,sd,9.) if k==2 else (FX+(5 if k<2 else -5),sd,1.5) if 0 else (FX,sd,3 if k in(1,2,3) else 1))
    yb((L0+1.35,sd*1.16,1.18),(2.5,.42,.10),t=YEL); yb((L0+.16,sd*1.16,.86),(.12,.42,.60)); yb((L0+2.62,sd*1.10,.86),(.75,.50,.80)) # rear wing, step box
    yb((FX+.86,sd*1.02,1.47),(.10,.22,.20),t=(.045,.045,.045),m='jetblk'); b.tint=(1,1,1); b.box('jetlamp',(FX+.918,sd*1.02,1.47),(.012,.17,.15),None,.004)
    for z in(1.0,1.28): b.tint=(.35,.15,.02); b.box('jetsteel',(L0+2.70,sd*1.37,z-.2),(.30,.05,.04),None,.005)
    for x in(FX+.9,FX+.3): b.tint=(.30,.16,.05); b.lathe('jetsteel',(x,sd*1.05,1.645 if x<FX+.5 else 1.36),Z_,[(0,.03),(.03,.03),(.03,0)],8)
# bonnet and grille
yb((FX+.22,0,1.52),(1.30,1.34,1.12),bev=.05); b.tint=(.030,.027,.022); b.box('jetblk',(FX+.875,0,1.50),(.02,1.12,.92),None,.004)
for i in range(26): b.tint=(.20,.11,.04); b.box('jetsteel',(FX+.893,-.54+i*.0432,1.50),(.022,.012,.90),None,.002)
yb((FX+.89,0,1.99),(.05,1.30,.07)); yb((FX+.89,0,1.01),(.05,1.30,.08)); [yb((FX+.89,q*.62,1.5),(.05,.07,1.0)) for q in(1,-1)]
yb((FX+.18,0,2.085),(1.16,1.16,.02),t=(.52,.40,.24),bev=.005)
b.tint=(.07,.06,.055); b.box('jetsteel',(FX+1.24,0,.74),(.14,.30,.26),None,.04); b.lathe('jetsteel',(FX+1.25,0,.74),(1,0,0),[(0,.09),(.14,.09),(.14,.05),(.0,.05)],14)
for q in(1,-1): b.tint=(.02,.02,.02); b.lathe('jetblk',(FX+1.185,q*.02+.62*q,1.02),(1,0,0),[(0,.035),(.012,.035),(.012,0)],10); b.tint=(.58,.42,.20); b.box('jetyel',(FX+1.187,q*.95,.98),(.004,.42,.10),None,.001)
# cab: posts, roof, glass
cx0,cx1=L0+2.10,FX-.42; zb0,zb1=1.30,2.70; cw=1.16
yb(((cx0+cx1)/2,0,1.32),(cx1-cx0,2*cw,.72),bev=.03); yb(((cx0+cx1)/2-.02,0,2.70),(cx1-cx0+.16,2*cw+.10,.09),bev=.03)
for sd in(1,-1):
    for x,x2 in((cx1-.03,cx1-.16),(cx0+.03,cx0+.03),((cx0+cx1)/2+.42,(cx0+cx1)/2+.36)): b.tint=YEL; b.bar((x,sd*(cw-.04),1.64),(x2,sd*(cw-.07),2.68),.07,.09,'jetyel',up=(1,0,0))
    for (a,c) in((cx0+.08,(cx0+cx1)/2+.36),((cx0+cx1)/2+.46,cx1-.12)): b.tint=(.10,.12,.12); b.fan('jetglass',[(a,sd*(cw-.05),1.74),(c,sd*(cw-.05),1.74),(c-(.08 if c>cx1-.3 else 0),sd*(cw-.08),2.62),(a,sd*(cw-.08),2.62)],((cx0+cx1)/2,0,2.2))
    b.tint=(.42,.20,.015); b.box('jetyel',((cx0+cx1)/2-.1,sd*(cw+.006),1.33),(.92,.012,.60),None,.004); b.tint=(.05,.05,.05); b.box('jetblk',(cx0+.35,sd*(cw+.02),1.50),(.14,.02,.04),None,.004)
for q in(1,-1): b.tint=(.10,.12,.12); b.fan('jetglass',[(cx1-.02,q*.05,1.76),(cx1-.02,q*(cw-.11),1.76),(cx1-.14,q*(cw-.13),2.62),(cx1-.14,q*.05,2.62)],(cx0,0,2.2))
b.tint=YEL; b.bar((cx1-.02,0,1.66),(cx1-.15,0,2.68),.06,.07,'jetyel',up=(1,0,0)); b.tint=(.05,.05,.052); b.box('jetblk',(cx0+.02,0,2.15),(.04,2*cw-.1,1.0),None,.01)
b.tint=(.04,.04,.042); b.torus('jetblk',(cx1-.42,.55,1.98),(.7,0,.7),.20,.016,18,5); b.box('jetblk',(cx0+.50,.55,1.86),(.50,.55,.14),None,.04); b.box('jetblk',(cx0+.28,.55,2.10),(.12,.52,.46),None,.04)
# dark generator box with louvres behind the cab
yb((L0+1.02,0,2.02),(1.72,1.86,1.52),t=(.045,.05,.052),m='jetpaint',bev=.03)
for sd in(1,-1):
    for i in range(9): b.tint=(.09,.095,.10); b.box('jetpaint',(L0+.78,sd*.94,1.62+i*.10),(.62,.03,.05),Matrix.Rotation(sd*.5,3,'X'),.003)
    b.tint=(.6,.6,.6); b.box('jetpaint',(L0+1.45,sd*.935,2.45),(.14,.006,.18),None,.001)
b.tint=(.14,.14,.14); b.bar((0.10,0,.66),(L0+.35,0,.78),.14,.14,'jetsteel'); [b.bar((.05,q*.32,.62),(L0*.75,0,.72),.07,.07,'jetsteel') for q in(1,-1)]
for sd in(1,-1):
    for x in(FX,RX): tyre(b,(x,sd*1.08,.60),sd,.60,.36,rim=(.46,.24,.03),n=24,gro=3)
b=bb # parked: no tractor in front
empty('steer',(X(-3.3),.55,tiltz(-3.3,8.55)))

# ================================================================ cockpit, as in the photo of the pilots' seats: cream walls and posts, dark panel, control column. Seen from the driver's seat
b.tilt=True; CRM=(.86,.83,.72); PO=V((0,0,0))
SW=[[(-2.56,8.97),(-2.73,9.38),(-3.01,9.38),(-3.13,8.91)],[(-3.19,8.89),(-3.1,9.40),(-3.51,9.41),(-3.72,8.86)]]
def inpoly(q,x,z):
    s=[]
    for (a,c),(d,e) in zip(q,q[1:]+q[:1]): s.append((d-a)*(z-c)-(e-c)*(x-a)); 
    return all(v>=0 for v in s) or all(v<=0 for v in s)
CX=np.linspace(-.95,-4.7,94); za=[8.05]+list(np.linspace(8.72,9.62,31)); 
def cang(x): 
    T=float(JS.T_(x)); L_=[]
    for z in za: L_.append(Az(x,min(z,T-.02)))
    a=L_[-1]; return L_+[a+(pi/2-a)*(i+1)/5 for i in range(5)]
CR=[cang(x) for x in CX]
for sd in(1,-1):
    G_=[];Nn=[];nv=len(CR[0])
    for x,A in zip(CX,CR):
        for a in A: n=N(x,a); p=P(x,a)-n*.085; p[2]=max(p[2],8.02); p[1]=max(p[1],0); G_.append(m2(p,sd)); Nn.append(tuple(-c for c in m2(n,sd)))
    F=[]
    for i in range(len(CX)-1):
        for j in range(nv-1):
            c=[P(CX[i+q],CR[i+q][j+w]) for q in(0,1) for w in(0,1)]; m_=sum(c)/4; 
            if any(inpoly(q,m_[0],m_[2]) for q in SW): continue
            if 8.87<m_[2]<9.52 and .0<=m_[1]<1.58 and m_[0]>-2.75: continue
            f=(i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1); vs=[V(G_[k]) for k in f]
            if (vs[2]-vs[0]).cross(vs[3]-vs[1]).length<1e-6: continue
            F.append(f if (vs[2]-vs[0]).cross(vs[3]-vs[1]).dot(V(Nn[f[0]]))>0 else f[::-1])
    b.tint=CRM; b.add('jetcock',G_,F,nor=Nn)
    def ins(x,z,o=.10): a=Az(x,z); return V(m2(P(x,a)-N(x,a)*o,sd))
    # straight posts and rails, broad and flat as in the photo, with a dark rubber seal and screws along them
    def beam(A,D,wd,dp,nn,m='jetcock',t=CRM,bv=.022,ext=.03):
        A=V(A); D=V(D); dd=(D-A).normalized(); n=V(nn); n=(n-dd*n.dot(dd)).normalized(); b.tint=t; b.bar(A-dd*ext,D+dd*ext,wd,dp,m,up=tuple(n),bev=bv); return A,D,dd,n
    def seal(cs,nn): # thin dark line on the glass side of a frame
        for A,D in zip(cs,cs[1:]+cs[:1]): beam(A,D,.030,.030,nn,'jetblk',(.03,.03,.032),.004,.0)
    for q in SW:
        nn=tuple(-c for c in m2(N(sum(p[0] for p in q)/4,Az(sum(p[0] for p in q)/4,9.14)),sd)); cs=[ins(x,z,.10) for x,z in q]
        beam(cs[0],cs[3],.13,.10,nn); beam(cs[1],cs[2],.12,.10,nn)
        A,D,dd,n=beam(cs[0],cs[1],.115,.12,nn,ext=.05); b.tint=(.30,.29,.26)
        beam(cs[3],cs[2],.115,.12,nn,ext=.05)
        for k in range(5): b.lathe('jetsteel',A+(D-A)*(.12+.19*k)+n*.062,n,[(0,.008),(.003,.006),(.003,0)],6)
        m_=sum(cs,V())/4; seal([c+(m_-c).normalized()*.085 for c in cs],nn)
    def fi(y,z,o=.10): x=onhull(y,z); a=Az(x,z); return V(m2(P(x,a)-N(x,a)*o,sd))
    q=[(.045,8.90),(1.60,8.86),(1.42,9.50),(.045,9.53)]; cs=[fi(*p) for p in q]; nn=(-1,-.25*sd,-.35)
    beam(cs[0],cs[1],.16,.12,nn,ext=.05); beam(cs[3],cs[2],.15,.13,nn,ext=.05); A,D,dd,n=beam(cs[1],cs[2],.17,.12,nn,ext=.05)
    for k in range(5): b.tint=(.30,.29,.26); b.lathe('jetsteel',A+(D-A)*(.12+.19*k)+n*.062,n,[(0,.008),(.003,.006),(.003,0)],6)
    if sd>0: beam((cs[0][0],0,cs[0][2]),(cs[3][0],0,cs[3][2]),.15,.12,(-1,0,-.35),ext=.05)
    m_=sum(cs,V())/4; seal([c+(m_-c).normalized()*.10 for c in cs],nn)
    b.tint=CRM
    b.tint=(.52,.50,.43); b.bar((-2.3,sd*1.62,8.52),(-4.6,sd*1.95,8.52),.42,.10,'jetcock',bev=.02); b.bar((-2.3,sd*1.50,8.25),(-4.6,sd*1.80,8.25),.10,.55,'jetcock',bev=.01)
    for x in(-2.9,-3.5): b.tint=(.05,.05,.05); b.box('jetblk',(x,sd*(1.405-(x+2.9)*.13),8.32),(.24,.012,.16),Matrix.Rotation(-sd*.13,3,'Z'),.003)
b.tint=(.40,.36,.27); b.fan('jetcock',[(-1.2,-1.7,8.03),(-1.2,1.7,8.03),(-4.7,1.9,8.03),(-4.7,-1.9,8.03)],(-3,0,5)); b.tint=(.42,.41,.37); b.fan('jetcock',[(-4.7,-2.2,8.0),(-4.7,2.2,8.0),(-4.7,1.9,9.6),(-4.7,.9,10.2),(-4.7,-.9,10.2),(-4.7,-1.9,9.6)],(-9,0,9))
RP=Matrix.Rotation(.18,3,'Y'); PN=RP@V((-1,0,0)); PU=RP@V((0,0,1)); PC=V((-2.28,0,8.52))-V((.0,0,0)); pp=lambda y,h,o=.034:PC+V((0,y,0))+PU*h+PN*o
b.tint=(.026,.026,.028); b.bar((-2.14,-1.36,8.83),(-2.14,1.36,8.83),.50,.045,'jetblk',bev=.02) # glare shield, straight in the middle, arched over each pilot's dials
for y0 in(-.62,.62):
    A_=[V((-2.36,y0+.50*math.cos(t),8.775+.115*math.sin(t))) for t in np.linspace(pi,0,13)]
    for p,q in zip(A_,A_[1:]): b.bar(p,q,.17,.022,'jetblk',up=(0,-(q-p)[2],(q-p)[1]),bev=.006)
b.tint=(.050,.055,.062); b.box('jetblk',(-2.40,0,8.80),(.07,.62,.115),None,.012)
for k in range(9): b.tint=(.020,.022,.026); b.box('jetglass',(-2.438,-.26+k*.065,8.818),(.008,.048,.034),None,.002); b.tint=(.45,.45,.43); b.lathe('jetsteel',(-2.436,-.26+k*.065,8.772),(-1,0,0),[(0,.011),(.018,.009),(.018,0)],8)
b.tint=(.105,.115,.130); b.box('jetblk',PC,(.06,2.6,.56),RP,.01)
for y in(-1.0,-.33,.33,1.0): b.tint=(.06,.065,.075); b.box('jetblk',pp(y,0,.032),(.006,.008,.52),RP,.001)
def dial(y,h,r,face): # a round instrument: rim, black face, white scale and hand; without face the empty hole it left, as in the photo
    c=pp(y,h); b.tint=(.17,.18,.195); b.tube('jetsteel',[c+V((0,1,0))*(r*math.cos(t))+PU*(r*math.sin(t))+PN*.006 for t in np.linspace(0,2*pi,17)[:-1]],.0065,5,closed=True)
    b.tint=(.006,.006,.007); b.lathe('jetblk',c+PN*.001,PN,[(.002,r),(.002,0)],16)
    if not face: return
    b.tint=(1,1,1)
    for k in range(11):
        t=-.75*pi+k*.15*pi+pi/2; d=V((0,1,0))*math.cos(t)+PU*math.sin(t); b.bar(c+d*r*.74+PN*.0045,c+d*r*.92+PN*.0045,.005 if k%5 else .009,.002,'jetlamp',up=tuple(PN),bev=0)
    t=rr(-.7*pi,.7*pi)+pi/2; d=V((0,1,0))*math.cos(t)+PU*math.sin(t); b.bar(c-d*r*.2+PN*.006,c+d*r*.70+PN*.006,.008,.002,'jetlamp',up=tuple(PN),bev=0)
for y0 in(-.665,.665):
    for i in range(4):
        for j in range(2): dial(y0+(i-1.5)*.150,.125-j*.150,.060,(i+j*3+(y0>0))%4!=1)
    for i in range(3): dial(y0+(i-1)*.12,-.155,.042,i==1)
for i in range(4):
    for j in range(3): dial((i-1.5)*.125,.150-j*.120,.044,(i*2+j)%5!=3)
for y,h,e_ in((.93,-.12,-.05),(-.40,.10,-.10),(.52,-.03,.13),(-.86,-.02,.06),(.40,-.10,-.06),(.76,.12,.10)): # wires that hang out where instruments were taken
    for k in range(3): b.tint=[(.55,.42,.03),(.45,.05,.03),(.50,.50,.48)][k]; q=k*.012; b.rod([pp(y+q,h),pp(y+q+e_*.3,h-.02,.09),pp(y+q+e_*.7,h-.10-.02*k,.10),pp(y+q+e_,h-.17-.03*k,.05)],.0042,m='jetrub',n=4)
b.tint=(.10,.11,.13); b.box('jetblk',(-2.82,0,8.34),(1.05,.46,.52),Matrix.Rotation(.20,3,'Y'),.03)
for i in range(4): b.tint=(.55,.55,.53); b.bar((-2.84,-.13+i*.087,8.56),(-2.70,-.13+i*.087,8.74),.035,.02,'jetsteel',up=(0,1,0)); b.box('jetsteel',(-2.70,-.13+i*.087,8.76),(.05,.06,.04),None,.01)
for i in range(18): b.tint=random.choice([(.6,.6,.58),(.5,.08,.05),(.55,.40,.08),(.2,.2,.2)]); b.box('jetsteel',(rr(-3.22,-2.95),rr(-.19,.19),8.52),(.025,.02,.03),None,.003)
for sd in(1,-1): # columns, seats, headset hook
    y=sd*.56; b.tint=(.30,.31,.33); b.rod([(-2.55,y,8.03),(-2.58,y,8.12),(-2.72,y,8.62)],.045,m='jetsteel',n=10); b.tint=(.50,.48,.40); b.lathe('jetcock',(-2.55,y,8.03),Z_,[(0,.17),(.05,.15),(.09,.07)],16)
    if sd<0: b.tint=(.03,.03,.033); b.box('jetblk',(-2.76,y,8.66),(.08,.13,.10),Matrix.Rotation(-.35,3,'Y'),.02); b.rod([(-2.80,y-.20,8.80),(-2.80,y-.21,8.70),(-2.80,y-.14,8.62),(-2.79,y,8.64),(-2.80,y+.14,8.62),(-2.80,y+.21,8.70),(-2.80,y+.20,8.80)],.017,m='jetblk',n=7)
    b.tint=(.07,.08,.10)
    if sd<0: b.box('jetblk',(-3.62,y,8.42),(.52,.50,.12),None,.05); b.box('jetblk',(-3.92,y,8.80),(.12,.48,.72),Matrix.Rotation(-.12,3,'Y'),.05); b.box('jetblk',(-3.98,y,9.24),(.09,.26,.18),None,.04); b.tint=(.25,.25,.26); b.box('jetsteel',(-3.62,y,8.20),(.30,.30,.34),None,.02)
b.tint=(.09,.095,.10); b.box('jetblk',(-3.35,0,9.86),(1.0,.62,.05),Matrix.Rotation(-.10,3,'Y'),.02)
for i in range(6):
    for j in range(5): b.tint=random.choice([(.5,.5,.48),(.4,.4,.4),(.5,.35,.08)]); b.lathe('jetsteel',(-3.75+i*.15,-.22+j*.11,9.835-.10*(i*.15-.4)),(0,0,-1),[(0,.010),(.022,.008),(.022,0)],5)
# the captain's yoke turns with the wheels: its own small object
st_=bpy.data.objects['steer']; pw=V((-2.78+SH,.56,8.70+TH*2.78)); st_.location=pw; axv=V((-.93,0,.37)).normalized(); st_.rotation_euler=axv.to_track_quat('Z','Y').to_euler(); bb=b; b=J(); b.tilt=False
b.tint=(.03,.03,.033); b.box('jetblk',(0,0,.02),(.12,.16,.07),None,.02)
UPL=st_.rotation_euler.to_matrix().inverted()@V((0,0,1)); UPL.z=0; UPL.normalize(); SDL=V((0,0,1)).cross(UPL)
b.rod([SDL*q+UPL*w+Z_*.02 for q,w in((-.20,.13),(-.215,.03),(-.15,-.06),(-.05,-.02),(.05,-.02),(.15,-.06),(.215,.03),(.20,.13))],.017,m='jetblk',n=8); b.tint=(.5,.5,.5); b.box('jetsteel',Z_*.06,(.06,.05,.006),None,.002)
b.make('yoke',parent=st_); b=bb
b.make('body'); L=np.array([tuple(p)[:3]+(4.,) for p in LED],np.float32); np.save('out/jet_led.npy',L)
from collections import Counter; C=Counter()
for o in bpy.data.objects:
    if o.type=='MESH': C[o.data.materials[0].name]+=sum(len(p.vertices)-2 for p in o.data.polygons)
print('TRIS',sum(C.values()),dict(C),'LED',len(LED)); bpy.ops.wm.save_as_mainfile(filepath='out/big747_raw.blend')
