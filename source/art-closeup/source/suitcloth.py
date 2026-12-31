# The fire suits as real garments: tubes of cloth that are a bit too large, dropped on a dummy with Blender's cloth simulation. python suitcloth.py <0|1> -> out/suit<k>.npz
import bpy,sys,math,numpy as np,time
from mathutils import Vector as V
k0=int(sys.argv[1]);only=sys.argv[2] if len(sys.argv)>2 else ''
A=lambda *p:np.array(p,float)
POSE=[dict(ft=((-.30,-.05,.08),(.24,.10,.15)),kn=((-.24,.10,.52),(.24,.22,.58)),ha=((-.36,.42,1.30),(.42,.30,1.38)),el=((-.44,.05,1.14),(.46,.02,1.14)),head=(.03,.05,1.79)),
 dict(ft=((-.16,.0,.08),(.34,-.02,.08)),kn=((-.17,.12,.53),(.29,.08,.52)),ha=((-.12,.40,1.52),(.50,.12,.90)),el=((-.40,.12,1.30),(.46,-.04,1.12)),hip=(.05,0,.97),head=(-.03,.06,1.79))][k0]
Q=dict(hip=(0,0,.98),chest=(0,.02,1.42));Q.update(POSE);hp,ch,hd=(A(*Q[k]) for k in('hip','chest','head'))
sc=bpy.context.scene
for o in list(bpy.data.objects):bpy.data.objects.remove(o)
sc.gravity=(0,0,-9.8);N=int(sys.argv[3]) if len(sys.argv)>3 else 44
def loft(C,X,Y,m,close=0):  # C centres, X and Y half axes per row as vectors
    v=[];f=[];n=len(C)
    for i in range(n):
        for j in range(m):a=2*math.pi*j/m;x,y=math.sin(a),math.cos(a);v.append(tuple(C[i]+X[i]*x+Y[i](x,y)*y if callable(Y[i]) else C[i]+X[i]*x+Y[i]*y))
    f=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]
    return v,f
def path(P,n):  # a smooth curve through the points, evenly spaced
    P=[A(*p) for p in P];o=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for t in np.linspace(0,1,30,endpoint=False):o.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    o=np.array(o+[P[-1]]);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))];s=np.linspace(0,d[-1],n);return np.stack([np.interp(s,d,o[:,k]) for k in range(3)],1),d[-1]
def tube(P,R,h=.0115,ref=(0,-1,0)):
    c,L=path(P,10);n=round(L/h);c,L=path(P,n);t=np.gradient(c,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];r=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(R)),R);m=round(2*math.pi*max(R)/h);u=A(*ref);X=[];Y=[]
    for i in range(n):u=u-t[i]*(u@t[i]);u/=np.linalg.norm(u);w=np.cross(t[i],u);X.append(w*r[i]);Y.append(u*r[i])
    v,f=loft(c,X,Y,m);return v,f,n,m
def mesh(n,v,f):me=bpy.data.meshes.new(n);me.from_pydata([tuple(p) for p in v],[],f);me.update();o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);return o
def collide(o,th=.006,fr=12):o.modifiers.new('c','COLLISION');c=o.collision;c.thickness_outer=th;c.thickness_inner=.02;c.cloth_friction=fr;c.use_culling=True;return o
def cap(a,c,r0,r1,n=20,k=8):  # a limb of the dummy
    a,c=A(*a),A(*c);d=c-a;L=np.linalg.norm(d);d/=L;u=np.cross(d,(0,1,.3));u/=np.linalg.norm(u);w=np.cross(d,u);C=[];R=[]
    for q in np.linspace(-math.pi/2+.02,0,k):C.append(a+d*r0*math.sin(q));R.append(r0*math.cos(q))
    for q in np.linspace(0,math.pi/2-.02,k):C.append(c+d*r1*math.sin(q));R.append(r1*math.cos(q))
    v,f=loft(C,[u*r for r in R],[w*r for r in R],n);m=len(C);f=[tuple(q[::-1]) for q in f];f+=[tuple(range(n)),tuple((m-1)*n+j for j in range(n))[::-1]];o=mesh('b',v,f);bm(o);return collide(o)
