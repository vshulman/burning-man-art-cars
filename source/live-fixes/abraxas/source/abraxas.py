# Abraxas, the golden dragon, in its orange look (a private photo; Reuters 2017; crew 2018). Metres, +x forward, +y left, +z up.
# Sizes: 60 ft long (published); heights from people standing beside it.
from lib2 import *
import bmesh
from mathutils.bvhtree import BVHTree
from skimage import measure
rng=np.random.default_rng(7); D=math.radians; I=np.interp
M.update(
 abskin=mat('abskin',tex='abxa_c.jpg',nor='abxa_n.jpg',orm='abxa_orm.jpg'), abface=mat('abface',tex='abxa_c.jpg',nor='abxa_n.jpg',orm='abxa_orm.jpg'), abin=mat('abin',(.16,.05,.015),.85,0,nor='abxt_n.jpg'),
 abcop=mat('abcop',(.86,.265,.014),.38,.45,nor='abxt_n.jpg'), abwing=mat('abwing',(.66,.47,.21),.46,.35,nor='abxt_n.jpg'),
 abtab=mat('abtab',(.78,.26,.03),.38,.5,nor='abxt_n.jpg'), bone=mat('bone',(.56,.50,.41),.7,0), abeye=mat('abeye',(.75,.74,.70),.12,0,emit=(1,.85,.6)),
 abflood=mat('abflood',(1,.9,.7),.3,0,emit=(1,.8,.5)), cloth=mat('cloth',(.4,.4,.4),.85,0,nor='canvas_n.jpg'), rope=mat('rope',(.42,.32,.2),.9,0))
b=B2()
# the picture sheet, 2048 x 1664: the body from the side on top, the head below left, the hump below right (metres to picture)
AW,AH=2048,1664; TRI=[]
def uvb(p): x,y,z=p; a=abs(y); return ((x-.30*min(a,1.2)*sm(2.2,3.6,x)+6.75)*152/AW, 1-(5.5-z)*152/AH)
def uvh(p): x,y,z=p; a=min(abs(y),.6); return ((x-4.0)*226/AW+.004, 1-(850+(7.05-(z+a*(.35-.70*sm(4.5,5.3,z))))*226)/AH)
def pillow(m,c,sz,**k):   # a stuffed cushion the size of the box it replaces
    sq=lambda v,e:math.copysign(abs(v)**e,v); R=[]
    for i in range(15):
        t=-pi/2+pi*i/14; ct,st=sq(math.cos(t),.42),sq(math.sin(t),.42)
        ax=min(range(3),key=lambda q:sz[q]); o_=[q for q in range(3) if q!=ax]; row=[]
        for j in range(36): a=2*pi*j/36; p=[0,0,0]; p[ax]=st*sz[ax]/2; p[o_[0]]=ct*sq(math.cos(a),.30)*sz[o_[0]]/2; p[o_[1]]=ct*sq(math.sin(a),.30)*sz[o_[1]]/2; row.append(V(c)+V(p))
        R.append(row)
    fl=(R[8][1]-R[7][1]).cross(R[7][2]-R[7][1]).dot(R[7][1]-V(c))<0
    b.grid(m,R,[[((p.x+p.y)*.5,(p.z+p.x*.3)*.5) for p in r_] for r_ in R],close_v=True,flip=fl)
def keep(k,vs,fs,uv): TRI.append((k,np.array([tuple(v) for v in vs],np.float32),[tuple(f) for f in fs],np.array(uv,np.float32)))
# ---------------------------------------------------------------- body: rings between a top and a bottom point, ribs with the cloth pulled in between them
#      top x,z      bottom x,z   half width  fullness p q
S=np.array([
 (-6.6,3.36,-6.6,2.92,.30),(-6.15,3.30,-6.2,2.0,.95),(-5.4,3.06,-5.55,.95,1.55),(-4.3,2.80,-4.35,.24,1.90),
 (-2.5,2.74,-2.5,.24,2.04),(-.5,2.76,-.5,.24,2.08),(1.0,3.20,1.0,.24,2.08),(2.2,3.70,2.45,.24,2.02),
 (3.1,4.05,3.6,.36,1.86),(3.85,4.36,4.35,.62,1.62),(4.5,4.62,4.88,1.75,1.32),(5.05,4.85,5.32,2.95,1.06),(5.55,5.02,5.92,3.80,.90),(6.0,5.12,6.4,4.25,.78)])
FT=[0,.012,.05,.10,.25,.55,.80,.965,.985,1]; FW=[0,.55,.80,.90,.97,1,.96,.86,.80,0]
NR=12; PER=14; NS=NR*PER+1; NA=96; s0=np.linspace(0,len(S)-1,NS); P0=cat(S,24); s1=np.linspace(0,len(S)-1,len(P0))
SS=np.array([[I(q,s1,P0[:,k]) for k in range(5)] for q in s0])
def fold(x,z):   # pull lines in the cloth, fanning out from under the cheek
    dx,dz=5.5-x,z-4.9; r=math.hypot(dx,dz); a=math.atan2(dz,dx); return math.sin(a*34+math.sin(a*9)*2)*.026*sm(.5,1.3,r)*sm(4.6,2.2,r)+math.sin(a*61+1)*.006*sm(.6,1.2,r)*sm(3.6,1.8,r)
