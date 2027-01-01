import bpy, math, numpy as np, sys, random
from mathutils import Vector as V, Matrix, Quaternion
random.seed(3); pi=math.pi
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
# ---------- materials
def img(n,data=False):
    i=bpy.data.images.load(f'//tex/{n}' if False else f'/root/work/source3/tex/{n}' if False else __import__('os').path.abspath('tex/'+n)); 
    if data:i.colorspace_settings.name='Non-Color'
    return i
def mat(name,col=(.8,.8,.8),rough=.5,metal=0,tex=None,nor=None,orm=None,emit=None,alpha=False,ns=1):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if tex:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(tex); L(t.outputs[0],b.inputs['Base Color'])
        if alpha:
            r=nt.nodes.new('ShaderNodeMath'); r.operation='GREATER_THAN'; r.inputs[1].default_value=.5; L(t.outputs[1],r.inputs[0]); L(r.outputs[0],b.inputs['Alpha'])
    if orm:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(orm,1); s=nt.nodes.new('ShaderNodeSeparateColor'); L(t.outputs[0],s.inputs[0]); L(s.outputs[1],b.inputs['Roughness']); L(s.outputs[2],b.inputs['Metallic'])
    if nor:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(nor,1); n=nt.nodes.new('ShaderNodeNormalMap'); n.inputs[0].default_value=ns; L(t.outputs[0],n.inputs[1]); L(n.outputs[0],b.inputs['Normal'])
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=1
    return m