def bm(o):
    import bmesh
    b=bmesh.new();b.from_mesh(o.data);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free()
def cloth(o,pin,shrink,bend,self_=True,mass=.35):
    g=o.vertex_groups.new(name='pin')
    for i,w in pin:g.add([int(i)],w,'REPLACE')
    m=o.modifiers.new('cl','CLOTH');s=m.settings;s.quality=7;s.mass=mass;s.tension_stiffness=s.compression_stiffness=30;s.shear_stiffness=12;s.bending_model='ANGULAR';s.bending_stiffness=bend;s.tension_damping=s.compression_damping=12;s.shear_damping=8;s.bending_damping=1.5;s.air_damping=3;s.vertex_group_mass='pin';s.shrink_min=-shrink;s.pin_stiffness=5
    c=m.collision_settings;c.collision_quality=3;c.distance_min=.006;c.use_self_collision=self_;c.self_distance_min=.005;c.self_friction=4;m.point_cache.frame_start=1;m.point_cache.frame_end=N;return o
OUT={}
def run(L):
    t=time.time();sc.frame_start=1;sc.frame_end=N
    for i in range(1,N+1):sc.frame_set(i)
    dg=bpy.context.evaluated_depsgraph_get()
    for o,n,m in L:
        me=o.evaluated_get(dg).to_mesh();p=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',p);p=p.reshape(-1,3);OUT[o.name]=p.reshape(n,m,3);print(o.name,n,m,'size',p.min(0).round(2),p.max(0).round(2),'%.0fs'%(time.time()-t))
        o.modifiers.remove(o.modifiers['cl']);o.data.vertices.foreach_set('co',p.ravel());o.data.update()
# the dummy
pk=ch+(-.02,-.150,-.03)
cap(ch+(-.10,0,.04),ch+(.10,0,.04),.115,.115);cap(ch,hp,.15,.165);cap(pk+(0,0,.08),pk+(0,0,-.13),.095,.095);cap(ch,hd,.08,.08)
for i,s in((0,-1),(1,1)):
    sh,el,ha,kn,ft=ch+(s*.19,0,.07),A(*Q['el'][i]),A(*Q['ha'][i]),A(*Q['kn'][i]),A(*Q['ft'][i]);cap(sh,el,.080,.072);cap(el,ha,.072,.055);cap(hp+(s*.09,0,-.04),kn,.115,.085);cap(kn,ft+(0,-.02,.05),.085,.070);cap(ft+(0,-.05,0),ft+(s*.02,.13,-.01),.072,.062)
g=mesh('fl',[(-2,-2,.035),(2,-2,.035),(2,2,.035),(-2,2,.035)],[(0,1,2,3)]);collide(g)
L=[]
def add(name,v,f,n,m,pin,sh,be,**k):o=mesh(name,v,f);cloth(o,pin,sh,be,**k);L.append((o,n,m));return o
for i,s in((0,-1),(1,1)):
    sh,el,ha,kn,ft=ch+(s*.17,0,.065),A(*Q['el'][i]),A(*Q['ha'][i]),A(*Q['kn'][i]),A(*Q['ft'][i]);dv=(ha-el)/np.linalg.norm(ha-el)
    v,f,n,m=tube([sh,sh+(el-sh)*.5,el,ha-dv*.06],[.128,.122,.118,.116,.112]);add('arm%d'%i,v,f,n,m,[(j,1) for j in range(m*4)]+[(j,.8) for j in range(m*(n-2),m*n)],.075,6)
    v,f,n,m=tube([hp+(s*.085,0,.0),hp+(s*.095,0,-.12),kn+(0,-.01,0),ft+(0,-.02,.045)],[.150,.150,.138,.134,.138]);add('leg%d'%i,v,f,n,m,[(j,1) for j in range(m*6)]+[(j,.9) for j in range(m*(n-3),m*n)],.07,7)
