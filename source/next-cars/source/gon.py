# Gon KiRin, the Light Dragon (Ryan C. Doyle and Teddy Lo, 2010): scrap steel dragon on a 1963 Dodge W300. +x forward, +y left, +z up, metres, 0 = middle of the truck's wheels on the ground.
# Measured from four photos solved together (gfit.py), head from ghead.py, outlines of the skull drawn over the Maker Faire photo (gonhead.py).
from kit import *
from mathutils.geometry import delaunay_2d_cdt
import gonhead as gh
random.seed(9); rg=np.random.default_rng(5); PT=pickle.load(open('gfit.pkl','rb'))[1]
for n_,kw in dict(gonrust=dict(tex='gonrust_c.jpg',nor='gonrust_n.jpg',rough=.62,metal=.45),gonleafrust=dict(tex='gonleaf_c.jpg',nor='gonleaf_n.jpg',rough=.5,metal=.25),gontyre=dict(tex='gontyre_c.jpg',nor='gontyre_n.jpg',rough=.86),gonpanpaint=dict(tex='gonpan_c.jpg',rough=.7),gonmesh=dict(tex='gonpan_c.jpg',rough=.65,metal=.2),gonpaint=dict(rough=.55,metal=.15),gonsteel=dict(rough=.5,metal=.6),gondark=dict(rough=.8,metal=.1),gonled=dict(rough=.5),gonlamp=dict(rough=.35),gonclaw=dict(rough=.75),gonrub=dict(rough=.9)).items(): M[n_]=mat(n_,(1,1,1),**kw)
class D(H):
    wf=None
    def add(s,m,v,f,uv=None,smooth=True): super().add(m,[s.wf(p) for p in v] if s.wf else v,f,uv,smooth)
def W1(p): x,y,z=p; return V((float(it(x,[-6,-5.8,-4.5,-3.9,-3,-1.775,-1.1,0,.6,1.2,1.775,2.2,2.7,3.5],[-5.5,-5.3,-4.2,-3.7,-2.92,-1.775,-1.2,-.12,.5,1.1,1.72,2.07,2.62,3.42])),y*float(it(z,[1.6,2.9],[1,.82])),z*1. if z<.45 else float(it(z,[.45,.5,.93,1.6,2.93,3.6,9],[.45,.48,.83,1.43,2.70,3.40,8.8]))))
def W2(p): x,y,z=p; return V((1.143*x-.024*z-.312,y*float(it(abs(y),[.2,.9,1.3],[1.35,.87,.85])),.01*x+1.077*z-.162))
b=D(); b.wf=W1; hd=D(); LED=[]; X_=V((1,0,0)); Z_=V((0,0,1))
RED=(.62,.30,.25); BRN=(.40,.30,.27); BLK=(.045,.043,.042); GREY=(.22,.21,.20); TEND=(.115,.055,.055); LEDC=(.40,.385,.36)
j3=lambda s:V((rr(-s,s),rr(-s,s),rr(-s,s)))
def led(P,n=4,r=.0065,w=1.,B=None,closed=False,step=.11): # a rope of light: a grey plastic line by day
    P=[V(p) for p in P]; Q=P+([P[0]] if closed else []); L=[0]; B=B or b
    for p,q in zip(Q,Q[1:]): L.append(L[-1]+(q-p).length)
    k=max(2,int(L[-1]/step)); R=[]
    for i in range(k if closed else k+1): x=L[-1]*i/k; i0=min(len(Q)-2,max(0,int(np.searchsorted(L,x))-1)); R.append(Q[i0].lerp(Q[i0+1],(x-L[i0])/max(1e-6,L[i0+1]-L[i0])))
    B=B or b; t=B.tint; B.tint=LEDC; B.tube('gonled',R,r,n,closed=closed); B.tint=t; LED.extend([(*(B.wf(p) if B.wf else p),w*L[-1]/k) for p in R])
def lamp(p,w,W=None): LED.append((*(W(p) if W else p),w)) # hidden small floods that light the insides
def loft(B,m,P,ra,rb=None,n=10,up=Z_,uvs=1,cap=False): # tube with an oval, changing section
    P=[V(p) for p in P]; rb=rb or ra; G=[];U=[];l=0
    for i,p in enumerate(P):
        d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); s=d.cross(V(up)); s=(s if s.length>1e-3 else V((0,1,0))).normalized(); u=s.cross(d); l+=(p-P[i-1]).length if i else 0
        G.append([p+s*math.cos(2*pi*k/n)*ra[i]+u*math.sin(2*pi*k/n)*rb[i] for k in range(n)]); U.append([(l*uvs,k/n) for k in range(n)])
    B.grid(m,G,U,close_v=True)
def sheet(B,P2,holes,W,cr=None,lift=0,tint=(1,1,1),st=30,grid=33,ledw=1.,sides=(1,-1),nz=.0015,edge=True,m='gonrust'): # outline in photo points -> sheet of steel
    O=gh.refine(P2,st); Hs=[gh.refine(h,st) for h in holes]; lo,hi=O.min(0),O.max(0); I=[]; FL=[]
    LS=[]
    for L_,_,w0 in (gh.CRE[cr] if cr else []): # the fold itself and the two lines where its slopes begin
        A_=np.array(L_,float); tg=np.gradient(A_,axis=0); tg/=np.linalg.norm(tg,axis=1)[:,None]; nm=np.stack([-tg[:,1],tg[:,0]],1); LS+=[A_,A_+nm*w0,A_-nm*w0]
    for L_ in LS:
        q0=np.vstack([[p+(q-p)*t for t in np.linspace(0,1,max(2,int(np.linalg.norm(q-p)/20)))[:-1]] for p,q in zip(L_,L_[1:])]); mn=lambda q:min(np.hypot(*(C-q).T).min() for C in [O]+Hs+FL if len(C)); f_=[q for q in q0 if gh.inside(O,q) and not any(gh.inside(h,q) for h in Hs) and mn(q)>13]
        if f_: FL.append(np.array(f_)); I+=[tuple(q) for q in f_]
    FL=[f for f in FL if len(f)]
    for x in np.arange(lo[0],hi[0],grid):
        for y in np.arange(lo[1],hi[1],grid):
            q=(x+rr(-.3,.3)*grid,y+rr(-.3,.3)*grid)
            if gh.inside(O,q) and not any(gh.inside(h,q) for h in Hs) and min(np.hypot(*(C-q).T).min() for C in [O]+Hs+FL)>grid*.6: I.append(q)
    A=np.vstack([O]+Hs+([np.array(I)] if I else [])); E=[];o=0
    for C in [O]+Hs: k=len(C); E+=[(o+i,o+(i+1)%k) for i in range(k)]; o+=k
    vs,_,F,_,_,_=delaunay_2d_cdt([V((float(a),float(c_))) for a,c_ in A],E,[],0,1e-6); vs=np.array([tuple(v) for v in vs])
    F=[f for f in F if (lambda c_:gh.inside(O,c_) and not any(gh.inside(h,c_) for h in Hs))(vs[list(f)].mean(0))]
    Q=gh.lay(vs,W); Q[:,1]+=lift+(gh.crease(vs,cr) if cr else 0); no=len(O)+sum(map(len,Hs)); Q[no:,1]+=rg.normal(0,nz,len(Q)-no); ou,ov=rr(0,1),rr(0,1)
    # facets: cut the sheet where it folds, every facet with its own tone
    F=[tuple(f) for f in F]; fn=[]; 
    for f in F: a_,b_,c_=(Q[i] for i in f[:3]); u_,w_=b_-a_,c_-a_; n_=np.array([u_[1]*w_[2]-u_[2]*w_[1],u_[2]*w_[0]-u_[0]*w_[2],u_[0]*w_[1]-u_[1]*w_[0]]); fn.append(n_/max(1e-9,np.linalg.norm(n_)))
    pa=list(range(len(F))); fi=lambda i:i if pa[i]==i else fi(pa[i]); eg={}
    for i,f in enumerate(F):
        for p_,q_ in zip(f,f[1:]+f[:1]): eg.setdefault((min(p_,q_),max(p_,q_)),[]).append(i)
    if cr:
        for e_ in eg.values():
            if len(e_)==2 and fn[e_[0]]@fn[e_[1]]>math.cos(.20): pa[fi(e_[0])]=fi(e_[1])
        cl=[fi(i) for i in range(len(F))]; tone={c_:rr(.80,1.14) for c_ in sorted(set(cl))}; new={}; Q2=list(Q); vt=[1.]*len(Q); used={}; F2=[]; src=list(range(len(Q)))
        for f,c_ in zip(F,cl):
            g_=[]
            for i in f:
                if i not in used: used[i]=c_; new[(i,c_)]=i; vt[i]=tone[c_]
                if (i,c_) not in new: new[(i,c_)]=len(Q2); Q2.append(Q[i]); vt.append(tone[c_]); src.append(i)
                g_.append(new[(i,c_)])
            F2.append(tuple(g_))
        F=F2; Q0=Q; Q=np.array(Q2); vs=vs[src]
    else: src=list(range(len(Q))); vt=[1.]*len(Q)
    kk=rg.uniform(.95,1.05,len(Q))*np.array(vt); kk[np.array(src)<no]*=.66; gt=np.clip((vs[:,1]-(160 if cr=='S1' else 260 if cr=='S2' else 430))/(330 if cr=='S1' else 260 if cr=='S2' else 340),0,1) if cr in('S1','S2','J1') else None
    for s in sides:
        T0=[V((x,y*s,z)) for x,y,z in Q]; f0=F[0]; nrm=sum(((T0[f[1]]-T0[f[0]]).cross(T0[f[2]]-T0[f[0]]) for f in F),V()); Fs=F if nrm.y*s>0 else [f[::-1] for f in F]
        n0=len(B.t.get(m,[])); B.tint=tint; B.add(m,T0,Fs,[(ou+(x+.2*y)/1.5,ov+z/1.5) for x,y,z in Q]); 
        for i,k_ in enumerate(kk): g_=gt[i] if gt is not None else 0; tt=tuple(a_*(1-g_)+b_*g_ for a_,b_ in zip((.44,.41,.43),(1.0,.76,.50))) if gt is not None else tint; B.t[m][n0+i]=tuple(c_*k_ for c_ in tt)
        if edge:
            o=0
            for C in [O]+Hs: k=len(C); led([V((x,(y+.008)*s,z)) for x,y,z in Q[o:o+k]],w=ledw,B=B,closed=True,step=.085); o+=k
    return Q
