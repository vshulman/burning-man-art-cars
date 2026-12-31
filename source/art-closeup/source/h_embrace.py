from herolib import *
FAR=LOD==2
from skimage import measure
from scipy.ndimage import map_coordinates
# Embrace (2014), 22 m. The taller figure stands at -x and looks to +x, the shorter one faces it. Rounded lumps melted together, then covered in thin wooden strips that follow the flow of the body
b=H();b.pv=(1,1,1,1);rng=np.random.default_rng(5);random.seed(5)
h=.13;O=(-13.2,-10.4,-.6);X,Y,Z=np.mgrid[O[0]:13.4:h,O[1]:10.6:h,O[2]:23:h].astype(np.float32)
def el(c,r,rot=(0,0,0)):
    M=Matrix.Rotation(rot[2],3,'Z')@Matrix.Rotation(rot[1],3,'Y')@Matrix.Rotation(rot[0],3,'X');I=np.array(M.transposed());d=np.stack([X-c[0],Y-c[1],Z-c[2]],0).reshape(3,-1);q=(I@d).reshape(3,*X.shape);k=np.sqrt(sum((q[i]/r[i])**2 for i in range(3)));k2=np.sqrt(sum((q[i]/r[i]**2)**2 for i in range(3)))+1e-6;return k*(k-1)/k2
def cap(a,c,r0,r1):
    a,c=np.array(a,float),np.array(c,float);d=c-a;t=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1]+(Z-a[2])*d[2])/(d@d),0,1);return np.sqrt((X-a[0]-d[0]*t)**2+(Y-a[1]-d[1]*t)**2+(Z-a[2]-d[2]*t)**2)-(r0+(r1-r0)*t)
def U(a,c,k):q=np.clip(.5+.5*(c-a)/k,0,1);return c*(1-q)+a*q-k*q*(1-q)
def Sb(a,c,k):q=np.clip(.5-.5*(a+c)/k,0,1);return a*(1-q)-c*q+k*q*(1-q)
def head(c,yaw,pit,k):  # local f forward, l left, u up, in units of k; pit>0 looks down
    M=Matrix.Rotation(yaw,3,'Z')@Matrix.Rotation(pit,3,'Y')
    p=lambda f,l,u:tuple(V(c)+M@V((f,l,u))*k)
    R=lambda ry=0,rz=0:(0,pit+ry,yaw+rz)
    e=lambda f,l,u,a,q,w,ry=0,rz=0:el(p(f,l,u),(a*k,q*k,w*k),R(ry,rz))
    H=e(-.12,0,.16,.98,.80,.86);H=U(H,e(.18,0,-.34,.68,.60,.74),.30*k);H=U(H,e(.52,0,-.74,.34,.34,.26),.22*k)  # skull, face, chin
    H=U(H,e(.70,0,.245,.27,.56,.10),.09*k)  # brow
    for l in(-1,1):H=U(H,e(.52,l*.36,-.16,.24,.20,.18),.16*k);H=Sb(H,e(.86,l*.40,.045,.30,.27,.150,0,l*.55),.055*k)
    H=U(H,cap(p(.80,0,.15),p(1.08,0,-.19),.070*k,.115*k),.065*k)
    for l in(-1,1):H=U(H,e(.90,l*.10,-.23,.11,.08,.075),.05*k)
    H=U(H,e(.84,0,-.415,.20,.28,.070),.03*k);H=U(H,e(.83,0,-.560,.19,.23,.075),.03*k);H=Sb(H,e(.98,0,-.485,.22,.33,.022),.02*k);H=U(H,e(.66,0,-.80,.24,.24,.15),.10*k)  # lips
    return H,p,M
