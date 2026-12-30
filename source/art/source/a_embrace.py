from artlib import *
from skimage import measure
from scipy.ndimage import map_coordinates
# Embrace (2014), 22 m. The taller figure stands at -x and looks to +x, the shorter one faces it. Rounded lumps melted together, then covered in thin wooden strips that follow the flow of the body
b=A();rng=np.random.default_rng(5);random.seed(5)
h=.16 if not FAR else .30;O=(-13.2,-10.4,-.6);X,Y,Z=np.mgrid[O[0]:13.4:h,O[1]:10.6:h,O[2]:23:h].astype(np.float32)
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
    H=U(H,e(.68,0,.235,.24,.54,.11),.12*k)  # brow
    for l in(-1,1):H=U(H,e(.52,l*.36,-.16,.24,.20,.18),.16*k);H=Sb(H,e(.84,l*.39,.05,.26,.27,.145,0,l*.55),.09*k)
    H=U(H,cap(p(.80,0,.14),p(1.02,0,-.20),.075*k,.12*k),.09*k)
    for l in(-1,1):H=U(H,e(.90,l*.10,-.23,.11,.08,.075),.05*k)
    H=U(H,e(.82,0,-.415,.19,.29,.075),.035*k);H=U(H,e(.81,0,-.555,.18,.24,.078),.03*k);H=Sb(H,e(.98,0,-.482,.18,.31,.014),.03*k)  # lips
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
wood=np.array([(.62,.40,.20),(.70,.48,.26),(.55,.33,.15),(.76,.56,.33),(.66,.42,.19),(.48,.29,.14),(.72,.50,.30)])*np.array((.80,.70,.56))
def eyeloc(P):  # 1 inside an eye opening
    e=np.zeros(len(P),bool)
    for p,M,k in((p1,M1,HT[3]),(p2,M2,HS[3])):
        for l in(-1,1):
            q=(P-np.array(p(.72,l*.40,.03)))@np.array(M)/k;e|=(np.abs(q[:,1])/.27)**1.6+(np.abs(q[:,2])/.14)**1.6+(np.abs(q[:,0])/.34)**4<1.45
    return e
