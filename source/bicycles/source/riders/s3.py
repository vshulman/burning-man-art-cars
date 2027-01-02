# s3.py <w|m> [view]: goggles, scarf, dust and fine materials on the seated rider -> out/<id>_s3.blend
import bpy,sys,json,math,time,bmesh;sys.path[:0]=['/root/hum/hero']
import numpy as np
from mathutils import *
from mathutils.bvhtree import BVHTree
from spec import *
id_=sys.argv[1];t0=time.time();bpy.ops.wm.open_mainfile(filepath=f'/root/hum/out/{id_}_s2.blend');sc=bpy.context.scene;VL=bpy.context.view_layer
part={o['part']:o for o in bpy.data.objects if 'part' in o and o.name!='col'};col=bpy.data.objects['col'];MM=json.load(open(f'/root/hum/out/{id_}_M.json'));MH=Matrix(MM['5']);RE=json.load(open(f'/root/hum/out/{id_}_rest.json'));ez=RE['eye']
def only(o):
    bpy.ops.object.select_all(action='DESELECT');o.hide_set(False);o.select_set(True);VL.objects.active=o
def snap(o,name):
    dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);me=bpy.data.meshes.new_from_object(e,preserve_all_data_layers=True,depsgraph=dg);me.transform(o.matrix_world);n=bpy.data.objects.new(name,me);sc.collection.objects.link(n)
    for g in o.vertex_groups:
        if g.name not in n.vertex_groups:n.vertex_groups.new(name=g.name)
    return n
def bvh(o):
    me=o.data;me.calc_loop_triangles();return BVHTree.FromPolygons([v.co for v in me.vertices],[t.vertices for t in me.loop_triangles])
# standing head, for what sits on it
sc.frame_set(1);rest={k:snap(o,'r_'+k) for k,o in part.items() if k in('body','hair')};rest['col']=snap(col,'r_col')
for o in rest.values():o.hide_render=True
HB=[bvh(rest['col']),bvh(rest['hair'])];hp=[v.co for v in rest['col'].data.vertices if abs(v.co.z-ez)<.04 and v.co.y<.2];hc=Vector((0,(min(v.y for v in hp)+max(v.y for v in hp))/2,0))
sc.frame_set(58);P={k:snap(o,'p_'+k) for k,o in part.items()};full=snap(col,'p_full')
for o in list(part.values())+[col]:
    for m in list(o.modifiers):o.modifiers.remove(m)
    o.hide_render=True;o.hide_set(True)
full.hide_render=True
def mod(o,t,**k):
    only(o);m=o.modifiers.new('q',t)
    for a,b in k.items():setattr(m,a,b)
    n0=len(o.data.polygons);bpy.ops.object.modifier_apply(modifier='q')
    if t=='SOLIDIFY':
        # the inner side gets a place of its own in the picture
        at=o.data.attributes.new('side','INT','FACE')
        for i,x in enumerate(at.data):x.value=0 if i<n0 else 1 if i<2*n0 else 2
def sub(o,n=1,edge='PRESERVE_CORNERS'):mod(o,'SUBSURF',levels=n,render_levels=n,boundary_smooth=edge)
def newmesh(name,v,f,uv=None,bone='head',rest_=True):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(MH@Vector(p)) if rest_ else tuple(p) for p in v],[],f);o=bpy.data.objects.new(name,me);sc.collection.objects.link(o);l=me.uv_layers.new(name='UVMap')
    for lp in me.loops:l.data[lp.index].uv=uv[lp.vertex_index] if uv else (v[lp.vertex_index][0]+v[lp.vertex_index][1]*.31,v[lp.vertex_index][2]+v[lp.vertex_index][1]*.43)
    if bone:g=o.vertex_groups.new(name=bone);g.add(range(len(v)),1,'REPLACE')
    me.polygons.foreach_set('use_smooth',[True]*len(f));bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if name=='lens' and sum((f.normal for f in bm.faces),Vector()).dot(MH.to_3x3()@Vector((0,-1,0)))<0:bmesh.ops.reverse_faces(bm,faces=bm.faces)
    bm.to_mesh(me);bm.free();me.update();return o
def copyw(src,dst):
    only(dst)
    for g in src.vertex_groups:
        if g.name not in dst.vertex_groups:dst.vertex_groups.new(name=g.name)
    m=dst.modifiers.new('w','DATA_TRANSFER');m.object=src;m.use_vert_data=True;m.data_types_verts={'VGROUP_WEIGHTS'};m.vert_mapping='POLYINTERP_NEAREST';m.layers_vgroup_select_src='ALL';m.layers_vgroup_select_dst='NAME';bpy.ops.object.modifier_apply(modifier='w')
def hit(o,d,B,far=.3):
    r=None
    for b in B:
        h=b.ray_cast(o+d*far,-d,far)
        if h[0]:q=(h[0]-o).dot(d);r=q if r is None else max(r,q)
    return r