UU=[.5*(1-math.cos(pi*j/(NA/2))) for j in range(NA//2+1)]
def ring(q,sag):
    tx,tz,bx,bz,w=q; out=[]
    for j in range(NA):
        t=UU[j] if j<=NA//2 else UU[NA-j]; sd=1 if j<=NA//2 else -1
        x=tx+(bx-tx)*t; z=tz+(bz-tz)*t; k=sag*(1 if .06<t<.95 else 0); y=w*I(t,FT,FW)*(1-k*.5)+(fold(x,z) if .03<t<.96 else 0)
        out.append((x,sd*y,z))
    return out
G=[]
for i,q in enumerate(SS):
    u=(i%PER)/PER; G.append(ring(q,.042*math.sin(pi*u)**.7 if u else 0))
def mesh(name,vs,fs,m):
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(M['abskin']); me.materials.append(M['abin']); me.polygons.foreach_set('material_index',[m]*len(me.polygons)); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
vs=[v for r in G for v in r]; fs=[(i*NA+j,(i+1)*NA+j,(i+1)*NA+(j+1)%NA,i*NA+(j+1)%NA) for i in range(NS-1) for j in range(NA)]+[tuple(range(NA)),tuple((NS-1)*NA+j for j in range(NA))]
body=mesh('skin',vs,fs,0); full=BVHTree.FromPolygons([V(v) for v in vs],fs)
def prism(poly,ax,a,c,n=None):  # outline pushed along an axis: 0 x, 1 y, 2 z
    k=len(poly); mk=lambda p,h:[(h,p[0],p[1]),(p[0],h,p[1]),(p[0],p[1],h)][ax]
    return [mk(p,a) for p in poly]+[mk(p,c) for p in poly],[tuple(range(k)),tuple(range(k,2*k))]+[(j,(j+1)%k,k+(j+1)%k,k+j) for j in range(k)]
def cut(v,f):
    c=mesh('cut',v,f,1); m=body.modifiers.new('b','BOOLEAN'); m.object=c; m.operation='DIFFERENCE'; m.solver='EXACT'; dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(body.evaluated_get(dg)); body.modifiers.clear(); body.data=me; bpy.data.objects.remove(c)
DZ=2.80  # deck floor
hwd=lambda x:float(I(x,[-5.65,-5.4,-4.9,-4,0,1.15],[.7,1.1,1.42,1.58,1.62,1.60]))
xs=np.linspace(-5.65,1.15,34); cut(*prism([(x,hwd(x)) for x in xs]+[(x,-hwd(x)) for x in xs[::-1]],2,DZ-.13,6.5))
AR=[(1.36*math.cos(t)**1.0*(1-.18*math.sin(2*t)),.2+2.75*math.sin(t)) for t in np.linspace(0,pi/2,16)]  # the cloth parts like a tent flap over the windscreen
cut(*prism([(-y,z) for y,z in AR]+[(y,z) for y,z in AR[::-1][1:]]+[(1.4,-.2),(-1.4,-.2)],0,3.3,7.5))
me=body.data; print('body polys',len(me.polygons))
def noise(p,s,sd=0): return (math.sin(p[0]*s*1.7+sd)+math.sin(p[2]*s*2.3+sd*2+p[0]*s)+math.sin(p[1]*s*1.9+sd*3+p[2]*s*.7))/3
rx=[SS[i*PER] for i in range(NR+1)]
def skint(p):
    # satin orange; dusty and paler low down and towards the tail, a darker skirt under the bunting
    n=noise(p,.9)*.05; k=.72 if p[2]<1.16 and p[0]<4 else 1
    return tuple((1+n)*np.array((k,k*.92,k*.88)))
for mi,mn in((0,'abskin'),(1,'abin')):
    ix={};vv=[];ff=[];tt=[]
    for p in me.polygons:
        if p.material_index!=mi: continue
        f=[]
        for v in p.vertices:
            if v not in ix: ix[v]=len(vv); q=me.vertices[v].co; vv.append(tuple(q))
            f.append(ix[v])
        ff.append(tuple(f))
    b.tint=(1,1,1); o=len(b.t.get(mn,[])); uv_=[uvb(v) if mi==0 else (v[0]*.42+abs(v[1])*.15,v[2]*.42+abs(v[1])*.2) for v in vv]; b.add(mn,vv,ff,uv_,mi==0); mi==0 and keep('body',vv,ff,uv_)
    if mi==0: b.t[mn][o:]=[skint(v) for v in vv]
bpy.data.objects.remove(body)
def hit(o,d): r=full.ray_cast(V(o),V(d).normalized()); return (r[0],r[1] if r[1].dot(V(d))<0 else -r[1]) if r[0] else None
def side(x,z,s): return hit((x,s*5,z),(0,-s,0))
def edge(x,s):  # where the cloth ends beside the deck
    y=hwd(x); r=hit((x,s*y,8),(0,0,-1)); return r[0] if r else V((x,s*y,3.2))
# seams between the panels
for i in range(1,NR):
    for s in(1,-1):
        Q=[V((G[i*PER][j][0],s*G[i*PER][j][1],G[i*PER][j][2])) for j in range(8,NA//2-6)]; Q=[p for p in Q if not(p.x<1.3 and abs(p.y)<=hwd(p.x)+.03) and not(p.x>3.2 and p.z<3.0 and abs(p.y)<1.5)]
        if len(Q)>5 and i in(4,7): b.tint=(.7,.65,.6); b.tube('abcop',Q,.006,4,cap=False)
# ---------------------------------------------------------------- hanging cloth scales
def tab(m,p,n,w,l,tint,curl=.25,down=None):
    n=V(n).normalized(); dn=V(down or (0,0,-1)); dn=(dn-n*dn.dot(n)); dn=dn.normalized() if dn.length>.1 else V((0,0,-1)); sd=dn.cross(n).normalized(); R=[]
    for i in range(4):
        t=i/3; hw=w/2*(1-.12*t if t<.7 else .92*math.sqrt(max(0,1-((t-.7)/.32)**2))); R.append([V(p)+dn*l*t+n*(.02+curl*l*t**1.6+.03*(1-(2*u-1)**2))+sd*hw*(2*u-1) for u in(0,.33,.67,1)])
    b.tint=tint; q0,q1=rr(0,1),rr(0,1); b.grid(m,R,[[(q0+u*.11,q1+t*.11) for u in range(4)] for t in range(4)],flip=(R[1][1]-R[0][1]).cross(R[0][2]-R[0][1]).dot(n)<0)
# bunting along the sides, over a darker skirt
for s in(1,-1):
    for i,x in enumerate(np.arange(-5.2,3.75,.50)):
        r=side(x,1.24,s)
        if not r: continue
        p,n=r; n=V((n.x,n.y,0)).normalized(); u=V((0,0,1)).cross(n).normalized()*(1 if s<0 else -1); c=lambda a,z,o:p+u*a+V((0,0,z))+n*o
        for sc_,tt,o in((1,(1.25,1.7,2.6),.02),(.80,rng.choice([.7,.9,1.1])*np.array((.85,.75,.8)),.034)):
            R_=[]
            for k in range(6): t=k/5; w=.27*sc_*(1-t**1.5)+.004; R_.append([c(w*a,-.42*sc_*t-(1-sc_)*.10,o+.035*math.sin(pi*t)*(1-a*a)) for a in(-1,-.5,0,.5,1)])
            b.tint=tuple(tt); b.grid('abtab',R_,[[(i*.37+a*.10,t*.09) for a in range(5)] for t in range(6)],flip=(R_[1][2]-R_[0][2]).cross(R_[0][3]-R_[0][2]).dot(n)<0)
    P=[side(x,1.245,s) for x in np.linspace(-5.4,3.8,46)]; b.tint=(.9,.9,.9); b.tube('abtab',[q[0]+q[1]*.015 for q in P if q],.022,6)
# crumpled scales down the throat, and a fringe over the windscreen
cp=lambda:(lambda k:(1.05*k,.92*k,.8*k))(rr(.55,1.0))
NK=cat([(6.38,4.42),(5.92,3.86),(5.36,3.05),(5.05,2.75)],8)
for k,(nx,nz) in enumerate(NK):
    for a in np.arange(-36+(k%2)*6,37,12):
        d=V((math.cos(D(a)),math.sin(D(a)),-.15)); r=hit((nx-1.0,0,nz+.15),d)
        if r is None or r[0].z<2.55: continue
        tab('abcop',r[0]+d*.02,(d+V((0,0,.10))).normalized(),.25*rr(.7,1.4),.27*rr(.8,1.4),cp(),.05+rr(0,.45),down=(rr(-.5,.1),rr(-.5,.5),-1))
for y in np.arange(-1.3,1.31,.085):
    z=max((q[1] for q in [(abs(y)-0,I(abs(y),[a_[0] for a_ in AR][::-1],[a_[1] for a_ in AR][::-1]))]),default=0); r=hit((3.0,y,z+.05),(1,0,0))
    if r: tab('abcop',r[0]+V((.02,0,.05)),V((1,0,.05)),.10*rr(.7,1.3),rr(.18,.40),tuple(np.array((1.1,1.2,1.1))*rr(.7,1.1)),.05+rr(0,.2),down=(0,rr(-.12,.12),-1))
# the hump behind the neck: a cloth cave that opens on to the deck
HT=cat([(5.2,5.30,.70),(4.4,5.36,.84),(3.5,5.16,1.02),(2.65,5.05,1.18),(1.95,4.99,1.27),(1.58,4.80,1.30),(1.36,4.42,1.30)],9); HG=[]
for x,zt,w in HT:
    ze=I(x,[r[0] for r in SS],[r[1] for r in SS])-.45; HG.append([V((x+(.22*(1-math.sin(a))**1.5 if x<1.7 else 0),w*math.cos(a)*(1-.10*math.sin(a)**2)+(.012*math.sin(a*26+x*5)),ze+(zt-ze)*max(0,math.sin(a))**.72)) for a in np.linspace(0,pi,40)])
o=len(b.t.get('abskin',[])); b.tint=(1,1,1); HU=[[(1-(5.25-p.x)*205/AW, 1-(860+abs(j-19.5)/19.5*2.35*205)/AH) for j,p in enumerate(r)] for r in HG]; b.grid('abskin',HG,HU,flip=False); keep('hump',b.p['abskin'][0][o:],[tuple(i-o for i in f) for f in b.p['abskin'][1] if min(f)>=o],b.p['abskin'][2][o:]); b.t['abskin'][o:]=[tuple(np.array(skint((v[0],v[1],3.5)))*np.array((.94,.80,.72))) for v in b.p['abskin'][0][o:]]
b.tint=(.5,.4,.4); b.grid('abin',[[p+V((.01,-p.y*.03,-.03)) for p in r] for r in HG],[[(p.x*.4,p.y*.4) for p in r] for r in HG],flip=True)
b.tint=(.9,.7,.6); b.tube('abcop',HG[-1],.028,7); b.box('dark',(3.0,0,3.5),(.05,1.5,1.5))
b.tint=(1,1,1)
H0={m:len(q[0]) for m,q in b.p.items()}
# ---------------------------------------------------------------- head and tail: soft shapes blended together
smin=lambda a,c,k:(lambda h:np.minimum(a,c)-h*h*k*.25)(np.maximum(k-np.abs(a-c),0)/k)
smax=lambda a,c,k:-smin(-a,-c,k)
def ell(X,Y,Z,c,r): 
    q=np.sqrt(((X-c[0])/r[0])**2+((Y-c[1])/r[1])**2+((Z-c[2])/r[2])**2); return (q-1)*min(r)
def loft(X,Y,Z,T,p):
    T=np.array(T,float)[::-1] if T[0][0]>T[-1][0] else np.array(T,float); xs=T[:,0]; C=cat(T,12); f=lambda k:np.interp(X,C[:,0],C[:,k]); zt,zb,w=f(1),f(2),f(3); zc,h=(zt+zb)/2,np.maximum((zt-zb)/2,.05); d=((np.abs(Y)/w)**p+(np.abs(Z-zc)/h)**p)**(1/p)-1; d=d*np.minimum(w,h)
    return smax(d,np.maximum(xs[0]-X,X-xs[-1]),.35)
def cone(X,Y,Z,a,c,ra,rb):
    a,c=np.array(a,float),np.array(c,float); d=c-a; t=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1]+(Z-a[2])*d[2])/(d@d),0,1); return np.sqrt((X-a[0]-t*d[0])**2+(Y-a[1]-t*d[1])**2+(Z-a[2]-t*d[2])**2)-(ra+(rb-ra)*t)
def poly(X,Z,P):
    P=np.array(P,float); d=np.full(X.shape,1e9); ins=np.zeros(X.shape,bool)
    for i in range(len(P)):
        a,c=P[i],P[(i+1)%len(P)]; e=c-a; t=np.clip(((X-a[0])*e[0]+(Z-a[1])*e[1])/(e@e),0,1); d=np.minimum(d,np.hypot(X-a[0]-t*e[0],Z-a[1]-t*e[1])); ins^=((a[1]>Z)!=(c[1]>Z))&(X<(c[0]-a[0])*(Z-a[1])/(c[1]-a[1]+1e-12)+a[0])
    return np.where(ins,-d,d)
def solid(fn,lo,hi,h,mt,tint,uvs=.42,rnd=1):
    ax=[np.arange(l,u+h,h) for l,u in zip(lo,hi)]; F=fn(*np.meshgrid(*ax,indexing='ij')); v,f,_,_=measure.marching_cubes(F,0,spacing=(h,)*3); v+=np.array(lo); o=len(b.t.get(mt,[])); b.tint=(1,1,1)
    a,c,d=v[f[0]]; f=f if outward(v,f) else f[:,::-1]
    b.add(mt,[tuple(p) for p in v],[tuple(int(i) for i in q) for q in f],[(p[0]*uvs+abs(p[1])*.2,p[2]*uvs+abs(p[1])*.25) for p in v]); b.t[mt][o:]=[tint(p) for p in v]; return v,f
def outward(v,f): a,c,d=v[f[:,0]],v[f[:,1]],v[f[:,2]]; return np.einsum('ij,ij->i',a,np.cross(c,d)).sum()>0
UP=[(9.08,5.46,5.08,.38),(8.90,5.74,4.95,.64),(8.55,5.83,4.88,.68),(8.12,5.84,4.88,.65),(7.7,5.97,4.88,.65),(7.3,6.15,4.90,.69),(6.85,6.38,4.98,.76),(6.45,6.50,5.03,.84),(6.0,6.40,5.0,.84),(5.6,6.12,4.9,.78),(5.2,5.7,4.8,.6)]
LO=[(8.72,4.40,4.16,.38),(8.5,4.44,4.02,.58),(8.0,4.47,3.95,.64),(7.5,4.56,4.03,.62),(7.0,4.80,4.30,.63),(6.6,5.05,4.48,.66),(6.1,5.1,4.5,.7)]
EAR=[(6.42,5.02),(5.95,5.72),(5.40,5.88),(4.93,6.22),(4.96,5.74),(4.46,5.56),(4.80,5.16),(4.26,4.70),(5.0,4.76),(5.55,4.62),(6.15,4.78)]
EYE=V((6.55,.78,5.86)); NOS=V((8.68,.47,5.64))
earY=lambda X:.82+(6.5-X)*.40
def head(X,Y,Z):
    A=np.abs(Y); f=loft(X,Y,Z,UP,3.1); f=smin(f,ell(X,A,Z,(8.62,.42,5.62),(.40,.36,.33)),.25)                       # nostril bumps
    f=smin(f,ell(X,A,Z,(6.62,.62,6.14),(.60,.32,.22)),.25)                                                             # brow
    f=smax(f,-ell(X,A,Z,(EYE.x,EYE.y+.12,EYE.z),(.27,.26,.23)),.08); f=smax(f,-ell(X,A,Z,(NOS.x+.05,NOS.y+.10,NOS.z+.05),(.26,.19,.19)),.06)
    l=loft(X,Y,Z,LO,2.4); f=smin(f,l,.10)
    zl=np.interp(X[:,0,0],[r[0] for r in LO[::-1]],[r[1] for r in LO[::-1]])[:,None,None]+.005
    f=np.maximum(f,-np.maximum(np.maximum(6.85-X,A-I(X[:,0,0],[6.8,7.3,8.2,8.9],[.36,.46,.52,.38])[:,None,None]),np.maximum(zl-Z,Z-5.20)))
    d2=poly(X,Z,EAR); th=.05+.20*(1-np.exp(np.minimum(d2,0)/.22)); e=np.maximum(d2,np.abs(A-earY(X))*.93-th); f=smin(f,e,.14)
    f=smax(f,-loft(X,Y,Z,[(7.0,4.0,3.5,.3),(5,4.2,3.6,.4)],2),.05) if 0 else f
    return f
def ht(p):
    x,y,z=p; k=1+noise(p,2.1)*.05; c=np.array((1.,.98,.95))*k
    k=sm(.05,-.05,z-(4.84+.42*sm(8.12,8.72,x)))*sm(8.10,8.22,x) if z>4.7 else 0; c=c*(1-k)+np.array((.013,.045,1.1))*k                      # black lip
    if (V((x,abs(y),z))-NOS).length<.24 or(x>6.75 and abs(y)<.55 and 4.42<z<5.215 and x<8.95 and(z>4.89 or abs(y)<.44)): c=np.array((.009,.03,.8))
    return tuple(c)
hv,hf=solid(head,(4.0,-2.1,3.7),(9.3,2.1,6.85),.052,'abface',ht); o=len(b.p['abface'][2])-len(hv); MO=lambda p:p[0]>6.75 and abs(p[1])<.55 and 4.42<p[2]<5.215 and p[0]<8.95 and(p[2]>4.89 or abs(p[1])<.44); b.p['abface'][2][o:]=[((1450+(p[0]-6.8)*200)/AW,1-(1520+p[1]*180)/AH) if MO(p) else uvh(p) for p in hv]; keep('head',hv,[tuple(int(i) for i in q) for q in hf],[uvh(p) for p in hv])
import pickle; pickle.dump(dict(T=TRI,S=S,SS=np.array([SS[i*PER] for i in range(NR+1)]),AR=AR),open('out/abx_uv.pkl','wb'))
# tail: a copper claw
Y0=.0
def tail(X,Y,Z):
    f=1e9
    for ch,k in(([(-6.45,0,3.32,.33),(-7.0,0,3.42,.40),(-7.7,0,3.42,.33),(-8.4,0,3.26,.20),(-9.0,.10,3.16,.11),(-9.45,.16,2.98,.03)],.2),([(-6.85,0,3.6,.26),(-6.82,0,4.15,.17),(-7.0,0,4.58,.11),(-7.32,0,4.70,.075),(-7.55,0,4.48,.03)],.3),
      ([(-7.75,.05,3.55,.2),(-8.0,.08,4.0,.12),(-8.3,.08,4.16,.085),(-8.58,.08,4.06,.06),(-8.66,.08,3.84,.02)],.25),([(-7.0,-.12,3.6,.2),(-7.15,-.22,4.05,.11),(-7.35,-.24,4.3,.07),(-7.55,-.24,4.22,.03)],.2),([(-8.3,-.08,3.2,.14),(-8.8,-.2,2.98,.08),(-9.15,-.24,2.80,.03)],.15)):
        g=1e9
        for a,c in zip(ch,ch[1:]): g=smin(g,cone(X,Y,Z,a[:3],c[:3],a[3],c[3]),.06) if not np.isscalar(g) else cone(X,Y,Z,a[:3],c[:3],a[3],c[3])
        f=g if np.isscalar(f) else smin(f,g,k)
    return f
solid(tail,(-9.6,-.6,2.6),(-6.2,.6,4.95),.05,'abcop',lambda p:tuple(np.array((.98,.86,.80))*(1+noise(p,3)*.1)))
b.torus('abtab',(-6.44,0,3.32),(1,0,0),.34,.04,22,6)
# eyes, lashes, horns, curls, teeth, spikes
def cres(m,P,R,n=14,uvs=1): b.tube(m,P,R,n,uvs=uvs)
def horn(P,r0,n=26,m='bone',tip=.02,pw=.8,seg=14):
    C=cat(P,8); R=[max(tip,r0*(1-i/(len(C)-1))**pw) for i in range(len(C))]; b.tube(m,C,R,seg)
for s in(1,-1):
    c=V((EYE.x,s*(EYE.y-.10),EYE.z)); d=V((.42,s*.88,.05)).normalized()
    u=V((0,0,1)); u=(u-d*u.dot(d)).normalized(); w=d.cross(u); prof=[(.20*math.cos(t),.20*math.sin(t)) for t in [0,.12,.22,.29,.32,.42,.54,.57,.62,.70,.9,1.05,1.2,1.4,1.55,1.75]]
    EG=[[c+d*h+(u*math.cos(2*pi*j/28)+w*math.sin(2*pi*j/28))*r for h,r in prof] for j in range(28)]
    b.tint=(1,1,1); b.grid('abeye',EG,[[(r/.20*math.cos(2*pi*j/28),r/.20*math.sin(2*pi*j/28)) for h,r in prof] for j in range(28)],close_u=True,flip=(EG[1][8]-EG[0][8]).cross(EG[0][9]-EG[0][8]).dot(d)<0)
    E=b.t['abeye']; E[-28*16:]=[((.02,.02,.025) if r<.095 else (.50,.22,.05) if r<.135 else (.03,.025,.025)) for _ in range(28) for h,r in prof]
    b.tint=(.98,.95,.92); b.tube('abcop',[c+d*(.10+.07*math.sin(t))+(w*math.cos(t)*.24+u*(math.sin(t)*.155+.01)) for t in np.linspace(-.35,pi+.35,18)],[.03+.062*math.sin(i/17*pi) for i in range(18)],8)
    b.tint=(.05,.045,.04)
    for i in range(24): t=2*pi*i/24; q=c+d*.10+w*math.cos(t)*.235+u*math.sin(t)*.215; o=(w*math.cos(t)+u*math.sin(t)+d*.35).normalized(); b.tube('black',[q,q+o*(.10+.05*(math.sin(t)>0)),q+o*(.15+.07*(math.sin(t)>0))+w*.03],.009,4)
    # curl under the horn
    c=V((5.98,s*.90,6.20)); d=V((.12,s*.97,.12)).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); b.tint=(.62,.5,.42); b.lathe('abcop',c,d,[(-.35,.24),(.02,.28),(.09,.24),(.10,0)],22)
    P=[]; 
    for i in range(64): t=i/63; a=t*2*pi*3.1; r=.265*(1-t)+.02; P.append(c+d*(.10+.03*t)+(u*math.cos(a)+w*math.sin(a)*s)*r)
    b.tint=(.95,.80,.68); b.tube('abcop',P,.036,6)
    # horn: out, back and up at the tip
    b.tint=(1,.97,.9); HP=[(5.92,s*.62,6.22),(5.74,s*.88,6.46),(5.40,s*1.20,6.56),(5.0,s*1.50,6.50),(4.60,s*1.78,6.50),(4.25,s*1.98,6.68)]; C=cat(HP,7); o=len(b.t.get('bone',[])); b.tube('bone',C,[max(.02,.185*(1-(i/(len(C)-1))**1.5)**.75) for i in range(len(C))],16)
    b.t['bone'][o:]=[tuple(np.array((.92,.78,.52))*(1-k)+np.array((1.08,1.06,1.02))*k) for k in[sm(.9,1.6,abs(v[1])) for v in b.p['bone'][0][o:]]]
    b.tint=(.4,.26,.16); q=C[-7]; t=V(C[-6])-V(C[-7]); b.torus('strap',q,t,.085,.012,14,5); b.tint=(1,1,1)
    # rows of small spikes on the crown
    for i,(x,h) in enumerate([(7.05,.09),(6.8,.12),(6.5,.15),(6.2,.16),(5.9,.15)]):
        zt=float(np.interp(x,[r[0] for r in UP[::-1]],[r[1] for r in UP[::-1]])); y=.30+.05*math.sin(i*2); p=V((x,s*y,zt-.09)); horn([p,p+V((-.02,s*.02,h*.6)),p+V((-.08,s*.04,h+.05))],.075,seg=8,pw=.9)
    # white tips on the cheek web
    for i,o in((3,(-.55,.25,.75)),(5,(-.95,.25,0)),(7,(-.45,.2,-.75))):
        x,z=EAR[i]; o=V((o[0],s*o[1],o[2])).normalized(); p=V((x,s*earY(x),z))-o*.20; horn([p,p+o*.22,p+o*.42+V((0,0,.02))],.105,seg=10,pw=.75)
    # teeth: upper, lower
    for x,l,r in((8.66,.36,.085),(8.44,.17,.055),(8.22,.24,.06),(7.98,.40,.09),(7.72,.16,.05),(7.50,.24,.06),(7.28,.17,.05),(7.08,.16,.045)):
        y=s*float(I(x,[7.0,7.5,8.2,8.66],[.58,.53,.58,.50])); p=V((x,y,5.0)); horn([p,p+V((.01,0,-(l+.13)*.5)),p+V((-.03,-s*.02,-l-.13))],r*1.25,seg=8,pw=.95)
    for x,l,r in((8.50,.20,.06),(8.10,.26,.065),(7.82,.13,.05),(7.42,.20,.055),(7.18,.12,.045)):
        y=s*float(I(x,[7,7.6,8.1,8.45],[.55,.52,.50,.40])); z=float(np.interp(x,[r_[0] for r_ in LO[::-1]],[r_[1] for r_ in LO[::-1]])); p=V((x,y,z-.10)); horn([p,p+V((0,0,(l+.06)*.5)),p+V((-.02,0,l+.06))],r*1.25,seg=8,pw=.95)