def leaf(B,p,d,n,L,Wd,col,curl=.18,m='gonleafrust',K=(7,5),tint=(1,1,1),pw=1.,blade=False): # a pointed scale: root p, runs along d, faces n
    p,d,n=V(p),V(d).normalized(),V(n); n=(n-d*n.dot(d)).normalized(); s=d.cross(n); G=[];U=[]
    for i in range(K[0]+1):
        v=i/K[0]; w=Wd/2*((1-v)**.8 if blade else (1-max(0,(v-.42)/.58)**1.9)*(.80+.20*min(1,v/.3)) if v<1 else 0); R=[];q=[]
        for j in range(K[1]):
            u=j/(K[1]-1)*2-1; R.append(p+d*(L*v)+s*(u*w)+n*(curl*L*(v*v*.55)-Wd*.24*u*u*(1-v*.5)+.02)); q.append(((col+.5+u*.49)/4,1-v))
        G.append(R);U.append(q)
    B.tint=tint; B.grid(m,G,U,flip=True)
sin_=lambda x:max(0.,math.sin(x))
def limb(B,C,R,ns,twist,ln=(.5,1.),lift=(.0,.16),row=None,w=(.15,.23),core=True,up=Z_,fray=.25,seg=.11): # a leg: strips cut from truck tyres wound over a dark core
    P=cat(C,10); Rr=np.array(cat([(r,0,0) for r in R],10))[:,0]; P=[V(p) for p in P]; L=np.concatenate([[0],np.cumsum([(q-p).length for p,q in zip(P,P[1:])])]); LL=L[-1]; fr=[]; u=None
    for i,p in enumerate(P):
        d=(P[min(i+1,len(P)-1)]-P[max(0,i-1)]).normalized(); u=(V(up) if u is None else u); u=(u-d*u.dot(d)); u=(u if u.length>1e-3 else d.orthogonal()).normalized(); fr.append((d,u,d.cross(u)))
    def at(x):
        x=min(max(x,0),LL); i=min(len(P)-2,max(0,int(np.searchsorted(L,x))-1)); t=(x-L[i])/max(1e-6,L[i+1]-L[i]); return P[i].lerp(P[i+1],t),Rr[i]*(1-t)+Rr[i+1]*t,*(fr[i][k].lerp(fr[i+1][k],t).normalized() for k in range(3))
    if core: B.tint=(.035,.033,.032); loft(B,'gondark',P[::2]+[P[-1]],[r*.84 for r in Rr[::2]]+[Rr[-1]*.84],n=9)
    for k in range(ns):
        ph=2*pi*k/ns+rr(-.2,.2); l=rr(*ln)*LL; x0=rr(0,max(1e-6,LL-l)) if k%3 else (0 if k%2 else LL-l); x1=x0+l; tw=twist*rr(.6,1.4)*rr(.8,1); wd=rr(*w); off=rr(*lift); r_=rr(0,1); rw=random.randrange(4) if row is None else row; n=max(5,int(l/seg)); a1,a2,f1,f2=rr(.05,.16),rr(.05,.16),rr(1.5,4),rr(0,6); G=[];U=[]; fe=rr(0,fray) if random.random()<.5 else 0
        for i in range(n+1):
            t=i/n; x=x0+(x1-x0)*t; p,R0,d,e1,e2=at(x); a=ph+tw*x/LL+a1*math.sin(f1*t*3+f2); e=R0*(1+off+.06*math.sin(t*9+f2)); lf=fe*max(0,t-.82)/.18; nn=(e1*math.cos(a)+e2*math.sin(a)); tn=e1*-math.sin(a)+e2*math.cos(a); ro=a2*2.4*math.sin(f2+t*5); nq=(nn*math.cos(ro)+tn*math.sin(ro)); tq=(tn*math.cos(ro)-nn*math.sin(ro)); w_=wd*(1 if .04<t<.96 else .72)
            q=p+nn*(e+lf*.35)+d*(lf*.06); G.append([q+tq*(u_*w_/2)-nq*(abs(u_)**2*w_*w_*.33/max(.12,R0)+.0) for u_ in(-1,-.45,.45,1)]); U.append([(r_+x/.8,1-(rw+.5+u_*.49)/4) for u_ in(-1,-.45,.45,1)])
        c_=rr(.78,1.12); B.tint=(c_,c_*.99,c_*.97); B.grid('gontyre',G,U,flip=True)