HT=((-3.55,0,17.75),0,.16,4.05);HS=((3.95,0,14.05),pi,-.06,3.45)
def body():
    parts=[]
    ad=lambda F,G,k,ax:(parts.append((G,V(ax).normalized())),G if F is None else U(F,G,k))[1]
    T=ad(None,cap((-5.4,0,-2),(-5.3,.1,8.6),4.35,4.6),0,(0,0,1));T=ad(T,cap((-3.7,.1,-2),(-4.0,.1,6.4),4.3,4.0),1.5,(0,0,1));T=ad(T,cap((-8.2,-3.4,11.0),(-4.2,3.8,11.6),2.5,2.4),1.8,(.9,1,.0))
    T=ad(T,el((-2.7,-.8,9.2),(3.0,4.3,2.9),(0,.1,-.35)),1.2,(.6,1,-.5));T=ad(T,cap((-4.9,0,11),(-3.6,0,15.8),3.1,2.35),1.5,(.1,0,1))
    H1,p1,M1=head(*HT);T=ad(T,H1,.9,(-.45,0,1))
    ar=[((-8.9,-4.4,11.6),(-8.1,-5.2,8.0),2.6,2.65),((-8.1,-5.2,8.0),(.2,-5.9,.2),2.65,1.9),((-4.4,4.4,12.2),(-2.6,5.4,8.8),2.45,2.4),((-2.6,5.4,8.8),(5.4,6.0,.0),2.4,1.7)]
    for a,c,r0,r1 in ar:T=ad(T,cap(a,c,r0,r1),1.0,V(c)-V(a))
    S=ad(None,cap((6.9,0,-2),(6.8,0,5.6),3.7,3.9),0,(0,0,1));S=ad(S,cap((4.7,0,-2),(4.6,0,4.4),4.0,3.7),1.4,(0,0,1));S=ad(S,cap((7.0,0,9.6),(9.0,-2.8,7.8),1.7,1.9),1.4,(.7,-1,-.6));S=ad(S,cap((7.0,0,9.6),(8.2,2.9,7.8),1.7,1.9),1.4,(.6,1,-.6));S=ad(S,cap((8.8,-3.1,7.4),(7.6,3.5,7.5),2.1,2.1),1.6,(.1,1,.0))
    S=ad(S,el((4.6,.2,6.0),(2.5,3.5,2.5)),1.2,(.4,1,-.4));S=ad(S,cap((6.5,0,8),(4.5,0,12.2),2.9,1.95),1.6,(-.2,0,1))
    H2,p2,M2=head(*HS);S=ad(S,H2,.8,(.45,0,1))
    ar=[((9.5,-3.9,7.6),(9.6,-4.7,4.4),2.15,2.1),((9.6,-4.7,4.4),(4.4,-5.4,-.4),2.1,1.6),((8.6,3.8,7.6),(6.4,4.4,3.6),2.15,1.8),((6.4,4.6,3.6),(-.2,7.2,1.35),1.6,1.05)]
    for a,c,r0,r1 in ar:S=ad(S,cap(a,c,r0,r1),.9,V(c)-V(a))
    # the open hand on the ground at the taller one's back
    S=ad(S,el((-2.9,7.5,1.5),(2.7,.95,1.55),(0,.02,.10)),.5,(1,-.1,0))
    for q,(z0,z1,xe) in enumerate(((2.35,2.25,-7.9),(1.75,1.62,-8.5),(1.12,.98,-8.4),(.52,.40,-7.7))):S=ad(S,cap((-4.4,7.7,z0),(xe,7.2,z1),.52,.40),.20,(1,0,0))
    S=ad(S,cap((-2.4,7.6,2.3),(-5.4,7.6,4.1),.80,.50),.45,(-1,0,.55))
    F=U(T,S,.12)
    # doors at the foot
    cut=np.minimum(np.minimum(cap((-9.6,2.9,-1),(-9.4,2.7,2.6),1.15,.85),cap((-8.6,-3.6,-1),(-8.4,-3.5,2.3),1.15,.8)),cap((10.6,-1.8,-1),(10.4,-1.8,2.2),1.1,.75))
    return Sb(F,cut,.1),cut,parts,p1,M1,p2,M2