for y,l in((.16,.2),(-.16,.2)): p=V((8.90,y,5.02)); horn([p,p+V((.01,0,-(l+.1)*.5)),p+V((0,0,-l-.1))],.07,seg=8,pw=.95)
# flame pipe between the jaws
b.tint=(.55,.5,.45); b.lathe('steel',(7.3,0,4.68),(1,0,.03),[(0,.0),(0,.085),(1.2,.085),(1.2,.105),(1.38,.105),(1.38,.08),(1.1,.075),(1.1,0)],18); b.tube('black',[(7.4,0,4.66),(7.0,.1,4.72),(6.7,.1,4.9)],.03,6); b.tint=(1,1,1); 
# the whole head nods down a little, turning where it meets the neck
TILT=D(8); PV=(5.5,5.0); nod=lambda v:(PV[0]+(v[0]-PV[0])*math.cos(TILT)+(v[2]-PV[1])*math.sin(TILT),v[1],PV[1]-(v[0]-PV[0])*math.sin(TILT)+(v[2]-PV[1])*math.cos(TILT))
for m,q in b.p.items():
    for i in range(H0.get(m,0),len(q[0])):
        if q[0][i][0]>3.5: q[0][i]=type(q[0][i])(nod(q[0][i]))
empty('fire_mouth',nod((8.98,0,4.55)))
# ---------------------------------------------------------------- arms, hands and claws
for s in(1,-1):
    C=cat([(3.2,s*1.50,.80,.30),(3.9,s*1.66,.78,.36),(4.5,s*1.72,.74,.38),(5.0,s*1.62,.68,.38),(5.4,s*1.46,.62,.38)],7); o=len(b.t.get('abcop',[]))
    b.tint=(1,.94,.88); b.grid('abcop',[[V((c[0]-.12*math.sin(a),c[1]+math.cos(a)*c[3]*.98,max(.24,c[2]+math.sin(a)*c[3]*(1.0 if math.sin(a)>0 else .95)))) for a in np.linspace(0,2*pi,24,endpoint=False)] for c in C],[[(i*.09,j*.09) for j in range(24)] for i in range(len(C))],close_v=True)
    b.t['abcop'][o:]=[tuple(np.array((1,1,1))*(1+noise(v,2)*.1)) for v in b.p['abcop'][0][o:]]
    b.tint=(1,1,1); b.lathe('abcop',(5.35,s*1.42,.60),(1,-s*.12,-.05),[(0,.38),(.2,.34),(.38,.2),(.42,0)],22)
    F=[(.62,6.58,0),(1.42,6.50,.2),(1.98,5.72,.9)]
    for k,(y,xe,ot) in enumerate(F):
        a=V((5.15,s*(1.05+.34*(k-1)),.52)); e=V((xe,s*y,.38)); L=cat([(*a,.30,.26),(*(a.lerp(e,.55)+V((0,0,-.06))),.34,.22),(*(e+V((-.12,0,.02))),.37,.17),(*(e+V((.09,s*.05*ot,.26))),.39,.15),(*(e+V((.05,s*.06*ot,.50))),.39,.14)],6)
        dr=(e-a); dr.z=0; dr.normalize(); sd=V((-dr.y,dr.x,0)); R=[]
        for i,c in enumerate(L):
            q=V(c[:3]); t=V(L[min(i+1,len(L)-1)][:3])-V(L[max(i-1,0)][:3]); t.normalize(); nn=sd.cross(t).normalized(); sq=lambda v:math.copysign(abs(v)**.62,v); R.append([q+sd*sq(math.cos(u))*c[3]*.95+nn*sq(math.sin(u))*c[4]*.95 for u in np.linspace(0,2*pi,18,endpoint=False)])
        g=rr(.86,1.04); b.tint=(g,g,g); b.grid('abcop',R,[[(i*.07,j*.06) for j in range(18)] for i in range(len(R))],close_v=True,flip=False)
        # white claw: a tent of cloth, wide at the foot, bent back at the tip
        q=e+V((.05,s*.06*ot,.47)); W=[]; TT=np.linspace(0,1,9)
        for t in TT: r=(1-t)**1.0+.01; z=q+V((0,0,.50*t))-dr*(.02+.13*t*t)+dr*.05*math.sin(pi*t); W.append([z+sd*math.cos(u)*.39*r+dr*math.sin(u)*.17*r for u in np.linspace(0,2*pi,18,endpoint=False)])
        b.tint=(1.15,1.12,1.08); b.grid('bone',W,[[(t,j*.06) for j in range(18)] for t in TT],close_v=True)
    # the hands are love seats: blue cushions
    b.tint=(1,1,1); pillow('abcop',(5.55,s*.95,.80),(.75,1.0,.18),bev=.07); pillow('abcop',(5.16,s*.62,1.14),(.20,1.08,.52),bev=.08); b.tint=(1,1,1)
    b.tint=(.2,.2,.22); b.tube('steel',[(5.9,s*.2,.42),(6.3,s*1.0,.42),(6.1,s*1.6,.42)],.032,8); b.tint=(1,1,1)