if not FAR:
    N=6300;ok=(ct[:,2]>.05);pr=ar*ok*(1+1.2*(ct[:,2]>9.6));pr/=pr.sum();ix=rng.choice(len(ct),N,p=pr);P=ct[ix];Nn=nn[ix].copy()
    # smooth normals from the distance field
    G=np.stack(np.gradient(F,h),0);q=((P-np.array(O))/h).T;Nn=np.stack([map_coordinates(G[i],q,order=1) for i in range(3)],1);Nn/=np.linalg.norm(Nn,axis=1)[:,None]
    D,c=flow(P);ey=eyeloc(P);hd=np.zeros(N)
    for i in range(N):
        if c[i]<.12 or ey[i]:continue
        nv=V(Nn[i]);p=V(P[i]);d=V(D[i])
        for hc,sg in((HT,1),(HS,-1)):  # over the scalp the wood runs from the brow to the nape
            ww=max(0,1-((p-V(hc[0])).length/hc[3]-.8)/.35);ww=min(1,ww)
            if ww>0 and p.z>hc[0][2]-hc[3]*.75:t=nv.cross(V((0,1,0)))*sg;t*=1 if t.z*1+(-sg*t.x)*.2>0 else -1;d=d*(1-ww)+ww*(t+V((-.75*sg,0,.65))*.75*abs(nv.y))
        d=d-nv*d.dot(nv)
        if d.length<.1:d=nv.cross(V((0,1,.2)))
        d=Matrix.Rotation(rng.normal(0,.20),3,nv)@d.normalized();s=nv.cross(d)
        face=min((p-V(p1(.75,0,-.1))).length/HT[3],(p-V(p2(.75,0,-.1))).length/HS[3]);small=face<.50 or (p.y>6.6 and p.x<-1.5 and p.z<4.6)
        L=rr(1.3,3.0)*(.36 if small else 1);w=rr(.20,.44)*(.62 if small else 1)
        # follow the curve: find the height of the surface at both ends
        for _ in range(3):
            qs=np.array([list(p+d*L/2),list(p-d*L/2)]);sd=map_coordinates(F,((qs-np.array(O))/h).T,order=1)
            if max(abs(sd))<.42:break
            L*=.62
        l0=rr(.03,.09);up=[max(-.5,min(.5,-t))+rr(.02,.09)*(.6 if small else 1) for t in sd]
        t=wood[rng.integers(len(wood))]*rr(.80,1.18);b.tint=tuple(t)
        a0,a1=p+d*L/2+nv*up[0],p-d*L/2+nv*up[1];sk=d*rr(-.12,.12)
        if max(abs(x) for x in sd)>.24:  # two pieces where it bends
            m=p+nv*l0;b.add('plain',[a0+s*w/2+sk,m+s*w/2,a1+s*w/2,a1-s*w/2,m-s*w/2,a0-s*w/2-sk],[(0,1,4,5),(1,2,3,4)],[(0,0),(0,L*.5),(0,L),(w,L),(w,L*.5),(w,0)],False)
        else:b.add('plain',[a0+s*w/2+sk,a1+s*w/2,a1-s*w/2,a0-s*w/2-sk],[(0,1,2,3)],[(0,0),(0,L),(w,L),(w,0)],False)
    # dark splits between the strips, lit from inside at night
    M_=2100;ix=rng.choice(len(ct),M_,p=pr);P=ct[ix];q=((P-np.array(O))/h).T;Nn=np.stack([map_coordinates(G[i],q,order=1) for i in range(3)],1);Nn/=np.linalg.norm(Nn,axis=1)[:,None];D,c=flow(P);ey=eyeloc(P)
    for i in range(M_):
        if c[i]<.3 or ey[i]:continue
        nv=V(Nn[i]);d=V(D[i]);d=d-nv*d.dot(nv)
        if d.length<.15:continue
        d=Matrix.Rotation(rng.normal(0,.25),3,nv)@d.normalized();s=nv.cross(d);p=V(P[i])+nv*.135;big=rng.random()<.055
        L=rr(.5,.95) if big else rr(.25,.75);w=rr(.16,.30) if big else rr(.03,.07);k=rr(.10,.22) if big else rr(.35,1.2);b.tint=(1*k,.62*k,.30*k)
        b.add('gap',[p+d*L/2,p+s*w/2-d*L*rr(.0,.2),p-d*L/2,p-s*w/2+d*L*rr(0,.2)],[(0,1,2,3)],[(0,0)]*4,False)
