# Ursa Mater, after the makers' own photographs. Rounded lumps melted together, then a fur of pennies that follows a flow like the real one
from herolib import *
from skimage import measure
from scipy.spatial import cKDTree
b=H();h=(.024,.035,.09)[LOD];O=np.array((-2.1,-1.75,-.15));X,Y,Z=np.mgrid[-2.1:1.95:h,-1.75:1.35:h,-.15:4.05:h].astype(np.float32)
def el(c,r,rot=(0,0,0)):
    M=Matrix.Rotation(rot[2],3,'Z')@Matrix.Rotation(rot[1],3,'Y')@Matrix.Rotation(rot[0],3,'X');I=np.array(M.transposed(),np.float32);d=np.stack([X-c[0],Y-c[1],Z-c[2]],0).reshape(3,-1);q=(I@d).reshape(3,*X.shape);k=np.sqrt(sum((q[i]/r[i])**2 for i in range(3)));k2=np.sqrt(sum((q[i]/r[i]**2)**2 for i in range(3)))+1e-6;return k*(k-1)/k2
def cap(a,c,r0,r1):
    a,c=np.array(a,float),np.array(c,float);d=c-a;t=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1]+(Z-a[2])*d[2])/(d@d),0,1);return np.sqrt((X-a[0]-d[0]*t)**2+(Y-a[1]-d[1]*t)**2+(Z-a[2]-d[2]*t)**2)-(r0+(r1-r0)*t)
def U(a,c,k):q=np.clip(.5+.5*(c-a)/k,0,1);return c*(1-q)+a*q-k*q*(1-q)
def Sb(a,c,k):q=np.clip(.5-.5*(a+c)/k,0,1);return a*(1-q)-c*q+k*q*(1-q)
# rump, straight back up to the head, deep chest
F=el((-.74,.05,.74),(.86,.80,.82));F=U(F,cap((-.55,.05,1.0),(.60,.05,2.10),.74,.67),.25);F=U(F,cap((.60,.05,2.10),(.98,.0,2.95),.64,.50),.25)
F=U(F,el((.76,.02,1.75),(.52,.57,.66)),.2)
for s in(-1,1):
    F=U(F,cap((.86,s*.29,1.75),(1.00,s*.31,.28),.35,.25),.055);F=U(F,el((1.14,s*.33,.13),(.36,.25,.19)),.09)
    if LOD<2:
        for i in range(4):F=Sb(F,cap((1.36,s*.33+(i-1.5)*.125,.20),(1.58,s*.33+(i-1.5)*.125,.02),.012,.016),.03)  # toes
    if s>0:F=U(F,cap((-.55,.55,.75),(.35,.62,.35),.42,.28),.2);F=U(F,el((.55,.62,.15),(.36,.22,.17)),.1)
F=U(F,el((-.62,-.42,.72),(.66,.52,.70)),.10)  # near thigh, a round mass of its own
F=U(F,cap((-.20,.05,.45),(.72,.05,.45),.62,.56),.12)  # belly down to the ground
F=U(F,cap((-.62,-.66,.38),(.98,-.92,.17),.40,.21),.10)  # near hind leg, stretched forward in front of the cubs
a=-1.02;hd=lambda f,s,u:(1.02+math.cos(a)*f-math.sin(a)*s,-.02+math.sin(a)*f+math.cos(a)*s,3.12+u)  # head: forward, side, up
F=U(F,el(hd(-.02,0,.02),(.50,.485,.47),(0,0,a)),.16);F=U(F,el(hd(.12,0,-.16),(.42,.42,.30),(0,.1,a)),.12)
F=U(F,cap(hd(.34,0,-.05),hd(.655,0,-.06),.215,.155),.10);F=U(F,cap(hd(.30,0,-.24),hd(.60,0,-.25),.19,.115),.06)
for s in(-1,1):F=U(F,el(hd(.46,s*.10,-.12),(.20,.135,.135),(0,.1,a)),.05)  # cheeks beside the nose
for s in(-1,1):
    e=el(hd(-.05,s*.37,.44),(.085,.175,.175),(0,0,a));e=Sb(e,el(hd(.075,s*.37,.44),(.10,.115,.115),(0,0,a)),.03);F=U(F,e,.045);F=U(F,el(hd(.33,s*.205,.16),(.12,.13,.055),(0,0,a)),.07);F=Sb(F,el(hd(.455,s*.20,.075),(.06,.052,.05),(0,0,a)),.03)