# the coat
h=.0125;Z=[(.175,.095,.085,1),(.13,.15,.105,1.1),(.085,.215,.135,1.25),(.03,.245,.165,1.45),(-.06,.250,.18,1.52),(-.18,.258,.19,1.42),(-.30,.272,.205,1.18),(-.44,.285,.225,1.05),(-.73,.305,.25,1)]
Zz=np.array(Z);n=round(1.05/h);zz=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(Z)),np.arange(len(Z)));I=lambda k:np.interp(zz,np.arange(len(Z)),Zz[:,k]);dz,rx,ry,bk=(I(k) for k in range(4));m=round(1.70/h)
C=[ch*(1-q)+hp*q for q in np.clip(-dz/(ch[2]-hp[2]),0,1.0)];C=[np.r_[c[:2],ch[2]+d] for c,d in zip(C,dz)]
v,f=loft(C,[A(r,0,0) for r in rx],[(lambda x,y,r=r,b=b:A(0,r*(1+(b-1)*max(0,-y)**1.5*1.0) if y<0 else r,0)) for r,b in zip(ry,bk)],m);f=[q[::-1] for q in f]
add('coat',v,f,n,m,[(j,1) for j in range(m*7)],.05,9)
if only:
    for o,_,_ in L:
        if not o.name.startswith(only):bpy.data.objects.remove(o)
    L=[l for l in [(bpy.data.objects.get(only+str(i)) or bpy.data.objects.get(only),0,0) for i in(0,)]]
    raise SystemExit
if len(sys.argv)>4:OUT=dict(np.load(f'out/suit{k0}_a.npz'))
print('verts',sum(n*m for _,n,m in L))
# arms and legs first, then the coat over them, the hood last
S=[l for l in L if l[0].name!='coat'];co=[l for l in L if l[0].name=='coat']
hide=lambda o,q:[setattr(x,'show_viewport',not q) or setattr(x,'show_render',not q) for x in o.modifiers]
hide(co[0][0],True);run(S);hide(co[0][0],False)
for o,_,_ in S:
    if o.name.startswith('leg'):collide(o,.004,8)
sc.frame_set(1);run(co)
np.savez(f'out/suit{k0}_a.npz',**OUT)
for o in list(bpy.data.objects):bpy.data.objects.remove(o)
# the cape falls on a smooth stand-in for the jacket's shoulders
cap(ch+(-.17,.0,.055),ch+(.17,.0,.055),.150,.150);cap(ch+(-.10,-.02,.03),ch+(.10,-.02,.03),.165,.165);cap(pk+(0,.01,.09),pk+(0,.01,-.13),.125,.115);cap(ch+(0,.02,-.05),hp,.215,.24)
for i,s in((0,-1),(1,1)):cap(ch+(s*.17,0,.065),A(*Q['el'][i]),.143,.132);cap(A(*Q['el'][i]),A(*Q['ha'][i]),.13,.12)
L=[];ZZ=[(.243,.002,.002),(.239,.055,.052),(.224,.108,.102),(.192,.150,.142),(.135,.177,.167),(.05,.186,.175),(-.04,.188,.177),(-.095,.196,.186),(-.125,.23,.225),(-.138,.29,.27),(-.155,.36,.315),(-.20,.405,.345),(-.28,.425,.36)]
Zz=np.array(ZZ);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Zz[:,:2],axis=0),axis=1))];n=round(d[-1]/h);q=np.linspace(0,d[-1],n);z,rx,ry=(np.interp(q,d,Zz[:,k]) for k in range(3));m=round(2.3/h)
v,f=loft([hd+(0,-.01-.03*max(0,-a-.1)/.3,a) for a in z],[A(r,0,0) for r in rx],[A(0,r,0) for r in ry],m);f=[q[::-1] for q in f];np_=int(np.argmax(z<-.085))
add('hood',v,f,n,m,[(j,1) for j in range(m*np_)]+[(j,.5) for j in range(m*np_,m*(np_+3))],.05,7);sc.frame_set(1);run(L);np.savez(f'out/suit{k0}.npz',**OUT)