# ---------------------------------------------------------------- the bus inside
PK=(.62,.27,.20); b.tint=(.9,.85,.8); pillow('abcop',(4.45,0,1.12),(1.4,1.7,.72),bev=.12)
for s in(1,-1):
    p=V((5.62,s*.78,.52)); b.tint=(1,1,1); b.lathe('chrome',p,(1,0,0),[(-.02,.13),(.04,.13),(.045,.115),(.02,.10)],20); b.lathe('glow',p,(1,0,0),[(.02,.105),(.045,.07),(.05,0)],18); empty('head_'+('L' if s>0 else 'R'),(5.72,s*.78,.52))
b.tint=(.5,.5,.5); b.box('dark',(5.45,0,.68),(.16,2.0,.24)); b.tint=(.10,.09,.08); b.box('dark',(.5,0,.72),(6.9,.9,.22)); 
b.tint=(.30,.16,.10); 
for s in(1,-1): 
    b.box('paint',(.35,s*1.14,1.15),(6.8,.06,.62)); b.box('paint',(.35,s*1.14,2.36),(6.8,.06,.36))
    for x in np.arange(-2.9,3.7,.8): b.box('paint',(x,s*1.14,1.85),(.10,.06,.85))
b.tint=(.14,.10,.07); b.box('dark',(.35,0,.86),(6.8,2.24,.06)); b.box('dark',(.35,0,2.62),(6.8,2.3,.08)); b.box('dark',(-3.04,0,1.75),(.05,2.24,1.8)); b.tint=(.25,.13,.09); b.box('paint',(3.78,0,1.36),(.08,2.24,.62)); b.box('paint',(3.72,0,2.50),(.10,2.24,.20))
for y in(-1.09,0,1.09): b.box('paint',(3.77,y,2.05),(.07,.07,.90))
b.tint=(.10,.12,.13); 
for y in(-.545,.545): b.add('glass',[(3.80,y-.5,1.68),(3.80,y+.5,1.68),(3.72,y+.5,2.42),(3.72,y-.5,2.42)],[(0,1,2,3)])
b.tint=(.1,.1,.1)
for y in(-.6,.5): b.tube('black',[(3.86,y,1.66),(3.86,y+.28,2.02)],.010,5); b.tube('black',[(3.85,y+.10,1.90),(3.83,y+.42,2.14)],.012,5)
b.tint=(1,1,1); st=empty('steer',(3.42,.55,1.72)); w=B2(); ax=V((-.6,0,.8)).normalized(); w.torus('black',(0,0,0),ax,.23,.018,28,7); q=ax.orthogonal().normalized(); z_=ax.cross(q)
for u in(q,z_): w.tube('black',[u*-.22,u*.22],.013,6)
w.make('steer',parent=st); b.tube('black',[(3.42,.55,1.72),(3.62,.55,1.45)],.03,8)
b.tint=(.30,.05,.05); pillow('cloth',(2.85,.55,1.18),(.5,.6,.16),bev=.05); pillow('cloth',(2.62,.55,1.55),(.14,.6,.7),bev=.05); b.tint=(1,1,1)
# ---------------------------------------------------------------- deck
xs=np.linspace(-5.6,1.7,34); b.tint=(.72,.66,.58); L=[[(x,-hwd(x),DZ),(x,0,DZ),(x,hwd(x),DZ)] for x in xs]; b.grid('wood',L,[[(p[0]*.5,p[1]*.5) for p in r] for r in L],smooth=False,flip=True)
GO=(.95,.78,.45); RZ=DZ+1.06
def rail(P,wh):
    for i,p in enumerate(P): b.tint=GO; b.tube('brass',[p+V((0,0,DZ)),p+V((0,0,RZ))],.022,6)
    for z,r in((RZ,.028),(DZ+.10,.018)): b.tube('brass',[p+V((0,0,z)) for p in P],r,7)
    for i,(p,q) in enumerate(zip(P,P[1:])):
        c=(p+q)/2+V((0,0,DZ+.53)); u=(q-p).normalized(); L_=(q-p).length
        if i%2==wh and L_>.95:
            R=.47; N=12; b.tint=(.85,.70,.45); cir=lambda r,o:[c+u*math.cos(2*pi*(k+o)/N)*r+V((0,0,1))*math.sin(2*pi*(k+o)/N)*r for k in range(N)]
            b.torus('rope',c,u.cross(V((0,0,1))),R,.024,30,6); A=cir(R,0)
            for r,o in((.33,.5),(.20,1.0),(.10,1.5)):
                Bq=cir(r,o)
                for k in range(N): b.tube('rope',[A[k],Bq[k],A[(k+1)%N]],.006,3,cap=False)
                A=Bq
        else: b.tint=GO; m=(p+q)/2; b.tube('brass',[m+V((0,0,DZ)),m+V((0,0,RZ))],.014,5)
