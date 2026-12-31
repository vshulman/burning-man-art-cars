# Dance Dance Immolation from close by: only the rich version, the light ones stay as they were
from herolib import *
from skimage import measure
# Dance Dance Immolation. The players stand at -y with their backs to the visitor and face the screen at +y; between them the shields with the flamethrowers
b=H();b.pv=[1];b.pv=(1,1,1,1);random.seed(7);YEL=(.72,.40,.02);BLK=(.025,.024,.022);DK=(.05,.045,.04)
def quad(m,p,t,uv=None):b.tint=t;b.add(m,[V(q) for q in p],[(0,1,2,3)],uv or [(0,0),(.3,0),(.3,.3),(0,.3)],False)
def haz(a,c,w,up,n=None,off=.004):  # yellow and black slanted tape from a to c, w wide, up = across, on the side it faces
    a,c,up=V(a),V(c),V(up).normalized();d=c-a;L=d.length;d/=L;nr=d.cross(up)*off;k=max(2,round(L/(w*2.2)))*2;k=k if not FAR else max(2,k//2);s=min(w*.7,L/k*.8)
    for i in range(k):
        t0,t1=L*i/k,L*(i+1)/k;lo=lambda t:min(L,max(0,t+s/2));hi=lambda t:min(L,max(0,t-s/2))
        A0,A1=(0 if i==0 else lo(t0)),(L if i==k-1 else lo(t1));B0,B1=(0 if i==0 else hi(t0)),(L if i==k-1 else hi(t1))
        quad('tape',[a+d*A0+nr-up*w/2,a+d*A1+nr-up*w/2,a+d*B1+nr+up*w/2,a+d*B0+nr+up*w/2],YEL if i%2 else BLK)
def suit(o,rz,k0):  # the garments come from suitcloth.py (cloth simulation), boots and mittens are made here
    G=np.load(f'out/suit{k0}.npz');Q=[dict(hip=(0,0,.98),chest=(0,.02,1.42),ft=((-.30,-.05,.08),(.24,.10,.15)),ha=((-.36,.42,1.30),(.42,.30,1.38)),el=((-.44,.05,1.14),(.46,.02,1.14)),head=(.03,.05,1.79)),
     dict(chest=(0,.02,1.42),ft=((-.16,.0,.08),(.34,-.02,.08)),ha=((-.12,.40,1.52),(.50,.12,.90)),el=((-.40,.12,1.30),(.46,-.04,1.12)),hip=(.05,0,.97),head=(-.03,.06,1.79))][k0]
    hp,ch,hd=[np.array(Q[k]) for k in('hip','chest','head')];M=T(o,rz);R3=M.to_3x3();SV=(.66,.64,.60)
    def soot(p):
        w=M.inverted()@p;f=.5+.5*math.sin(w.x*9+w.z*6)*math.sin(w.z*11-w.y*8);g=.66*(.88+.12*f)*(.80+.20*min(1,max(0,w.z)/.45));return(g,g*.965,g*.90)
    def put(m,v,f,n,uv):b.X=None;b.raw=True;b.add(m,[M@V(p) for p in v],f,uv,True,[(R3@V(q)).normalized() for q in n]);b.raw=False
    NN={}
    for g in G.files:
        p=G[g].astype(float);n,m=p.shape[:2];du=np.roll(p,-1,1)-np.roll(p,1,1);dv=np.gradient(p,axis=0);q=np.cross(du,dv);q/=np.linalg.norm(q,axis=2)[...,None]+1e-9;c=p.mean(1)[:,None];q=q if ((p-c)*q).sum()>0 else -q;NN[g]=q
        f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)];me=bpy.data.meshes.new('t');me.from_pydata([tuple(x) for x in p.reshape(-1,3)],[],f);ob=bpy.data.objects.new('t',me);sc.collection.objects.link(ob);md=ob.modifiers.new('d','DECIMATE');md.ratio=.42
        m2=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(ob);vs=[x.co.copy() for x in m2.vertices];fs=[tuple(x.vertices) for x in m2.polygons];vn=np.array([x.normal[:] for x in m2.vertices])
        from mathutils.kdtree import KDTree
        kd=KDTree(n*m);[kd.insert(V(x),i) for i,x in enumerate(p.reshape(-1,3))];kd.balance();ix=[kd.find(x)[1] for x in vs];qn=q.reshape(-1,3)[ix]
        if sum(float((vs[x[1]]-vs[x[0]]).cross(vs[x[2]]-vs[x[0]]).dot(V(qn[x[0]]))) for x in fs)<0:fs=[x[::-1] for x in fs]
        b.tf=soot;b.tint=SV;put('sut',vs,fs,qn,[((i%m)/m*1.6+.3*len(g),(i//m)*.0125) for i in ix]);b.tf=None
        # thickness at the open end
        if g!='hood' or True:
            e,en=p[-1],q[-1];v=[x for i in range(m) for x in(e[i]+en[i]*.002,e[i]-en[i]*.004,p[-4][i]-q[-4][i]*.005)];b.tint=(.45,.43,.39);put('sut',v,[(i*3+k,((i+1)%m)*3+k,((i+1)%m)*3+k+1,i*3+k+1) for i in range(m) for k in(0,1)],[(-en[i//3] if i%3 else (0,0,-1)) for i in range(m*3)],[(i*.01,0) for i in range(m*3)])
    def ribbon(P,w,t,up=.0018):  # a band sewn on the cloth. P: places and normals
        P=[(V(p),V(q)) for p,q in P]
        for _ in range(2):P=[P[0]]+[((P[i-1][0]+P[i][0]*2+P[i+1][0])/4,(P[i-1][1]+P[i][1]*2+P[i+1][1]).normalized()) for i in range(1,len(P)-1)]+[P[-1]]
        v=[];N=[];n=len(P)
        for i,(p,q) in enumerate(P):e=(P[min(n-1,i+1)][0]-P[max(0,i-1)][0]).normalized();c=q.cross(e).normalized();v+=[p-c*w/2-q*.002,p-c*w*.38+q*up,p+c*w*.38+q*up,p+c*w/2-q*.002];N+=[(q-c*.7).normalized(),q,q,(q+c*.7).normalized()]
        f=[(i*4+k,i*4+k+1,i*4+k+5,i*4+k+4) for i in range(n-1) for k in range(3)]
        f=[x[::-1] for x in f]
        b.tint=t;put('sut',v,f,N,[(i//4*.02,i%4*.01) for i in range(n*4)])
    LG=(.58,.56,.52);ST=(.11,.10,.09)
    def seam(P,w=.018):ribbon(P,w,LG,.0022);ribbon(P,.0028,ST,.0034)
    row=lambda g,i:[(G[g][i][j%G[g].shape[1]],NN[g][i][j%G[g].shape[1]]) for j in range(0,G[g].shape[1]+2,2)]
    col=lambda g,a,i0=0,i1=None:[(G[g][i][int(a*G[g].shape[1])%G[g].shape[1]],NN[g][i][int(a*G[g].shape[1])%G[g].shape[1]]) for i in range(i0,i1 or G[g].shape[0]-1,2)]
    def patch(g,i0,i1,a0,a1,h,t):  # a pocket or flap that follows the cloth
        p,q=G[g],NN[g];m=p.shape[1];J=list(range(round(a0*m),round(a1*m)+1));I=list(range(i0,i1+1));v=[];N=[];w=len(J)
        for i in I:
            for j in J:ed=i in(I[0],I[-1]) or j in(J[0],J[-1]);v.append(V(p[i,j%m])+V(q[i,j%m])*(-.002 if ed else h));N.append(q[i,j%m])
        f=[(i*w+j,i*w+j+1,i*w+w+j+1,i*w+w+j) for i in range(len(I)-1) for j in range(w-1)];n=sum((v[x[1]]-v[x[0]]).cross(v[x[3]]-v[x[0]]).dot(V(N[x[0]])) for x in f)
        if n<0:f=[x[::-1] for x in f]
        b.tint=t;put('sut',v,f,N,[(V(x).x*1.2,V(x).z*1.2) for x in v])
    n=G['coat'].shape[0];seam(col('coat',.5,8));seam(col('coat',.27,20));seam(col('coat',.73,20));seam(row('coat',n-5));seam(row('coat',int(n*.27)));patch('coat',12,n-3,-.018,.018,.009,(.62,.60,.56))
    for s_ in(-1,1):
        A0,A1=sorted((s_*.055,s_*.150));patch('coat',int(n*.68),int(n*.86),A0,A1,.013,(.63,.61,.57));patch('coat',int(n*.655),int(n*.72),A0-.004,A1+.004,.020,(.60,.58,.54))
    for i in(0,1):
        g='arm%d'%i;seam(row(g,G[g].shape[0]-5));seam(row(g,G[g].shape[0]-8),.010);seam(col(g,.02,5));g='leg%d'%i;seam(row(g,G[g].shape[0]-5));seam(col(g,.27 if i else .73,5))
    z=G['hood'][:,0,2];j=int(np.argmax(z<hd[2]-.09));seam(row('hood',j),.024);seam(row('hood',G['hood'].shape[0]-4));seam(col('hood',.5,2));seam(col('hood',0.,2,int(np.argmax(z<hd[2]+.10))))
    # boots and mittens
    h=.011;O=(-.70,-.35,-.03);X,Y,Z=np.mgrid[O[0]:.75:h,O[1]:.62:h,O[2]:1.75:h].astype(np.float32)
    def cap(a,c,r0,r1):a,c=np.array(a,float),np.array(c,float);d=c-a;t=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1]+(Z-a[2])*d[2])/(d@d),0,1);return np.sqrt((X-a[0]-d[0]*t)**2+(Y-a[1]-d[1]*t)**2+(Z-a[2]-d[2]*t)**2)-(r0+(r1-r0)*t)
    def U(a,c,k):q=np.clip(.5+.5*(c-a)/k,0,1);return c*(1-q)+a*q-k*q*(1-q)
    F=np.full(X.shape,1.,np.float32)
    for i,s_ in((0,-1),(1,1)):
        ft,el,ha=[np.array(Q[k][i]) for k in('ft','el','ha')];dv=(ha-el)/np.linalg.norm(ha-el);F=np.minimum(F,U(cap(ft+(0,-.05,.0),ft+(s_*.03,.17,-.018),.066,.058),cap(ft+(0,-.05,.03),ft+(0,-.03,.05),.062,.06),.03));F=np.minimum(F,np.maximum(cap(ft+(0,-.06,-.012),ft+(s_*.03,.175,-.03),.078,.070),Z-(ft[2]-.045)))
        sd=np.cross(dv,(0,0,1.));q=U(cap(ha-dv*.13,ha+dv*.03,.060,.060),cap(ha+dv*.02,ha+dv*.11+(0,0,-.03),.056,.040),.03);F=np.minimum(F,U(q,cap(ha-sd*s_*.045+dv*.01,ha-sd*s_*.078+dv*.065,.026,.021),.02))
    v,f,nn,_=measure.marching_cubes(F,0,spacing=(h,)*3);v+=np.array(O);b.tf=lambda p:(.055,.05,.045) if (M.inverted()@p).z<.45 else (.40,.385,.35);nn=nn if ((v[f[:,1]]-v[f[:,0]]).shape) else nn
    w=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);sg_=1 if (v[f[:,0]]*w).sum()>0 else -1;f=f if sg_>0 else f[:,::-1];nn=nn if (nn[f[:,0]]*w*sg_).sum()>0 else -nn
    b.tint=(.4,.4,.4);put('sut',v,[tuple(int(i) for i in t) for t in f],nn,[(p[0]*1.2+p[1],p[2]*1.2) for p in v]);b.tf=None;b.X=M
    # visor: a gold mirrored window in a frame
    R=.182;c0=hd+np.array((0,-.01,0));aa=np.linspace(-1.0,1.0,15);zz=[hd[2]-.070,hd[2]+.0,hd[2]+.070];P=[(c0[0]+math.sin(a)*(R+.004),c0[1]+math.cos(a)*(R+.004),z) for z in zz for a in aa];k=len(aa);b.tint=(.42,.22,.05);b.add('visor',P,[(j*k+i+1,j*k+i,j*k+i+k,j*k+i+k+1) for j in(0,1) for i in range(k-1)],[(0,0)]*len(P),True)
    b.tint=(.60,.58,.54);lo=[(c0[0]+math.sin(a)*(R+.008),c0[1]+math.cos(a)*(R+.008),zz[0]-.006) for a in aa];up=[(p[0],p[1],zz[2]+.006) for p in lo];b.tube('sut',lo+up[::-1],.011,8,True)
    for a in aa[1::3]:
        for z in(zz[0]-.006,zz[2]+.006):b.dome('stl',(c0[0]+math.sin(a)*(R+.018),c0[1]+math.cos(a)*(R+.018),z),(math.sin(a),math.cos(a),0),.007,.004,6)
    b.X=None;i=int(n*.23);m=G['coat'].shape[1];return M@V(G['coat'][i,m//2])
def oct_(cx,cy,r,q):return [(cx+sx,cy+sy) for sx,sy in((-r+q,-r),(r-q,-r),(r,-r+q),(r,r-q),(r-q,r),(-r+q,r),(-r,r-q),(-r,-r+q))]
H=.46
for s in(-1,1):
    cx,cy=s*2.05,-3.8;o8=oct_(cx,cy,1.02,.42)
    b.tint=DK;b.add('stl',[V((x,y,H)) for x,y in o8],[tuple(range(8))],[(x*1.2,y*1.2) for x,y in o8],False)
    for i in range(8):
        (x0,y0),(x1,y1)=o8[i],o8[(i+1)%8];quad('pnt',[(x0,y0,0),(x1,y1,0),(x1,y1,H),(x0,y0,H)],(.045,.036,.030));haz((x0,y0,H-.045),(x1,y1,H-.045),.075,(0,0,1))
        if not FAR:
            for t in(.04,.96):x,y=x0+(x1-x0)*t,y0+(y1-y0)*t;b.rod('stl',(x,y,.02),(x,y,H-.09),.018,4,(.12,.11,.10))
    if not FAR:  # four arrow plates to dance on, tread bars between them
        for q in range(4):
            a=q*pi/2;c=V((cx+math.cos(a)*.42,cy+math.sin(a)*.42,H+.012));b.rbox('stl',c,(.38,.38,.02),None,(.30,.29,.28));d=V((math.cos(a),math.sin(a),0));e=V((-d.y,d.x,0));k=c+V((0,0,.013));b.tint=YEL;b.add('pnt',[k+d*.13,k+e*.13,k+e*.05,k-d*.12+e*.05,k-d*.12-e*.05,k-e*.05,k-e*.13],[(0,1,6),(2,3,4,5)],[(0,0)]*7,False)
    def plate(x0,x1,y0,y1,z,ins):  # raised bars of checker plate
        st_=.052;V_=[];F_=[]
        for i in range(int((x1-x0)/st_)):
            for j in range(int((y1-y0)/st_)):
                x,y=x0+(i+.5)*st_,y0+(j+.5)*st_
                if not ins(x,y):continue
                d=V((1,1,0)).normalized() if (i+j)%2 else V((1,-1,0)).normalized();e=V((-d.y,d.x,0));p=V((x,y,z));o_=len(V_);V_+=[p+d*.021,p+e*.0065,p-d*.021,p-e*.0065,p+d*.010+V((0,0,.0045)),p-d*.010+V((0,0,.0045))];F_+=[(o_,o_+1,o_+4),(o_+1,o_+2,o_+5,o_+4),(o_+2,o_+3,o_+5),(o_+3,o_,o_+4,o_+5)]
        b.tint=(.36,.33,.29);b.add('stl',V_,F_,[(p.x,p.y) for p in V_],False)
    plate(cx-1.0,cx+1.0,cy-1.0,cy+1.0,H+.001,lambda x,y:abs(x-cx)+abs(y-cy)<1.58 and not any(abs(x-cx-math.cos(q*pi/2)*.42)<.21 and abs(y-cy-math.sin(q*pi/2)*.42)<.21 for q in range(4)))
    plate(cx+s*1.28-.27,cx+s*1.28+.27,cy-.61,cy+.41,.2515,lambda x,y:True)
    # two steps at the outer side
    b.rbox('pnt',(cx+s*1.28,cy-.1,.12),(.52,1.0,.24),None,(.045,.036,.030));b.rbox('stl',(cx+s*1.28,cy-.1,.245),(.54,1.02,.012),None,(.12,.11,.10));x=cx+s*1.545;haz((x,cy-.6*s-.1+(0.1*s),.20),(x,cy+.4*s-.1+(.1*s),.20),.07,(0,0,1));haz((cx+s*1.28-.26,cy-.605,.20),(cx+s*1.28+.26,cy-.605,.20),.07,(0,0,1))
    # yellow rail behind the player, post with the steel box in front
    b.tint=YEL;yb=cy-.80
    for x in(-.42,.42):b.tube('pnt',[(cx+x,yb,H),(cx+x,yb,H+1.02)],.030,8)
    for z in(.55,1.02):
        w=[(cx-.42,yb+.42,H+z),(cx-.42,yb,H+z),(cx+.42,yb,H+z),(cx+.42,yb+.42,H+z)]
        for p,q in zip(w[:-1],w[1:]):b.tube('pnt',[p,q],.030,8)
    for x in(-.42,.42):b.tube('pnt',[(cx+x,yb+.42,H+.55),(cx+x,yb+.42,H+1.02)],.028,8)
    b.tint=YEL;b.tube('pnt',[(cx,cy+.86,H),(cx,cy+.86,H+1.10)],.042 if not FAR else .06,10)
    c=V((cx,cy+.84,H+1.24));q=[V((x,y,z)) for z in(-.14,.14) for x,y in((-.24,-.17),(.24,-.17),(.30,.20),(-.30,.20))];q[4].z=q[5].z=.06;b.tint=(.40,.38,.35);b.add('stl',[c+p for p in q],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],[(p.x*2,p.y*2+p.z*2) for p in q],False)
    # player and air hose
    ps=dict(ft=((-.30,-.05,.08),(.24,.10,.15)),kn=((-.24,.10,.52),(.24,.22,.58)),ha=((-.36,.42,1.30),(.42,.30,1.38)),el=((-.44,.05,1.14),(.46,.02,1.14)),head=(.03,.05,1.79)) if s<0 else dict(ft=((-.16,.0,.08),(.34,-.02,.08)),kn=((-.17,.12,.53),(.29,.08,.52)),ha=((-.12,.40,1.52),(.50,.12,.90)),el=((-.40,.12,1.30),(.46,-.04,1.12)),hip=(.05,0,.97),head=(-.03,.06,1.79))
    bk=suit((cx,cy-.05,H),(.12 if s<0 else -.10),0 if s<0 else 1);b.tint=(.50,.085,.035)
    hs=[bk,bk+V((0,-.35,-.05)),V((cx+s*.30,cy-1.35,1.00)),V((cx+s*.62,cy-1.75,.28)),V((cx+s*.9,cy-2.2,.05)),V((cx+s*1.6,cy-2.5,.045)),V((cx+s*2.5,cy-2.25,.045))]
    def spl(P,n=5):
        o=[]
        for i in range(len(P)-1):
            p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
            for j in range(n):t=j/n;o.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
        return o+[P[-1]]
    hp_=spl(hs,46);D=[0]
    for p,q in zip(hp_,hp_[1:]):D.append(D[-1]+(q-p).length)
    n_=int(D[-1]/.0125);hp_=[V([float(np.interp(D[-1]*i/n_,D,[p[k] for p in hp_])) for k in range(3)]) for i in range(n_+1)];b.tube('hose',hp_,[.0405 if i%2 else .0385 for i in range(n_+1)],10)
    d_=(hp_[2]-hp_[0]).normalized();b.tint=(.55,.50,.42);b.lathe('stl',bk-d_*.03,d_,[(0,.0),(0,.062),(.035,.062),(.04,.054),(.075,.054),(.08,.049),(.10,.049),(.10,.03)],20)
    # shield: a steep black pyramid with taped edges, the flamethrowers on a bent pipe on top
    sx,sy=s*2.05,.35;B_=[V((sx+x,sy+y,.02)) for x,y in((-.92,-.42),(.92,-.42),(.92,.62),(-.92,.62))];T_=[V((sx+x,sy+y,1.62)) for x,y in((-.26,-.10),(.26,-.10),(.26,.30),(-.26,.30))]
    for i in range(4):
        a0,a1,t0,t1=B_[i],B_[(i+1)%4],T_[i],T_[(i+1)%4];b.tint=(.150,.128,.104);g_=12;b.add('shd',[a0.lerp(a1,x/g_).lerp(t0.lerp(t1,x/g_),y/g_) for y in range(g_+1) for x in range(g_+1)],[(y*13+x,y*13+x+1,y*13+x+14,y*13+x+13) for y in range(g_) for x in range(g_)],[(x/g_*1.6,y/g_*1.6) for y in range(g_+1) for x in range(g_+1)],False);u=(t0-a0).normalized();w=(a1-a0).normalized();n_=w.cross(u)
        ac=lambda d:n_.cross(d)
        for r_ in range(1,46):  # expanded steel sheet: rows of slanted ribs
            k_=r_/46;p_,q_=a0.lerp(t0,k_),a1.lerp(t1,k_);L_=(q_-p_).length;m_=max(2,int(L_/.075))
            for g in range(m_):x0_=p_.lerp(q_,(g+.12+.5*(r_%2)-.25)/m_);x1_=p_.lerp(q_,min(1,(g+.80+.5*(r_%2)-.25)/m_));nn=-n_.normalized() if n_.dot(p_-V((sx,sy,.8)))<0 else n_.normalized();c_=[x0_,(x0_+x1_)/2+u*.011+nn*.006,x1_,(x0_+x1_)/2-u*.003+nn*.002];b.tint=(.33,.29,.24);b.add('shd',c_,[(0,3,2,1) if (c_[3]-c_[0]).cross(c_[1]-c_[0]).dot(nn)>0 else (0,1,2,3)],[(p.x+p.y,p.z) for p in c_],False)
        haz(a0+ac(t0-a0).normalized()*-.05,t0+ac(t0-a0).normalized()*-.05,.085,ac(t0-a0),off=.006);haz(t1+ac(t1-a1).normalized()*.05,a1+ac(t1-a1).normalized()*.05,.085,ac(a1-t1),off=.006);haz(a0+u*.06,a1+u*.06,.10,u,off=.008);haz(t0-u*.05,t1-u*.05,.07,u,off=.008)
    b.tint=BLK;b.add('blk',T_,[(0,1,2,3)],[(0,0)]*4,False);b.tint=(.10,.085,.07);r=.024
    zt=2.34;b.tube('blk',[(sx+.14,sy+.1,1.6),(sx+.14,sy+.1,zt-.12),(sx+.12,sy+.04,zt-.02),(sx+.04,sy-.1,zt+.02),(sx,sy-.5,zt)],r if not FAR else .035,6);b.tube('blk',[(sx-.12,sy+.12,1.6),(sx-.12,sy+.12,2.16),(sx-.1,sy-.05,2.22),(sx,sy-.5,2.2)],r,6)
    for x,z in((-.30,2.18),(0,2.36),(.30,2.18)):
        b.tint=(.10,.085,.07);b.tube('blk',[(sx,sy-.35,2.26),(sx+x*.9,sy-.52,z),(sx+x,sy-.62,z)],r,5);b.tint=(.42,.30,.16);b.lathe('stl',(sx+x,sy-.60,z),(0,-1,0),[(0,0),(0,.045),(.10,.050),(.12,.036),(.34,.036),(.35,.052),(.46,.055),(.46,.036),(.40,.02)],10)
        if not FAR:b.tint=(.35,.03,.02);b.tube('rub',[(sx+x,sy-.7,z-.04),(sx+x*.8,sy-.5,z-.22),(sx+x*.3+.05,sy-.1,2.0),(sx+.05,sy+.1,1.62)],.014,4)
    # pilot lights: a bent pipe on thin legs, little spouts pointing up
    y0,y1=-1.05,-2.0;R=[(sx-.95,y1,1.02),(sx-.95,y0,1.02),(sx+.95,y0,1.02),(sx+.95,y1,1.02)];b.tint=(.09,.075,.06)
    for p,q in zip(R[:-1],R[1:]):b.tube('blk',[p,q],.017 if not FAR else .031,5)
    for p in R+[(sx,y0,1.02)]:b.tube('blk',[(p[0],p[1],0),p],.016 if not FAR else .031,5)
    if not FAR:
        for i in range(7):x=sx-.84+i*.28;b.tube('blk',[(x,y0,1.02),(x+.02,y0-.04,1.12),(x-.01,y0-.05,1.22)],.010,4)
        for x,y in((sx-.95,-1.5),(sx+.95,-1.5)):b.tube('blk',[(x,y,1.02),(x,y,1.2)],.010,4)
        b.tint=(.02,.02,.02)
        for j in range(4):
            p=V((sx+rr(-.6,.6),sy-.3,.03));P=[p]
            for _ in range(5):p=p+V((rr(-.5,.5),rr(-.5,.1),0));P.append(p)
            b.tube('rub',spl(P,3),.014,4)
        # two small spots at the feet
        for x,y,t in((sx-s*1.25,-1.2,(1,.42,.10)),(sx+s*1.3,-.9,(1,.10,.03))):b.rod('blk',(x,y,0),(x,y,.30),.012,4,(.05,.05,.05));b.tint=(.05,.05,.05);d=V((0,-1,.25)).normalized();b.lathe('blk',V((x,y,.36))-d*.10,d,[(0,0),(0,.06),(.14,.10)],10);b.tint=t;b.lathe('sgl',V((x,y,.36))+d*.03,d,[(0,.092),(.01,0)],10)
# the screen: white cloth in a frame on taped legs. What it shows is drawn in the page (uv 0 to 1)
sw,sh_,sy,sz=2.45,1.75,7.0,1.15;b.pv=(.85,0,0,.25);quad('scr',[(-sw,sy,sz),(sw,sy,sz),(sw,sy,sz+sh_*2),(-sw,sy,sz+sh_*2)],(.80,.79,.76),[(0,0),(1,0),(1,1),(0,1)]);b.pv=(1,1,1,1);quad('plain',[(sw,sy+.02,sz),(-sw,sy+.02,sz),(-sw,sy+.02,sz+sh_*2),(sw,sy+.02,sz+sh_*2)],(.55,.54,.52))
for a,c in(((-sw,sz),(sw,sz)),((-sw,sz+2*sh_),(sw,sz+2*sh_)),((-sw,sz),(-sw,sz+2*sh_)),((sw,sz),(sw,sz+2*sh_))):b.bar('alu',(a[0],sy,a[1]),(c[0],sy,c[1]),.06,.06,(.30,.30,.30))
haz((-sw,sy-.035,sz-.09),(sw,sy-.035,sz-.09),.11,(0,0,1))
for x in(-sw,-.8,.8,sw):b.bar('pnt',(x,sy+.05,0),(x,sy+.05,sz),.07,.07,YEL);b.bar('pnt',(x,sy+1.1,0),(x,sy+.05,sz+.7),.05,.05,(.05,.05,.05))
for x in(-1,1):
    b.tint=(.10,.09,.08);b.tube('blk',[(x*sw,sy+.03,sz+2*sh_),(x*sw,sy+.03,sz+2*sh_+.30)],.03,6);b.lathe('stl',(x*sw,sy+.03,sz+2*sh_+.28),(0,0,1),[(0,.03),(.0,.09),(.12,.11),(.12,.09)],10);b.tint=(.55,.5,.4);b.tube('plain',[(x*sw,sy,sz+2*sh_),(x*5.0,sy+1.6,0)],.012,3);b.tube('plain',[(x*sw,sy,sz+2*sh_),(x*4.3,sy-1.6,0)],.012,3)
# projector on its black stand between the platforms
for x in(-.32,.32):
    for y in(-1.75,-1.25):b.bar('pnt',(x,y,0),(x,y,.75),.06,.06,(.04,.035,.03))
b.rbox('pnt',(0,-1.5,.78),(.80,.66,.05),None,(.05,.045,.04));b.rbox('pnt',(0,-1.5,.25),(.72,.58,.04),None,(.05,.045,.04));b.rbox('pnt',(0,-1.5,.93),(.44,.40,.22),None,(.16,.16,.16));b.tint=(.02,.02,.03);b.lathe('gls',(0,-1.30,.94),(0,1,0),[(0,.07),(.06,.07),(.05,.055),(.05,0)],12);haz((-.4,-1.835,.78),(.4,-1.835,.78),.05,(0,0,1))
# two lattice towers behind the players, with lamps
for s in(-1,1):
    c=V((s*4.6,-5.0,0));q=[c+V((math.cos(a)*.19,math.sin(a)*.19,0)) for a in(.5,.5+2*pi/3,.5+4*pi/3)];HT=3.7
    for p in q:b.tint=(.50,.50,.50);b.tube('alu',[p,p+V((0,0,HT))],.024 if not FAR else .035,6)
    if not FAR:
        for i in range(12):
            for j in range(3):z=HT*i/12;b.rod('alu',q[j]+V((0,0,z)),q[(j+1)%3]+V((0,0,z+HT/12)),.011,4,(.45,.45,.45))
    for a in(.5,.5+2*pi/3,.5+4*pi/3):b.bar('alu',c+V((0,0,.04)),c+V((math.cos(a)*.8,math.sin(a)*.8,.03)),.05,.05,(.35,.35,.35))
    b.rbox('blk',c+V((0,.12,HT+.10)),(.62,.30,.40),None,(.03,.03,.03));f=V((-s*.45,1,-.42)).normalized()
    for x in(-.17,.17):p=c+V((x,.30,HT+.08));b.tint=(.05,.05,.05);b.lathe('blk',p-f*.06,f,[(0,.10),(.16,.13)],10);b.tint=(1,.45,.12);b.lathe('sgl',p+f*.05,f,[(0,.115),(.015,0)],10)
    # speaker on a stand at the screen
    p=V((s*3.6,6.4,0));b.rod('blk',p,p+V((0,0,1.5)),.03,6,(.04,.04,.04));b.rbox('blk',p+V((0,0,1.85)),(.42,.36,.70),None,(.03,.03,.03))
    if not FAR:
        for z,r in((1.70,.14),(2.02,.09)):b.tint=(.07,.07,.07);b.lathe('rub',p+V((0,-.181,z)),(0,-1,0),[(0,r),(.012,r*.95),(-.01,r*.4),(.005,0)],14)
        for a in range(3):b.rod('blk',p+V((0,0,.55)),p+V((math.cos(a*2.1)*.5,math.sin(a*2.1)*.5,.02)),.016,4,(.04,.04,.04))
for s in(-1,1):  # bolts on the platforms
    cx,cy=s*2.05,-3.8;o8=oct_(cx,cy,1.02,.42);b.tint=(.5,.48,.45)
    for i in range(8):
        p,q=V((*o8[i],0)),V((*o8[(i+1)%8],0));n=V(((p+q)/2-V((cx,cy,0)))).normalized();m=max(2,round((q-p).length/.22))
        for j in range(m):
            for z in(.05,.33):b.dome('stl',p.lerp(q,(j+.5)/m)+n*.002+V((0,0,z)),n,.010,.006,6)
    for x in(-.42,.42):b.lathe('pnt',(cx+x,cy-.80,H),(0,0,1),[(0,.075),(.012,.075),(.012,.03)],18);[b.bolt('stl',(cx+x+.055*math.cos(a),cy-.80+.055*math.sin(a),H+.012),(0,0,1),.010,.009) for a in(.8,2.4,3.9,5.5)]
hdone(b,'dance-dance-immolation');sys.exit()
import json  # flames: x, y, z, size, direction, kind (1 left jet, 2 right jet, 3 steady corner flame, 4 pilot)
Q=[]
for s in(-1,1):
    for x,z in((-.30,2.18),(0,2.36),(.30,2.18)):Q.append([round(s*2.05+x,2),-.72,z,1.2,-.0-x*.25,-1,.0,1 if s<0 else 2])
    Q.append([s*2.05,-1.7,2.15,1.35,.0,-.85,.5,1 if s<0 else 2]);Q.append([s*2.05,-2.5,2.2,1.15,.0,-.45,.9,1 if s<0 else 2]);Q.append([s*2.45,sy and .35,7,0,0,0,0,9]) if 0 else None
    Q.append([s*sw,sy+.03,sz+2*sh_+.36,.24,0,0,1,3])
    for i in range(7):Q.append([round(s*2.05-.85+i*.28,2),-1.10,1.21,.085,0,0,1,4])
if not FAR:json.dump(Q,open('out/ddi_fire.json','w'))