if LOD<2:  # the mouth: a line that droops at both corners
    ML=[hd(.735-.22*abs(t)**1.6,.165*t,-.205-.045*t*t) for t in np.linspace(-1,1,7)]
    for i in range(6):F=Sb(F,cap(ML[i],ML[i+1],.016,.016),.012)
def cub(hx,hy,hz,ang,k,B):  # small head with the body B
    G=B;c,s_=math.cos(ang),math.sin(ang);p=lambda f,s,u:(hx+c*f*k-s_*s*k,hy+s_*f*k+c*s*k,hz+u*k)
    G=U(G,el(p(0,0,0),(.27*k,.265*k,.25*k),(0,0,ang)),.08);G=U(G,cap(p(.16,0,-.05),p(.36,0,-.075),.125*k,.075*k),.06)
    for s in(-1,1):
        e=el(p(-.03,s*.205,.215),(.05*k,.10*k,.10*k),(0,0,ang));e=Sb(e,el(p(.04,s*.205,.215),(.055*k,.062*k,.062*k),(0,0,ang)),.015);G=U(G,e,.03);G=Sb(G,el(p(.235,s*.105,.045),(.034*k,.03*k,.028*k),(0,0,ang)),.02)
    return G,p
B1=U(cap((-.18,-.62,.70),(.02,-.80,1.45),.30,.24),cap((.02,-.95,1.28),(.36,-1.06,1.20),.12,.085),.06)
for i in range(3):B1=U(B1,el((.40+.030*i,-1.135+.045*i,1.185),(.055,.030,.045)),.012)  # its paw on the other one's head
C1,p1=cub(.02,-.92,1.72,-1.35,1.0,B1)
B2=U(cap((.10,-.92,.80),(.62,-.80,.52),.27,.34),cap((.62,-.80,.50),(.98,-.78,.24),.32,.24),.1);C2,p2=cub(.0,-1.12,1.0,-1.15,.95,B2)
F=U(F,U(C1,C2,.02),.022)
F+=.014*np.sin(X*7+Z*3)*np.sin(Y*6-Z*4)+.007*np.sin(X*17+Y*9)*np.sin(Z*15)  # laid by hand
v,f,_,_=measure.marching_cubes(F,0,spacing=(h,)*3);v+=O;me=bpy.data.meshes.new('t');me.from_pydata([tuple(p) for p in v],[],[tuple(int(i) for i in t[::-1]) for t in f]);ob=bpy.data.objects.new('t',me);sc.collection.objects.link(ob);bpy.context.view_layer.objects.active=ob
sm=ob.modifiers.new('s','SMOOTH');sm.factor=.5;sm.iterations=(3,2,0)[LOD];md=ob.modifiers.new('d','DECIMATE');md.ratio=min(1,(62000,14000,2500)[LOD]/len(f));m2=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(ob)
vs=np.array([p.co[:] for p in m2.vertices]);fs=np.array([p.vertices[:] for p in m2.polygons if len(p.vertices)==3]);nn=np.cross(vs[fs[:,1]]-vs[fs[:,0]],vs[fs[:,2]]-vs[fs[:,0]])
if (vs[fs[:,0]]*nn).sum()<0:fs=fs[:,::-1];nn=-nn
keep=vs[fs][:,:,2].max(1)>-.02;fs=fs[keep];nn=nn[keep];ar=np.linalg.norm(nn,axis=1)/2;fnn=nn/(2*ar[:,None]+1e-12)
vn=np.zeros_like(vs)
for i in range(3):np.add.at(vn,fs[:,i],nn)
vn/=np.linalg.norm(vn,axis=1)[:,None]+1e-12;fc=vs[fs].mean(1)
# how the fur runs: down and back over the body, away from the nose on the faces
no0,no1,no2=np.array(hd(.70,0,-.02)),np.array(p1(.36,0,.0)),np.array(p2(.36,0,.0));HC=np.array(hd(0,0,0)),np.array(p1(0,0,0)),np.array(p2(0,0,0))
def flow(p,n):
    d=np.tile(np.array([-.10,-.05,-1.]),(len(p),1))+.30*np.stack([np.sin(p[:,1]*2.7+p[:,2]*1.3),np.sin(p[:,0]*2.3+p[:,2]*1.9),0*p[:,0]],1)
    for q,c,r in((no0,HC[0],.62),(no1,HC[1],.33),(no2,HC[2],.32)):
        w=np.clip(1.6-np.linalg.norm(p-c,axis=1)/r*1.05,0,1)[:,None];w0=np.clip(1.5-np.linalg.norm(p-(c+q)/2,axis=1)/(r*.55),0,1)[:,None];w=np.maximum(w,w0);e=p-q;e/=np.linalg.norm(e,axis=1)[:,None]+1e-6;d=d*(1-w)+e*w*1.3
    d=d-n*(d*n).sum(1)[:,None];l=np.linalg.norm(d,axis=1)[:,None];alt=np.cross(n,np.array([0,1.,.01]));d=np.where(l>.05,d,alt);return d/(np.linalg.norm(d,axis=1)[:,None]+1e-9)