rx_=np.linspace(-5.0,.9,6)
for s in(1,-1): rail([V((x,s*(hwd(x)-.05),0)) for x in rx_],0)
rail([V((-5.0,y,0)) for y in(1.36,0,-1.36)],1)
b.tint=(.05,.045,.04)
for s in(1,-1): b.tube('black',[(x,s*(hwd(x)+.02),DZ-.02) for x in np.linspace(-5.2,.4,12)],.05,6)
# music desk on the left, red bus seats at the back, speakers, as in the 2015 photo
b.tint=GO; 
for x in(-.35,.95):
    for y in(.62,1.1): b.tube('brass',[(x,y,DZ),(x,y,DZ+.98)],.02,6)
b.tint=(.12,.10,.09); b.box('dark',(.3,.86,DZ+1.0),(1.45,.62,.05)); b.tint=(.05,.05,.055); b.box('dark',(.3,.86,DZ+1.06),(.40,.36,.07)); 
for x in(-.12,.72): b.box('dark',(x,.86,DZ+1.055),(.34,.38,.06)); b.tint=(.45,.46,.48); b.lathe('alu',(x,.86,DZ+1.085),(0,0,1),[(0,.14),(.015,.14),(.018,0)],20); b.tint=(.05,.05,.055)
for i in range(3):
    x=-3.5-i*.55; w_=hwd(x)-.18; b.tint=(.40,.025,.03); [(pillow('cloth',(x,s*(w_+.18)/2,DZ+.42),(.44,w_-.18,.15),bev=.06),pillow('cloth',(x-.20,s*(w_+.18)/2,DZ+.78),(.12,w_-.18,.58),bev=.055)) for s in(1,-1)]; b.tint=(.1,.1,.1)
    for y in(-w_*.7,w_*.7): b.box('steel',(x,y,DZ+.18),(.36,.05,.36))