def pline(P,n): return [V(p) for p in cat(P,n)]
# ================================================================ head
Jt=(1.05,.85,.62); St=(.74,.64,.60)
sheet(hd,gh.S1,gh.S1H,gh.S_,'S1',lift=.02,tint=St); sheet(hd,gh.S2,[],gh.S_,'S2',tint=(.92,.76,.64)); sheet(hd,gh.S3,[],gh.S_,lift=.0,tint=(.6,.5,.46),edge=False)
sheet(hd,gh.J1,[gh.SLOT],gh.J_,'J1',tint=Jt); sheet(hd,gh.J2,gh.J2H,gh.C_,'J2',tint=(.40,.34,.31),ledw=.7)
q=[(x,y) for x,y in gh.SLOT]; sheet(hd,q,[],gh.J_,lift=-.012,tint=(.42,.34,.27),edge=False,m='gonmesh',nz=0)
top=gh.lay([(560,110),(610,148),(680,172),(760,182),(830,190),(900,205),(985,228),(1060,232)],gh.S_); nb=gh.lay([(430,78),(500,85)],gh.S_); R=[V(p) for p in np.vstack([nb,top])]
def roof(R,sag,tint,k=6,skip=None): # plates across the top from the left edge to the right
    ou=rr(0,1); G=[[V((p.x+.03*math.cos(u*pi/2),p.y*u,p.z+sag*(1-u*u)+rr(-.008,.008))) for u in np.linspace(1,-1,k*2+1)] for p in R]; hd.tint=tint; hd.sh('gonrust',G,(R[len(R)//2].x,0,R[0].z-3),uv=[[(ou+v.x/1.5,v.y/1.5) for v in r] for r in G],mask=skip)
roof(R[:6],.045,(.74,.62,.58)); roof(R[6:],.06,(.60,.50,.47))
cr=gh.lay([(1180,208),(1260,212),(1330,228),(1400,238),(1470,250),(1530,268)],gh.S_); R2=[V(p) for p in cr]; roof([R2[0],R2[1],R2[2]],.09,(.66,.54,.50),k=7); roof(R2[3:],.07,(.72,.60,.55),k=7)
# muzzle: dark barrel with the burner, ring of teeth wires, upper lip
hd.wf=None; ax_=V((1,0,.10)).normalized(); sd_=V((0,1,0)); up_=ax_.cross(sd_)*-1; up_=up_ if up_.z>0 else -up_
BO=[(7.35,.20,3.70),(7.8,.22,3.69),(8.2,.225,3.66),(8.52,.215,3.64)]; jag=[rr(-.014,.014) for _ in range(28)]
for q_,c_ in((1.,(.24,.18,.155)),(.965,(.030,.026,.024))): hd.tint=c_; hd.sh('gonrust' if q_==1 else 'gondark',[[V((x+(jag[k%28] if i==3 else 0)-(.075*math.sin(2*pi*k/28) if i==3 else 0),math.cos(2*pi*k/28)*r*q_,z+math.sin(2*pi*k/28)*r*q_*1.02)) for k in range(29)] for i,(x,r,z) in enumerate(BO)],(8,0,9 if q_==1 else 3.6))
hd.tint=(.05,.045,.042); hd.tube('gonsteel',[(7.3,0,3.60),(7.8,0,3.60),(8.18,0,3.62)],.030,8); hd.lathe('gonsteel',(8.16,0,3.62),(1,0,.25),[(0,.04),(.02,.06),(.10,.065),(.11,.05),(.04,.045)],14)
ed=gh.lay([(290,425),(330,435),(430,430),(545,500),(700,500),(760,440),(920,465)],gh.S_) # palate: closes the snout from below, dark
hd.tint=(.045,.036,.032); hd.sh('gondark',[[V((p[0],p[1]*.93*u,p[2]+.05+.10*(1-u*u))) for u in np.linspace(1,-1,9)] for p in ed],(7,0,9))
ed=gh.lay([(440,165),(560,130),(680,185),(830,200),(985,240)],gh.S_); hd.tint=(.045,.036,.032); hd.sh('gondark',[[V((p[0]-.05,p[1]*.9*u,p[2]-.10+.03*(1-u*u))) for u in np.linspace(1,-1,9)] for p in ed],(7,0,0))
for s in(1,-1):
    hd.wf=None; P=[V((x,(y+.035)*s,z)) for x,y,z in gh.lay(gh.ROD,gh.J_)]; hd.tint=(.125,.055,.052); hd.tube('gondark',[V(p) for p in cat(P,3)],[.030]+[.040]*(3*len(P)-4)+[.036,.03],8)
    for h_ in gh.HORNS:
        P=[V((x,(y+.05+.05*math.sin(i*1.1))*s,z)) for i,(x,y,z) in enumerate(gh.lay(h_,gh.S_))]; P=[V(p) for p in cat(P,5)]; hd.tint=(.14,.066,.062); hd.tube('gondark',P,list(np.linspace(.034,.007,len(P))),7)
    hd.wf=W2
    for i in range(9): t=i/8; p=V((7.30-t*.9,s*(.33+t*.10),3.30-.12*t)); hd.tint=(.10,.09,.08); hd.tube('gonsteel',[p,p+V((.03,.02*s,-.05)),p+V((.01,.03*s,-.09)),p+V((-.04,.01*s,-.07))],.006,4)
    # tubes that hold the sheets, eye frame
    hd.tint=BRN
    for A in([(5.0,.30,3.35),(5.7,.45,3.45),(6.4,.33,3.45),(7.3,.16,3.6)],[(5.0,.35,2.95),(5.6,.62,2.75),(6.3,.45,2.72),(7.0,.22,2.80)],[(5.25,.78,3.55),(5.15,.60,3.1),(5.3,.60,2.6)],[(5.75,.70,3.75),(5.80,.50,3.3),(5.7,.62,2.75)],[(6.45,.36,3.75),(6.40,.30,3.4)],[(6.9,.28,3.7),(6.85,.30,3.1)]): hd.tube('gonsteel',[mir(p,s) for p in A],.018,6)
    e0=V((5.80,.42*s,3.60)); hd.tint=(.03,.03,.03); R3=Matrix.Rotation(s*.75,3,'Z')@Matrix.Rotation(-.10,3,'Y'); hd.box('gondark',e0,(.06,.30,.13),R3,bev=.01)
    for a in range(9):
        for c_ in range(4): hd.tint=(1.,.08,.03) if (a*3+c_*5+a*c_)%3 else (.15,1.,.12); hd.rivet('gonlamp',e0+R3@V((.036,(a-4)*.031,(c_-1.5)*.028)),R3@X_,.0095)
    lamp(e0+R3@V((.12,0,0)),2.2,W2); 
for a,c_ in(((5.7,.46,3.45),(5.7,-.46,3.45)),((6.4,.34,3.45),(6.4,-.34,3.45)),((5.3,.60,2.6),(5.3,-.60,2.6)),((5.6,.62,2.75),(5.6,-.62,2.75)),((6.3,.45,2.72),(6.3,-.45,2.72)),((5.2,.6,3.3),(5.2,-.6,3.3)),((7.0,.22,2.8),(7.0,-.22,2.8))): hd.tint=BRN; hd.tube('gonsteel',[a,c_],.017,6)
hd.tint=(.30,.12,.10); hd.sh('gonrust',[[V((x,y,2.33+.05*abs(y)+.10*max(0,x-6.2))) for y in np.linspace(-.5,.5,7)] for x in np.linspace(5.25,6.35,7)],(6,0,5))
for y in(.27,-.27): # car seats in the mouth
    hd.tint=(.055,.05,.048); hd.box('gondark',(5.95,y,2.62),(.44,.42,.14),Matrix.Rotation(-.12,3,'Y'),bev=.05); hd.box('gondark',(5.66,y,2.93),(.13,.42,.56),Matrix.Rotation(-.28,3,'Y'),bev=.05); hd.box('gondark',(5.56,y,3.24),(.10,.24,.14),Matrix.Rotation(-.28,3,'Y'),bev=.04)
lamp((6.3,0,3.0),2.4,W2); lamp((5.45,0,3.5),1.6,W2)
# mane: blades of dark green steel and long whips
for s in(1,-1):
    for i,(x,y,z,L_,le) in enumerate([(6.32,.30,3.86,.26,-.10),(6.16,.36,3.90,.34,-.18),(6.05,.48,3.88,.24,-.1),(5.92,.42,3.94,.40,-.25),(5.80,.55,3.95,.46,-.28),(5.70,.40,3.98,.36,-.2),(5.60,.62,3.94,.48,-.30),(5.48,.52,3.95,.56,-.42),(5.38,.72,3.90,.42,-.35),(5.30,.60,3.92,.62,-.60),(5.55,.22,4.0,.50,-.30),(5.36,.25,3.98,.66,-.55),(5.75,.18,4.0,.38,-.2)]):
        d=V((le,s*.14+rr(-.08,.08),.42)).normalized(); c_=rr(.8,1.2); leaf(hd,(x,y*s,z-.05),d,V((.5,s,.1)),L_*1.12,.15,0,curl=-.22,m='gonpaint',K=(5,3),tint=(.062*c_,.088*c_,.076*c_),blade=True); leaf(hd,(x,y*s,z-.05),d,V((-.5,-s,.1)),L_*1.12,.15,0,curl=.22,m='gonpaint',K=(5,3),tint=(.05*c_,.072*c_,.064*c_),blade=True)
    for i in range(5):
        x,y=rr(5.2,5.65),rr(.15,.8); a=rr(.45,.95); P=cat([(x,y*s,3.9),(x-.30*a,(y+.06)*s,4.16+.12*a),(x-.72*a,(y+.12)*s,4.42+.16*a),(x-1.12*a,(y+rr(0,.25))*s,4.66+rr(-.1,.2))],5); c_=rr(.8,1.2); hd.tint=(.10*c_,.14*c_,.12*c_); hd.tube('gonpaint',P,list(np.linspace(.030,.003,len(P))),6)
    P=cat([(5.45,.90*s,3.80),(5.10,.98*s,3.92),(4.60,1.02*s,3.80),(4.00,1.02*s,3.50),(3.55,.98*s,3.18)],6); hd.tint=(.055,.085,.070); hd.tube('gonpaint',P,list(np.linspace(.040,.006,len(P))),8)
    # tubes of old leather that hang behind the jaw
    for i in range(13):
        x,y,z=rr(4.75,5.30),rr(.30,.92),rr(2.35,3.35); L_=rr(.7,1.45); w1=rr(-.22,.22); P=cat([(x+.15,(y-.1)*s,z+.12),(x-.05,(y+.10)*s,z+.02),(x-.10+w1*.3,(y+.16)*s,z-L_*.35),(x-.06+w1,(y+.10+rr(-.1,.1))*s,z-L_*.72),(x-.02+w1*rr(.2,2),(y+rr(-.1,.15))*s,max(1.05,z-L_))],5); c_=rr(.7,1.25); hd.tint=tuple(k*c_ for k in(TEND if i%3 else (.10,.075,.07))); hd.tube('gondark',P,list(np.linspace(rr(.030,.052),.010,len(P))),6)
    for i in range(12): # torn strips under the jaw
        x,y=rr(5.2,6.4),rr(.05,.62); z=2.30+.05*abs(y); L_=rr(.25,.85); w_=rr(.012,.05); d=V((rr(-.3,.1),0,-1)).normalized(); c_=rr(.03,.075); hd.tint=(c_,c_*.82,c_*.72); hd.grid('gondark',[[V((x,y*s,z))+d*(L_*t)+V((.05*math.sin(t*5+i),k_*w_*(1-t*.7)+.03*math.sin(t*4+i*2),0)) for k_ in(-1,1)] for t in np.linspace(0,1,6)])
for i in range(60): # beard: frayed rope
    x,y=rr(6.88,7.16),rr(-.26,.26); L_=rr(.2,.8)*(1-abs(y)*1.5); P=[V((x,y*.7,2.55))]; 
    for k in range(6): P.append(P[-1]+V((rr(-.05,.05),rr(-.05,.05),-L_/6)))
    c_=rr(.6,1.2); hd.tint=(.10*c_,.078*c_,.058*c_); hd.tube('gondark',P,[.008,.007,.007,.006,.005,.004,.003],4)
hd.make('body_head')
b.wf=None
# ================================================================ neck: ribs and leaves cut from car roofs and oil drums
nX=[2.5,2.80,3.10,3.6,4.2,4.75,5.35]; nz_=[2.98,2.93,2.92,3.0,3.18,3.31,3.27]; nr_=[.32,.42,.55,.64,.62,.54,.42]; ny_=[.34,.42,.50,.54,.53,.49,.42]; nk=lambda x,t:V((x,math.sin(t)*float(it(x,nX,ny_)),float(it(x,nX,nz_))+math.cos(t)*float(it(x,nX,nr_))))
b.tint=(.04,.035,.033); loft(b,'gondark',[(x,0,z) for x,z in zip(nX,nz_)],[y*.80 for y in ny_],[r*.80 for r in nr_],n=14)
b.tint=BRN; b.bars((2.3,.22,2.85),(5.5,.20,3.45),.07,.10,'gonrust'); b.bars((2.4,.26,2.60),(5.6,.34,2.80),.06,.08,'gonrust'); [b.rod([(2.9,.25,2.50),(3.9,.30,2.62),(5.55,.42,2.90)],.035,(1,-1),'gonsteel',8)]
row=0
for x in np.arange(5.42,2.72,-.37):
    n=7
    for i in range(n):
        t=(i+.5*(row%2)-(n-1)/2)/n*2*pi*.96; 
        if abs(t)>3.0: continue
        p=nk(x,t); no=V((0,math.sin(t)/.55,math.cos(t)/.6)).normalized(); s_=rr(.72,1.22); col=[0,1,1,1,0,2,0,1,1,3][random.randrange(10)]
        if abs(t)>1.0 and random.random()<.08: col=3
        d=V((-1,rr(-.34,.34),-.42*abs(math.sin(t))+rr(-.18,.12))); c_=rr(.85,1.15); leaf(b,p+no*.015,d,no+V((.10,0,0)),.84*s_,.70*s_,col,curl=rr(.10,.30),tint=(c_,c_,c_))
    row+=1
for x in np.arange(5.2,2.9,-.18): # small torn curls along the back of the neck
    for y in(-.10,.10): p=nk(x,y*2); c_=rr(.7,1.1); leaf(b,p,V((-.75,rr(-.3,.3),.8)),V((-.6,rr(-.4,.4),1)),rr(.16,.26),.10,random.choice((0,3,3)),curl=.5,K=(4,3),tint=(c_,c_,c_))
for i in range(5): p=nk(3.0+i*.45,2.6); b.tint=BLK; b.rod(cat([p,p+V((.1,.05,-.35)),p+V((.45,.03,-.30)),nk(3.45+i*.45,2.6)],6),.012,m='gondark',n=5)
lamp((3.8,.0,2.2),2.0); lamp((3.0,.75,2.7),1.6); lamp((3.0,-.75,2.7),1.6)
# ================================================================ legs
for s in(1,-1):
    m_=lambda *P:[(x,y*s,z) for x,y,z in P]
    limb(b,m_((1.66,.82,3.28),(1.74,1.05,2.95),(1.93,1.48,2.12),(2.05,2.12,1.40),(2.14,2.74,.84)),[.40,.48,.40,.34,.30],26,1.9*s,w=(.17,.27),up=(1,0,.3))
    limb(b,m_((1.72,.70,2.95),(1.60,.88,3.30),(1.82,1.24,3.10),(2.12,1.45,2.52)),[.20,.26,.30,.26],7,2.6*s,ln=(.7,1),core=False,w=(.18,.26)) # shoulder wraps
    limb(b,m_((1.95,2.84,.62),(2.32,2.90,.74),(3.05,2.86,.80),(3.85,2.80,.82),(4.50,2.78,.86),(4.98,2.76,.88)),[.26,.34,.36,.31,.17,.05],28,.95*s,w=(.13,.24),fray=.4)
    limb(b,m_((2.0,2.62,1.05),(2.02,2.97,.80),(2.40,3.04,.46),(2.72,3.04,.34)),[.22,.26,.24,.18],7,1.4*s,ln=(.7,1),core=False)
    limb(b,m_((-1.60,.84,3.20),(-1.87,.98,3.05),(-2.62,1.03,2.60),(-3.32,1.06,2.12),(-3.82,1.07,1.80)),[.30,.42,.47,.36,.22],26,1.15*s,w=(.18,.28))
    limb(b,m_((-3.86,1.07,1.98),(-3.80,1.06,1.62),(-3.48,1.04,1.14),(-3.10,1.0,.66)),[.20,.25,.24,.10],15,1.2*s,w=(.12,.2),up=(1,0,0),fray=.5)
    for i in range(9): # wire claw of the back foot
        y=1.0+rr(-.16,.16); P=cat([(-3.12,y*s,.74),(-3.55,(y+rr(-.1,.1))*s,.80),(-4.05,(y+rr(-.15,.2))*s,.72),(-4.40,(y+rr(-.2,.3))*s,.40),(-4.45,(y+rr(-.2,.3))*s,.22)],4); b.tint=(.36,.30,.24); b.tube('gonsteel',P,.010,4)
    # arms that carry the front wheels
    b.tint=BRN; b.bar((2.2,.5*s,.75),(2.55,2.72*s,.50),.09,.09,'gonrust'); b.bar((1.2,.5*s,.68),(2.40,2.70*s,.48),.07,.07,'gonrust'); b.bar((2.25,2.70*s,.32),(2.85,2.70*s,.32),.06,.10,'gonrust')
    b.bar((1.7,.40*s,2.70),(1.75,1.05*s,2.9),.09,.09,'gonrust'); b.bar((-1.8,.40*s,2.70),(-1.8,1.0*s,3.0),.09,.09,'gonrust'); b.bar((-3.7,.40*s,2.70),(-3.55,1.0*s,2.0),.05,.05,'gonrust')
    for p in((1.85,1.2,2.2),(2.0,1.8,1.5),(3.2,2.5,.5),(-2.6,.75,2.35),(-3.4,.8,1.5)): lamp(mir(p,s),1.5)
    for A in([(1.90,.86,3.30),(2.22,1.3,2.6),(2.30,1.9,1.66),(2.32,2.5,1.08)],[(1.42,1.1,2.95),(1.50,1.6,2.1),(1.72,2.25,1.35)],[(2.6,3.26,.84),(3.3,3.18,.86),(4.2,2.96,.90)],[(-1.7,1.42,3.0),(-2.6,1.50,2.5),(-3.5,1.34,1.92)],[(-2.0,1.22,3.44),(-2.8,1.26,3.0),(-3.7,1.20,2.05)]): [lamp(mir(p,s),.10) for p in cat(A,4)]
# ---------------------------------------------------------------- front paws: white gauze over wire, lit from inside
pw=D()
for s in(1,-1):
    k=lambda x,y,z:(4.80+(x-4.66)*1.17,(2.70+y*.95-.10*(x-4.66))*s,.88+(z-.74)*1.10); W_=(.80,.79,.76)
    k2=lambda x,y,z:V((x,(2.74+y-.12*(x-4.8))*s,z)); seg=lambda q,n:1.02-.05*((q*n)%1)
    def shell(P,Ra,Rb,ns,rings,nn=15,up=Z_): # gauze in short overlapping pieces, each held by a wire hoop
        C=[V(p) for p in cat(P,8)]; t=np.linspace(0,1,len(C)); tk=np.linspace(0,1,len(P)); ra=[float(it(q,tk,Ra))*seg(q,ns)*rr(.97,1.03) for q in t]; rb_=[float(it(q,tk,Rb))*seg(q,ns)*rr(.97,1.03) for q in t]; pw.tint=W_; loft(pw,'gonclaw',C,ra,rb_,n=nn,up=up)
        for q in range(rings):
            i=min(len(C)-2,1+int(q*(len(C)-2)/max(1,ns))); d=(C[i+1]-C[i-1]).normalized(); sd=d.cross(V(up)).normalized(); u=sd.cross(d); pw.tint=(.36,.34,.31); pw.tube('gonsteel',[C[i]+sd*(ra[i]*1.012*math.cos(a))+u*(rb_[i]*1.012*math.sin(a)) for a in np.linspace(0,2*pi,18)[:-1]],.0055,4,closed=True)
    shell([k2(4.66,0,.90),k2(4.76,0,.90),k2(5.02,0,.88),k2(5.36,0,.94),k2(5.70,0,.95),k2(5.98,0,.88)],[.24,.275,.27,.29,.33,.22],[.24,.27,.23,.22,.22,.13],4,4)
    for y,x0,L_ in((.21,5.80,1.),(-.23,5.78,1.),(.03,5.24,.86)): shell([k2(x0-.12,y*.75,.93),k2(x0+.14,y,.92),k2(x0+.36*L_,y*1.1,.74),k2(x0+.46*L_,y*1.12,.42),k2(x0+.40*L_,y*1.12,.12)],[.12,.175,.150,.105,.008],[.12,.165,.150,.110,.008],3,3,11,up=V((0,1,0)))
    for i in range(6): a=i*pi/3+.3; pw.tint=(.26,.22,.18); pw.tube('gonsteel',[k(4.2,.03+.10*math.cos(a),.72+.10*math.sin(a)),tuple(k2(4.70,.25*math.cos(a),.90+.25*math.sin(a)))],.008,4)
    LED.extend([(*k2(5.1,0,.55),2.6),(*k2(5.7,0,.5),2.0)])
# ================================================================ back plates: seven pairs, each one long horn of three sheets
PL=D(); fy=lambda i,a,z:a
sx=[.08,.03,0,0,.02,.05,.10]
for i in range(1,8):
    g=lambda n:np.array(PT[f'{n}{i}']); T_,R_,F_,L_=g('T'),g('R'),g('F'),g('L'); r_,f_=g('r'),g('f')
    ow=[.84,.85,.82,.78,.70,.62,.50][i-1]; oe=[1.08,1.13,1.15,1.10,1.0,.88,.62][i-1]; T_[1]=.17; R_[1]=F_[1]=ow; r_[1]=f_[1]=oe; L_[1]=[.98,1.22,1.29,1.16,1.0,.86,.72][i-1]
    pass
    bend=lambda A,B_,c,t:A*(1-t)**2+B_*t*t+2*t*(1-t)*((A+B_)/2+c)
    up_=[(bend(T_,R_,np.array([.20,-.14,.18]),t),bend(T_+[.02,.0,.0],F_,np.array([.28,-.34,.23]),t)) for t in np.linspace(0,1,10)]; up_[0]=(T_+[-.03,0,-.02],T_+[.05,0,.035])
    lo=[(r_+(L_-r_)*t+np.array([.02,.0,-.045])*4*t*(1-t),f_+(L_+[.03,0,.03]-f_)*t+np.array([.02,.02,.05])*4*t*(1-t)) for t in np.linspace(0,1,8)]; e_=lo[-1]; lo[-1]=((e_[0]*.62+e_[1]*.38)+[.02,0,-.02],(e_[0]*.4+e_[1]*.6)+[.05,0,.0]); lo[-2]=(lo[-2][0],lo[-2][1])
    G3=[up_,[up_[-1],(r_,f_)],lo]
    for s in(1,-1):
        for q_,G in enumerate(G3):
            nv=5; Gv=[[V((a+(c_-a)*t)*np.array([1,s,1]))+V((0,s*.03*4*t*(1-t),.02*4*t*(1-t))) for t in np.linspace(0,1,nv)] for a,c_ in G]; ou,ov=rr(0,1),rr(0,1); k_=[(.60,.51,.54),(.54,.48,.50),(.68,.56,.53)][q_]; c_=rr(.85,1.12)
            n0=len(PL.t.get('gonrust',[])); PL.tint=tuple(z*c_ for z in k_); PL.sh('gonrust',Gv,((T_[0]+L_[0])/2,0,3.6),uv=[[(ou+v.x/1.5+.3*v.y,ov+v.z/1.5) for v in r] for r in Gv])
            for a in range(len(Gv)):
                for d_ in range(nv): z=(.66 if d_ in(0,nv-1) else 1)*rr(.9,1.08); PL.t['gonrust'][n0+a*nv+d_]=tuple(y*z for y in PL.tint)
        a_=[p for p,_ in up_]+[r_]+[p for p,_ in lo[1:]]; c2=[p for _,p in up_]+[f_]+[p for _,p in lo[1:]]; led([V(p*np.array([1,s,1])) for p in a_+c2[::-1]],B=PL,closed=True,step=.12,w=1.)
        PL.tint=(.20,.12,.10); PL.rod([V(p*np.array([1,s,1])) for p in(up_[-1][0],up_[-1][1])],.012,m='gonsteel',n=5)
        zb=lambda x:float(it(x,[-3.0,-2.1,-1.1,-.2,.9,2.6],[4.02,4.22,4.55,4.86,4.92,4.62])); 
        for P in((up_[5][0]+up_[5][1])/2,(r_+f_)/2): x=P[0]-.12; PL.tint=BRN; PL.bar(V((x,.50*s*(1 if i<7 else .7),zb(x))),V(P*np.array([1,s,1]))-V((0,.02*s,.01)),.035,.035,'gonrust')
for s in(1,-1): PL.tint=BRN; [PL.bar((a,.50*s,zb(a)),(c_,.50*s,zb(c_)),.06,.06,'gonrust') for a,c_ in((-2.1,-1),(-1,0),(0,1),(1,2.6))]; PL.bar((-3.0,.30*s,4.02),(-2.1,.50*s,zb(-2.1)),.05,.05,'gonrust')
for x in(-2.1,-1,0,1,1.9,2.6): PL.tint=BRN; PL.bar((x,-.50,zb(x)),(x,.50,zb(x)),.05,.05,'gonrust')
for x in(2.3,1.1,0,-1.2): lamp((x,0,zb(x)-.15),1.4)
for s in(1,-1):
    for x,z in((2.05,4.75),(.95,4.71),(-.55,4.04),(-1.76,3.88)): PL.tint=BRN; PL.bar((x,s*.82,z),(x+.1,s*.50,zb(x+.1)),.045,.045,'gonrust')
PL.make('body_plates')
b.wf=W1
# ================================================================ DJ booth of steel mesh on the upper floor
CX=[(2.17,4.95),(1.05,4.91),(-.40,4.24),(-1.66,4.08)]
for s in(1,-1):
    for x,z in CX: b.tint=BRN; b.bar((x,s*1.0,3.50),(x,s*1.0,z),.055,.055,'gonrust',up=(1,0,0));  
    b.tint=BRN; [b.bar((a[0],s*1.0,a[1]),(c_[0],s*1.0,c_[1]),.05,.05,'gonrust') for a,c_ in zip(CX,CX[1:])]; b.bar((-1.75,s*1.0,3.62),(2.25,s*1.0,3.62),.05,.06,'gonrust'); b.bar((-1.75,s*1.0,3.46),(2.25,s*1.0,3.46),.05,.08,'gonrust')
    for (x0,z0),(x1,z1),(u0,v0,u1,v1) in((CX[1],CX[0],(0,.5,.374,1)),(CX[2],CX[1],(.376,.5,.874,1)),(CX[3],CX[2],(.50,.126,.98,.249))): # on the left the words read mirrored, as in the photos: one see-through print
        if s>0 and u0==0: u0,u1=u1,u0
        if s>0 and u0>.3 and v1==1: pass
        elif s<0: pass
        ln=1 if s<0 or v1<1 or u0<.375 and u1<.375 else 1; b.tint=(.60,.55,.53); G=[[V((x0+(x1-x0)*i/8,s*1.03,3.64+((z0+(z1-z0)*i/8)-3.66)*j/6)) for j in range(7)] for i in range(9)]; b.sh('gonmesh',G,(0,0,4),uv=[[(u0+(u1-u0)*i/8,v0+(v1-v0)*j/6) for j in range(7)] for i in range(9)])
    b.tint=BRN; b.bar((-1.66,s*1.0,3.62),(-.40,s*1.0,4.24),.035,.035,'gonrust'); b.bar((-.4,s*1.0,3.62),(1.05,s*1.0,4.91),.03,.03,'gonrust'); led([V((2.21,s*1.02,3.6)),V((2.21,s*1.02,4.86))],w=.8); led([V((-.40,s*1.05,3.66)),V((-.40,s*1.05,4.22))],w=.7); led([V((-1.70,s*1.03,3.66)),V((2.2,s*1.03,3.66))],w=.5)
    for i,x in enumerate((1.18,.42,-.10,-.62)): # loudspeakers hung under the floor, tilted down
        R3=Matrix.Rotation(-s*.24,3,'X'); w_,h_=(.52,.66) if i==0 else (.42,.64); c0=V((x,s*1.24,3.18)); b.tint=(.052,.052,.055); b.box('gondark',c0,(w_,.40,h_),R3,bev=.04); fn=R3@V((0,s,0)); b.tint=(.03,.03,.032); b.box('gondark',c0+fn*.205,(w_*.84,.012,h_*.88),R3,bev=.006)
        b.tint=(.075,.073,.07); b.lathe('gondark',c0+fn*.212+R3@V((0,0,-.12)),fn,[(.0,.165),(.012,.16),(.004,.135),(-.03,.06),(-.012,.05),(0,0)],20); b.lathe('gondark',c0+fn*.212+R3@V((0,0,.18)),fn,[(0,.085),(.010,.08),(-.03,.02),(-.03,0)],14); b.tint=(.10,.09,.085); b.bar(c0+R3@V((0,0,.33)),(x,s*1.0,3.55),.03,.03,'gonsteel')
        if i==2: b.tint=(.1,.2,1.); b.rivet('gonlamp',c0+fn*.218+V((.12,0,.27)),fn,.012)
    b.tint=(.30,.17,.13); b.bar((2.15,s*.55,3.92),(2.85,s*.62,3.98),.05,.05,'gonrust')
b.tint=(.30,.17,.13); b.box('gonrust',(.25,0,3.50),(4.0,1.96,.05),bev=.004); b.box('gonrust',(2.52,0,3.95),(.40,2.0,.045),bev=.006); b.bar((2.17,-1,4.95),(2.17,1,4.95),.05,.05,'gonrust'); b.bar((-1.66,-1,4.08),(-1.66,1,4.08),.05,.05,'gonrust'); b.bar((2.17,-.5,3.5),(2.17,-.5,4.95),.05,.05,'gonrust',up=(1,0,0)); b.bar((2.17,.5,3.5),(2.17,.5,4.95),.05,.05,'gonrust',up=(1,0,0))
b.tint=(.055,.05,.05); b.box('gondark',(1.72,0,4.20),(.50,1.5,.06)); b.box('gondark',(1.72,0,3.86),(.44,1.4,.62)); 
for y in(-.45,.45): b.tint=(.10,.10,.105); b.box('gondark',(1.72,y,4.26),(.34,.36,.07)); b.tint=(.24,.24,.25); b.lathe('gonsteel',(1.72,y,4.295),(0,0,1),[(0,.125),(.018,.12),(.02,0)],24)
b.tint=(.085,.085,.09); b.box('gondark',(1.72,0,4.26),(.34,.30,.08))
for i in range(4): b.tint=(.3,.9,1.); b.rivet('gonlamp',(1.60+i*.07,.0,4.302),Z_,.008)
b.tint=(.30,.02,.018) # the red cloth over the rail
b.sh('gondark',[[V((2.24+.03*math.sin(j*1.7+i*.4)+.02*(i==0),.30+j*.055+.02*math.sin(i*1.3),4.86-i*.13-.02*math.cos(j*2))) for j in range(9)] for i in range(7)],(0,.4,4.4))
lamp((.3,0,4.3),1.8,W1); lamp((-1,0,4.1),1.4,W1)
# ================================================================ upper chassis, posts, pod under the floor
b.tint=RED; b.bars((-3.95,.42,2.96),(2.62,.42,2.96),.08,.20,'gonrust'); b.tint=(.36,.17,.13); [b.bar((x,-.98,3.38),(x,.98,3.38),.05,.08,'gonrust') for x in(-1.6,-.6,.4,1.3,2.1)]; [b.bar((x,-.5,3.02),(x,.5,3.02),.06,.10,'gonrust') for x in(-3.9,-2.9,-1.8,-.7,.4,1.5,2.6)]
for s in(1,-1):
    b.tint=(.26,.09,.065); [b.bar((x,s*.42,.95),(x,s*.42,2.88),.12,.12,'gonrust',up=(1,0,0)) for x in(-1.10,-2.40)]; b.bar((-1.10,s*.42,2.3),(-.6,s*.42,2.88),.06,.06,'gonrust'); [b.bar((x,s*.42,3.05),(x,s*.9,3.36),.05,.05,'gonrust') for x in(-1.6,-.6,.4,1.3,2.1)]
    b.tint=(.52,.045,.035); b.rod([(2.62,.52*s,.55),(2.62,.52*s,2.90)],.035,m='gonpaint',n=10); b.tint=BRN; b.bar((2.62,.5*s,2.2),(2.30,.45*s,2.86),.045,.045,'gonrust'); b.bar((2.62,-.5*s,2.18),(2.62,.42*s,2.86),.03,.03,'gonrust')
b.tint=BRN; b.bar((2.62,-.62,2.18),(2.62,.62,2.18),.05,.07,'gonrust'); b.tint=(.50,.045,.035)
for z in(1.02,1.50): pass
loop=[]; 
for a in np.linspace(-pi/2,pi/2,8): loop.append((2.72,.86+.24*math.cos(a),1.26+.24*math.sin(a)))
for a in np.linspace(pi/2,3*pi/2,8): loop.append((2.72,-.86+.24*math.cos(a),1.26+.24*math.sin(a)))
b.tube('gonpaint',loop,.030,9,closed=True); b.tint=(.05,.05,.05); b.box('gondark',(2.62,0,.62),(.34,1.9,.09)); b.bars((2.75,.7,.60),(2.95,.7,.05),.03,.03,'gonsteel'); b.bars((2.78,.7,.32),(2.78,-.7,.32),.025,.025,'gonsteel')
b.tint=(1.,1.,1.); G=[[V((2.76,y,z)) for z in(1.06,1.62)] for y in(-.42,.30)]; b.sh('gonpanpaint',G,(0,0,1.3),uv=[[(0,.127),(0,.499)],[(.499,.127),(.499,.499)]],smooth=False); b.tint=(.10,.10,.09); b.box('gondark',(2.742,-.06,1.34),(.025,.73,.57),bev=.004)
# red tank between the front posts
b.tint=(.50,.030,.022); b.lathe('gonpaint',(2.50,.0,2.50),(1,0,0),[(0,0),(.03,.12),(.10,.20),(.2,.235),(.32,.24)],20); b.lathe('gonpaint',(3.10,0,2.50),(1,0,0),[(0,.24),(.12,.235),(.22,.20),(.29,.12),(.32,0)],20); b.tint=(.46,.36,.24); b.lathe('gonpaint',(2.82,0,2.50),(1,0,0),[(0,.243),(.28,.243)],20); b.tint=BLK; [b.torus('gonsteel',(x,0,2.5),X_,.248,.012,22,4) for x in(2.80,3.11)]
# the old painted hull that hangs under the floor
hs=[]; 
for x,w_,z0,z1 in((-1.75,.10,2.74,2.86),(-1.35,.34,2.58,2.86),(-.6,.46,2.46,2.82),(.3,.48,2.42,2.78),(1.1,.46,2.42,2.76),(1.55,.40,2.46,2.80),(1.80,.26,2.58,2.84)): hs.append([V((x,y*w_,z)) for y,z in((1,z1),(1.03,z1-.07),(.92,(z0+z1)/2),(.72,z0+.03),(0,z0),(-.72,z0+.03),(-.92,(z0+z1)/2),(-1.03,z1-.07),(-1,z1))])
b.tint=(1,1,1); vv=[.13,.17,.26,.42,.48,.42,.26,.17,.13]; b.sh('gonpanpaint',hs,(0,0,3.4),uv=[[(.51+.47*(i/6),.255+(vv[j]-.13)*.65 if 1<j<7 else (.16 if j in(1,7) else .14)) for j in range(9)] for i in range(7)])
b.tint=(.16,.10,.08); b.fan('gonrust',[(-1.7,-.12,2.85),(1.75,-.26,2.83),(1.75,.26,2.83),(-1.7,.12,2.85)],(0,0,0))
for i in range(5): # chains with foot bars
    for s in(1,-1):
        x=-.9+i*.55; b.tint=(.12,.08,.07); P=cat([(x,.92*s,2.92),(x+.05,.94*s,2.55),(x+.16,.95*s,2.30),(x+.27,.94*s,2.55),(x+.32,.92*s,2.92)],5); b.tube('gonsteel',P,.010,4); b.tint=(.30,.16,.12); b.tube('gonsteel',[(x+.10,.95*s,2.31),(x+.22,.95*s,2.31)],.02,7)
lamp((.3,0,2.2),2.0,W1); lamp((-1.6,0,2.5),2.0,W1); lamp((2.2,0,1.9),1.6,W1)
# ================================================================ the Dodge
b.tint=(.06,.055,.052); b.bars((-3.55,.40,.70),(2.55,.40,.70),.07,.16,'gonsteel'); [b.bar((x,-.4,.70),(x,.4,.70),.07,.10,'gonsteel') for x in(-3.4,-2.3,-1.1,.1,1.2,2.4)]
for x in(1.775,-1.775): b.tint=(.07,.06,.055); b.rod([(x,-.78,.42),(x,.78,.42)],.055,m='gonsteel',n=8); b.lathe('gonsteel',(x,.12,.42),(1,0,0),[(-.16,.05),(-.10,.15),(.05,.17),(.14,.07)],14); b.bars((x-.5,.52,.58),(x+.5,.52,.58),.06,.05,'gonsteel')
b.rod([(-1.7,.1,.44),(.4,.05,.62),(1.0,0,.72)],.04,m='gonsteel',n=8)
b.tint=(.20,.11,.09); b.box('gonrust',(-1.98,0,.92),(2.06,1.96,.07)); b.box('gonrust',(-.1,0,.86),(1.75,1.72,.04))
for s in(1,-1):
    c_=(.21,.20,.185); b.tint=c_; b.box('gondark',(-1.98,s*.74,1.13),(1.98,.50,.36),bev=.05); b.box('gondark',(-1.98,s*.95,1.32),(2.0,.12,.52),bev=.05) # side benches with grey covers
    b.tint=(.27,.255,.235); G=[[V((-2.92+i*.135,s*(1.062+.020*math.sin(i*1.9+j*.9)),1.56-.115*j-.05*math.sin(pi*i/14)*(j>0)*(j<4)+.02*math.sin(i*2.3))) for j in range(6)] for i in range(15)]; b.sh('gondark',G,(-2,0,1.3))
    b.tint=(.055,.055,.06); b.box('gondark',(-.46,s*.80,.72),(.76,.36,.42)); b.tint=(.10,.09,.085); [b.box('gonsteel',(x,s*.985,.72),(.035,.012,.44),bev=.002) for x in(-.66,-.26)]
    b.tint=(.10,.065,.055); b.rod([(.5,.62*s,.50),(.5,.62*s,.86)],.02,m='gonsteel'); b.bar((-3.0,s*.90,.90),(-3.55,s*.60,.62),.05,.05,'gonrust')
b.tint=(.045,.12,.30); b.box('gonpaint',(.77,-.86,.70),(.66,.36,.34),bev=.03); b.tint=(.62,.62,.60); b.box('gonpaint',(.77,-.86,.885),(.68,.38,.05),bev=.02)
b.tint=(.052,.05,.05); b.box('gondark',(-.64,-.35,1.40),(.56,.62,.90)); b.tint=(.11,.11,.115); b.box('gonsteel',(-.64,-.665,1.5),(.40,.012,.34)); b.box('gonsteel',(-.60,-.665,1.12),(.28,.012,.30)); b.tint=(.30,.29,.27); b.bar((-.72,-.68,1.60),(-.56,-.68,1.60),.012,.03,'gonsteel')
for y in(.42,-.30): # bucket seats
    x0=.12; b.tint=(.075,.07,.068); b.box('gondark',(x0,y,1.10),(.48,.46,.14),Matrix.Rotation(-.10,3,'Y'),bev=.05); b.box('gondark',(x0-.29,y,1.42),(.13,.46,.62),Matrix.Rotation(-.24,3,'Y'),bev=.05); b.box('gondark',(x0-.39,y,1.79),(.10,.24,.14),Matrix.Rotation(-.24,3,'Y'),bev=.04); b.tint=(.05,.05,.05); b.box('gonsteel',(x0,y,.95),(.36,.34,.16))
b.tint=(.24,.085,.06); b.box('gonrust',(1.16,0,1.20),(.05,1.50,.66),bev=.01); b.tint=(.075,.07,.066); b.box('gondark',(1.05,0,1.42),(.20,1.30,.20),bev=.03)
for i,y in enumerate((.56,.42,.28)): b.tint=(.62,.60,.52); b.lathe('gonpaint',(.948,y,1.44),(-1,0,0),[(0,.05),(.006,.045),(.004,0)],16)
b.tint=(.05,.05,.05); b.rod([(1.12,.42,1.05),(.66,.42,1.56)],.022,m='gonsteel',n=8); b.rod([(.72,.10,.90),(.60,.12,1.24)],.012,m='gonsteel'); b.rivet('gondark',(.60,.12,1.25),Z_,.03)
# engine under an old drum
b.tint=(.075,.07,.065); b.box('gonsteel',(1.70,0,1.02),(.74,.46,.42)); [b.tube('gonsteel',cat([(1.40+.15*i,.24*s,1.12),(1.42+.15*i,.40*s,1.08),(1.44+.15*i,.44*s,.92)],4),.024,6) for i in range(4) for s in(1,-1)]
b.tint=(.40,.34,.25); GG=[[V((x,math.sin(a)*.47,1.20+math.cos(a)*.40)) for a in np.linspace(-1.9,1.9,17)] for x in np.linspace(1.24,2.36,7)]; b.sh('gonpaint',GG,(1.8,0,1.2)); b.tint=(.62,.40,.05); b.sh('gonpaint',[[V((x,math.sin(a)*.485,1.20+math.cos(a)*.415)) for a in np.linspace(.25,1.25,7)] for x in(1.45,2.05)],(1.8,0,1.2)); b.tint=(.45,.07,.05); b.sh('gonpaint',[[V((x,-math.sin(a)*.485,1.20+math.cos(a)*.415)) for a in np.linspace(.7,1.35,5)] for x in(1.5,2.1)],(1.8,0,1.2))
b.tint=(.55,.52,.46); b.torus('gonpaint',(2.36,0,1.16),X_,.44,.035,30,6); b.torus('gonpaint',(1.24,0,1.18),X_,.43,.025,28,5); b.tint=(.045,.04,.038); b.lathe('gondark',(2.30,0,1.16),(1,0,0),[(0,.42),(.004,0)],26); b.tint=(.17,.15,.13); [b.box('gonsteel',(2.325,y,1.16),(.012,.018,2*math.sqrt(max(.01,.16-y*y))),bev=.002) for y in np.linspace(-.36,.36,15)]
b.tint=(.42,.38,.30); [b.bar((2.35,-.17*s,.98),(2.35,.17*s,1.34),.03,.03,'gonsteel') for s in(1,-1)]
b.tint=(.10,.09,.08); [b.tube('gondark',cat([(1.5+rr(-.2,.5),rr(-.4,.4),1.0),(1.9+rr(-.2,.3),rr(-.5,.5),1.62),(2.3,rr(-.4,.4),1.9),(2.55,rr(-.45,.45),2.8)],5),.012,5) for _ in range(7)]
for s in(1,-1): b.tint=(.16,.15,.14); b.lathe('gonsteel',(2.60,.70*s,.86),(1,0,0),[(-.07,.02),(-.05,.07),(.02,.09),(.03,.085)],16); b.tint=(1.,.86,.62); b.lathe('gonlamp',(2.62,.70*s,.86),(1,0,0),[(.004,.085),(.018,.05),(.022,0)],16)
# the big round silver lamp behind the cab
c0=V((-1.42,-.18,2.30)); b.tint=(.34,.33,.31); b.lathe('gonsteel',c0,(0,-1,0),[(-.16,0),(-.16,.14),(-.05,.24),(.05,.255),(.08,.25),(.075,.225)],26); b.tint=(1.,.80,.55); b.lathe('gonlamp',c0,(0,-1,0),[(.06,.225),(.085,.12),(.09,0)],24); b.tint=(.10,.08,.07); b.rod([c0+V((0,0,-.25)),c0+V((0,.02,-.62))],.03,m='gonsteel'); b.bar((-1.75,-.5,1.72),(-1.1,-.42,1.72),.05,.05,'gonrust')
# ================================================================ stern: ladder, red couch, propane, cage for bags, tail mast
b.tint=(.15,.014,.012); b.box('gondark',(-3.22,0,2.98),(1.00,1.80,.24),bev=.08); b.box('gondark',(-2.80,0,3.36),(.20,1.82,.62),bev=.095); [b.box('gondark',(-3.22,.96*s,3.22),(1.04,.20,.74),bev=.095) for s in(1,-1)]; b.tint=(.12,.011,.010); [b.box('gondark',(-3.27,y,3.13),(.80,.50,.16),bev=.075) for y in(-.51,0,.51)]
b.tint=(.20,.13,.11); b.box('gonrust',(-3.30,0,2.84),(1.35,2.0,.04)); b.tint=BRN; b.bars((-3.95,1.0,2.86),(-2.65,1.0,2.86),.05,.06,'gonrust')
for s in(1,-1):
    A,B_=V((-4.56,-.92,.30)),V((-3.93,-.92,3.56)); o=V((0,.38 if s>0 else 0,0)); b.tint=(.30,.165,.13); b.bar(A+o,B_+o,.04,.06,'gonrust'); 
b.tint=(.30,.165,.13); [b.bar(A.lerp(B_,t),A.lerp(B_,t)+V((0,.38,0)),.03,.03,'gonrust') for t in np.linspace(.08,.92,10)]; sq=[(-4.27,-.92,3.30),(-4.20,-.92,3.68),(-3.86,-.92,3.60),(-3.93,-.92,3.24)]; [b.bar(p,q,.05,.05,'gonrust') for p,q in zip(sq,sq[1:]+sq[:1])]
for s in(1,-1): b.tint=BRN; b.bar((-5.80,.78*s,1.86),(-3.85,.80*s,1.80),.05,.05,'gonrust'); b.bar((-5.80,.78*s,1.86),(-4.92,.78*s,1.0),.05,.06,'gonrust'); b.bar((-4.95,.78*s,1.02),(-3.55,.70*s,1.06),.06,.10,'gonrust'); b.bar((-3.6,.6*s,.62),(-4.45,.60*s,.55),.05,.05,'gonrust'); b.bar((-4.45,.6*s,.55),(-4.75,.78*s,1.0),.04,.04,'gonrust'); b.bar((-3.88,.8*s,1.05),(-3.88,.8*s,1.8),.05,.05,'gonrust',up=(1,0,0))
b.bar((-5.8,-.78,1.86),(-5.8,.78,1.86),.05,.05,'gonrust'); b.bar((-4.93,-.78,1.0),(-4.93,.78,1.0),.05,.07,'gonrust'); b.tint=(.055,.05,.048); b.box('gondark',(-4.42,0,1.42),(.98,1.3,.72),bev=.03); b.tint=(.16,.10,.085); b.box('gonrust',(-4.42,0,1.80),(1.15,1.5,.05))
for x,y in((-4.72,-.42),(-4.22,-.42),(-4.50,.10),(-4.72,.50)):
    b.tint=(.40,.40,.385); b.lathe('gonpaint',(x,y,1.83),(0,0,1),[(0,.13),(.03,.135),(.04,.12),(.07,.15),(.12,.165),(.32,.165),(.38,.150),(.42,.11),(.435,.03)],20); b.lathe('gonpaint',(x,y,2.24),(0,0,1),[(-.03,.108),(.13,.108),(.13,.100),(-.03,.100)],18); b.tint=(.36,.25,.10); b.tube('gonsteel',[(x,y,2.24),(x,y,2.35)],.022,6)
b.tint=(.030,.28,.21); b.box('gonpaint',(-3.55,.72,1.12),(.55,.50,.14),bev=.03); b.box('gonpaint',(-3.55,.94,1.32),(.55,.08,.32),bev=.03)
b.tint=BRN; # mast of the tail
for s in(1,-1): b.bar((-2.70,.36*s,3.0),(-2.70,.36*s,4.48),.07,.07,'gonrust',up=(1,0,0)); b.bar((-3.95,.36*s,4.42),(-2.30,.36*s,4.44),.06,.07,'gonrust'); b.bar((-3.65,.36*s,3.90),(-2.68,.36*s,3.92),.05,.05,'gonrust'); b.bar((-3.65,.36*s,3.88),(-3.65,.36*s,4.42),.045,.045,'gonrust',up=(1,0,0)); b.bar((-2.70,.36*s,3.9),(-2.15,.42*s,3.05),.05,.05,'gonrust'); b.bar((-2.35,.36*s,4.42),(-1.7,.80*s,4.08),.05,.05,'gonrust')
[b.bar((x,-.36,z),(x,.36,z),.05,.05,'gonrust') for x,z in((-3.95,4.42),(-2.7,4.46),(-3.65,3.90),(-2.7,3.92))]
lamp((-3.3,0,4.0),1.4,W1); lamp((-4.4,.95,1.6),1.4,W1); lamp((-4.4,-.95,1.6),1.4,W1); lamp((-2.2,0,1.8),1.8,W1)
# ================================================================ tail: drive shafts welded into a lattice, eleven pairs of fins, a star of blades
tl=D(); TC=cat([(-3.35,0,3.92),(-3.8,0,3.90),(-4.4,0,3.80),(-5.11,0,3.68),(-5.93,0,3.55),(-6.75,0,3.39),(-7.58,0,3.21),(-8.37,0,3.00),(-8.75,0,2.86)],8); n=len(TC); 
def tp(t): x=t*(n-1); i=min(n-2,int(x)); return V(TC[i]).lerp(V(TC[i+1]),x-i)
def tf(t): d=(tp(min(1,t+.02))-tp(max(0,t-.02))).normalized(); return d,V((0,1,0)),(V((0,1,0)).cross(d)*-1 if V((0,1,0)).cross(d).z<0 else V((0,1,0)).cross(d))
rad=lambda t:.18*(1-t)+.05*t
ch=lambda t,k:tp(t)+(tf(t)[1]*(k*rad(t))+tf(t)[2]*(rad(t)*(-.45)) if k else tf(t)[2]*rad(t)*.75)
tl.tint=(.24,.13,.10)
for k in(-1,0,1): tl.tube('gonsteel',[ch(t,k) for t in np.linspace(0,1,34)],.027 if k else .030,6)
J=34
for i in range(J):
    t0,t1=i/J,(i+1)/J; tl.tint=(.14,.08,.068)
    for a,c_ in((1,0),(-1,0),(1,-1)): tl.tube('gonsteel',[ch(t0,a),ch(t1,c_)],.010,4); tl.tube('gonsteel',[ch(t0,a),ch(t0,c_)],.009,4)
    p=tp(t0+.02); tl.tint=(.18,.13,.11); d=tf(t0)[0]; tl.lathe('gonsteel',p-tf(t0)[2]*rad(t0)*.5,d,[(-.05,.02),(-.04,.045),(.04,.045),(.05,.02)],8)
for i in range(11):
    t=.09+i*.080; L_=.92*(1-t)+.42*t; h_=.92*(1-t)+.46*t; d,y_,u_=tf(t); d1=d
    # a hood of sheet steel: ridge that arches from the front corner up to a tip swept back, one leg down to the lattice on each side, all edges hollow
    o_=ch(t,0); F_=o_+d*(-.42*L_)+u_*(h_*.34); T_=o_+d*(.84*L_)+u_*(h_*1.02); M_=o_+d*(.02*L_)+u_*(h_*1.18); rd=lambda q:F_*(1-q)**2+M_*(2*q*(1-q))+T_*q*q; ou=rr(0,1); c_=rr(.8,1.1); rim=[]
    for s in(1,-1):
        Bp=o_+d*(.20*L_)+y_*(s*rad(t)*1.75)-u_*(.02+.04*h_); G=[]
        for q in np.linspace(0,1,9):
            row=[]
            for k in np.linspace(0,1,7): k_=1-(1-k)**1.15; ce=rd(.5).lerp(Bp,k_); p=rd(q).lerp(Bp,k_); p=ce+(p-ce)*(1-1.75*k_*(1-k_))+y_*(s*.30*L_*k_*(1-k_)*(1-.5*abs(2*q-1))); row.append(p)
            G.append(row)
        tl.tint=(.66*c_,.50*c_,.52*c_); tl.sh('gonrust',G,o_-u_*.5,uv=[[(ou+v.x/1.2,v.z/1.2+s*.2) for v in r] for r in G]); led([r for r in G[0]][::2]+[Bp]+[r for r in G[-1]][::-1][2::2],B=tl,w=.6)
        tl.tint=(.10,.065,.055); [tl.tube('gonsteel',[ch(t+.012*e_,s),rd(.5+.14*e_).lerp(Bp,.30)],.009,4) for e_ in(-1,1)]
led([ch(t,1)-V((0,0,.02)) for t in np.linspace(0,1,40)],B=tl,w=.6); led([ch(t,-1)-V((0,0,.02)) for t in np.linspace(0,1,40)],B=tl,w=.6)
e=tp(1); 
for i in range(17):
    v=V((rg.normal(-.35,.7),rg.normal(0,.8),rg.normal(-.1,.75))).normalized(); c_=rr(.8,1.2); leaf(tl,e,v,v.orthogonal(),rr(.32,.58),.10,3,curl=.08,m='gonrust',K=(4,3),tint=(.5*c_,.40*c_,.36*c_),blade=True)
tl.tint=(.2,.12,.1); tl.lathe('gonsteel',e,(1,0,0),[(-.07,0),(-.05,.06),(.05,.06),(.07,0)],10)
tl.make('tail')
# ================================================================ steering wheel, road wheels
es=empty('steer',W1((.64,.42,1.58))); st=H(); ax=V((-.68,0,.72)).normalized(); st.tint=(.06,.058,.055); st.torus('gondark',(0,0,0),ax,.205,.014,28,7); e1=V((0,1,0)); e2=ax.cross(e1); [st.tube('gonsteel',[(0,0,0),(e1*math.cos(a)+e2*math.sin(a))*.2],.010,5) for a in(pi/2,pi/2+2.09,pi/2+4.19)]; st.lathe('gonsteel',(0,0,0),ax,[(-.03,.03),(.012,.035),(.018,.02),(.02,0)],12); st.make('steer',parent=es)
def whl(name,x,y,R,W,hub,rim):
    e=empty('wheel_'+name,(x,y,R)); w=H(); sd=1 if y>0 else -1; a=(0,sd,0); h=W/2; w.tint=(.15,.14,.13); w.lathe('gonrub',(0,0,0),a,[(-h*.8,R*.60),(-h,R*.72),(-h,R*.88),(-h*.84,R*.965),(-h*.3,R*.985),(h*.3,R*.985),(h*.84,R*.965),(h,R*.88),(h,R*.72),(h*.8,R*.60)],36); w.tint=(.10,.095,.09)
    for i in range(32):
        t=2*pi*i/32
        for q in(-1,1): w.box('gonrub',(math.cos(t)*R*.985,q*W*.26,math.sin(t)*R*.985),(.03,W*.44,.045),Matrix.Rotation(-t,3,'Y')@Matrix.Rotation(q*.4,3,'X'),.004)
    w.tint=rim; w.lathe('gonpaint',(0,0,0),a,[(h*.75,R*.62),(h*.62,R*.585),(h*.1,R*.55),(h*.10,R*.40),(h*.45,R*.32),(h*.5,R*.17),(h*.95,R*.15),(h,R*.06),(h,.0)],28)
    for i in range(6): t=i*pi/3; w.tint=(.02,.02,.02); w.lathe('gondark',(math.cos(t)*R*.46,sd*(h*.16),math.sin(t)*R*.46),a,[(0,R*.055),(.004,0)],10); w.tint=hub; w.rivet('gonsteel',(math.cos(t+.5)*R*.235,sd*h*.52,math.sin(t+.5)*R*.235),a,.016)
    w.make('wheel_'+name,parent=e)
RR=(.20,.035,.025)
for s,q in((1,'L'),(-1,'R')): whl('F'+q,1.775,.84*s,.39,.25,(.3,.28,.25),RR); whl('R'+q,-1.775,.86*s,.39,.25,(.3,.28,.25),RR); whl('L'+q,2.55,2.93*s,.32,.21,(.3,.28,.25),(.36,.32,.25))
empty('fire_M',(8.34,0,3.66))
for s in(1,-1): empty('head_'+('L' if s>0 else 'R'),(2.58,.70*s,.78))
b.make('body'); pw.make('paws'); np.save('out/gonkirin_led.npy',np.array(LED,np.float32))
from collections import Counter; C=Counter()
for o in bpy.data.objects:
    if o.type=='MESH': C[o.data.materials[0].name]+=sum(len(p.vertices)-2 for p in o.data.polygons)
print('TRIS',sum(C.values()),dict(C),'LED',len(LED)); bpy.ops.wm.save_as_mainfile(filepath='out/gon_raw.blend')