# ---- materials: one small node kit -----------------------------------------------------------------
class K:
    def __init__(s,name,kind):
        s.m=bpy.data.materials.new(name);s.m.use_nodes=True;s.N=s.m.node_tree.nodes;s.L=s.m.node_tree.links;s.N.clear();s.m['kind']=kind;s.geo=s.n('NewGeometry');s.pos=s.geo.outputs['Position'];s.nor=s.geo.outputs['Normal'];s.uv=s.n('UVMap').outputs[0];s.uv.node.uv_map='src'
    def n(s,t,**k):
        x=s.N.new('ShaderNode'+t)
        for a,b in k.items():setattr(x,a,b)
        return x
    def put(s,v,i):
        if isinstance(v,(int,float)):
            i.default_value=v if i.type!='RGBA' else (v,v,v,1)
        elif isinstance(v,(tuple,list)):i.default_value=(*v,1) if i.type=='RGBA' else v
        else:s.L.new(v,i)
    def op(s,o,a,b=0,c=0,clamp=False):
        x=s.n('Math',operation=o,use_clamp=clamp);s.put(a,x.inputs[0]);s.put(b,x.inputs[1]);s.put(c,x.inputs[2]);return x.outputs[0]
    def mix(s,f,a,b,t='MIX'):
        x=s.n('Mix',data_type='RGBA',blend_type=t,clamp_factor=True);s.put(f,x.inputs[0]);s.put(a,x.inputs[6]);s.put(b,x.inputs[7]);return x.outputs[2]
    def noise(s,sc_,det=5,v=None,ty='NOISE',dist=0.,ro=.55):
        if ty=='VOR':x=s.n('TexVoronoi');x.inputs['Scale'].default_value=sc_;s.L.new(v or s.pos,x.inputs['Vector']);return x.outputs['Distance']
        x=s.n('TexNoise');x.inputs['Scale'].default_value=sc_;x.inputs['Detail'].default_value=det;x.inputs['Distortion'].default_value=dist;x.inputs['Roughness'].default_value=ro;s.L.new(v or s.pos,x.inputs['Vector']);return x.outputs['Fac']
    def rng(s,v,a,b,c=0.,d=1.):
        x=s.n('MapRange',interpolation_type='SMOOTHSTEP');s.put(v,x.inputs[0]);x.inputs[1].default_value=a;x.inputs[2].default_value=b;x.inputs[3].default_value=c;x.inputs[4].default_value=d;return x.outputs[0]
    def img(s,path,data=False):
        x=s.n('TexImage');x.image=bpy.data.images.load(path,check_existing=True) if isinstance(path,str) else path
        if data:x.image.colorspace_settings.name='Non-Color'
        s.L.new(s.uv,x.inputs[0]);return x
    def sep(s,v,i):x=s.n('SeparateXYZ');s.L.new(v,x.inputs[0]);return x.outputs[i]
    def hsv(s,c,h=.5,sa=1,v=1):x=s.n('HueSaturation');s.put(c,x.inputs['Color']);x.inputs['Hue'].default_value=h;x.inputs['Saturation'].default_value=sa;x.inputs['Value'].default_value=v;return x.outputs[0]
    def ao(s,d=.02):x=s.n('AmbientOcclusion',samples=6);x.inputs['Distance'].default_value=d;return x.outputs['AO']
    def done(s,c,rough,height=None,hd=.001,nimg=None,ns=1,metal=0.,alpha=None,dust=1.,low=1.,up=1.,dcol=(.56,.47,.37)):
        'playa dust: on what faces up, in the corners, and more near the ground'
        z=s.sep(s.pos,2);nz=s.sep(s.nor,2);a=s.ao(.03);big=s.noise(9,6);fine=s.noise(70,6,ro=.7)
        k=s.op('ADD',s.op('MULTIPLY',s.rng(nz,-.1,.95),.42*up),s.op('MULTIPLY',s.rng(z,.85,.28),.5*low));k=s.op('ADD',k,s.op('MULTIPLY',s.op('SUBTRACT',1,a),.55));k=s.op('ADD',k,.08)
        k=s.op('MULTIPLY',k,s.op('MULTIPLY',s.rng(big,.3,.68,.35,1.25),s.rng(fine,.3,.7,.55,1.25)));k=s.op('MULTIPLY',k,dust,clamp=True);c=s.mix(k,c,dcol);rough=s.op('ADD',rough,s.op('MULTIPLY',k,.45),clamp=True)
        b=s.n('BsdfPrincipled');s.put(c,b.inputs['Base Color']);s.put(rough,b.inputs['Roughness']);mt=s.op('MULTIPLY',metal,s.op('SUBTRACT',1,k));s.put(mt,b.inputs['Metallic']);nr=None
        if nimg:x=s.n('NormalMap');x.uv_map='src';x.inputs['Strength'].default_value=ns;s.L.new(nimg,x.inputs['Color']);nr=x.outputs[0]
        if height is not None:
            x=s.n('Bump');x.inputs['Distance'].default_value=hd;x.inputs['Strength'].default_value=1;s.L.new(height,x.inputs['Height'])
            if nr:s.L.new(nr,x.inputs['Normal'])
            nr=x.outputs[0]
        if nr:s.L.new(nr,b.inputs['Normal'])
        if alpha is not None:s.put(alpha,b.inputs['Alpha'])
        o=s.n('OutputMaterial');s.L.new(b.outputs[0],o.inputs[0]);e=s.n('Emission');e.name='E';s.put(1.,e.inputs[0]);s.m['o']=[o.name,b.name];q=s.n('TexImage');q.name='BAKE'
        for nm,v in(('c',c),('r',rough),('m',mt),('a',1. if alpha is None else alpha)):
            e=s.n('Emission');e.name='E'+nm;s.put(v,e.inputs[0])
        s.m['nr']=1 if nr else 0;return s.m
