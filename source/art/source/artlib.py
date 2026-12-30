# shared helpers for the playa art pieces. Blender z is up, one unit is a metre, front faces -y (towards the visitor)
from lib2 import *
import sys,os
FAR=os.environ.get('FAR','')  # 'far' builds the light version that stands in the distance
def mm(n,col,rough=.5,metal=0,**k): M[n]=mat(n,col,rough,metal,**k)
mm('eye',(1,.6,.05),.4,emit=(1,.6,.05));mm('tth',(.6,.57,.5),.35,.8);mm('cop',(1,1,1),.35,1);mm('rub',(.05,.048,.045),.9);mm('chr',(.8,.8,.8),.12,1);mm('gls',(.02,.025,.03),.08);mm('port',(1,.8,.5),.3,emit=(1,.6,.2))
mm('sgl',(1,.8,.5),.3,emit=(1,.8,.5));mm('pnt',(1,1,1),.32);mm('stl',(.42,.42,.42),.4,1);mm('blk',(.03,.03,.03),.6,.3);mm('plain',(1,1,1),.8);mm('stain',(1,1,1),.25);mm('leaf',(1,1,1),.6);mm('bark',(1,1,1),.85);mm('birds',(1,1,1),.6);mm('mir',(.9,.9,.9),.02,1);mm('pen',(1,1,1),.42,.75);mm('sid',(1,1,1),.86);mm('neo',(1,.03,.01),.4,emit=(1,.03,.01));mm('pan',(1,1,1),.6);mm('glow',(1,1,1),.5);mm('cut',(1,1,1),.4,.6);mm('sign',(1,1,1),.5,tex='sgflip.png');mm('amb',(1,.55,.15),.4,emit=(1,.4,.08));mm('plk',(1,1,1),.85,tex='wood_c.jpg',nor='wood_n.jpg')
mm('dic',(.6,.9,.5),.2);mm('led',(1,1,1),.4,emit=None);mm('skn',(1,1,1),.8);mm('sut',(1,1,1),.34,.9);mm('scr',(1,1,1),.8);mm('gap',(.02,.015,.01),.9)
def mul(c,k):return tuple(x*k for x in c)
def wid(p,k):return V((p.x*k,p.y*k,p.z))
class A(B2):
    def rivet(s,*a,**k):
        if not FAR:super().rivet(*a,**k)
    def lathe(s,m,o,ax,prof,n=24,ref=None):super().lathe(m,o,ax,prof,max(8,n//3) if FAR and n<40 else 20 if FAR else n,ref)
    def torus(s,*a,**k):
        if not FAR:super().torus(*a,**k)
    def tube(s,m,pts,r,n=10,closed=False,cap=True,uvs=1):
        if FAR:
            q=max(r) if hasattr(r,'__len__') else r
            if q<.03:return
            n=min(n,3 if q<.2 else 6);pts=list(pts)
            if len(pts)>6 and not closed:
                k=list(range(0,len(pts)-1,3))+[len(pts)-1];r=[r[i] for i in k] if hasattr(r,'__len__') else r;pts=[pts[i] for i in k]
            cap=False
        super().tube(m,pts,r,n,closed,cap,uvs)
    def bx(s,m,c,sz,R=None,tint=None):  # plain box, 12 triangles
        if tint is not None:s.tint=tint
        x,y,z=[a/2 for a in sz];c=V(c);R=R or Matrix.Identity(3);vs=[];fs=[];uv=[]
        L=max(range(3),key=lambda i:sz[i]);ou,ov=random.random()*3,random.random()*3
        for a in range(3):
            o=[k for k in range(3) if k!=a]
            if L in o and o[0]!=L:o=o[::-1]
            for sg in(-1,1):
                q=[];b=len(vs)
                for p,r in((-1,-1),(1,-1),(1,1),(-1,1)):
                    v=[0,0,0];v[a]=sg*sz[a]/2;v[o[0]]=p*sz[o[0]]/2;v[o[1]]=r*sz[o[1]]/2;q.append(V(v));uv.append((v[o[0]]*.8+ou,v[o[1]]*.8+ov))
                n=(q[1]-q[0]).cross(q[2]-q[0]);f=[b,b+1,b+2,b+3];f=f if n[a]*sg>0 else f[::-1];vs+=[c+R@v for v in q];fs.append(tuple(f))
        s.add(m,vs,fs,uv,False)
    def bar(s,m,a,b,w,h=None,tint=None,up=(0,0,1)):  # box from point to point
        a,b=V(a),V(b);d=b-a;l=d.length
        if l<1e-4:return
        x=d/l;u=V(up)
        if abs(x.dot(u))>.98:u=V((1,0,0))
        y=u.cross(x).normalized();z=x.cross(y);R=Matrix((x,y,z)).transposed();s.bx(m,(a+b)/2,(l,w,h or w),R,tint)
    def rod(s,m,a,b,r,n=6,tint=None,cap=False):
        if tint is not None:s.tint=tint
        s.tube(m,[a,b],r,n,cap=cap)
def frame(o,x,z):  # 4x4 with local x along x, local z near z
    x=V(x).normalized();z=V(z);z=(z-x*z.dot(x)).normalized();y=z.cross(x);m=Matrix((x,y,z)).transposed().to_4x4();m.translation=V(o);return m
def done(b,name):
    e=empty(name);b.make(name,parent=e);t=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in sc.objects if o.type=='MESH');v=sum(len(o.data.vertices) for o in sc.objects if o.type=='MESH')
    print('TRIS',name,t,'verts',v,{o.name:len(o.data.polygons) for o in sc.objects if o.type=='MESH'});bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/{name}{FAR}_raw.blend'))
import os
