from artlib import *
from skimage import measure
# faces +x with the head turned to the visitor. Built as rounded lumps melted together, then cut to a mesh
b=A();h=.035 if not FAR else .10;X,Y,Z=np.mgrid[-2.1:1.9:h,-1.75:1.35:h,-.12:3.95:h].astype(np.float32)
def el(c,r,rot=(0,0,0)):
    M=Matrix.Rotation(rot[2],3,'Z')@Matrix.Rotation(rot[1],3,'Y')@Matrix.Rotation(rot[0],3,'X');I=np.array(M.transposed());d=np.stack([X-c[0],Y-c[1],Z-c[2]],0).reshape(3,-1);q=(I@d).reshape(3,*X.shape);k=np.sqrt(sum((q[i]/r[i])**2 for i in range(3)));k2=np.sqrt(sum((q[i]/r[i]**2)**2 for i in range(3)))+1e-6;return k*(k-1)/k2
def cap(a,c,r0,r1):
    a,c=np.array(a,float),np.array(c,float);d=c-a;t=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1]+(Z-a[2])*d[2])/(d@d),0,1);return np.sqrt((X-a[0]-d[0]*t)**2+(Y-a[1]-d[1]*t)**2+(Z-a[2]-d[2]*t)**2)-(r0+(r1-r0)*t)
def U(a,c,k):q=np.clip(.5+.5*(c-a)/k,0,1);return c*(1-q)+a*q-k*q*(1-q)
def Sb(a,c,k):q=np.clip(.5-.5*(a+c)/k,0,1);return a*(1-q)-c*q+k*q*(1-q)
F=el((-.72,.05,.78),(.86,.82,.80));F=U(F,cap((-.55,.05,1.0),(.62,.05,2.05),.74,.66),.25);F=U(F,cap((.62,.05,2.05),(1.02,.0,2.95),.60,.42),.25)  # rump, back, neck
F=U(F,el((.78,.02,1.75),(.50,.56,.62)),.2)
for s in(-1,1):
    F=U(F,cap((.86,s*.27,1.65),(1.00,s*.28,.30),.33,.23),.14);F=U(F,el((1.18,s*.30,.13),(.36,.23,.17)),.10)
    if s>0:F=U(F,cap((-.55,.55,.75),(.35,.62,.35),.42,.28),.2);F=U(F,el((.55,.62,.15),(.36,.22,.17)),.1)
F=U(F,cap((-.70,-.55,.70),(-.25,-.62,.42),.45,.30),.2);F=U(F,el((.02,-.72,.14),(.34,.22,.17)),.1)  # near hind leg
a=-1.02;hd=lambda f,s,u:(1.02+math.cos(a)*f-math.sin(a)*s,-.02+math.sin(a)*f+math.cos(a)*s,3.10+u)  # head: forward, side, up
F=U(F,el(hd(.02,0,.02),(.47,.44,.43),(0,0,a)),.12);F=U(F,el(hd(.42,0,-.10),(.36,.215,.185),(0,.12,a)),.10);F=U(F,el(hd(.20,0,-.18),(.30,.30,.17),(0,.1,a)),.10)
for s in(-1,1):
    e=el(hd(-.02,s*.34,.40),(.085,.165,.165),(0,0,a));e=Sb(e,el(hd(.10,s*.34,.40),(.085,.10,.10),(0,0,a)),.03);F=U(F,e,.05);F=U(F,el(hd(.30,s*.19,.13),(.12,.12,.06),(0,0,a)),.06);F=Sb(F,el(hd(.44,s*.175,.055),(.05,.05,.045),(0,0,a)),.03)
F=Sb(F,el(hd(.72,0,-.215),(.19,.14,.012),(0,.15,a)),.02)
def cub(hx,hy,hz,ang,k,B):  # small head with the body B
    G=B;c,s_=math.cos(ang),math.sin(ang);p=lambda f,s,u:(hx+c*f*k-s_*s*k,hy+s_*f*k+c*s*k,hz+u*k)
    G=U(G,el(p(0,0,0),(.27*k,.26*k,.25*k),(0,0,ang)),.08);G=U(G,el(p(.24,0,-.06),(.17*k,.125*k,.115*k),(0,.1,ang)),.06)
    for s in(-1,1):e=el(p(-.03,s*.20,.22),(.05*k,.10*k,.10*k),(0,0,ang));G=U(G,e,.03);G=Sb(G,el(p(.235,s*.105,.045),(.03*k,.03*k,.028*k),(0,0,ang)),.02)
    return G,p