D,cv=flow(vs);ev=eyeloc(vs)
fc=vs[fs].mean(1);cf=cv[fs].min(1)<.10
base=np.array([wood[i%7] for i in range(len(vs))])*(.62 if not FAR else 1.0)
_X=np.stack([fc[:,0],fc[:,1],fc[:,2]],1)
if FAR:  # far away the strips are drawn, not built: u runs across the wood, v along it, both in metres
    D,_=flow(fc);D/=np.linalg.norm(D,axis=1)[:,None];nf=np.cross(vs[fs[:,1]]-vs[fs[:,0]],vs[fs[:,2]]-vs[fs[:,0]]);nf/=np.linalg.norm(nf,axis=1)[:,None]
    ds=np.array([(0,0,1),(.7,0,.7),(-.7,0,.7),(0,.7,.7),(0,-.7,.7),(1,0,0),(0,1,0),(.35,0,.94),(-.35,0,.94)]);ns=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(.7,.7,0),(.7,-.7,0),(-.7,.7,0),(-.7,-.7,0)]);T_=D-nf*(D*nf).sum(1)[:,None];gi=np.abs(T_@ds.T).argmax(1)*20+(nf@ns.T).argmax(1);gi[cf]=-1
    for g in np.unique(gi):
        if g<0:continue
        ff=fs[gi==g];d=ds[g//20];d=d/np.linalg.norm(d);s_=np.cross(ns[g%20],d);s_=s_/max(np.linalg.norm(s_),1e-6);ids,inv=np.unique(ff,return_inverse=True);inv=inv.reshape(-1,3);P=vs[ids];b.tint=(.80,.49,.21);b.add("skn",[V(p) for p in P],[tuple(int(i) for i in t) for t in inv],[(float(p@s_),float(p@d)) for p in P],True)
for ax in range(3):
    nf=np.cross(vs[fs[:,1]]-vs[fs[:,0]],vs[fs[:,2]]-vs[fs[:,0]]);sel=(np.abs(nf).argmax(1)==ax)
    for m,ss in(('plain',sel&~cf&(not FAR)),('gap',sel&cf)):
        ff=fs[ss]
        if not len(ff):continue
        ids,inv=np.unique(ff,return_inverse=True);inv=inv.reshape(-1,3);P=vs[ids];uv=(P[:,[1,2]] if ax==0 else P[:,[0,2]] if ax==1 else P[:,[0,1]])*.8
        b.tint=(.55,.30,.13) if m=='plain' else (.10,.052,.02);st=len(b.t.get(m,[]));b.add(m,[V(p) for p in P],[tuple(int(i) for i in t) for t in inv],[tuple(u) for u in uv],True)
        if m=='plain':b.t[m][st:]=[tuple(base[i]) for i in ids]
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
        b.tint=(.05,.16,1.0);b.add('gap',[o]+A_,[(0,i+1,(i+1)%16+1) for i in range(16)],[(0,0)]*17,False)
        if not FAR:
            for j in range(9):  # little lattice behind the opening
                a=rr(0,pi);dd=sx*math.cos(a)+up*math.sin(a)*.4;c0=o+sx*rr(-.08,.08)*k+up*rr(-.03,.03)*k+out*.02;b.bar('blk',c0-dd*.08*k,c0+dd*.08*k,.05,.03,(.03,.03,.05),out)
            for sg in(1,-1):  # lids
                L=[o+sx*x*.25*k+up*sg*(.125 if sg>0 else .09)*(1-x*x*.75)*k-out*(x*x*.05*k-.03) for x in np.linspace(-1,1,7)]
                for a,c in zip(L[:-1],L[1:]):b.bar('plain',a,c,.16,.10,tuple(wood[rng.integers(7)]),out)
# guy wires to wooden props around the foot
pr=[((-9.6,-4.6,12.6),(-15.4,-7.5)),((-9.0,3.0,12.4),(-16.0,5.4)),((-3.6,5.6,12.8),(-6.2,14.2)),((9.6,-3.4,8.6),(14.6,-8.4)),((9.2,3.6,8.8),(14.8,7.2)),((7.2,4.2,8.6),(3.6,13.8)),((9.8,-3.8,8.4),(5.6,-13.4))]
for a,g in pr:
    g=V((*g,0));u=V((g.x,g.y,0)).normalized();s=V((-u.y,u.x,0));t=g-u*.2+V((0,0,2.3));tn=(.50,.33,.17)
    b.bar('plain',g+u*1.7,t,.20,.20,tn);b.bar('plain',g+s*.95-u*.3,t-V((0,0,.25)),.18,.18,tn)
    if not FAR:b.bar('plain',g-s*.95-u*.3,t-V((0,0,.25)),.18,.18,tn);b.rod('blk',V(a),t,.018,3,(.1,.1,.1))
if not FAR:  # stones around the foot
    for i in range(420):
        a=rr(0,2*pi);p=V((math.cos(a)*rr(11.6,12.6)*(1.0 if math.cos(a)<0 else .97),math.sin(a)*rr(7.6,9.2),0));s=rr(.06,.17);g=rr(.35,.6);b.tint=(g,g*.92,g*.80);R=rr(0,pi)
        b.add('plain',[p+V((math.cos(R+q)*s,math.sin(R+q)*s,-.01)) for q in(0,1.9,4)]+[p+V((0,0,s*.8))],[(0,1,3),(1,2,3),(2,0,3)],[(0,0),(.3,0),(0,.3),(.2,.2)],False)
done(b,'embrace')
