# Behind Closed Eyes (Spencer Hansen and team, 2026): a sitting creature carved in steps out of stacked blocks, ring eyes, a trunk down to the door between its legs. Sizes from seven photos, people for scale: 5.7 m high
from sculpt import *
from sculpt import _run,_me
NZ=N3();P_=(.088,.176,None)[LOD]
mixn=lambda a,b,t:a+(b-a)*np.asarray(t)[:,None]
ip=lambda z,T:np.interp(z,[t[0] for t in T],[t[1] for t in T])
F0=-.55  # f: metres in front of the eyes; page front is -y
def st(x,p=P_,s=.5,keep=0.):  # middle of the layer a point is in
    if p is None:return x
    t=x/p+s;c=np.floor(t);q=t-c-.5;e=.34;return p*(c+.5-s+np.sign(q)*np.maximum(np.abs(q)-e,0)/(.5-e)*.5)   # a staircase with slanted edges
def rib(x,p=P_,s=.5,a=.011):  # rounded ridge on every layer
    if p is None:return 0*x
    q=np.abs(x/p+s-np.floor(x/p+s)-.5)*2;return a*(p/.088)*q**3
def sect(chain,f,z,k=.12):  # outline seen from the side: chain of round bones
    d=None
    for a,b,ra,rb in chain:
        a=np.array(a,float);b=np.array(b,float);e=b-a;t=np.clip(((f-a[0])*e[0]+(z-a[1])*e[1])/(e@e),0,1);q=L2(f-a[0]-e[0]*t,z-a[1]-e[1]*t)-(ra+(rb-ra)*t);d=q if d is None else smin(d,q,k)
    return d
ARM=[((-.98,2.35),(-.42,2.80),.50,.60),((-.42,2.80),(-.18,2.55),.60,.60),((-.18,2.55),(.16,.75),.56,.44),((.16,.75),(.42,.16),.44,.26),((.42,.20),(1.20,.05),.24,.11)]
TRK=[((-.16,4.25),(-.04,3.65),.25,.27),((-.04,3.65),(.16,2.95),.27,.37),((.16,2.95),(.19,2.62),.37,.49),((.19,2.62),(.20,2.36),.49,.44)]
def arm(x,f,z):
    a=np.abs(x);toe=np.clip((.55-z)/.5,0,1)*np.clip((f-.15)/.9,0,1);xc=ip(z,[(0,.94),(.25,.86),(.8,.80),(1.4,.81),(2.2,.93),(3.0,1.02),(3.4,1.02)])+.12*toe;hw=ip(z,[(0,.47),(.25,.37),(.8,.305),(1.4,.33),(2.2,.43),(3.0,.475),(3.4,.475)])+.06*toe
    ur=(a-xc)/hw;w_=(2/11,2/6,None)[LOD];out=np.maximum(np.abs(ur)-1,0)*hw;u=np.clip(np.abs(st(ur,w_)),0,1);ins=.60*(1-np.sqrt(np.maximum(1-u**2.3,0)))*np.where(ur<0,.6,1.)*ip(z,[(0,.25),(.5,.50),(1.6,.72),(2.6,1)])
    d=sect(ARM,f,z)+ins+(0 if w_ is None else rib(ur,w_)*.088/w_*hw*w_/.088*2.0);return np.maximum(smax(d,out-.0,.01)+(out>0)*.05,-z-.05)
def armx2(f,z):return ip(z,[(1.4,.81),(2.2,.93),(3.0,1.02)])+ip(z,[(1.4,.33),(2.2,.43),(3.0,.475)])
def side(P,F_2,Z_2):  # distance to a line of points, positive on its inner side
    d=None
    for a_,b_ in zip(P,P[1:]):
        e_=np.array(b_,float)-np.array(a_);t_=np.clip(((F_2-a_[0])*e_[0]+(Z_2-a_[1])*e_[1])/(e_@e_),0,1);px,pz_=F_2-a_[0]-e_[0]*t_,Z_2-a_[1]-e_[1]*t_;r_=np.hypot(px,pz_);sg=np.sign(e_[0]*pz_-e_[1]*px);q=r_*sg;d=q if d is None else np.where(np.abs(q)<np.abs(d)-1e-9,q,d)
    return d
def inarch(F,Z):return -smax(side([(-.42,2.86),(-.16,2.55),(.16,.75)],F,Z)+ip(Z,[(.9,.11),(1.6,.085),(2.3,.0)]),-side([(-.36,2.84),(-.98,2.37),(-1.6,1.55)],F,Z),.05)
def trunk(x,f,z):
    a=np.abs(x);hw=ip(z,[(1.8,.37),(2.3,.395),(3.0,.375),(3.5,.305),(4.1,.275),(4.5,.28)]);xc=hw-.012;ur=(a-xc)/hw;w_=(2/8,2/4,None)[LOD];out=np.maximum(np.abs(ur)-1,0)*hw;u=np.clip(np.abs(st(ur,w_)),0,1);ins=.25*(1-np.sqrt(np.maximum(1-u**2.9,0)))*np.where(ur<0,.30,1.);return smax(sect(TRK,f,z)+ins+(0 if w_ is None else rib(ur,w_)*hw*1.5),out,.01)+(out>0)*.05