def tintf(p):  # rubbed bright beside the noses, darker in patches
    t=.92+.16*np.sin(p[:,0]*3.1+p[:,2]*2.3)*np.sin(p[:,1]*2.7+p[:,2]*1.9)+.10*np.sin(p[:,0]*8.3-p[:,1]*6.1)*np.sin(p[:,2]*7.7);T=np.stack([t,t,t],1);w=0*t
    for s in(-1,1):w=np.maximum(w,np.exp(-(np.linalg.norm(p-np.array(hd(.56,s*.20,-.12)),axis=1)/.17)**2))
    for q in(no1,no2):w=np.maximum(w,.8*np.exp(-(np.linalg.norm(p-q,axis=1)/.12)**2))
    return T*(1-w[:,None])+np.array([1.75,1.70,1.60])*w[:,None]
# cut into patches, each laid flat with the fur along v
rs=np.random.default_rng(8);K=(230,60,14)[LOD];fl=flow(fc,fnn);feat=np.concatenate([fc,fnn*.30,fl*.16],1);cen=feat[rs.choice(len(feat),K,replace=False,p=ar/ar.sum())]
for _ in range(9):
    lb=cKDTree(cen).query(feat)[1]
    for k in range(K):
        q=lb==k
        if q.any():cen[k]=(feat[q]*ar[q,None]).sum(0)/ar[q].sum()
T_=tintf(vs)
for k in range(K):
    q=lb==k
    if not q.any():continue
    n=(fnn[q]*ar[q,None]).sum(0);n/=np.linalg.norm(n);d=(fl[q]*ar[q,None]).sum(0);d-=n*(d@n);d/=np.linalg.norm(d);s=np.cross(d,n);ids,inv=np.unique(fs[q],return_inverse=True);P=vs[ids];c=P.mean(0);o=rs.random(2)*3
    uv=np.stack([(P-c)@s+o[0],-((P-c)@d)+o[1]],1);b.tint=(1,1,1);b.raw=True;b.add('penny',[V(p) for p in P],[tuple(int(i) for i in t) for t in inv.reshape(-1,3)],[tuple(u) for u in uv],True,[V(x) for x in vn[ids]]);b.t['penny'][-len(ids):]=[tuple(x) for x in T_[ids]]
