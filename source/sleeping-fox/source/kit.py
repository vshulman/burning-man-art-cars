import bpy,numpy as np,math,random,json,gzip,base64,os
from mathutils import Vector
pi=math.pi
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def rng(s): return np.random.default_rng(s)
def nz(v): return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def mesh(name,V,F,mat,uv=None,col=None,smooth=False):
    """V (n,3), F (m,3 or 4)"""
    V=np.asarray(V,np.float32);F=np.asarray(F,np.int32);m=bpy.data.meshes.new(name);k=F.shape[1]
    m.vertices.add(len(V));m.vertices.foreach_set('co',V.ravel());m.loops.add(F.size);m.loops.foreach_set('vertex_index',F.ravel())
    m.polygons.add(len(F));m.polygons.foreach_set('loop_start',np.arange(0,F.size,k,dtype=np.int32))
    if smooth:m.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    if uv is not None:
        l=m.uv_layers.new(name='UVMap');l.data.foreach_set('uv',np.asarray(uv,np.float32)[F.ravel()].ravel())
    if col is not None:
        c=np.asarray(col,np.float32)
        if c.shape[1]==3:c=np.c_[c,np.ones(len(c))]
        a=m.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',c.astype(np.float32).ravel())
    m.update(calc_edges=True);o=bpy.data.objects.new(name,m);sc.collection.objects.link(o);m.materials.append(mat);return o
