# the shape of Embrace, as in the game's model (distance to the skin, metres; x towards the smaller figure, z up)
import numpy as np,math
from mathutils import Vector as V,Matrix
pi=math.pi
h=.2;O=(-13.2,-10.4,-.6);X,Y,Z=np.mgrid[O[0]:13.4:h,O[1]:10.6:h,O[2]:23:h].astype(np.float32)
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