# single coins that stand out, so that the outline is one of coins too
if LOD==0:
    M_=15000;fi=rs.choice(len(fs),M_,p=ar/ar.sum());u=rs.random((M_,2));u=np.where(u.sum(1)[:,None]>1,1-u,u);t=vs[fs[fi]];p=t[:,0]+(t[:,1]-t[:,0])*u[:,:1]+(t[:,2]-t[:,0])*u[:,1:];ok=p[:,2]>.02;p,fi=p[ok],fi[ok];n=fnn[fi];d=flow(p,n);s=np.cross(d,n);TT=tintf(p)
    kinds=np.array([[.115,.058,.036],[.19,.082,.045],[.30,.122,.062],[.43,.185,.10],[.60,.31,.20]]);kc=kinds[rs.choice(5,len(p),p=(.25,.3,.26,.12,.07))];P=[];N_=[];Fc=[];Tt=[]
    for i in range(len(p)):
        th=math.radians(min(66,max(28,rs.normal(48,9))));w=s[i]*math.sin(th)+n[i]*math.cos(th);e=d[i]+s[i]*rs.normal(.1,.14);e/=np.linalg.norm(e);R=.0098;o=p[i]-n[i]*.0015;q=len(P);nf=np.cross(e,w);nf=nf if nf@n[i]>0 else -nf;nf=nf*.5+n[i]*.7;nf/=np.linalg.norm(nf)
        for an in(0,.7,1.571,2.44,pi):P.append(V(o+e*R*math.cos(an)+w*R*math.sin(an)));N_.append(V(nf));Tt.append(tuple(kc[i]*TT[i]*(.75+.55*math.sin(an))))
        g=(np.cross(np.array(P[q+1]-P[q]),np.array(P[q+2]-P[q]))@nf)>0
        for t in((0,1,2),(0,2,3),(0,3,4)):Fc.append(tuple(q+j for j in(t if g else t[::-1])))
    Tt=[tuple(min(1,x*1.12) for x in t) for t in Tt];b.tint=(1,1,1);b.add('cop',P,Fc,None,True,N_);b.t['cop'][-len(P):]=Tt
b.raw=False
def eye(p,fw,r):  # blown glass: honey iris with brown flecks, wide pupil
    p=V(p);fw=V(fw).normalized();x=fw.orthogonal().normalized();y=fw.cross(x)
    if LOD==2:b.tint=(.04,.03,.02);b.lathe('eye',p,fw,[(0,r),(r,0)],6);return
    n=(20,10)[LOD];rg=[(1.0,.0),(.98,.16),(.82,.55),(.62,.78),(.43,.90),(.41,.91),(.0,1.0)];co=[(.02,.012,.006),(.09,.045,.014),(.42,.25,.075),(.50,.33,.12),(.26,.14,.04),(.004,.004,.004),(.004,.004,.004)];b.tint=(.045,.032,.022);b.tube('flat',[p+(x*math.cos(2*pi*j/n)+y*math.sin(2*pi*j/n))*r*1.10+fw*r*.12 for j in range(n)],r*.20,6,closed=True)
    P=[];T=[];N_=[]
    for (q,z),c in zip(rg,co):
        for j in range(n):
            t=2*pi*j/n;k=random.uniform(.55,1.2) if .4<q<.9 else 1;P.append(p+(x*math.cos(t)+y*math.sin(t))*q*r+fw*z*r);T.append(tuple(v*k for v in c));N_.append((x*math.cos(t)+y*math.sin(t))*min(q,1)+fw*max(z,.15))
    Fc=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rg)-1) for j in range(n)];b.raw=True;b.tint=(1,1,1);b.add('eye',P,Fc,None,True,[v.normalized() for v in N_]);b.t['eye'][-len(P):]=T;b.raw=False
fw=V((math.cos(a),math.sin(a),0));sd=V((-math.sin(a),math.cos(a),0));up=V((0,0,1))
for s in(-1,1):eye(hd(.408,s*.20,.075),fw+sd*s*.35+up*.05,.036)
A1,A2=[V((math.cos(t),math.sin(t),0)) for t in(-1.35,-1.15)]
for p,A_,k in((p1,A1,1),(p2,A2,.95)):
    for s in(-1,1):eye(p(.214,s*.105,.047),A_+V((-A_.y,A_.x,0))*s*.35,.021*k)