B1=U(cap((-.18,-.62,.70),(.02,-.80,1.45),.30,.24),cap((.02,-.95,1.28),(.42,-.98,1.18),.12,.10),.08);C1,p1=cub(.02,-.92,1.72,-1.35,1.0,B1)
B2=U(cap((.10,-.95,.72),(.72,-.86,.42),.27,.33),cap((.75,-.98,.40),(1.05,-1.02,.12),.18,.12),.1);B2=U(B2,cap((.05,-1.02,.55),(-.02,-1.18,.15),.15,.11),.08);C2,p2=cub(.0,-1.12,1.0,-1.15,.95,B2)
F=U(F,U(C1,C2,.03),.035)
F+=.012*np.sin(X*7+Z*3)*np.sin(Y*6-Z*4)+.006*np.sin(X*17+Y*9)*np.sin(Z*15)  # hand-laid unevenness
v,f,n,_=measure.marching_cubes(F,0,spacing=(h,)*3);v+=np.array((-2.1,-1.75,-.12));me=bpy.data.meshes.new('t');me.from_pydata([tuple(p) for p in v],[],[tuple(int(i) for i in t[::-1]) for t in f]);ob=bpy.data.objects.new('t',me);sc.collection.objects.link(ob);bpy.context.view_layer.objects.active=ob;md=ob.modifiers.new('d','DECIMATE');md.ratio=min(1,(27000 if not FAR else 2600)/len(f));dg=bpy.context.evaluated_depsgraph_get();m2=bpy.data.meshes.new_from_object(ob.evaluated_get(dg));bpy.data.objects.remove(ob)
vs=np.array([p.co[:] for p in m2.vertices]);nr=np.array([p.normal[:] for p in m2.vertices]);fs=np.array([p.vertices[:] for p in m2.polygons if len(p.vertices)==3]);ce=vs.mean(0)
nn=np.cross(vs[fs[:,1]]-vs[fs[:,0]],vs[fs[:,2]]-vs[fs[:,0]]);vol=(vs[fs[:,0]]*nn).sum()
if vol<0:fs=fs[:,::-1];nn=-nn
def ink(p):  # colour: brown pennies, brighter copper on noses
    c=np.array((.165,.072,.042));w=0
    for q,r in((V(hd(.60,0,-.08)),.30),(V(p1(.30,0,-.05)),.14),(V(p2(.30,0,-.05)),.14)):w=max(w,math.exp(-((V(p)-q).length/r)**2*1.6))
    z=.5+.5*math.sin(p[0]*3.1+p[2]*2.3)*math.sin(p[1]*2.7+p[2]*1.9);c=c*(.80+.40*z);return tuple(c*(1-w)+np.array((.36,.17,.10))*w)
T_=[ink(p) for p in vs]
for ax in range(3):  # flat projection from the side each bit faces most; the pennies always hang downwards
    sel=np.abs(nn).argmax(1)==ax;ff=fs[sel]
    if not len(ff):continue
    ids,inv=np.unique(ff,return_inverse=True);inv=inv.reshape(-1,3);P=vs[ids];K=2.0;uv=(np.stack([P[:,1],P[:,2]],1) if ax==0 else np.stack([P[:,0],P[:,2]],1) if ax==1 else np.stack([P[:,0],P[:,1]],1))*K;st=len(b.t.get('pen',[]));b.add('pen',[V(p) for p in P],[tuple(int(i) for i in t) for t in inv],[tuple(u) for u in uv],True);b.t['pen'][st:]=[T_[i] for i in ids]
def ball(m,c,r,t,d=(0,-1,0),n=10):b.tint=t;b.lathe(m,V(c),d,[(-r,0),(-r*.7,r*.7),(0,r),(r*.7,r*.7),(r,0)],n)
fw=V((math.cos(a),math.sin(a),0))
for s in(-1,1):
    ball('gls',hd(.405,s*.175,.055),.044,(.36,.20,.05),fw,12);ball('gls',V(hd(.405,s*.175,.055))+fw*.030,.022,(.01,.01,.01),fw,8)
    for p,an in((p1,-1.35),(p2,-1.15)):ball('gls',p(.225,s*.105,.045),.024,(.012,.010,.01),(math.cos(an),math.sin(an),0),8)
b.X=frame(hd(.735,0,-.035),(-math.sin(a),math.cos(a),0),(0,0,1))@Matrix.Diagonal((.115,.075,.078,1));b.tint=(.02,.019,.018);b.lathe('gls',(0,0,0),(0,0,1),[(-math.cos(t),math.sin(t)*(1 if math.cos(t)<0 else .8)) for t in np.linspace(0,pi,8)],14);b.X=None
for p,an in((p1,-1.35),(p2,-1.15)):ball('gls',p(.405,0,-.02),.042,(.02,.019,.018),(math.cos(an),math.sin(an),0),8)
done(b,'ursa-mater')