b.tint=(.05,.05,.05)
for s in(1,-1):
    for x,y,rz in((-2.75,1.18,0),(1.5,.80,0)):
        b.box('dark',(x,s*y,DZ+.40),(.48,.46,.78),bev=.03); d=V((0,s,0)); 
        b.tint=(.16,.16,.17); b.lathe('dark',(x,s*(y+.235),DZ+.30),d,[(0,.19),(.012,.19),(.012,.17),(-.03,.06),(.0,.05),(.012,0)],20); b.lathe('dark',(x,s*(y+.235),DZ+.66),d,[(0,.08),(.01,.08),(-.01,0)],14); b.tint=(.05,.05,.05)
b.tint=(1,1,1)
# ---------------------------------------------------------------- wings: four curved blades a side, saw-toothed behind
def blade(P,wd,s,nt):
    n=nt*4; C=cat(P,40); C=C[np.linspace(0,len(C)-1,n+1).astype(int)]; Ls=[];Rs=[];Ms=[]
    for i,c in enumerate(C):
        t=i/n; T_=V(C[min(i+1,n)])-V(C[max(i-1,0)]); T_.normalize(); nrm=V((0,s*.94,.34)); sd=T_.cross(nrm).normalized()*(1 if s>0 else -1); w=wd*(math.sin(pi*min(1,t*.80+.17))**.8)*(1-t**6); 
        sd=sd if sd.x<0 or T_.z<.1 else -sd; tooth=1-.20*(1-(i%4)/3)*(.6+.4*math.sin(i*1.7))
        q=V(c); Rs.append(q); Ms.append(q+sd*w*.5+nrm*.05*math.sin(i*1.9)*w); Ls.append(q+sd*w*tooth+nrm*.04*math.sin(i*2.7))
    g=rr(.85,1.1); b.tint=(g,g*.95,g*.85); b.grid('abwing',[[a,m,l] for a,m,l in zip(Rs,Ms,Ls)],[[(i*.12,0),(i*.12,.2),(i*.12,.4)] for i in range(n+1)]); b.tint=(.8,.62,.4); b.tube('abwing',Rs,[.034*(1-.7*i/n) for i in range(n+1)],6)
