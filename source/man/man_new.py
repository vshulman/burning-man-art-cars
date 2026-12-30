# The optional replacements for the Man. python man_new.py <keeper|wanderer|dancer> -> out/man-<id>.glb
# Own designs. Plank-built timber giants; no textures inside, the page lends them the playa's wood.
# Vertex colour: rgb = plank tint x baked shade, a = baked light from the lamps inside (sRGB-free, 0..1)
import bpy,math,random,sys,os,numpy as np
from mathutils import Vector as V, Matrix
W=sys.argv[1]; random.seed(11); pi=math.pi; TAU=2*pi
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
Q={}  # material -> verts, faces, uvs, tints, smooth
def add(m,vs,fs,uv,tint=(1,1,1),sm=True):
    q=Q.setdefault(m,[[],[],[],[],[]]); o=len(q[0]); q[0]+=[tuple(v) for v in vs]; q[1]+=[tuple(i+o for i in f) for f in fs]; q[2]+=uv; q[3]+=[tint]*len(vs); q[4]+=[sm]*len(fs)
def tone(base=(1,1,1),v=.16):
    k=1+random.uniform(-v,v); w=random.uniform(-.05,.05); return tuple(max(0,min(1,c*k*(1+w*(1-i)))) for i,c in enumerate(base))
def plank(C,N,w,t,tint=None,m='wood',caps=True):
    """a board bent along C, its broad face turned to N"""
    C=[V(c) for c in C]; k=len(C); w=w if hasattr(w,'__len__') else [w]*k; tint=tint or tone(); ou,ov=random.random(),random.random(); l=0; S=[]
    for i,c in enumerate(C):
        T=(C[min(i+1,k-1)]-C[max(i-1,0)]).normalized(); n=V(N[i]); n=(n-T*n.dot(T)).normalized(); s=T.cross(n)
        if i:l+=(c-C[i-1]).length
        S.append((c,n,s,l,w[i]))
    for ax,(a,b) in enumerate((((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1)),((-1,-1),(1,-1)))): # corners as (normal side, width side)
        vs=[];uv=[];acr=lambda q:q[1]*.5
        for c,n,s,l,ww in S:
            for q in(a,b): vs.append(c+n*q[0]*t/2+s*q[1]*ww/2); uv.append((l*.35+ou,(q[1]*ww/2 if ax%2==0 else q[0]*t/2)*.6+ov))
        # outward: check the first quad against the face direction
        d=(S[0][1]*(a[0]+b[0])+S[0][2]*(a[1]+b[1])); f=(0,1,3,2); nn=(vs[1]-vs[0]).cross(vs[3]-vs[0]); fl=nn.dot(d)<0
        add(m,vs,[((2*i,2*i+2,2*i+3,2*i+1) if fl else (2*i,2*i+1,2*i+3,2*i+2)) for i in range(k-1)],uv,tint)
    if caps:
        for e,sg in((0,-1),(k-1,1)):
            c,n,s,_,ww=S[e]; vs=[c+n*x*t/2+s*y*ww/2 for x,y in((1,1),(1,-1),(-1,-1),(-1,1))]; T=(C[e]-C[e-sg])
            f=(0,1,2,3); f=f if (vs[1]-vs[0]).cross(vs[2]-vs[0]).dot(T)>0 else f[::-1]; add(m,vs,[f],[(ou,ov),(ou+.1,ov),(ou+.1,ov+.1),(ou,ov+.1)],tuple(x*.8 for x in tint),False)
def beam(p,q,w=.14,t=None,tint=None,m='wood'):
    p,q=V(p),V(q); T=(q-p).normalized(); n=T.cross(V((0,0,1))); n=n if n.length>.05 else V((1,0,0)); plank([p,q],[n,n],w,t or w,tint,m)
def tube(m,P,r,n=6,tint=(1,1,1)):
    P=[V(p) for p in P]; k=len(P); up=None; vs=[];uv=[]
    for i,p in enumerate(P):
        T=(P[min(i+1,k-1)]-P[max(i-1,0)]).normalized(); up=(up-T*up.dot(T)).normalized() if up else T.orthogonal().normalized(); s=T.cross(up); R=r[i] if hasattr(r,'__len__') else r
        for j in range(n): a=TAU*j/n; vs.append(p+(up*math.cos(a)+s*math.sin(a))*R); uv.append((i*.2,j/n))
    fs=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]; add(m,vs,fs,uv,tint)