def beams(name,A,B,w,h,mat,up=(0,0,1),col=None,seed=0):
    """boxes from A to B, width w along side, thickness h along the other. up: hint for thickness direction"""
    A=np.asarray(A,float).reshape(-1,3);B=np.asarray(B,float).reshape(-1,3);n=len(A);d=nz(B-A);up=np.broadcast_to(np.asarray(up,float),(n,3))
    s=np.cross(d,up);bad=np.linalg.norm(s,axis=1)<1e-4;s[bad]=np.cross(d[bad],[1,0,0.01]);s=nz(s);t=nz(np.cross(s,d));w=np.broadcast_to(w,(n,))[:,None]/2;h=np.broadcast_to(h,(n,))[:,None]/2
    V=np.stack([P+a*s*w+b*t*h for P in(A,B) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],1).reshape(-1,3)
    f=np.array([(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);F=(f[None]+np.arange(n)[:,None,None]*8).reshape(-1,4)
    L=np.linalg.norm(B-A,axis=1);r=rng(seed).random((n,2))*50;q=np.array([0,.25,.5,.75])
    U=np.stack([np.stack([r[:,0]+(L if e else 0),r[:,1]+q[i]],1) for e in(0,1) for i in range(4)],1).reshape(-1,2)
    if col is not None: col=np.repeat(np.broadcast_to(np.asarray(col,float),(n,3)),8,0)
    return mesh(name,V,F,mat,U,col)
def polybeam(name,P,w,h,mat,up=(0,0,1),closed=False,**k):
    P=np.asarray(P,float);Q=np.roll(P,-1,0) if closed else P[1:];P0=P if closed else P[:-1];d=nz(Q-P0)*min(w,h)*.3;up=np.asarray(up,float);up=up[:len(P0)] if up.ndim>1 else up;return beams(name,P0-d,Q+d,w,h,mat,up,**k)
def tubes(name,A,B,r,mat,n=6,col=None):
    A=np.asarray(A,float).reshape(-1,3);B=np.asarray(B,float).reshape(-1,3);N=len(A);d=nz(B-A);s=np.cross(d,[0,0,1.]);b=np.linalg.norm(s,axis=1)<1e-4;s[b]=[1,0,0];s=nz(s);t=np.cross(s,d);r=np.broadcast_to(r,(N,))[:,None]
    a=np.arange(n)/n*2*pi;V=np.stack([P+r*(s*math.cos(x)+t*math.sin(x)) for P in(A,B) for x in a],1).reshape(-1,3);i=np.arange(n);j=(i+1)%n
    F=(np.stack([i,j,j+n,i+n],1)[None]+np.arange(N)[:,None,None]*2*n).reshape(-1,4);return mesh(name,V,F,mat,np.tile([[0,0]],(len(V),1)),None if col is None else np.repeat(np.broadcast_to(np.asarray(col,float),(N,3)),2*n,0),True)
_ico=None;SUB=1
def dots(name,P,r,mat,col=None):
    global _ico
    if _ico is None:
        import bmesh;b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=SUB,radius=1);_ico=(np.array([v.co[:] for v in b.verts]),np.array([[v.index for v in f.verts] for f in b.faces]))
    v,f=_ico;P=np.asarray(P,float).reshape(-1,3);n=len(P);r=np.broadcast_to(r,(n,))[:,None,None]
    return mesh(name,(P[:,None]+v[None]*r).reshape(-1,3),(f[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,3),mat,None,None if col is None else np.repeat(np.asarray(col,float),len(v),0),True)
# ---- materials
class N:
    def __init__(s,name):
        s.m=bpy.data.materials.new(name);s.m.use_nodes=True;s.t=s.m.node_tree;s.b=s.t.nodes['Principled BSDF'];s.out=s.t.nodes['Material Output']
    def n(s,t,**k):
        x=s.t.nodes.new('ShaderNode'+t)
        for a,v in k.items():setattr(x,a,v)
        return x
    def l(s,a,b):s.t.links.new(a,b)
    def math(s,op,a,b=None):
        x=s.n('Math',operation=op)
        for i,v in enumerate((a,b)):
            if v is None:continue
            if isinstance(v,(int,float)):x.inputs[i].default_value=v
            else:s.l(v,x.inputs[i])
        return x.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        x=s.n('Mix',data_type='RGBA',blend_type=mode)
        for i,v in((0,f),(6,a),(7,b)):
            if isinstance(v,(int,float)):x.inputs[i].default_value=v
            elif isinstance(v,tuple):x.inputs[i].default_value=(*v,1)
            else:s.l(v,x.inputs[i])
        return x.outputs[2]
def wood(name,a,b,rough=.75,vcol=False,spec=.3,grain=.55):
    k=N(name);uv=k.n('UVMap');mp=k.n('Mapping');mp.inputs['Scale'].default_value=(1.1,26,1);k.l(uv.outputs[0],mp.inputs[0]);no=k.n('TexNoise');no.inputs['Scale'].default_value=1;no.inputs['Detail'].default_value=5;k.l(mp.outputs[0],no.inputs[0])
    g=k.n('NewGeometry');c=k.mix(g.outputs['Random Per Island'],a,b)
    if vcol:
        v=k.n('VertexColor');v.layer_name='Col';c=k.mix(1.,c,v.outputs[0],'MULTIPLY')
    gr=k.math('ADD',k.math('MULTIPLY',no.outputs[0],grain*2),1-grain);h=k.n('CombineColor')
    for i in range(3):k.l(gr,h.inputs[i])
    c=k.mix(1.,c,h.outputs[0],'MULTIPLY');k.l(c,k.b.inputs['Base Color']);k.b.inputs['Roughness'].default_value=rough;k.b.inputs['Specular IOR Level'].default_value=spec
    bp=k.n('Bump');bp.inputs['Strength'].default_value=.25;bp.inputs['Distance'].default_value=.01;k.l(no.outputs[0],bp.inputs['Height']);k.l(bp.outputs[0],k.b.inputs['Normal']);return k.m
def cloth(name,tr=.5,glow=0.):
    k=N(name);v=k.n('VertexColor');v.layer_name='Col';k.l(v.outputs[0],k.b.inputs['Base Color']);k.b.inputs['Roughness'].default_value=.8;k.b.inputs['Specular IOR Level'].default_value=.15
    t=k.n('BsdfTranslucent');k.l(v.outputs[0],t.inputs[0]);m=k.n('MixShader');m.inputs[0].default_value=tr;k.l(k.b.outputs[0],m.inputs[1]);k.l(t.outputs[0],m.inputs[2]);k.l(m.outputs[0],k.out.inputs[0])
    if glow:k.l(v.outputs[0],k.b.inputs['Emission Color']);k.b.inputs['Emission Strength'].default_value=glow
    return k.m
def glow(name,col,s,vcol=False):
    k=N(name);e=k.n('Emission');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=s
    if vcol:
        v=k.n('VertexColor');v.layer_name='Col';k.l(v.outputs[0],e.inputs[0])
    k.l(e.outputs[0],k.out.inputs[0]);k.m.cycles.emission_sampling='NONE';return k.m
def plain(name,c,rough=.6,metal=0):
    k=N(name);k.b.inputs['Base Color'].default_value=(*c,1);k.b.inputs['Roughness'].default_value=rough;k.b.inputs['Metallic'].default_value=metal;return k.m
def lamp(p,w,c=(1,.55,.22),r=.3):
    l=bpy.data.lights.new('l','POINT');l.energy=w;l.color=c;l.shadow_soft_size=r;o=bpy.data.objects.new('l',l);o.location=p;sc.collection.objects.link(o);return o
def spot(p,to,w,c=(1,.55,.22),ang=60,r=.2,blend=.6):
    l=bpy.data.lights.new('s','SPOT');l.energy=w;l.color=c;l.spot_size=math.radians(ang);l.spot_blend=blend;l.shadow_soft_size=r;o=bpy.data.objects.new('s',l);o.location=p;o.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);return o
# ---- people from the game
_P=None
def folk():
    global _P
    if _P is None:
        R=gzip.decompress(base64.b64decode(json.load(open('people/models/people.json'))['glb']));n=int.from_bytes(R[:4],'little');_P=(json.loads(R[4:4+n]),R[4+n:])
    return _P
PAR=[-1,0,1,2,3,4,3,6,7,8,0,10,11,3,13,14,15,0,17,18]
def qm(q):
    x,y,z,w=nz(q);return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
_mats={}
def pmat(i):
    if i not in _mats:
        k=N('p_'+i);im=bpy.data.images.load(f'people/tex/people/{i}_c.webp');t=k.n('TexImage',image=im);k.l(t.outputs[0],k.b.inputs['Base Color']);k.l(k.math('GREATER_THAN',t.outputs[1],.5),k.b.inputs['Alpha']);k.b.inputs['Roughness'].default_value=.85;_mats[i]=k.m
    return _mats[i]
def person(pos,head,who=0,kind='stand',clip=0,frame=0,lod=0,stoop=0):
    H,D=folk();ps=H['people'];p=ps[who%len(ps)];cs=[c for c in H['clips'] if c['kind'].startswith(kind)] or H['clips'];c=cs[clip%len(cs)];f=frame%c['n'];nb=20
    A=lambda o,n,t:np.frombuffer(D,t,n,o)
    Q=A(c['q']+f*nb*8,nb*4,np.int16).reshape(nb,4).astype(float);RE=np.array(p['rest']);M=[qm(q) for q in Q]
    if stoop:
        a=-stoop;S=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])
        for j in(1,2,3,4,5,6,7,8,9,13,14,15,16):M[j]=S@M[j]
    J=np.zeros((nb,3))
    for j in range(1,nb):J[j]=J[PAR[j]]+M[PAR[j]]@(RE[j]-RE[PAR[j]])
    L=p['lod'][lod];n=L['n'];v=A(L['pos'],n*3,np.int16).reshape(n,3)/8000.;uv=A(L['uv'],n*2,np.uint16).reshape(n,2)/65535.;ix=A(L['ix'],n*4,np.uint8).reshape(n,4);w=A(L['w'],n*4,np.uint8).reshape(n,4)/255.;tri=A(L['tri'],L['t']*3,np.uint16).reshape(-1,3)
    o=np.zeros((n,3));M=np.array(M)
    for q in range(4):
        b=ix[:,q];o+=w[:,q:q+1]*(np.einsum('nij,nj->ni',M[b],v-RE[b])+J[b])
    o[:,1]-=np.percentile(o[:,1],.3);X=np.c_[o[:,0],-o[:,2],o[:,1]];ch,sh=math.cos(head),math.sin(head)
    X=np.c_[X[:,0]*ch-X[:,1]*sh,X[:,0]*sh+X[:,1]*ch,X[:,2]]+np.asarray(pos)
    return mesh('person',X,tri,pmat(p['id']),np.c_[uv[:,0],1-uv[:,1]],None,True)
