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