def lathe(m,o,prof,n=16,tint=(1,1,1),ax=None):
    R=V((0,0,1)).rotation_difference(V(ax)).to_matrix() if ax else Matrix.Identity(3); vs=[];uv=[]
    for h,r in prof:
        for j in range(n): a=TAU*j/n; vs.append(V(o)+R@V((r*math.cos(a),r*math.sin(a),h))); uv.append((j/n*2,h*.4))
    add(m,vs,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)-1) for j in range(n)],uv,tint)
def cat(P,n):
    p=np.array(P,float); p=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); o=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False):
            a,b,c,d=p[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o.append(p[-2]); return np.array(o)
def curve(P): # smooth lookup 0..1 through rows of numbers
    D=cat(P,16); return lambda u:[float(np.interp(u,np.linspace(0,1,len(D)),D[:,j])) for j in range(D.shape[1])]
def shell(path,rad,side=(0,1,0)): # surface round a path: rad(u,a)->(r along side, r along the other)
    c=curve(path)
    def f(u,a):
        p=V(c(u)); T=(V(c(min(1,u+.01)))-V(c(max(0,u-.01)))).normalized(); s=V(side); s=(s-T*s.dot(T)).normalized(); o=s.cross(T); r=rad(u,a); return p+s*math.cos(a)*r[0]+o*math.sin(a)*r[1]
    return f
def norm(f,u,a,c):
    e=.004; du=f(min(1,u+e),a)-f(max(0,u-e),a); da=f(u,a+e)-f(u,a-e); n=du.cross(da); n=n.normalized() if n.length>1e-9 else V((0,0,1)); return n if n.dot(f(u,a)-c)>0 else -n
def cen(f,u): return sum((f(u,TAU*i/8) for i in range(8)),V())/8
def hoops(f,us,w,t=.05,seg=40,parts=3,skip=None,tint=(1,1,1),tilt=0):
    for u in us:
        c=cen(f,u); off=random.randrange(seg); cuts=sorted({(off+round(i*seg/parts)+random.randint(-3,3))%seg for i in range(parts)}); runs=[]
        for i,s in enumerate(cuts):
            e=cuts[(i+1)%len(cuts)]; e+=seg if e<=s else 0; r=[]
            for j in range(s,e+1):
                a=TAU*j/seg
                if skip and skip(u,(a+pi)%TAU-pi):
                    if len(r)>1: runs.append(r)
                    r=[]
                else: r.append(a)
            if len(r)>1: runs.append(r)
        for r in runs:
            r=list(r); r[0]+=.012; r[-1]-=.012; P=[f(u,a) for a in r]; N=[norm(f,u,a,c)+V((0,0,tilt)) for a in r]; plank(P,N,w,t,tone(tint))
def staves(f,n,us,gap=.06,t=.05,tint=(1,1,1),phase=0,cut=.0):
    for i in range(n):
        a=TAU*(i+phase)/n; P=[f(u,a) for u in us]; N=[norm(f,u,a,cen(f,u)) for u in us]; w=[max(.03,(f(u,a+pi/n)-f(u,a-pi/n)).length-gap) for u in us]
        k=len(us)
        if cut and k>5 and random.random()<cut: j=random.randint(2,k-3); plank(P[:j+1],N[:j+1],w[:j+1],t,tone(tint)); q=[p.copy() for p in P[j:]]; q[0]=q[0].lerp(q[1],.06); plank(q,N[j:],w[j:],t,tone(tint))
        else: plank(P,N,w,t,tone(tint))
def orb(m,c,r,n=12,sq=1): lathe(m,c,[(-r*sq*math.cos(pi*i/8),max(.002,r*math.sin(pi*i/8))) for i in range(9)],n)
def deck(z,r,h,n=20): # round step of boards laid across, with a plank skirt
    k=int(2*r/.42)
    for i in range(k):
        x=-r+(i+.5)*2*r/k; y=math.sqrt(max(0,r*r-x*x)); plank([(x,-y,z+h-.04),(x,y,z+h-.04)],[(0,0,1)]*2,2*r/k-.03,.08,tone())
    for i in range(n): a,b=TAU*i/n,TAU*(i+1)/n; p,q=[V((math.cos(x)*r*.985,math.sin(x)*r*.985,z+h/2-.05)) for x in(a+.006,b-.006)]; plank([p,q],[p*V((1,1,0))]*2 if 0 else [V((p.x,p.y,0)),V((q.x,q.y,0))],h-.1,.06,tone((.86,.84,.8)))
def flood(p,r=.35): orb('flood',p,r,8) # only for the bake: floodlights on the ground around the figure
def festoon(p,q,sag,n,r=.07): # string of bulbs
    p,q=V(p),V(q); P=[p.lerp(q,t)-V((0,0,sag*4*t*(1-t))) for t in np.linspace(0,1,9)]; tube('steel',P,.012,3)
    for i in range(n): t=(i+.5)/n; orb('light',p.lerp(q,t)-V((0,0,sag*4*t*(1-t)+r)),r,5)
exec(open(f'man_{W}.py').read())
# ---------- mesh, bake, export
col={'wood':(.5,.5,.5),'flood':(0,0,0),'light':(1,.85,.6),'lightsoft':(1,.85,.6),'neon':(.6,.6,.6),'steel':(.35,.35,.36),'canvas':(.7,.68,.62)}; root=bpy.data.objects.new('man',None); sc.collection.objects.link(root); obs={}
for m,(v,f,uv,tn,sm) in Q.items():
    me=bpy.data.meshes.new('man_'+m); me.from_pydata(v,[],f); M=bpy.data.materials.new(m); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col[m],1); b.inputs['Roughness'].default_value=.9
    if m in('flood','light','lightsoft','neon'): b.inputs['Emission Color'].default_value=(1,1,1,1); b.inputs['Emission Strength'].default_value={'light':GLOW,'lightsoft':SOFT,'neon':NEON,'flood':globals().get('FLOOD',0)}[m]
    me.materials.append(M); l=me.uv_layers.new(name='UVMap'); vi=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',vi); l.data.foreach_set('uv',np.array(uv)[vi].astype(np.float32).ravel()); me.polygons.foreach_set('use_smooth',sm); me.update()
    o=bpy.data.objects.new('man_'+m,me); sc.collection.objects.link(o); o.parent=root; obs[m]=(o,np.array(tn),vi); print('TRIS',m,sum(len(p)-2 for p in f))