# forged noses: a dark shell with two big comma nostrils
def nose(c,fw,k):
    c=V(c);fw=V(fw);sd=V((-fw.y,fw.x,0));u=(up-fw*.28).normalized();f_=(fw+up*.28).normalized();dome=lambda x,y:-.10*max(0,y)-2.2*x*x;at=lambda x,y,z:c+(sd*x+u*y+f_*(z+dome(x,y)))*k;nr=lambda P:None
    def ring(L,m):  # closed smooth outline
        q=[];h_=len(L)
        for i in range(h_):
            p0,p1_,p2_,p3=[np.array(L[(i+t)%h_],float) for t in(-1,0,1,2)]
            for t in np.linspace(0,1,m,endpoint=False):q.append(.5*(2*p1_+(p2_-p0)*t+(2*p0-5*p1_+4*p2_-p3)*t*t+(3*p1_-p0-3*p2_+p3)*t**3))
        return q
    R_=[(0,-.082),(.045,-.078),(.085,-.030),(.115,.030),(.098,.076),(.045,.092)];ol=ring(R_+[(0,.090)]+[(-x,y) for x,y in R_[:0:-1]],(4,2,1)[LOD]);n=len(ol);b.raw=True;b.tint=(.030,.031,.033)
    P=[];rs_=[(1.0,-.07),(1.05,-.01),(1.03,.018),(.96,.034)];ns=[]
    if LOD<2:
        for g,z in rs_:P+=[at(x*g,y*g,z) for x,y in ol]
        b.add('nose',P,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rs_)-1) for j in range(n)],None,True)
    # the front: a plate with two comma holes, deep and dark, their floor bright
    hole=ring([(.014,-.052),(.034,-.058),(.050,-.030),(.082,.012),(.084,.050),(.052,.066),(.022,.050),(.018,.005)],(3,1,1)[LOD])
    if LOD==2:b.add('nose',[at(x,y,0) for x,y in ol],[tuple(range(n))],None,False);b.raw=False;return
    vs_,_,fs_,*_=delaunay_2d_cdt([V(tuple(q*.96)) for q in ol]+[V(tuple(q)) for q in hole]+[V((-q[0],q[1])) for q in hole],[(i,(i+1)%n) for i in range(n)]+[(n+i,n+(i+1)%len(hole)) for i in range(len(hole))]+[(n+len(hole)+i,n+len(hole)+(i+1)%len(hole)) for i in range(len(hole))],[],0,1e-6)
    from matplotlib.path import Path
    H1=Path(hole);inh=lambda q:H1.contains_point(q) or H1.contains_point((-q[0],q[1]))
    Fc=[t if (vs_[t[1]]-vs_[t[0]]).cross(vs_[t[2]]-vs_[t[0]])>0 else t[::-1] for t in fs_ if not inh(sum((vs_[i] for i in t),V((0,0)))/3)]
    b.add('nose',[at(q.x,q.y,.034+(.010*math.exp(-(q.x/.018)**2))) for q in vs_],Fc,None,True)
    m_=len(hole)
    for s in(-1,1):
        fl=lambda z,g=1.:[at(s*x*g,y,z) for x,y in hole];b.tint=(.012,.012,.013);W_=fl(.034)+fl(-.010);b.add('nose',W_,[(j,(j+1)%m_,m_+(j+1)%m_,m_+j)[::-s] for j in range(m_)],None,True)
        b.add('flat',fl(-.010),[tuple(range(m_))[::s]],None,False);b.tint=(.20,.19,.175);lo=[(x,y) for x,y in hole if y<.012];b.add('flat',[at(s*x,y,-.004) for x,y in lo],[tuple(range(len(lo)))[::s]],None,False)
        b.tint=(.036,.037,.040);b.tube('nose',[at(s*x,y,.036) for x,y in hole],.0055*k,6,closed=True)
    b.raw=False
nose(hd(.788,0,-.005),fw,1.0);nose(p1(.432,0,-.04),A1,.48);nose(p2(.432,0,-.04),A2,.46)
if LOD<2:b.tint=(.10,.085,.065);b.tube('flat',[V(q)-fw*.022 for q in ML],.015,6)
hdone(b,'ursa-mater')