F,cut,parts,p1,M1,p2,M2=body()
v,f,n,_=measure.marching_cubes(F,0,spacing=(h,)*3);v+=np.array(O)
me=bpy.data.meshes.new('t');me.from_pydata([tuple(p) for p in v],[],[tuple(int(i) for i in t[::-1]) for t in f]);ob=bpy.data.objects.new('t',me);sc.collection.objects.link(ob);bpy.context.view_layer.objects.active=ob
md=ob.modifiers.new('d','DECIMATE');md.ratio=min(1,(8000 if not FAR else 1900)/len(f));m2=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(ob)
vs=np.array([p.co[:] for p in m2.vertices]);fs=np.array([p.vertices[:] for p in m2.polygons if len(p.vertices)==3])
fs=fs[(vs[fs][:,:,2].max(1)>-.05)]
# sample the finest surface for the strips
tv=v[f[:,::-1]];nn=np.cross(tv[:,1]-tv[:,0],tv[:,2]-tv[:,0]);ar=np.linalg.norm(nn,axis=1)/2
if (tv[:,0]*nn).sum()<0:nn=-nn
nn/=np.maximum(np.linalg.norm(nn,axis=1),1e-9)[:,None];ct=tv.mean(1)
def flow(P):  # direction of the wood at points P
    global X,Y,Z
    X,Y,Z=[P[:,i].astype(np.float32) for i in range(3)];_,c,pt,*_=body();D=np.stack([g for g,_ in pt],1);w=np.exp(-np.maximum(D,-.6)/.55);A_=np.array([a[:] for _,a in pt]);A_[A_[:,2]<0]*=-1
    return w@A_/w.sum(1)[:,None],c
wood=np.array([(.62,.40,.20),(.70,.48,.26),(.55,.33,.15),(.76,.56,.33),(.66,.42,.19),(.48,.29,.14),(.72,.50,.30)])*np.array((1.02,.92,.74))
def eyeloc(P):  # 1 inside an eye opening
    e=np.zeros(len(P),bool)
    for p,M,k in((p1,M1,HT[3]),(p2,M2,HS[3])):
        for l in(-1,1):
            q=(P-np.array(p(.72,l*.40,.03)))@np.array(M)/k;e|=(np.abs(q[:,1])/.27)**1.6+(np.abs(q[:,2])/.14)**1.6+(np.abs(q[:,0])/.34)**4<1.45
    return e

# every board is a real one: it follows the grain of the body and bends with it, lies over its neighbours and stands off a little at the ends
G=np.stack(np.gradient(F,h),0);gx=lambda P:((P-np.array(O))/h).T
def cutS(P):return map_coordinates(cut,gx(P),order=1,mode='nearest')
def sdf(P):return map_coordinates(F,gx(P),order=1,mode='nearest')
def nrm(P):q=gx(P);n=np.stack([map_coordinates(G[i],q,order=1,mode='nearest') for i in range(3)],1);return n/np.maximum(np.linalg.norm(n,axis=1),1e-6)[:,None]
# direction of the grain near the skin, on a coarser grid
st=2;Fc=F[::st,::st,::st];sh=Fc.shape;I=np.argwhere(np.abs(Fc)<.75);Pc=I*h*st+np.array(O);Dc,_=flow(Pc);Dc=Dc.copy();nc=nrm(Pc)
for hc,sg in((HT,1),(HS,-1)):
    r=np.linalg.norm(Pc-np.array(hc[0]),axis=1);ww=np.clip(1-(r/hc[3]-.8)/.35,0,1)*(Pc[:,2]>hc[0][2]-hc[3]*.75);t=np.cross(nc,(0,1,0))*sg;t*=np.where(t[:,2]-sg*t[:,0]*.2>0,1,-1)[:,None];Dc=Dc*(1-ww)[:,None]+ww[:,None]*(t+np.array((-.75*sg,0,.65))*(.75*np.abs(nc[:,1]))[:,None])