def skull(x,f,z):  # head and neck in upright layers, seen from the side like a map
    q=st(x);P=(q,f,z);d=ell(P,(0,-.88,4.42),(.70,.86,.82));d=smin(d,ell(P,(0,-.80,4.92),(.62,.66,.46)),.25);d=smin(d,cap(P,(0,-1.12,4.1),(0,-1.45,3.3),.50,.74),.35);return d+rib(x)*2.0
def ears(x,f,z):
    p=.15 if LOD<2 else None;a=np.abs(x);zz=z+.10*(f+.9) if 0 else z;q=st(zz,p,.2);r=ip(q,[(4.80,.40),(5.1,.35),(5.35,.285),(5.58,.19),(5.75,.135)])
    bul=0 if p is None else (1-np.abs(((zz/p+.2)%1)-.45)**2*3.2)*.055;d=L2(a-.275-.02*(z-5),(f+.90+.10*(z-5.1))/1.15)-r-bul;return np.maximum(d*.85,np.maximum(z-5.735,4.8-z))
def sockets(x,f,z):  # rings stepping back round each eye
    a=np.abs(x);q=(a-.345,f+.34,z-4.55);r=L2(q[0],q[2]*.94);p=(.085,.17,None)[LOD];rq=st(r,p,.35);h=.375*np.sqrt(np.clip(1-(rq/.44)**2.2,0,1))+(0 if p is None else -rib(r,p,.35,.014));d=np.maximum(q[1]-h,np.maximum(r-.415,-q[1]-.35));return d*.8
BR=[];BC=np.array([.335,-.40,4.86]);BX=np.array([.345,.40,.40])
for row in range(6):
    e=R2(14+15.5*row);n_=(5,5,4,4,3,3)[row]
    for i in range(n_):
        t=R2((i-(n_-1)/2)*(30 if row<4 else 36)+(6 if row%2 else -4));d_=np.array([math.sin(t)*math.cos(e*.75),math.cos(t)*math.cos(e),math.sin(e)]);p=BC+BX*d_*.97
        if p[0]>.03:BR.append((*p,.088-.004*row))
def brow(x,f,z):
    a=np.abs(x);d=ell((st(a),f,z),BC,BX*.96)
    if LOD<2:
        for bx,bf,bz,r in BR:
            q=L2((a-bx)/.95,f-bf,(z-bz)/1.12)-r;d=np.minimum(d,q)
    return d
def torso(x,f,z):
    a=np.abs(x);e=3.2
    def body(a,f,z):return (((a/1.18)**e+(np.abs(f+1.32)/1.10)**e+(np.abs(z-1.70)/1.90)**e+1e-9)**(1/e)-1)*1.05
    sl=.13*np.sin(f*2.1+.6)+.03*NZ((a,f,z*.3),1.6);p=(.115,.19,None)[LOD];zz=z+sl;lo=body(a,f,st(zz,p))
    lo=np.minimum(lo,ell((a,f,st(zz,p)),(.93,-.95,1.10),(.50,.86,1.35)))   # thigh
    if p is not None:lo=lo+rib(zz,p,.5,.050)*(.088/p if 0 else 1)*.75-.012
    hi=body(st(a),f,z)+rib(a)*2.0;q=(st(a)-.72)/.66;qa=np.clip(np.abs(q),0,1);q=np.where(np.abs(q)<1,.75*np.sqrt(1-(1-qa)**2)+.25*qa,np.abs(q));hi=smin(hi,ell((.66*q,f,z),(0,-1.42,2.72),(.66,.95,1.0)),.12)
    k=np.clip((z-(2.35+.25*(f+1.3)))/.10,0,1);d=lo*(1-k)+hi*k;return np.maximum(d,-z-.05)
def whole(P):
    x,y,z=P;f=-y+F0;d=np.minimum(torso(x,f,z),skull(x,f,z));d=np.minimum(d,arm(x,f,z));d=np.minimum(d,ears(x,f,z));d=np.minimum(d,sockets(x,f,z));d=np.minimum(d,brow(x,f,z));t=trunk(x,f,z)
    # the gap behind the trunk, under the chin
    d=np.maximum(d,-np.maximum(np.maximum(np.abs(x)-.80,np.maximum(z-3.98,3.28-z)),np.maximum(-.62-f,f-.9))) if LOD<2 else d
    d=np.minimum(d,t)
    # holes of the eyes, the room between the legs
    a=np.abs(x);d=np.maximum(d,-np.maximum(L2(a-.345,z-4.55)-.075,-.45-f));room=np.maximum(np.maximum(a-.49-.05*np.clip(1-z,0,1)*0,z-1.90),np.maximum(-1.72-f,f-2));return np.maximum(d,-room)