OUT=[]
def put(o,m,budget=None):
    me=o.data
    # keep only one picture layer, called src
    k=[l.name for l in me.uv_layers if l.active_render] or [me.uv_layers[0].name]
    for l in [l.name for l in me.uv_layers if l.name!=k[0]]:me.uv_layers.remove(me.uv_layers[l])
    me.uv_layers[0].name='src';me.materials.clear();me.materials.append(m);me.polygons.foreach_set('material_index',[0]*len(me.polygons));me.calc_loop_triangles();n=len(me.loop_triangles)
    if budget and n>budget*1.05:mod(o,'DECIMATE',ratio=budget/n,use_collapse_triangulate=True,delimit={'UV'});me=o.data;me.calc_loop_triangles()
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));print('part',m.name,n,len(me.loop_triangles));OUT.append(o)
def im(o,*w):
    for m in o.data.materials:
        for n in m.node_tree.nodes:
            if n.type=='TEX_IMAGE' and n.image and all(x in n.image.filepath for x in w):return bpy.path.abspath(n.image.filepath)
# ---- skin
o=P['body'];si=im(o,'.');sub(o);k=K('skin',0);c=k.img(si).outputs[0];z=k.sep(k.pos,2)
if id_=='w':c=k.hsv(c,.5,1.02,.86);c=k.mix(1,c,(1.,.90,.80),'MULTIPLY')
else:c=k.hsv(c,.5,1.12,.74);c=k.mix(1,c,(1.,.88,.77),'MULTIPLY')
# sun on shoulders, arms and nose; grime in patches
red=k.op('MULTIPLY',k.rng(k.sep(k.nor,2),.1,.95),k.rng(k.noise(7,4),.35,.7));c=k.mix(k.op('MULTIPLY',red,.30),c,k.mix(1,c,(1.,.62,.50),'MULTIPLY'))
gr=k.op('MULTIPLY',k.rng(k.noise(17,7,ro=.68,dist=.4),.52,.70),.36);c=k.mix(gr,c,k.mix(1,c,(.50,.38,.28),'MULTIPLY'))
fr=k.op('MULTIPLY',k.rng(k.noise(330,2),.63,.72),.20);c=k.mix(fr,c,k.mix(1,c,(.62,.42,.30),'MULTIPLY'))
po=k.op('ADD',k.noise(900,3,ty='VOR'),k.op('MULTIPLY',k.noise(420,5),.7));skinm=k.done(c,k.rng(k.noise(30,4),.3,.7,.40,.56),po,.00035,dust=.62,low=.55)

if id_=='w':
    gi={g.index:g.name for g in o.vertex_groups};me=o.data;leg=np.zeros(len(me.vertices))
    for v in me.vertices:leg[v.index]=sum(g.weight for g in v.groups if gi[g.group].split('_')[0] in('thigh','calf','foot','ball','pelvis','bigtoe') or 'toe' in gi[g.group])
    tg=o.copy();tg.data=me.copy();sc.collection.objects.link(tg)
    for q,keep in((tg,1),(o,0)):
        bm=bmesh.new();bm.from_mesh(q.data);bm.verts.ensure_lookup_table();bm.normal_update()
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if (sum(leg[v.index] for v in f.verts)/len(f.verts)>.5)!=bool(keep)],context='FACES')
        if keep:
            for v in bm.verts:v.co+=v.normal*.0008
        bm.to_mesh(q.data);bm.free()
    P['tights']=tg
put(o,skinm,26000 if id_=='w' else 32000)
if id_=='w':
    k=K('tights',2);u=k.op('MULTIPLY',k.sep(k.uv,0),1.);v_=k.sep(k.uv,1)
    def tri(x,n):return k.op('ABSOLUTE',k.op('SUBTRACT',k.op('FRACT',k.op('MULTIPLY',x,n)),.5))
    d=k.op('ADD',tri(u,46.),tri(v_,34.));ln=k.op('MULTIPLY',k.rng(d,.42,.45),k.rng(d,.55,.52));dot=k.rng(d,.16,.13);ba=k.mix(k.rng(k.noise(3.2,3),.35,.65),(.035,.085,.095),(.095,.030,.085));c=k.mix(ln,ba,(.42,.27,.11));c=k.mix(dot,c,(.50,.40,.28));c=k.mix(k.rng(k.noise(18,7,ro=.66),.45,.72,0,.35),c,k.hsv(c,.5,.5,1.5));put(P['tights'],k.done(c,.78,k.noise(1500,2),.0004,dust=.75,low=.8),12000)
# ---- eyes, brows, lashes
for n in('brow','lash','eyes'):
    o=P[n];k=K(n,5 if n=='eyes' else 4);x=k.img(im(o,'.'));put(o,k.done(k.hsv(x.outputs[0],.5,1,.9 if n=='eyes' else .55),.08 if n=='eyes' else .6,alpha=None if n=='eyes' else x.outputs[1],dust=0. if n=='eyes' else .5))