Dg=np.zeros((3,)+sh,np.float32);Wg=np.zeros(sh,np.float32);Dg[:,I[:,0],I[:,1],I[:,2]]=Dc.T;Wg[I[:,0],I[:,1],I[:,2]]=1
def grain(P):q=gx(P)/st;return np.stack([map_coordinates(Dg[i],q,order=1) for i in range(3)],1)/np.maximum(map_coordinates(Wg,q,order=1),1e-3)[:,None]
N=int(sys.argv[1]) if len(sys.argv)>1 else 12500;ok=ct[:,2]>.02;pr=ar*ok*(1+2.2*((ct[:,1]>6.2)&(ct[:,0]<-1.2)&(ct[:,2]<4.8))+.7*(ct[:,2]<7)+.5*(ct[:,2]>13));pr/=pr.sum();ix=rng.choice(len(ct),N,p=pr);P0=ct[ix];_,cu=flow(P0);ey=eyeloc(P0);keep=(cu>.10)&~ey;P0=P0[keep];N=len(P0)
nn0=nrm(P0);d0=grain(P0);d0-=nn0*(d0*nn0).sum(1)[:,None];bad=np.linalg.norm(d0,axis=1)<.1;d0[bad]=np.cross(nn0[bad],(0,1,.2));d0/=np.linalg.norm(d0,axis=1)[:,None]
an=rng.normal(0,.075,N);sd0=np.cross(nn0,d0)
face=np.minimum(np.linalg.norm(P0-np.array(p1(.75,0,-.1)),axis=1)/HT[3],np.linalg.norm(P0-np.array(p2(.75,0,-.1)),axis=1)/HS[3]);small=(face<.50)|((P0[:,1]>6.4)&(P0[:,0]<-1.5)&(P0[:,2]<4.6))
Ls=rng.uniform(1.8,4.4,N)*np.where(small,.36,1);Wd=rng.uniform(.17,.36,N)*np.where(small,.50,1)*np.where(rng.random(N)<.12,.5,1)
K=9;pts=np.zeros((N,K,3));pts[:,K//2]=P0
for sg in(1,-1):  # walk along the grain, staying on the skin
    p=P0.copy();dl=d0*np.cos(an)[:,None]+sd0*np.sin(an)[:,None];dl=dl*sg
    for k in range(1,K//2+1):
        for _ in range(2):
            n_=nrm(p);g=grain(p)*sg;g=np.where(((g*dl).sum(1)<0)[:,None],-g,g);dl=dl*.90+g/np.maximum(np.linalg.norm(g,axis=1),1e-3)[:,None]*.10;dl-=n_*(dl*n_).sum(1)[:,None];dl/=np.maximum(np.linalg.norm(dl,axis=1),1e-6)[:,None];p=p+dl*(Ls/(K-1)/2)[:,None]
            p=p-nrm(p)*np.clip(sdf(p),-.4,.4)[:,None]
        pts[:,K//2+sg*k]=p
WD=wood;cnt=0
for i in range(N):
    q=pts[i];nq=nrm(q);tk=.012+.006*rng.random();l0=rng.uniform(.006,.046)*(.7 if small[i] else 1);e0,e1=rng.uniform(0,.010,2)*(1 if rng.random()<.96 else 6);s_=np.linspace(0,1,K)
    # fewer joints where the board runs straight
    ben=np.arccos(np.clip((nq[0]*nq[-1]).sum(),-1,1));J=[0,8] if ben<.09 else [0,4,8] if ben<.42 else [0,3,5,8] if ben<.75 else [0,2,4,6,8] if ben<1.3 else list(range(9));t=np.gradient(q,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-9;sd=np.cross(nq,t)
    out_=np.minimum(cutS(q),9)
    if out_.min()<.04:  # stops at the edge of a doorway
        J=[j for j in range(9) if out_[j]>.04]
        if len(J)<3:continue
    if q[:,2].min()<-.05:
        J=[j for j in J if q[j,2]>-.12]
        if len(J)<2:continue
    lift=l0*.8+e0*(1-s_)**6+e1*s_**6;sk=rng.uniform(-.07,.07,2);v=[];nl=[];T_=[];n=len(J);W=Wd[i]/2;tp=rng.uniform(.75,1.0)
    for a,j in enumerate(J):
        c=V(q[j]+nq[j]*lift[j]);w=V(sd[j])*W*(1 if a<n-1 else tp);z=V(nq[j])*tk;sl=V(t[j])*(sk[0] if a==0 else sk[1] if a==n-1 else 0);v+=[c-w-sl-z*1.6,c-w-sl+z,c+w+sl+z,c+w+sl-z*1.6];zz=V(nq[j]);ww_=V(sd[j]);nl+=[(zz*.25-ww_).normalized(),(zz-ww_*.22).normalized(),(zz+ww_*.22).normalized(),(zz*.25+ww_).normalized()]
    f=[(a*4+k,a*4+k+1,a*4+k+5,a*4+k+4) for a in range(n-1) for k in range(3)];
    m=WD[rng.integers(len(WD))]*rng.uniform(.86,1.10);gr=rng.random();m=m*.36+np.array((.78,.555,.30))*.64
    if gr<.20:m=m*.55+np.array((.80,.66,.46))*.45
    elif gr<.36:m=m*np.array((.86,.70,.53))*rng.uniform(.85,1.1)
    b.tint=tuple(m);u0,v0=rng.random(2)*7;uv=[(u0+(0,.012,W*2,W*2+.012)[k%4],v0+s_[J[k//4]]*Ls[i]) for k in range(len(v))];cnt+=1
    f=[x[::-1] for x in f];b.raw=True;b.add('plank',v,f,uv,True,nl);b.raw=False
print('boards',cnt)
# the skin under the boards: dark, warm light from inside after dark
from scipy.spatial import cKDTree
fc=vs[fs].mean(1);D_,cv=flow(vs);nv_=nrm(vs);vin=vs-nv_*.02;b.tint=(.60,.43,.25);b.raw=True;sk_=(cv[fs].min(1)>.12)&(vs[fs][:,:,2].max(1)>-.05);b.add('skin',[V(p) for p in vin],[tuple(int(x) for x in t[::-1]) for t in fs[sk_]],[(p[0],p[2]) for p in vin],True);b.raw=False
# splits between the boards: dark by day, the light inside shines through after dark
def dens(P):  # they come in patches
    return .5+.5*np.sin(P[:,0]*.9+2.1*np.sin(P[:,2]*.55))*np.sin(P[:,2]*1.05+P[:,1]*.7+1.7*np.sin(P[:,0]*.6))
for M_,hole in((2300,0),(110,1)):
    pr2=ar*(ct[:,2]>(1.2 if hole else 1.8))*(.05+dens(ct)**4.5)*(1+1.0*(ct[:,2]>8));pr2/=pr2.sum();ix=rng.choice(len(ct),M_,p=pr2);Pg=ct[ix];ng=nrm(Pg);dg=grain(Pg);dg-=ng*(dg*ng).sum(1)[:,None];_,cg=flow(Pg);eg=eyeloc(Pg)
    for i in range(M_):
        if cg[i]<.4 or eg[i] or np.linalg.norm(dg[i])<.1:continue
        nv=V(ng[i]);d=Matrix.Rotation(rng.normal(0,.10),3,nv)@V(dg[i]).normalized();s=nv.cross(d);p=V(Pg[i])+nv*.072;L=rng.uniform(.30,.75) if hole else rng.uniform(.16,.70);w=rng.uniform(.07,.16) if hole else rng.uniform(.018,.055);k=rng.uniform(.12,1)**1.3;b.tint=(2*k,2*k,2*k)
        f=(0,1,2,3);v=[p+d*L/2,p+s*w/2-d*L*rng.uniform(-.25,.35),p-d*L/2,p-s*w/2+d*L*rng.uniform(-.25,.35)];f=f if (v[1]-v[0]).cross(v[2]-v[0]).dot(nv)>0 else f[::-1];b.raw=True;b.add('split',v,[f],[(0,0)]*4,False);b.raw=False
# the red heart of rings with its bulbs, hanging in the taller one's chest (seen through the doors)
hc=V((-4.7,-.1,0));hr=lambda z:1.05*math.sqrt(max(0,math.sin(pi*min(1,max(0,(z-1.5)/3.4)**.62))))
random.seed(9)
for i in range(120):
    z=rr(1.55,4.75);a=rr(0,2*pi);r=max(.12,hr(z));p=hc+V((math.cos(a)*r,math.sin(a)*r,z));n=V((math.cos(a),math.sin(a),(hr(z-.1)-hr(z+.1))*1.5)).normalized();u=n.orthogonal().normalized();w=n.cross(u);q=rr(.13,.33);a0=rr(0,6.3);g=rr(.7,1.1);b.tint=(.50*g,.030*g,.030*g);P=[]
    for k in range(13):
        t=a0+k/12*rr(5.2,5.3);x=p+u*math.cos(t)*q+w*math.sin(t)*q;d=V((x.x-hc.x,x.y-hc.y,0));r2=max(.1,hr(x.z)+.02);d=d.normalized()*r2 if d.length>.01 else d;P.append(V((hc.x+d.x,hc.y+d.y,x.z)))
    b.tube('ring',P,rr(.014,.026),5)
for i in range(9):
    a=i*2.4;z=2.1+i*.27;r=hr(z)*.55;p=hc+V((math.cos(a)*r,math.sin(a)*r,z));b.tint=(1,.62,.25);b.lathe('bulb',p,(0,0,1),[(-.09,0),(-.07,.045),(0,.06),(.06,.035),(.09,.02)],10);b.tint=(.1,.09,.08);b.tube('frame',[p+V((0,0,.08)),V((hc.x,hc.y,4.9))],.008,4)
# eyes: dark almonds, blue after dark
for p,M,k in((p1,M1,HT[3]),(p2,M2,HS[3])):
    for l in(-1,1):
        out=M@V((math.cos(.74),l*math.sin(.74),-.02));sx=V((0,0,1)).cross(out).normalized();up=out.cross(sx);o=V(p(.70,l*.41,.03))
        # push out until it lies just above the skin
        r=[]
        for t in np.arange(-.2,.35,.02):
            w=o+out*t*k;q=((np.array(w[:])-np.array(O))/h)[:,None];r.append((abs(map_coordinates(F,q,order=1)[0]),t))
        o=o+out*(min(r)[1]*k+.17)
        A_=[o+sx*math.cos(a)*.235*k+up*math.sin(a)*(.115 if math.sin(a)>0 else .08)*k*(1-.35*abs(math.cos(a)))-out*abs(math.cos(a))**2*.05*k for a in np.linspace(0,2*pi,17)[:-1]]
        b.tint=(.02,.08,.62);b.add('eye',[o]+A_,[(0,i+1,(i+1)%16+1) for i in range(16)],[(0,0)]*17,False)
        if not FAR:
            for j in range(9):  # little lattice behind the opening
                a=rr(0,pi);dd=sx*math.cos(a)+up*math.sin(a)*.4;c0=o+sx*rr(-.08,.08)*k+up*rr(-.03,.03)*k+out*.02;b.bar('frame',c0-dd*.08*k,c0+dd*.08*k,.05,.03,(.03,.03,.05),out)
            for sg in(1,-1):  # lids
                L=[o+sx*x*.25*k+up*sg*(.125 if sg>0 else .09)*(1-x*x*.75)*k-out*(x*x*.05*k-.03) for x in np.linspace(-1,1,7)]
                for a,c in zip(L[:-1],L[1:]):b.bar('plank',a,c,.16,.10,tuple(wood[rng.integers(7)]),out)
# guy wires to wooden props around the foot
pr=[((-9.6,-4.6,12.6),(-15.4,-7.5)),((-9.0,3.0,12.4),(-16.0,5.4)),((-3.6,5.6,12.8),(-6.2,14.2)),((9.6,-3.4,8.6),(14.6,-8.4)),((9.2,3.6,8.8),(14.8,7.2)),((7.2,4.2,8.6),(3.6,13.8)),((9.8,-3.8,8.4),(5.6,-13.4))]
for a,g in pr:
    g=V((*g,0));u=V((g.x,g.y,0)).normalized();s=V((-u.y,u.x,0));t=g-u*.2+V((0,0,2.3));tn=(.50,.33,.17)
    b.bar('plank',g+u*1.7,t,.20,.20,tn);b.bar('plank',g+s*.95-u*.3,t-V((0,0,.25)),.18,.18,tn)
    if not FAR:b.bar('plank',g-s*.95-u*.3,t-V((0,0,.25)),.18,.18,tn);b.rod('frame',V(a),t,.018,3,(.1,.1,.1))
if not FAR:  # stones around the foot
    for i in range(420):
        a=rr(0,2*pi);p=V((math.cos(a)*rr(11.6,12.6)*(1.0 if math.cos(a)<0 else .97),math.sin(a)*rr(7.6,9.2),0));s=rr(.04,.12);g=rr(.16,.30);b.tint=(g,g*.90,g*.76);q0=rr(0,pi);v=[p+V((math.cos(q0+k*pi/3)*s*rr(.8,1.2),math.sin(q0+k*pi/3)*s*rr(.7,1.1),-.01)) for k in range(6)];w=[p+(x-p)*.62+V((0,0,s*rr(.5,.75))) for x in v]
        b.add('stone',v+w,[(k,(k+1)%6,(k+1)%6+6,k+6) for k in range(6)]+[(6,7,8,9,10,11)],[(x.x,x.y) for x in v+w],False)
hdone(b,'embrace')