for s in(1,-1): blade([(1.50,s*1.24,3.7),(1.46,s*1.32,4.7),(1.40,s*1.40,5.7),(1.20,s*1.46,6.7),(.80,s*1.50,7.55)],.46,s,13)
# ---------------------------------------------------------------- flood lamps on arms, turned back at the cloth
FL=[]
for x,z,L_,dx in((3.35,3.62,1.75,-.25),(-5.3,2.75,1.55,-.35)):
    for s in(1,-1):
        r=side(x,z,s); a=(r[0] if r else V((x,s*1.2,z)))-V((0,s*.05,0)); e=a+V((dx,s*L_,.34)); b.tint=(.30,.30,.32); b.tube('steel',[a,e],.021,6); b.tint=(.6,.5,.4); b.lathe('abtab',a,(0,s,.2),[(0,.09),(.03,.07),(.035,0)],12)
        for o in(-.13,.13):
            p=e+V((o,0,-.10)); d=(V((x+o*2-.2,s*1.5,z-1.0))-p).normalized(); b.tint=(.2,.2,.22); b.tube('steel',[e+V((o,0,0)),p],.012,5); b.lathe('steel',p,d,[(-.13,.03),(-.10,.06),(.03,.085),(.05,.085),(.045,.07)],14); b.tint=(1,1,1); b.lathe('abflood',p,d,[(.03,.072),(.045,.05),(.05,0)],14)
        FL.append((round(e.x,2),round(e.z,2),round(-e.y,2)))