b=K()
def room(x,f,z):return np.maximum(np.maximum(np.abs(x)-.49,z-1.90),np.maximum(-1.72-f,f-2))
def gap(x,f,z):return np.maximum(np.maximum(np.abs(x)-.80,np.maximum(z-3.98,3.28-z)),np.maximum(-.62-f,f-.9))
def mcw(fn,lo,hi,st_,warp):  # marching cubes on a bent grid, so that the grid follows the ribs. warp: grid place -> real place
    g=lambda P:fn(*warp(*P));st_=np.array(st_,float);v,f=mc(lambda P:g([P[i]*st_[i] for i in range(3)]),np.array(lo)/st_,np.array(hi)/st_,1.0);v=np.stack(warp(*(v*st_).T),1);p=v[f]-v.mean(0)
    return v,(f if (p[:,0]*np.cross(p[:,1],p[:,2])).sum()>0 else f[:,::-1])
if LOD==2:v,f=mc(whole,(-1.62,-1.95,-.06),(1.62,2.02,5.80),.055)
if LOD==2:  # soft and even, then few triangles
    E_=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);E_=np.vstack([E_,E_[:,::-1]]);cn_=np.bincount(E_[:,0],minlength=len(v))[:,None]
    for w_ in(.6,.6,-.35)*4:v=v+w_*(np.stack([np.bincount(E_[:,0],v[E_[:,1],q],len(v)) for q in range(3)],1)/np.maximum(cn_,1)-v)