def crowd(L):
    """(x,y,heading deg,kind)"""
    r=random.Random(5)
    for i,t in enumerate(L):
        x,y,h,k=t[:4];z=t[4] if len(t)>4 else 0;st=t[5] if len(t)>5 else 0
        person((x,y,z),math.radians(h),i*7+3,k,r.randrange(9),r.randrange(200),0,st)
# ---- world
def ground():
    k=N('playa');tc=k.n('NewGeometry');mp=k.n('Mapping');mp.inputs['Scale'].default_value=(.16,.16,.16);k.l(tc.outputs['Position'],mp.inputs[0])
    t=k.n('TexImage',image=bpy.data.images.load(os.path.abspath('tex/playa_c.jpg')));k.l(mp.outputs[0],t.inputs[0]);no=k.n('TexNoise');no.inputs['Scale'].default_value=.07;no.inputs['Detail'].default_value=6;k.l(tc.outputs['Position'],no.inputs[0])
    c=k.mix(k.math('MULTIPLY',no.outputs[0],.9),t.outputs[0],(.60,.50,.39));k.l(k.mix(.35,c,(.56,.47,.37)),k.b.inputs['Base Color']);k.b.inputs['Roughness'].default_value=.95;k.b.inputs['Specular IOR Level'].default_value=.1
    n=k.n('TexImage',image=bpy.data.images.load(os.path.abspath('tex/playa_n.jpg')));n.image.colorspace_settings.name='Non-Color';k.l(mp.outputs[0],n.inputs[0]);nm=k.n('NormalMap');nm.inputs[0].default_value=.7;k.l(n.outputs[0],nm.inputs[1]);k.l(nm.outputs[0],k.b.inputs['Normal'])
    s=6000;mesh('ground',[(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],[(0,1,2,3)],k.m,[(0,0)]*4)
    # mountains
    R=rng(8);m=720;a=np.arange(m)/m*2*pi;h=np.zeros(m)
    for o in range(2,90):h+=np.sin(a*o+R.random()*6.3)*R.normal()/o**.95
    h=150+95*h/h.std()*.75;h=np.clip(h,25,None);V=[];rr=[4200,4500,4900]
    fr=[0,.45,1];n2=np.convolve(R.normal(size=m),np.ones(3)/3,'same')
    for q,f in zip(rr,fr):V.append(np.c_[np.cos(a)*(q+n2*70),np.sin(a)*(q+n2*70),h*f+(n2*16*f)])
    V=np.concatenate(V);i=np.arange(m);j=(i+1)%m;F=np.concatenate([np.stack([i+m*b,j+m*b,j+m*b+m,i+m*b+m],1) for b in(0,1)]);mesh('hills',V,F,plain('hill',(.20,.15,.12),.95),None,None,True)
def sky_day(sun_el=7,sun_az=0,strength=.135):
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;t=w.node_tree;s=t.nodes.new('ShaderNodeTexSky')
    try:s.sky_type='MULTIPLE_SCATTERING'
    except Exception:s.sky_type='NISHITA'
    s.sun_elevation=math.radians(sun_el);s.sun_rotation=math.radians(90-sun_az);s.altitude=1200;s.sun_size=math.radians(1.1);s.sun_intensity=.8
    for a,v in(('dust_density',2.2),('aerosol_density',2.2)):
        if hasattr(s,a):setattr(s,a,v)
    b=t.nodes['Background'];b.inputs[1].default_value=strength
    nn=t.nodes.new;L=t.links.new;g=nn('ShaderNodeTexCoord');x=nn('ShaderNodeSeparateXYZ');L(g.outputs['Generated'],x.inputs[0])
    def M(o,a,c=None):
        q=nn('ShaderNodeMath');q.operation=o
        for i,v in enumerate((a,c)):
            if v is None:continue
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:L(v,q.inputs[i])
        return q.outputs[0]
    z=M('ADD',M('MAXIMUM',x.outputs[2],.0),.10);c=nn('ShaderNodeCombineXYZ');L(M('DIVIDE',x.outputs[0],z),c.inputs[0]);L(M('MULTIPLY',M('DIVIDE',x.outputs[1],z),2.6),c.inputs[1]);n=nn('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.55;n.inputs['Detail'].default_value=7;n.inputs['Roughness'].default_value=.62;n.inputs['Distortion'].default_value=.5;L(c.outputs[0],n.inputs[0])
    r=nn('ShaderNodeMapRange');r.inputs[1].default_value=.50;r.inputs[2].default_value=.78;L(n.outputs[0],r.inputs[0]);fa=M('MINIMUM',M('MULTIPLY',M('MAXIMUM',x.outputs[2],0.),9.),1.);mk=M('MULTIPLY',r.outputs[0],fa)
    m=nn('ShaderNodeMix');m.data_type='RGBA';m.blend_type='MIX';L(M('MULTIPLY',mk,.62),m.inputs[0]);L(s.outputs[0],m.inputs[6]);m.inputs[7].default_value=(8.2,4.5,3.1,1);L(m.outputs[2],b.inputs[0])
def sky_night(stars=True,city=True):
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;t=w.node_tree;L=t.links.new;nn=t.nodes.new;g=nn('ShaderNodeTexCoord');sx=nn('ShaderNodeSeparateXYZ');L(g.outputs['Generated'],sx.inputs[0])
    r=nn('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=0;e[0].color=(.030,.034,.060,1);e[1].position=.55;e[1].color=(.0035,.006,.018,1);q=e.new(.12);q.color=(.013,.018,.042,1);L(sx.outputs[2],r.inputs[0])
    b=t.nodes['Background'];b.inputs[1].default_value=1.0;L(r.outputs[0],b.inputs[0])
    if stars:
        R=rng(4);n=2600;v=nz(R.normal(size=(n,3)));v[:,2]=np.abs(v[:,2]);v=v[v[:,2]>.05];m=np.clip(R.pareto(1.6,len(v))*.5+.25,0,3.5);D=5600;c=np.where(R.random((len(v),1))<.3,[[1,.82,.62]],[[.75,.85,1]])*m[:,None]
        o=dots('stars',v*D,2.1*np.clip(m,.5,1.5),glow('star',(1,1,1),1.6,True),c);o.visible_diffuse=o.visible_glossy=o.visible_shadow=False
    if city:
        R=rng(6);n=420;a=R.random(n)*2*pi;d=R.uniform(900,1500,n);z=np.abs(R.normal(size=n))*5+1.5;c=np.array([[1,.5,.15],[1,.15,.5],[.2,.5,1],[.15,1,.6],[1,.85,.6],[.7,.25,1]])[R.integers(0,6,n)]*R.uniform(.4,2.5,(n,1))
        o=dots('city',np.c_[np.cos(a)*d,np.sin(a)*d,z],R.uniform(.5,1.3,n),glow('cl',(1,1,1),2.5,True),c);o.visible_diffuse=o.visible_glossy=o.visible_shadow=False
def shoot(name,cam,to,lens=32,w=1600,spp=96,asp=9/16,mist=(60,5200)):
    c=bpy.data.cameras.new('c');c.lens=lens;c.clip_end=20000;o=bpy.data.objects.new('c',c);o.location=cam;o.rotation_euler=(Vector(to)-Vector(cam)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);sc.camera=o
    r=sc.render;r.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.03;sc.cycles.max_bounces=5;sc.cycles.diffuse_bounces=3;sc.cycles.transparent_max_bounces=12;sc.cycles.sample_clamp_indirect=6
    r.resolution_x=w;r.resolution_y=int(w*asp);sc.view_settings.view_transform='Raw'
    try:sc.view_settings.view_transform='Standard'
    except:pass
    vl=sc.view_layers[0];vl.use_pass_z=True;s=r.image_settings
    try:s.media_type='MULTI_LAYER_IMAGE'
    except Exception:pass
    s.file_format='OPEN_EXR_MULTILAYER';s.color_depth='16';r.filepath=os.path.abspath(f'out/{name}.exr');bpy.ops.render.render(write_still=True)