# ---- hair
o=P['hair'];hi=im(o,'.')
if id_=='m':
    # nothing may stick out through the hat
    bm=bmesh.new();bm.from_mesh(o.data);inv=MH.inverted()
    kill=[]
    for f in bm.faces:
        p=f.calc_center_median();q=inv@p
        if q.z>ez+.050:kill.append(f)
    bmesh.ops.delete(bm,geom=kill,context='FACES');bm.to_mesh(o.data);bm.free()
sub(o);k=K('hair',4);x=k.img(hi);c=k.hsv(x.outputs[0],.5,.9,1.0) if id_=='m' else k.mix(1,k.hsv(x.outputs[0],.5,.6,2.6),(1.0,.60,.36),'MULTIPLY')
put(o,k.done(c,.42,k.noise(520,3),.0003,alpha=x.outputs[1],dust=.62,low=0.,up=1.1,dcol=(.50,.40,.31)),24000)
# ---- clothes
def leather(name,base,rub,src=None,sc_=1,dust=1.,low=1.,img_=None,rough=.5,nimg=None):
    k=K(name,3);c=k.img(src).outputs[0] if src else base
    if src:c=k.mix(1,c,base,'MULTIPLY')
    w=k.rng(k.noise(24*sc_,7,ro=.66),.46,.68);c=k.mix(k.op('MULTIPLY',w,.55),c,rub);ed=k.op('SUBTRACT',1,k.ao(.008));c=k.mix(k.op('MULTIPLY',ed,.8),c,k.mix(1,c,(.35,.28,.22),'MULTIPLY'))
    h=k.op('ADD',k.op('MULTIPLY',k.noise(620,2,ty='VOR'),.45),k.op('MULTIPLY',k.noise(45,7,ro=.62,dist=.6),1.4));return k.done(c,k.rng(w,0,1,rough,rough+.22),h,.0011,nimg=k.img(nimg,True).outputs[0] if nimg else None,dust=dust,low=low)
if id_=='w':
    o=P['toigo_keyhole_tank_top'];mod(o,'SOLIDIFY',thickness=.0022,offset=1,use_rim=True);k=K('tank',2);c=k.hsv(k.img(im(o,'.')).outputs[0],.5,.92,.80);f=k.rng(k.noise(12,6),.35,.75,0,.3);c=k.mix(f,c,k.hsv(c,.5,.55,1.25));put(o,k.done(c,.86,k.noise(1500,2),.0004,dust=.85,low=.3),15000)
    o=P['cortu_jeans_shorts'];sub(o,2);T=bvh(full);bm=bmesh.new();bm.from_mesh(o.data)
    for _ in range(3):
        for v in bm.verts:
            p,nn,_i,_d=T.find_nearest(v.co,.03)
            if p:
                s_=(v.co-p).dot(nn)
                if s_<.0055:v.co+=nn*(.0055-s_)
        bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.35,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    bm.to_mesh(o.data);bm.free();mod(o,'SOLIDIFY',thickness=.0022,offset=1);ji=im(o,'diff');jn=im(o,'norm');k=K('denim',1);c=k.hsv(k.img(ji).outputs[0],.5,.95,1.9);a=k.ao(.012);w=k.rng(k.noise(26,7,ro=.65),.42,.7);c=k.mix(k.op('MULTIPLY',w,.30),c,(.34,.42,.52));c=k.mix(k.op('MULTIPLY',k.op('SUBTRACT',1,a),.7),c,(.02,.03,.06));put(o,k.done(c,.84,k.noise(36,7,ro=.6,dist=.5),.005,nimg=k.img(jn,True).outputs[0],ns=1.4,dust=.8,low=.4),8000)
    o=P['culturalibre_male_boots'];put(o,leather('boots',(1.0,.68,.44),(.40,.23,.11),im(o,'.'),dust=.62),15000)