if LOD<2:
    yf=lambda y:-y+F0;SQ=((-.5,-.36,-.12,.12,.36),(-.5,-.33,.33))[LOD]
    def cols(p,s,lo,hi):  # where the columns of the net stand: on every rib its edges, its slants and its back
        o=[]
        for k in range(int(np.floor(lo/p+s))-1,int(np.ceil(hi/p+s))+1):o+=[(k+.5+q-s)*p for q in SQ]
        o=np.array(o);return o[(o>lo-1e-6)&(o<hi+1e-6)]
    def ring(d2,c,sp,R=3.2):  # first outline round c=(f,z), evenly spaced
        t=np.linspace(0,2*pi,2000,endpoint=False);a=np.zeros(2000);b_=np.full(2000,R)
        # from outside inwards: first touch, then halve
        r=np.full(2000,R);done=np.zeros(2000,bool)
        for rr_ in np.linspace(R,.02,260):
            h_=d2(c[0]+rr_*np.cos(t),c[1]+rr_*np.sin(t))<0;n_=h_&~done;r[n_]=rr_;done|=h_
        lo=r.copy();hi=r+R/255
        for _ in range(18):m=(lo+hi)/2;h_=d2(c[0]+m*np.cos(t),c[1]+m*np.sin(t))<0;lo=np.where(h_,m,lo);hi=np.where(h_,hi,m)
        q=np.stack([c[0]+lo*np.cos(t),c[1]+lo*np.sin(t)],1);l=np.r_[0,np.cumsum(np.hypot(*(np.roll(q,-1,0)-q).T))];n=max(12,int(l[-1]/sp));u=np.arange(n)/n*l[-1];qq=np.vstack([q,q[:1]]);return np.stack([np.interp(u,l,qq[:,0]),np.interp(u,l,qq[:,1])],1)
    def flow(q,d2,it=14):  # slides the outline along the slope until it lies on the new one; where there is none left it stops on the ridge
        q=q.copy();e=.004;best=q.copy();bd=np.full(len(q),9.)
        for _ in range(it):
            d=d2(q[:,0],q[:,1]);k=np.abs(d)<bd;best[k]=q[k];bd=np.minimum(bd,np.abs(d));gx=(d2(q[:,0]+e,q[:,1])-d2(q[:,0]-e,q[:,1]))/(2*e);gz=(d2(q[:,0],q[:,1]+e)-d2(q[:,0],q[:,1]-e))/(2*e);g2=np.maximum(gx*gx+gz*gz,.25);st_=np.clip(d,-.12,.12)*.9;q=q-np.stack([gx,gz],1)*(st_/g2)[:,None]
        d=d2(q[:,0],q[:,1]);k=np.abs(d)<bd;best[k]=q[k];return best
    from mathutils.geometry import tessellate_polygon as tess
    def net(R3,close=True,caps=False):  # rows of points -> triangles
        a,m=R3.shape[:2];v=R3.reshape(-1,3);I=np.arange(a-1)[:,None]*m;J=np.arange(m if close else m-1)[None];A=(I+J).ravel();B=(I+(J+1)%m).ravel();f=np.vstack([np.stack([A,B,B+m],1),np.stack([A,B+m,A+m],1)]);tn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);f=f[np.linalg.norm(tn,axis=1)>2e-7]
        if caps:
            for r,o_ in((0,0),(a-1,(a-1)*m)):
                q=R3[r];T=np.array(tess([[V((p[1],p[2],0)) for p in q]])).reshape(-1,3)+o_;tc=np.cross(v[T[:,1]]-v[T[:,0]],v[T[:,2]]-v[T[:,0]])[:,0];sd=np.sign(R3[r][:,0].mean()-R3[a//2][:,0].mean());T=np.where((np.sign(tc)*sd>0)[:,None],T,T[:,::-1]);FC.append(T)
        FC_=np.vstack(FC) if FC else np.zeros((0,3),int);FC.clear();p=v[f]-v.mean(0);return v,np.vstack([f if (p[:,0]*np.cross(p[:,1],p[:,2])).sum()>0 else f[:,::-1],FC_]).astype(int)
    FC=[]
    sp_=(.046,.11)[LOD];MESH={}
    def limb(chain,w_,insf,xw,c):
        q0=ring(lambda f,z:sect(chain,f,z),c,sp_);rows=[];cs=cols(w_,.5,-1,1);half=[]
        for sg in(-1,1):
            q=q0
            L=[]
            for w in (cs[cs>=0] if sg>0 else cs[cs<0][::-1]):q=flow(q,lambda f,z:sect(chain,f,z)+insf(w,z));L.append((w,q))
            # the outer side goes on in small steps towards its middle
            for e_,dw in ((.05,0),(.060,.07),(.120,.07),(.130,.14)) if LOD==0 else ((.10,0),):q=flow(q,lambda f,z:sect(chain,f,z)+insf(w,z)+e_,20);L.append((w*(1-dw),q))
            half.append(L)
        for w,q in half[0][::-1]+half[1]:rows.append(np.stack([xw(w,q[:,0],q[:,1]),-(q[:,0]-F0),q[:,1]],1))
        return net(np.array(rows),caps=True)
    def armx(w,f,z):toe=np.clip((.55-z)/.5,0,1)*np.clip((f-.15)/.9,0,1);return ip(z,[(0,.94),(.25,.86),(.8,.80),(1.4,.81),(2.2,.93),(3.0,1.02),(3.4,1.02)])+.12*toe+w*(ip(z,[(0,.47),(.25,.37),(.8,.305),(1.4,.33),(2.2,.43),(3.0,.475),(3.4,.475)])+.06*toe)
    w_=(2/11,2/6)[LOD];MESH['arm']=limb(ARM,w_,lambda w,z:.60*(1-math.sqrt(max(1-min(abs(float(st(np.array(w),w_))),1)**2.3,0)))*(.6 if w<0 else 1)*ip(z,[(0,.25),(.5,.50),(1.6,.72),(2.6,1)])+float(rib(np.array(w),w_)/w_*.088)*(3.6,4.0)[LOD],armx,(-.15,1.9))
    w2=(2/8,2/4)[LOD];hwt=lambda z:ip(z,[(1.8,.37),(2.3,.395),(3.0,.375),(3.5,.305),(4.1,.275),(4.5,.28)]);MESH['trunk']=limb(TRK,w2,lambda w,z:.25*(1-math.sqrt(max(1-min(abs(float(st(np.array(w),w2))),1)**2.9,0)))*(.30 if w<0 else 1)+float(rib(np.array(w),w2)/w2*.088)*(3.4,3.8)[LOD],lambda w,f,z:hwt(z)-.012+w*hwt(z),(.1,2.9))
    gapb=lambda f,z:np.minimum(np.minimum(f+.62,3.98-z),z-3.28)   # >0 in the hole under the chin
    def sheet(d3,c,xm):  # upright layers: outline in the middle, then slide outwards layer by layer
        cs=cols(P_,.5,0,xm);q=ring(lambda f,z:d3(cs[0]*0,f,z),c,sp_);L=[np.stack([np.zeros(len(q)),-(q[:,0]-F0),q[:,1]],1)];
        for x in cs:
            q=flow(q,lambda f,z:d3(x,f,z));L.append(np.stack([np.full(len(q),x),-(q[:,0]-F0),q[:,1]],1))
            if np.abs(d3(x,q[:,0],q[:,1])).mean()>.03:break
        for e_,dx in((.05,.0),(.06,.02),(.13,.02)):q=flow(q,lambda f,z:d3(x,f,z)+e_,20);L.append(np.stack([np.full(len(q),x-dx),-(q[:,0]-F0),q[:,1]],1))
        R3=np.array(L);R3=np.vstack([(R3*np.array([-1,1,1]))[:0:-1],R3]);return net(R3,caps=True)
    sk=lambda x,f,z:smax(skull(np.full_like(f,x),f,z),gapb(f,z),.05);MESH['sk']=sheet(sk,(-1.1,4.2),.95)
    cutz=lambda f:2.35+.25*(f+1.3)
    def hi3(x,f,z):return smax(torso(np.full_like(f,x),f,np.maximum(z,cutz(f)+.101)),cutz(f)-.03-z,.02)
    MESH['hi']=sheet(hi3,(-1.35,2.9),1.56)
    # lower body: layers lying flat, outline by rays from the middle
    nt=(150,64)[LOD];t=np.linspace(0,2*pi,nt,endpoint=False);pz=(.115,.19)[LOD];L=[]
    for zz in cols(pz,.5,-.22,2.95):
        lo=np.zeros(nt);hi=np.full(nt,2.2)
        sl=lambda f:.13*np.sin(f*2.1+.6)
        for _ in range(20):
            m=(lo+hi)/2;x=m*np.cos(t);f_=-1.15+m*np.sin(t);zr=zz-sl(f_)-.03*NZ((np.abs(x),f_,zz*.3),1.6);h_=torso(x,f_,np.minimum(zr,cutz(f_)-1e-3))<0;lo=np.where(h_,m,lo);hi=np.where(h_,hi,m)
        x=lo*np.cos(t);f_=-1.15+lo*np.sin(t);zr=zz-sl(f_)-.03*NZ((np.abs(x),f_,zz*.3),1.6);L.append(np.stack([x,-(f_-F0),np.minimum(zr,cutz(f_)+.02)],1))
    for k_ in(.66,.33,.01):
        x=lo*k_*np.cos(t);f_=-1.15+lo*k_*np.sin(t);L.append(np.stack([x,-(f_-F0),cutz(f_)+.02],1))
    vl,fl=net(np.array(L));op=(np.abs(vl[:,0])<.475)&(vl[:,2]<1.90)&(yf(vl[:,1])>-1.0);fl=fl[~op[fl].all(1)];MESH['lo']=(vl,fl)
    L=[];pe=.15;nt=(40,20)[LOD];t=np.linspace(0,2*pi,nt,endpoint=False)
    for zz in sorted(list(np.arange(4.80,5.735,pe/(6,4)[LOD]))+[5.735,5.736,5.70]):
        q=(zz/pe+.2)%1;r=float(ip(st(np.array(zz),pe,.2),[(4.80,.40),(5.1,.35),(5.35,.285),(5.58,.19),(5.75,.135)]))+(1-abs(q-.45)**2*3.2)*.055-.03
        if zz==5.736:r=.001
        L.append(np.stack([.275+.02*(zz-5)+r*np.cos(t),-((-.90-.10*(zz-5.1)+r*1.15*np.sin(t))-F0),np.full(nt,zz)],1))
    MESH['ears']=net(np.array(L))
    L=[];nt=(56,26)[LOD];t=np.linspace(0,2*pi,nt,endpoint=False);pr=(.085,.14)[LOD]
    for r in list(cols(pr,.35,.06,.40))+[.415]:
        h_=.375*math.sqrt(max(0,1-(float(st(np.array(r),pr,.35))/.44)**2.2))-float(rib(np.array(r),pr,.35,.014));L.append(np.stack([.345+r*np.cos(t),np.full(nt,-((-.34+h_)-F0)),4.55+r/.97*np.sin(t)],1))
    e_=L[-1].copy();e_[:,1]=-(-.55-F0);L.append(e_);e_=e_.copy();e_[:,0]=.30+(e_[:,0]-.345)*.72;e_[:,2]=4.55+(e_[:,2]-4.55)*.8;e_[:,1]=-(-.95-F0);L.append(e_);v0,f0=net(np.array(L));c_=v0[f0].mean(1);tn=np.cross(v0[f0[:,1]]-v0[f0[:,0]],v0[f0[:,2]]-v0[f0[:,0]])
    if tn[:len(f0)//3,1].sum()>0:f0=f0[:,::-1]
    MESH['so']=(v0,f0);qb=(.020,.045)[LOD];eh=lambda x,f,z:-np.maximum(L2(np.abs(x)-.345,z-4.55)-.10,-.45-f);MESH['br']=mc(lambda P:np.maximum(brow(P[0],yf(P[1]),P[2]),eh(P[0],yf(P[1]),P[2])),(-.84,-.75,4.4),(.84,.4,5.5),qb)
    # what is hidden in the other parts goes
    F_=dict(arm=arm,trunk=trunk,sk=lambda x,f,z:np.maximum(skull(x,f,z),gapb(f,z)),hi=lambda x,f,z:np.maximum(np.maximum(torso(x,f,np.maximum(z,cutz(f)+.101)),cutz(f)-z),-room(x,f,z)),lo=lambda x,f,z:np.maximum(np.maximum(torso(x,f,np.minimum(z,cutz(f)-1e-3)),z-cutz(f)),-room(x,f,z)),ears=ears,so=sockets,br=brow)
    V_=[];T_=[];o=0
    for nm,(va,fa) in MESH.items():
        mir=nm in('arm','trunk','ears','so');k0=0
        for m_ in((1,-1) if mir else (1,)):
            vb=va*np.array([m_,1,1]);fb=fa if m_>0 else fa[:,::-1];ins=np.full(len(vb),9.)
            for k2,fn in F_.items():
                if k2!=nm:ins=np.minimum(ins,fn(vb[:,0],yf(vb[:,1]),vb[:,2]))
            if nm=='trunk':ins=np.where(vb[:,0]*m_<-.004,-1,ins)
            e3=np.max([np.linalg.norm(vb[fb[:,a_]]-vb[fb[:,a_-1]],axis=1) for a_ in range(3)],0);cg=vb[fb].mean(1);ic=np.full(len(fb),9.)
            for k2,fn in F_.items():
                if k2!=nm:ic=np.minimum(ic,fn(cg[:,0],yf(cg[:,1]),cg[:,2]))
            if nm=='arm':fq_=yf(cg[:,1]);rm_=(np.abs(cg[:,0])>armx2(fq_,np.maximum(cg[:,2],1.9))-.17)&(inarch(fq_,cg[:,2])>.05)&(cg[:,2]>1.80)&(cg[:,2]<2.85)&(fq_>-1.3);fb=fb[~rm_];e3=e3[~rm_];ic=ic[~rm_]
            fb=fb[~((ins[fb]<-.030).all(1)&(ic<-.03)&(e3<.30))&(vb[fb][:,:,2]>-.04).any(1)];V_.append(vb);T_.append(fb+o);o+=len(vb);k0+=len(fb)
        print(nm,len(fa),k0)
    v=np.vstack(V_);f=np.vstack(T_)
    i_=(np.abs(v[:,0])<.492)&(v[:,2]<1.9)&(yf(v[:,1])>-1.70)&(yf(v[:,1])<1.0);v[i_,0]=np.where(v[i_,0]>0,1,-1)*.494   # nothing sticks into the doorway
    # a plain body just under the skin: only what shows through the last slits between the parts is kept
    from mathutils.bvhtree import BVHTree
    bt=BVHTree.FromPolygons(v.tolist(),f.tolist());core=lambda P:np.min([fn(P[0],yf(P[1]),P[2]) for fn in F_.values()],0)+.032
    vc,fc=mc(core,(-1.6,-1.95,-.1),(1.6,2.05,5.8),(.052,.10)[LOD]);nc=vnorm(vc,fc);cg=vc[fc].mean(1);ng=np.cross(vc[fc[:,1]]-vc[fc[:,0]],vc[fc[:,2]]-vc[fc[:,0]]);ng/=np.linalg.norm(ng,axis=1,keepdims=True)+1e-12;R_=np.random.default_rng(3).normal(size=(46,3));R_[:,2]=np.abs(R_[:,2])*.7-.12;R_/=np.linalg.norm(R_,axis=1,keepdims=True);kp=np.zeros(len(fc),bool)
    for i in np.where(cg[:,2]>0)[0]:
        o_=V(cg[i]+ng[i]*.003)
        for d_ in R_[(R_@ng[i])>.12]:
            if bt.ray_cast(o_,V(d_))[0] is None:kp[i]=True;break
    print('core',len(fc),kp.sum());fk=np.zeros(len(vc),bool);fk[fc[kp].ravel()]=True;fc=fc[fk[fc].any(1)];f=np.vstack([f,fc+len(v)]);v=np.vstack([v,vc])
    # folded bits that only show their back are turned round
    yb,yt=-(-1.72-F0),-(-.23-F0);w_=[(-.49,yt,0),(-.49,yb,0),(-.49,yb,1.9),(-.49,yt,1.9),(.49,yt,0),(.49,yb,0),(.49,yb,1.9),(.49,yt,1.9),(-.72,yt,0),(.72,yt,0),(.72,yt,2.45),(-.72,yt,2.45)];o_=len(v)
    bt=BVHTree.FromPolygons(v.tolist()+w_,f.tolist()+[[o_+i for i in q] for q in((0,1,2,3),(4,5,6,7),(1,5,6,2),(0,4,7,3),(3,7,10,11),(8,0,3,11),(4,9,10,7))]);cg=v[f].mean(1);ng=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);ng/=np.linalg.norm(ng,axis=1,keepdims=True)+1e-12;rl=[V(t) for t in R_];D_=ng@R_.T
    def seen(i,s_):
        o_=V(cg[i]+s_*ng[i]*.003)
        return any(bt.ray_cast(o_,rl[k])[0] is None for k in np.where(D_[i]*s_>.1)[0])
    fl_=[i for i in np.where(cg[:,2]>.02)[0] if seen(i,-1) and not seen(i,1)];print('turned',len(fl_));f=np.array(f);f[fl_]=f[fl_][:,::-1]
v,f=deci(v,f,(int(__import__('os').environ.get('ND',205000)),30000,4300)[LOD]);n=vnorm(v,f)
# colours: brown blocks in the picture, here only weather: orange patches, grey on top, pale edges where the steps turn
x,y,z=v.T;ff=-y+F0;M_=np.array([.155,.112,.088]);c=np.ones((len(v),3))*(1+.10*NZ((x,y,z),.9)+.06*NZ((x,y,z),.25))[:,None]
c=mixn(c,np.array([1.40,1.12,.84]),np.clip(.8*NZ((x*1.3,y*1.3,z),1.1)-.55,0,.55));c=mixn(c,np.array([.86,.95,1.12]),np.clip(.7*NZ((x+9,y,z),1.5)-.15,0,.5))
up=np.clip(n[:,2],0,1);c=mixn(c,np.array([1.45,1.55,1.60]),up**2*.45)
if LOD<2:
    lift=np.zeros(len(v));
    for _ in range(2):pass
    e=(.030,.05)[LOD];lift=whole([x+n[:,0]*-e,y-n[:,1]*e,z-n[:,2]*e])/e+1;cv=np.clip(lift*1.6,0,1);va_=np.clip(.55-lift*1.15,0,1);c=c*(1-.62*va_**1.2)[:,None];c=mixn(c,np.array([2.0,1.90,1.85]),cv*.60)   # worn edges are paler
inn=(np.abs(x)<.50)&(ff>-1.74)&(ff<.1)&(z<1.92)&(z>-.1);dk=np.where(inn,np.clip((.25-ff)/.6,0,1),0);c=c*(1-.55*dk)[:,None]
# every triangle takes the picture from the side it looks to
tn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);tn/=np.linalg.norm(tn,axis=1,keepdims=True)+1e-12;ax=np.where(np.abs(tn[:,0])*1.0>np.abs(tn[:,1])*1.0,0,1);ax=np.where(np.abs(tn[:,2])>.86,2,ax)
for k,uv in((0,np.stack([y+.37,z],1)),(1,np.stack([x,z],1)),(2,np.stack([x+.2,y],1))):put(b,'blok',v,f[ax==k],n,c,uv)
# eyes: turned rings, grey and worn, with a dark hole
for s in(-1,1):
    o=V((s*.345,-(.045-F0),4.55));nn=V((s*.10,-1,.02)).normalized();pr=[(-.16,.22),(0,.235),(.030,.232),(.040,.218),(.040,.195),(.028,.180),(.030,.160),(.046,.150),(.050,.128),(.036,.112),(.042,.100),(.052,.088),(.050,.070),(-.05,.066)]
    if LOD==2:pr=[(-.12,.22),(0,.235),(.04,.21),(.04,.07),(-.05,.066)]
    b.tint=(1,1,1);b.lathe('ring',o+nn*.005,nn,pr,(56,28,12)[LOD])
    b.tint=(.1,.1,.1);b.lathe('ring',o-nn*.05,nn,[(0,.07),(.001,.001)],(20,12,8)[LOD])
# lath frames on the ground round the feet
for s in(-1,1):
    L=[(s*.45,-(1.52-F0)),(s*1.05,-(1.50-F0)),(s*1.74,-(.55-F0)),(s*1.78,-(-1.0-F0)),(s*1.5,-(-2.30-F0))]
    for i in range(len(L)-1):
        b.tint=(1.1,1.05,.95);p,q=V((*L[i],.022)),V((*L[i+1],.022));b.rbar('lath',p,q,.045,.055)
b.tint=(1,1,1);b.rbar('lath',V((-1.5,-(-2.30-F0),.022)),V((1.5,-(-2.30-F0),.022)),.045,.055)
# the room: plain dark walls
if LOD<2:
    b.tint=(.42,.42,.42);yb,yt=-(-1.72-F0),-(-.23-F0)
    for p_,n_ in(([(-.49,yt,0),(-.49,yb,0),(-.49,yb,1.9),(-.49,yt,1.9)],0),([(.49,yb,0),(.49,yt,0),(.49,yt,1.9),(.49,yb,1.9)],0),([(-.49,yb,0),(.49,yb,0),(.49,yb,1.9),(-.49,yb,1.9)],1),([(-.49,yb,1.9),(.49,yb,1.9),(.49,yt,1.9),(-.49,yt,1.9)],2)):
        q=[V(t) for t in p_];c_=(q[0]+q[2])/2;nn=(q[1]-q[0]).cross(q[2]-q[0]);q=q if nn.dot(V((0,(yb+yt)/2,.95))-c_)>0 else q[::-1];b.add('blok',q,[(0,1,2,3)],[((t.y,t.z) if n_==0 else (t.x,t.z) if n_==1 else (t.x,t.y)) for t in q],False)
    for xa,xb,za,zb in((-.72,-.49,0,2.45),(.49,.72,0,2.45),(-.49,.49,1.9,2.45)):b.add('blok',[V((xa,yt,za)),V((xb,yt,za)),V((xb,yt,zb)),V((xa,yt,zb))],[(0,1,2,3)],[(xa,za),(xb,za),(xb,zb),(xa,zb)],False)
    for s_ in(-1,1):  # plugs behind the slits
        for xq,fa_,fb_,za,zb,w in((.505,-1.7,-.23,0,1.95,1),(.36,-.02,.12,2.9,4.2,1)):
            q=[V((s_*xq,-(fa_-F0),za)),V((s_*xq,-(fb_-F0),za)),V((s_*xq,-(fb_-F0),zb)),V((s_*xq,-(fa_-F0),zb))];nn=(q[1]-q[0]).cross(q[2]-q[0]);q=q if nn.x*s_*w>0 else q[::-1];b.tint=(.8,.8,.8);b.add('blok',q,[(0,1,2,3)],[(t.y,t.z) for t in q],False)
if LOD<2:  # inside the bent arm the ridges go on inwards, one behind the other, as on the photo
    nf,nz_=((92,104),(26,30))[LOD];F_2,Z_2=np.meshgrid(np.linspace(-1.45,.06,nf),np.linspace(1.25,3.0,nz_),indexing='ij')
    S_=inarch(F_2,Z_2)
    p_=(.074,.10)[LOD];nb_=1+.18*NZ((F_2,Z_2,0*F_2),.5);X_=armx2(F_2,np.maximum(Z_2,1.9))+.030-.10*np.maximum(S_,0)-.5*np.maximum(-.02-S_,0)-.060*np.abs(2*((S_*nb_/p_)%1)-1)**1.7-.9*np.maximum(-1.18-F_2,0)**1.25-.50*np.maximum(1.80-Z_2,0)**1.2
    vq=np.stack([X_.ravel(),-(F_2.ravel()-F0),Z_2.ravel()],1);I=np.arange(nf-1)[:,None]*nz_;J=np.arange(nz_-1)[None];A=(I+J).ravel();fq=np.vstack([np.stack([A,A+nz_,A+nz_+1],1),np.stack([A,A+nz_+1,A+1],1)])
    s0=S_.ravel();fq=fq[(s0[fq]>-.075).any(1)]
    for s_ in(-1,1):
        vs=vq*np.array([s_,1,1]);fs=fq.copy();tn_=np.cross(vs[fs[:,1]]-vs[fs[:,0]],vs[fs[:,2]]-vs[fs[:,0]])
        if tn_[:,0].mean()*s_<0:fs=fs[:,::-1]
        nq=vnorm(vs,fs);vl_=np.abs(2*((s0*nb_.ravel()/p_)%1)-1);cq=np.ones((len(vs),3))*(1.18-.5*vl_**2)[:,None]
        put(b,'blok',vs,fs,nq,cq,np.stack([vs[:,1]+.37,vs[:,2]],1))
# the bench inside
b.tint=(.5,.5,.5);b.rbox('lath',V((.33,-(-.95-F0),.42)),(.30,1.40,.05));b.rbox('lath',V((.20,-(-.95-F0),.21)),(.03,1.40,.40));b.tint=(.25,.25,.25);b.rbox('lath',V((0,-(-.9-F0),.006)),(.98,1.7,.02))
# small lights on the ground, as on the evening photo: amber outside, red at the feet, a red glow in the room
NL=[]
for x_,f_,tx,tf,tz,cl,e,lamp in((-1.95,.55,-1.0,.0,1.6,[1,.50,.05],420,1),(-1.85,-1.1,-1.2,-1.1,1.9,[1,.55,.06],240,1),(-.95,1.72,-.85,.3,1.0,[1,.05,.03],150,1),(.95,1.72,.85,.3,1.0,[1,.05,.03],190,1),(1.95,.35,1.0,0,1.5,[1,.05,.03],230,1),(1.85,-1.2,1.2,-1.1,1.9,[1,.05,.03],210,1),(0,-.75,0,-.9,1.0,[1,.07,.03],55,0),(.0,-3.0,0,-2.3,2.4,[1,.40,.05],260,1)):
    p=V((x_,-(f_-F0),.16));d=(V((tx,-(tf-F0),tz))-p).normalized();NL.append(dict(p=list(p+d*.05) if lamp else [0,-(f_-F0),1.5],e=e,c=cl,r=.05,**(dict(d=list(d),a=150,b=1) if lamp else {})))
    if lamp:
        b.tint=(.5,.5,.5);b.rbox('blk',V((x_,p.y,.012)),(.10,.10,.02))
        if LOD<2:b.tube('blk',[V((x_,p.y,.02)),V((x_,p.y,.10)),p-d*.03],.008,(8,5)[LOD]);b.tube('blk',[p-d*.03,p+d*.045],.026,(14,8)[LOD])
        g=b.tint=tuple(min(1,t*1.) for t in cl);b.lathe('gled',p+d*.046,d,[(0,.022),(.002,.001)],(12,6,4)[LOD])
__import__('json').dump(NL,open('eyes_night.json','w'));hdone(b,'eyes')