for s in(1,-1):   # lamp poles at the front of the deck
    a=V((1.0,s*1.50,DZ+.1)); e=V((.15,s*1.75,5.25)); b.tint=(.12,.12,.12); b.tube('steel',[a,a.lerp(e,.5),e],.024,6); b.tube('steel',[e+V((.18,0,.05)),e,e+V((-.22,0,-.04))],.016,5)
    for o in(.18,-.22): p=e+V((o,0,-.04)); d=V((.55,-s*.15,-1)).normalized(); b.tint=(.2,.2,.22); b.lathe('steel',p,d,[(-.02,.02),(0,.05),(.12,.085),(.14,.085),(.13,.07)],14); b.tint=(1,1,1); b.lathe('abflood',p,d,[(.12,.072),(.135,.05),(.14,0)],14)
    FL.append((round(e.x,2),round(e.z,2),round(-e.y,2)))
print('FLOODS',FL)
b.tint=(1,1,1); b.make('body')
# ---------------------------------------------------------------- wheels
for n,x,s in(('FL',4.4,1),('FR',4.4,-1)): wheel(n,x,s*1.02,.50,.27,rim=(.55,.5,.45))
for n,s in(('RL',1),('RR',-1)): wheel(n,-2.4,s*.96,.50,.55,rim=(.55,.5,.45))
t={}
for o in sc.objects:
    if o.type=='MESH': o.data.calc_loop_triangles(); k=o.data.materials[0].name; t[k]=t.get(k,0)+len(o.data.loop_triangles)
print('TRIS',sum(t.values()),t); bpy.ops.wm.save_as_mainfile(filepath='out/abraxas_raw.blend')