else:
    o=P['male_worksuit01'];f=bpy.path.abspath;d=im(o,'diffuse');n=im(o,'normal');a_=im(o,'_ao');me=o.data
    bm=bmesh.new();bm.from_mesh(me);isl={};sz=[]
    for v in bm.verts:
        if v in isl:continue
        q=len(sz);st=[v];isl[v]=q;L=[]
        while st:
            x=st.pop();L.append(x)
            for e in x.link_edges:
                y=e.other_vert(x)
                if y not in isl:isl[y]=q;st.append(y)
        sz.append(L)
    big=sorted(range(len(sz)),key=lambda i:-len(sz[i]))[:2];zz={i:sum(v.co.z for v in sz[i])/len(sz[i]) for i in big};tee=max(zz,key=zz.get);ov=[i for i in big if i!=tee][0]
    bm.normal_update();pol=[tuple(v.index for v in f.verts) for f in bm.faces if isl[f.verts[0]]==tee];T=BVHTree.FromPolygons([v.co.copy() for v in bm.verts],pol);lift=0
    for v in bm.verts:
        if isl[v]==tee:continue
        p,nn,_,dd=T.find_nearest(v.co,.03)
        if p:
            s_=(v.co-p).dot(nn);w=.0045 if isl[v]==ov else .007
            if s_<w and nn.dot(v.normal)>.2 or -.02<s_<.0:v.co+=nn*(w-s_);lift+=1
    # iron out folds that cut through each other
    vs=[v for v in bm.verts if isl[v]==ov and not v.is_boundary]
    for _ in range(2):bmesh.ops.smooth_vert(bm,verts=vs,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    bm.to_mesh(me);bm.free();print('lifted',lift)
    # denim, and the white shirt under it, by their colour in the source picture
    k=K('denim',1);s_=k.img(d).outputs[0];ao_=k.img(a_,True).outputs[0];sep=k.n('SeparateColor',mode='HSV');k.L.new(s_,sep.inputs[0]);cl=k.rng(sep.outputs[1],.22,.42)
    w=k.rng(k.noise(21,7,ro=.66),.42,.70);e=k.op('SUBTRACT',1,k.ao(.012));c=k.hsv(s_,.505,.72,.36);c=k.mix(k.op('MULTIPLY',w,.28),c,k.hsv(s_,.5,.45,.95));c=k.mix(k.op('MULTIPLY',k.rng(e,.15,1.),.45),c,(.05,.07,.12));t=k.mix(k.rng(k.noise(11,7,ro=.65,dist=.5),.42,.72,0,.75),(.66,.62,.55),(.43,.36,.28));c=k.mix(cl,t,c);c=k.mix(.55,c,k.mix(1,c,ao_,'MULTIPLY'))
    put(o,k.done(c,.86,k.noise(30,7,ro=.62,dist=.7),.0075,nimg=k.img(n,True).outputs[0],ns=1.3,dust=.95,low=.9),30000)
    o=P['shoes01'];sub(o);put(o,leather('boots',(1.0,.80,.62),(.40,.25,.13),im(o,'diffuse'),dust=.66,nimg=im(o,'normal')),9000)
    # a worn felt hat of our own
    N=112;B=[];zb=lambda w:ez+.046+.006*math.cos(w)
    for i in range(N):
        w=(i/N+.5)*math.tau;d=Vector((math.sin(w),-math.cos(w),0));B.append(max(hit(Vector((0,hc.y,ez+.03+.01*q)),d,HB) or .08 for q in range(4))+.0045)
    for _ in range(14):B=[(B[i-1]+B[i]*2+B[(i+1)%N])/4 for i in range(N)]
    def crown(w,i,r,h):
        p=Vector((math.sin(w)*B[i]*r,-math.cos(w)*B[i]*r,h));fr=max(0,-p.y/.1);top=max(0,min(1,(h-.03)/.07));p.x*=1-.30*top*fr**1.4*(1 if r>.3 else r/.3);g=max(0,(h-.095)/.02);p.z-=min(1,g)*(.030*math.exp(-(p.x/.026)**2)*(1-.35*(p.y/.1)**2)+.016*fr*fr);p.z+=.010*top*fr;p.z+=.002*math.sin(3*w+1)*top;return Vector((p.x,hc.y+p.y,zb(w)+p.z))
    pr=[(1.0,-.012),(1.0,.0),(1.,.012),(.998,.026),(.99,.042),(.975,.06),(.95,.078),(.915,.094),(.86,.107),(.78,.1165),(.68,.1205),(.56,.1215),(.44,.121),(.32,.120),(.2,.119),(.09,.1185)];V=[];F=[]
    for a_,(r_,h_) in enumerate(pr):
        for i in range(N):V.append(crown((i/N+.5)*math.tau,i,r_,h_))
        if a_:F+=[((a_-1)*N+i,(a_-1)*N+(i+1)%N,a_*N+(i+1)%N,a_*N+i) for i in range(N)]
    V.append(sum(V[-N:],Vector())/N);F+=[((len(pr)-1)*N+i,(len(pr)-1)*N+(i+1)%N,len(pr)*N) for i in range(N)];b0=len(V)
    for a_ in range(13):
        q=a_/12
        for i in range(N):
            w=(i/N+.5)*math.tau;L=.066+.012*abs(math.cos(w))**2;rr=B[i]-.002+L*q;u_=math.sin(w)**2;z=.0+.046*u_*q**2.1-.014*(1-u_)*q**1.5+.0035*math.sin(5*w+2)*q+.003*math.sin(9*w)*q*q;V.append(Vector((math.sin(w)*rr*(1-.10*u_*q*q),hc.y-math.cos(w)*rr,zb(w)+z)))
        if a_:F+=[(b0+(a_-1)*N+i,b0+(a_-1)*N+(i+1)%N,b0+a_*N+(i+1)%N,b0+a_*N+i) for i in range(N)]
    U=[(i%N/N*.6,i//N*.011) for i in range(len(V))];o=newmesh('hat',V,F,U);mod(o,'SOLIDIFY',thickness=.0026,offset=0)
    k=K('hat',2);gr=k.rng(k.noise(13,7,ro=.66,dist=.3),.42,.72);c=k.mix(gr,(.125,.075,.040),(.23,.155,.095));sw=k.rng(k.op('ADD',k.sep(k.uv,1),k.op('MULTIPLY',k.noise(20,5),.02)),.040,.030);c=k.mix(k.op('MULTIPLY',sw,k.rng(k.sep(k.uv,1),.001,.01,0,.55)),c,(.05,.03,.018));put(o,k.done(c,.93,k.op('ADD',k.noise(28,7,ro=.6,dist=.4),k.op('MULTIPLY',k.noise(900,3),.08)),.0045,dust=.95,low=0.,up=1.15),16000)
    V=[];F=[]
    for a_,(r_,h_) in enumerate([(1.0,.002),(1.022,.0035),(1.026,.010),(1.026,.022),(1.020,.0275),(1.0,.029)]):
        for i in range(N):V.append(crown((i/N+.5)*math.tau,i,r_,h_))
        if a_:F+=[((a_-1)*N+i,(a_-1)*N+(i+1)%N,a_*N+(i+1)%N,a_*N+i) for i in range(N)]
    put(newmesh('hatband',V,F,[(i%N/N*.6,i//N*.007) for i in range(len(V))]),leather('hatband',(.055,.030,.017),(.22,.12,.06),sc_=2,dust=.8,low=0.))
# ---- goggles
def strap(z0,z1,off,tilt,n=72,rows=5,a0=0,a1=math.tau):
    V=[];F=[];U=[];closed=a1-a0>6.2;m=n if closed else n+1
    R=[[0]*rows for _ in range(m)]
    for i in range(m):
        w=a0+(a1-a0)*i/n;d=Vector((math.sin(w),-math.cos(w),0));bk=(1-math.cos(w))/2
        for j in range(rows):
            z=z0+(z1-z0)*j/(rows-1)+tilt*bk;R[i][j]=(hit(Vector((0,hc.y,z)),d,HB) or .08,z,d)
    for i in range(m):
        rr=[max(R[(i+q)%m if closed else min(m-1,max(0,i+q))][j][0]-abs(q)*.0008 for q in range(-3,4)) for j in range(rows)];r=sum(rr)/rows;r=max(r,max(rr)-.003)
        for j in range(rows):d=R[i][j][2];V.append(Vector((0,hc.y,R[i][j][1]))+d*(r+off+.0012*(1-(2*j/(rows-1)-1)**2)));U.append((i/n*(a1-a0)*.09,(z1-z0)*j/(rows-1)))
    for _ in range(4):
        for i in range(m):
            if closed or 0<i<m-1:
                for j in range(rows):V[i*rows+j]=(V[((i-1)%m)*rows+j]+V[i*rows+j]*2+V[((i+1)%m)*rows+j])/4
    for i in range(n):
        for j in range(rows-1):a=i*rows+j;b=((i+1)%m)*rows+j;F.append((a,b,b+1,a+1))
    return V,F,U
def metal(name,col_,rough=.32,dust=.55):
    k=K(name,7);w=k.rng(k.noise(60,7,ro=.7),.45,.66);c=k.mix(k.op('MULTIPLY',w,.75),col_,tuple(x*.38 for x in col_));e=k.op('SUBTRACT',1,k.ao(.004));c=k.mix(e,c,(.05,.035,.02));return k.done(c,k.rng(w,0,1,rough,rough+.25),k.noise(300,5),.0004,metal=1.,dust=dust,low=0.)
def lens(name,c):
    k=K(name,6);s_=k.rng(k.noise(40,8,ro=.72),.56,.72,0,.35);return k.done(c,k.op('ADD',.05,k.op('MULTIPLY',s_,.5)),None,metal=.0,dust=.30,low=0.,up=1.1)
if id_=='w':
    V,F,U=strap(ez-.012,ez+.012,.0035,.018,a0=.62,a1=math.tau-.62);o=newmesh('strap',V,F,U);mod(o,'SOLIDIFY',thickness=.003,offset=0);put(o,leather('strap',(.13,.07,.035),(.30,.18,.09),sc_=2,dust=.9,low=0.))
    cup=([],[]);ring=([],[]);gl=([],[])
    def rev(G,cc,R_,prof,N,kn=None,face=None):
        b=len(G[0])
        for a,(r,q) in enumerate(prof):
            for i in range(N):
                w=i/N*math.tau;rr=r
                if kn and a in kn:rr+=.0007*(1 if i%2 else -1)
                p=cc+R_@Vector((math.cos(w)*rr*1.08,q,math.sin(w)*rr))
                if face and a==0:
                    d=R_@Vector((0,-1,0));y=hit(p,d,HB[:1],.12)
                    if y is not None:p+=d*(y+.001)
                G[0].append(p)
            if a:
                for i in range(N):x=b+(a-1)*N;G[1].append((x+i,x+(i+1)%N,x+N+(i+1)%N,x+N+i))
        return b
    for s in(-1,1):
        o_=Vector((s*.0335,hc.y,ez));y=-max(hit(o_+Vector((math.cos(a)*.033,0,math.sin(a)*.031)),Vector((0,-1,0)),HB,.25) or 0 for a in [i*.35 for i in range(18)] if abs((o_+Vector((math.cos(a)*.033,0,0))).x)>.014);print('cup',y);cc=Vector((s*.0335,hc.y+y-.004,ez));R_=Matrix.Rotation(s*.20,3,'Z')@Matrix.Rotation(.04,3,'X')
        rev(cup,cc,R_,[(.0325,.004),(.0325,-.001),(.031,-.004),(.0285,-.006)],48,face=1)
        rev(ring,cc,R_,[(.0285,-.003),(.0300,-.0035),(.0306,-.005),(.0306,-.0125),(.0298,-.0138),(.0262,-.0142),(.0252,-.0132),(.0252,-.011)],96,kn=(2,3))
        b=rev(gl,cc,R_,[(.0254,-.0118),(.021,-.0128),(.0155,-.0136),(.009,-.0142),(.003,-.0144)],48);n=len(gl[0]);gl[1].append(tuple(n-48+i for i in range(48)))
        # four little air holes on each cup
        for a in range(6):
            w=a/6*math.tau+.3;p=cc+R_@Vector((math.cos(w)*.0318*1.08,-.0025,math.sin(w)*.0318));x=R_@Vector((math.cos(w),0,math.sin(w)));t=R_@Vector((0,1,0));u=x.cross(t);b=len(ring[0])
            for r,h in((.0022,0),(.0022,.0014),(.0012,.0014),(.0012,0)):
                for i in range(10):g=i/10*math.tau;ring[0].append(p+(t*math.cos(g)+u*math.sin(g))*r+x*h)
            for q in range(3):
                for i in range(10):z_=b+q*10;ring[1].append((z_+i,z_+(i+1)%10,z_+10+(i+1)%10,z_+10+i))
    # bridge over the nose
    b=len(ring[0]);y=-hit(Vector((0,hc.y,ez+.004)),Vector((0,-1,0)),HB[:1],.25);pts=[Vector((-.0075+.015*i/8,hc.y+y-.011-.003*math.sin(i/8*math.pi),ez+.004)) for i in range(9)]
    for i,p in enumerate(pts):
        for q in range(8):g=q/8*math.tau;ring[0].append(p+Vector((0,math.cos(g)*.0016,math.sin(g)*.0034)))
    for i in range(8):
        for q in range(8):x=b+i*8;ring[1].append((x+q,x+(q+1)%8,x+8+(q+1)%8,x+8+q))
    put(newmesh('cup',*cup),leather('cup',(.10,.055,.03),(.26,.15,.08),sc_=3,dust=.9,low=0.,rough=.55));put(newmesh('ring',*ring),metal('brass',(.78,.50,.20)));put(newmesh('lens',*gl),lens('lens',(.05,.025,.008)))
else:
    V,F,U=strap(ez-.018,ez+.018,.0035,.006);o=newmesh('strap',V,F,U);mod(o,'SOLIDIFY',thickness=.0025,offset=0);k=K('strap',2);v_=k.sep(k.uv,1);st=k.op('MULTIPLY',k.rng(v_,.009,.0095),k.rng(v_,.027,.0265));c=k.mix(st,(.018,.018,.02),(.50,.13,.03));put(o,k.done(c,.8,k.noise(900,2),.0005,dust=.9,low=0.))
    N=112;A=1.02;rows={};loop=[]
    for i in range(N):
        w=i/N*math.tau;cx=math.copysign(abs(math.cos(w))**.62,math.cos(w));sy=math.copysign(abs(math.sin(w))**.72,math.sin(w));th=cx*A;z=sy*(.043 if sy>0 else .040)
        if sy<0:z+=.030*math.exp(-(th/.17)**2)*min(1,-sy*1.6)
        loop.append((th,z+.001))
    def face(th,z):
        d=Vector((math.sin(th),-math.cos(th),0));return hit(Vector((0,hc.y,ez+z)),d,HB[:1]) or .08
    fr=[face(*l) for l in loop];nose=max(face(0,z/1000) for z in range(-20,35,5));fw=[max(f_+.016,.098+.012*math.cos(l[0])) for f_,l in zip(fr,loop)]
    for _ in range(12):fw=[(fw[i-1]+fw[i]*2+fw[(i+1)%N])/4 for i in range(N)]
    def P3(th,z,r):return Vector((math.sin(th)*r,hc.y-math.cos(th)*r,ez+z))
    def rings(rs):
        V=[];F=[]
        for a,f_ in enumerate(rs):
            V+=[f_(i) for i in range(N)]
            if a:F+=[((a-1)*N+i,(a-1)*N+(i+1)%N,a*N+(i+1)%N,a*N+i) for i in range(N)]
        return V,F
    S=lambda i,k_,r:P3(loop[i][0]*k_,loop[i][1]*(1-(1-k_)*1.6),r)
    V,F=rings([lambda i:S(i,.985,fr[i]-.002),lambda i:S(i,1.0,fr[i]+.003),lambda i:S(i,1.0,fw[i]-.011),lambda i:S(i,.985,fw[i]-.009)]);k=K('foam',2);put(newmesh('foam',V,F),k.done((.05,.048,.045),.95,k.noise(900,2,ty='VOR'),.0012,dust=.9,low=0.))
    V,F=rings([lambda i:S(i,.99,fw[i]-.010),lambda i:S(i,1.035,fw[i]-.010),lambda i:S(i,1.05,fw[i]-.006),lambda i:S(i,1.045,fw[i]+.001),lambda i:S(i,1.02,fw[i]+.004),lambda i:S(i,.985,fw[i]+.0035),lambda i:S(i,.955,fw[i]+.001),lambda i:S(i,.945,fw[i]-.002)]);k=K('frame',8);w=k.rng(k.noise(50,7,ro=.7),.5,.68);put(newmesh('frame',V,F),k.done(k.mix(k.op('MULTIPLY',w,.5),(.035,.036,.04),(.16,.15,.14)),.42,k.noise(1200,2),.0003,dust=.75,low=0.))
    Q=[1,.86,.7,.52,.34,.17];V=[];F=[]
    for a,q in enumerate(Q):
        for i in range(N):
            th,z=loop[i];ze=z*(1-.05*1.6)*q;rr=fw[i]-.0005+(1-q*q)*.004;rm=sum(fw)/N;V.append(P3(th*.95*q,ze+(1-q)*.004,rr*q**.5+(rm+.0045)*(1-q**.5)))
        if a:F+=[((a-1)*N+i,(a-1)*N+(i+1)%N,a*N+(i+1)%N,a*N+i) for i in range(N)]
    V.append(sum(V[-N:],Vector())/N);F+=[(5*N+i,5*N+(i+1)%N,6*N) for i in range(N)];put(newmesh('lens',V,F),lens('lens',(.07,.018,.004)))
# ---- a loose cloth ring falls around the neck
J=json.load(open(f'/root/hum/out/pose_{id_}_b.json'))['j'];tb=lambda v:Vector((-v[2],-v[0],v[1]));nk,hd=tb(J[4]),tb(J[5]);ax=(hd-nk).normalized();sx=Vector((1,0,0));fy=ax.cross(sx).normalized()
if fy.y>0:fy=-fy
import random;random.seed(4);ns=150;nv=26;H=.15 if id_=='w' else .165;V=[];F=[];U=[]
neck=[v.co for v in full.data.vertices if abs((v.co-nk).dot(ax)-.055)<.012 and (v.co-nk-ax*.055).length<.11];cc=sum(neck,Vector())/len(neck);ra=max((v-cc).dot(sx) for v in neck);rb=max(abs((v-cc).dot(fy)) for v in neck);print('neck',ra,rb)
ph=[random.random()*6.28 for _ in range(6)]
for j in range(nv):
    for i in range(ns):
        w=i/ns*math.tau;t=j/(nv-1);k_=1+.05*math.sin(7*w+ph[0]+3*t)+.045*math.sin(11*w+ph[1]-4*t)+.03*math.sin(17*w+ph[2]+5*t);o_=cc+ax*(-.01+H*.62*t-.018);front=(1+math.cos(w))/2
        V.append(o_+sx*math.sin(w)*(ra+.014)*k_+fy*math.cos(w)*(rb+.014)*k_-ax*front*.012);U.append((w*(ra+rb)/2*1.0,t*H))
for j in range(nv-1):
    for i in range(ns):F.append((j*ns+i,j*ns+(i+1)%ns,(j+1)*ns+(i+1)%ns,(j+1)*ns+i))
o=newmesh('scarf',V,F,U,bone=None,rest_=False)
m=full.modifiers.new('c','COLLISION');full.collision.thickness_outer=.0025;full.collision.thickness_inner=.02;full.collision.cloth_friction=25;full.hide_set(False)
for n in(('toigo_keyhole_tank_top',) if id_=='w' else ('male_worksuit01',)):P[n].modifiers.new('c','COLLISION');P[n].collision.thickness_outer=.002;P[n].collision.cloth_friction=25
m=o.modifiers.new('cl','CLOTH');s=m.settings;s.quality=8;s.mass=.12;s.tension_stiffness=s.compression_stiffness=18;s.shear_stiffness=6;s.bending_stiffness=.35;s.air_damping=2;cs=m.collision_settings;cs.distance_min=.0025;cs.use_self_collision=True;cs.self_distance_min=.0025;cs.collision_quality=3;m.point_cache.frame_start=60;m.point_cache.frame_end=100
for f in range(60,92):sc.frame_set(f)
only(o);bpy.ops.object.modifier_apply(modifier='cl')
for q in [full]+list(P.values()):
    for m in list(q.modifiers):
        if m.type=='COLLISION':q.modifiers.remove(m)
full.hide_set(True);mod(o,'SOLIDIFY',thickness=.0016,offset=1);sub(o);copyw(full,o);k=K('scarf',2);u,v_=k.sep(k.uv,0),k.sep(k.uv,1)
# a printed bandana: dots and little paisley-like rings, white on colour
def cell(sz,r0,r1,ox=0,oy=0):
    a=k.op('SUBTRACT',k.op('FRACT',k.op('ADD',k.op('DIVIDE',u,sz),ox)),.5);b=k.op('SUBTRACT',k.op('FRACT',k.op('ADD',k.op('DIVIDE',v_,sz),oy)),.5);d=k.op('SQRT',k.op('ADD',k.op('MULTIPLY',a,a),k.op('MULTIPLY',b,b)));return k.op('MULTIPLY',k.rng(d,r0-.03,r0),k.rng(d,r1+.03,r1))
p=k.op('MAXIMUM',cell(.024,.24,.32),cell(.024,-.1,.10));p=k.op('MAXIMUM',p,cell(.024,-.1,.09,.5,.5));p=k.op('MAXIMUM',p,cell(.008,-.1,.10));base=(.34,.022,.016) if id_=='w' else (.045,.07,.15);c=k.mix(p,base,(.68,.62,.53));c=k.mix(k.rng(k.noise(16,7,ro=.65),.4,.72,0,.5),c,k.hsv(c,.5,.6,1.15));put(o,k.done(c,.88,k.noise(1400,2),.0004,dust=.9,low=0.),16000)
for o in list(bpy.data.objects):
    if o not in OUT:bpy.data.objects.remove(o)
for o in OUT:o.hide_render=False;o.hide_set(False)
bpy.ops.wm.save_as_mainfile(filepath=f'/root/hum/out/{id_}_s3.blend');print('OK3',round(time.time()-t0,1))