sc.render.engine='CYCLES'; sc.cycles.samples=int(os.environ.get('SPP',96)); wd=bpy.data.worlds.new('w'); sc.world=wd; wd.light_settings.distance=2.6; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
bpy.ops.mesh.primitive_plane_add(size=400); g=bpy.context.object; sc.render.bake.target='VERTEX_COLORS'
for m in('wood','steel','canvas'):
    if m not in obs: continue
    o,tn,vi=obs[m]; me=o.data; a=me.color_attributes.new('ao','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=a; me.color_attributes.render_color_index=me.color_attributes.active_color_index
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o; n=len(a.data)
    def grab(kind,**k):
        bpy.ops.object.bake(type=kind,**k); c=np.empty(n*4,np.float32); a.data.foreach_get('color',c); c=c.reshape(-1,4)[:,0]; s=np.zeros(len(me.vertices)); q=s.copy(); np.add.at(s,vi,c); np.add.at(q,vi,1); return (s/np.maximum(q,1))[vi]
    ao=grab('AO'); ao=.12+.88*np.clip(ao*1.1,0,1)**.9; gl=grab('DIFFUSE',pass_filter={'DIRECT','INDIRECT'}); print(m,'glow',np.percentile(gl,[50,90,99]))
    out=np.empty((n,4),np.float32); out[:,:3]=ao[:,None]*tn[vi]; out[:,3]=np.sqrt(np.clip(gl/4,0,1)); a.data.foreach_set('color',out.ravel())
bpy.data.objects.remove(g)
if 'flood' in obs: bpy.data.objects.remove(obs['flood'][0])
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/man-{W}.blend'),compress=True)
bpy.ops.export_scene.gltf(filepath=f'out/man-{W}_b.glb',export_format='GLB',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_yup=True)