M={
 'copper':mat('copper',tex='copper_c.jpg',orm='copper_orm.jpg',nor='copper_n.jpg'),
 'perf':mat('perf',tex='perf_c.png',orm='copper_orm.jpg',alpha=True),
 'scale':mat('scale',tex='scale_c.jpg',orm='scale_orm.jpg',nor='scale_n.jpg'),
 'black':mat('black',(.018,.016,.015),.42,.75),
 'brass':mat('brass',(.78,.52,.2),.26,1),
 'pipe':mat('pipe',(.72,.33,.18),.3,1),
 'chrome':mat('chrome',(.75,.75,.74),.12,1),
 'rubber':mat('rubber',(.03,.028,.026),.88,0),
 'leather':mat('leather',(.16,.022,.016),.46,0,nor='leather_n.jpg'),
 'strap':mat('strap',(.09,.04,.02),.6,0),
 'floor':mat('floor',(.10,.055,.03),.7,0),
 'glass':mat('glass',(.9,.85,.7),.08,0),
 'knob':mat('knob',(.9,.9,.9),.2,0,emit=(1,1,1)),
 'lamp':mat('lamp',(1,.8,.5),.3,0,emit=(1,.6,.25)),
 'tail':mat('tail',(.4,.01,.01),.3,0,emit=(1,.05,.02)),
}
# ---------- mesh builder
class B:
    def __init__(s): s.p={}
    def add(s,m,verts,faces,uv=None,smooth=True):
        q=s.p.setdefault(m,[[],[],[],[]]); o=len(q[0]); q[0]+= [tuple(v) for v in verts]
        if uv is None: uv=[(v[0]*.8+v[1]*.8,v[2]*.8) for v in verts]
        q[2]+=[tuple(u) for u in uv]
        for f in faces: q[1].append(tuple(i+o for i in f)); q[3].append(smooth)
    def grid(s,m,P,uv=None,close_u=False,close_v=False,flip=False,smooth=True,mask=None):
        nu,nv=len(P),len(P[0]); vs=[v for r in P for v in r]; fs=[]
        for i in range(nu-(0 if close_u else 1)):
            for j in range(nv-(0 if close_v else 1)):
                if mask and not mask(i,j): continue
                a,b,c,d=i*nv+j,((i+1)%nu)*nv+j,((i+1)%nu)*nv+(j+1)%nv,i*nv+(j+1)%nv
                fs.append((a,d,c,b) if flip else (a,b,c,d))
        s.add(m,vs,fs,[u for r in uv for u in r] if uv else None,smooth)
    def tube(s,m,pts,r,n=10,closed=False,cap=True,uvs=1):
        pts=[V(p) for p in pts]; k=len(pts); rs=r if hasattr(r,'__len__') else [r]*k; up=None; P=[];UV=[];l=0
        for i,p in enumerate(pts):
            t=(pts[(i+1)%k]-pts[i-1]) if closed else (pts[min(i+1,k-1)]-pts[max(i-1,0)]); t.normalize()
            if up is None: up=t.orthogonal().normalized()
            up=(up-t*up.dot(t)).normalized(); sd=t.cross(up)
            if i:l+=(p-pts[i-1]).length
            P.append([p+(up*math.cos(2*pi*j/n)+sd*math.sin(2*pi*j/n))*rs[i] for j in range(n)]); UV.append([(l*uvs,j/n*.2) for j in range(n)])
        s.grid(m,P,UV,close_u=closed,close_v=True,flip=True)  # faces outwards, or the baked shading turns black
        if cap and not closed: s.add(m,P[0],[tuple(reversed(range(n)))],smooth=False); s.add(m,P[-1],[tuple(range(n))],smooth=False)
    def lathe(s,m,o,ax,prof,n=24,ref=None):
        ax=V(ax).normalized(); u=ax.orthogonal().normalized() if ref is None else V(ref); w=ax.cross(u)
        s.grid(m,[[V(o)+ax*h+(u*math.cos(2*pi*j/n)+w*math.sin(2*pi*j/n))*r for h,r in prof] for j in range(n)],[[(j/n,h) for h,r in prof] for j in range(n)],close_u=True)
    def box(s,m,c,sz,rot=None,bev=.012):
        x,y,z=[a/2 for a in sz]; b=min(bev,x*.9,y*.9,z*.9); R=rot or Matrix.Identity(3); c=V(c)
        vs=[];ix={}
        for sx in(-1,1):
            for sy in(-1,1):
                for sz_ in(-1,1):
                    for a,v in enumerate([(x,y-b,z-b),(x-b,y,z-b),(x-b,y-b,z)]):
                        ix[(sx,sy,sz_,a)]=len(vs); vs.append(c+R@V((sx*v[0],sy*v[1],sz_*v[2])))
        fs=[]
        for a in range(3):
            o=[k for k in range(3) if k!=a]
            for sg in(-1,1):
                q=[]
                for p,r in((-1,-1),(1,-1),(1,1),(-1,1)):
                    k=[0,0,0];k[a]=sg;k[o[0]]=p;k[o[1]]=r;q.append(ix[(*k,a)])
                fs.append(tuple(q))
        for a in range(3):
            o=[k for k in range(3) if k!=a]
            for p in(-1,1):
                for r in(-1,1):
                    def K(e,ax): k=[0,0,0];k[a]=e;k[o[0]]=p;k[o[1]]=r;return ix[(*k,ax)]
                    fs.append((K(-1,o[0]),K(1,o[0]),K(1,o[1]),K(-1,o[1])))
        for k in[(i,j,l) for i in(-1,1) for j in(-1,1) for l in(-1,1)]: fs.append(tuple(ix[(*k,a)] for a in range(3)))
        # orient outward
        F=[]
        for f in fs:
            p=[V(vs[i]) for i in f]; n=(p[1]-p[0]).cross(p[2]-p[0]); F.append(f if n.dot(sum(p,V())/len(p)-c)>0 else f[::-1])
        s.add(m,vs,F,smooth=False)
    def rivet(s,m,p,n,r=.011):
        n=V(n).normalized(); u=n.orthogonal().normalized(); w=n.cross(u); p=V(p)
        vs=[p+n*r*.75]; 
        for rr,h in((.66,.55),(1,0)): vs+=[p+n*r*h+(u*math.cos(j*pi/3)+w*math.sin(j*pi/3))*r*rr for j in range(6)]
        s.add(m,vs,[(0,1+j,1+(j+1)%6) for j in range(6)]+[(1+j,7+j,7+(j+1)%6,1+(j+1)%6) for j in range(6)])
    def torus(s,m,c,ax,R,r,n=28,k=8):
        ax=V(ax).normalized();u=ax.orthogonal().normalized();w=ax.cross(u)
        s.tube(m,[V(c)+(u*math.cos(2*pi*i/n)+w*math.sin(2*pi*i/n))*R for i in range(n)],r,k,closed=True)
    def make(s,name,parent=None,origin=(0,0,0)):
        obs=[]
        for m,(v,f,uv,sm) in s.p.items():
            me=bpy.data.meshes.new(name+'_'+m); o=V(origin); me.from_pydata([V(x)-o for x in v],[],f); me.materials.append(M[m])
            l=me.uv_layers.new(name='UVMap'); vi=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',vi); l.data.foreach_set('uv',np.array(uv)[vi].ravel())
            me.polygons.foreach_set('use_smooth',sm); me.update()
            ob=bpy.data.objects.new(name+'_'+m,me); sc.collection.objects.link(ob)
            ob.parent=parent; 
            if parent is None: ob.location=o
            obs.append(ob)
        return obs
def cat(pts,n):  # catmull through tuples of any dim
    p=np.array(pts,float); p=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); out=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False):
            a,b,c,d=p[i-1:i+3]; out.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    out.append(p[-2]); return np.array(out)
def sm(a,b,x): t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
