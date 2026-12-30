import json,time
from human import *
import bmesh, numpy as np
from mathutils.bvhtree import BVHTree
SP=json.load(open('/root/hum/people.json'))
KEEP=['pelvis','spine_01','spine_02','spine_03','neck_01','head']+[a+s for s in('_l','_r') for a in('clavicle','upperarm','lowerarm','hand','thigh','calf','foot')]
def tex(a,kind):
    'colour, normal picture and flat colour of an asset, from its own material file'
    f=glob.glob(a+'/*.mhmat')[0];d=n=None;c=None
    for l in open(f,errors='ignore'):
        p=l.split()
        if len(p)>1 and p[0].lower()=='diffusetexture':d=os.path.join(a,p[1])
        if len(p)>1 and p[0].lower()=='normalmaptexture':n=os.path.join(a,p[1])
        if len(p)>3 and p[0].lower()=='diffusecolor':c=[float(x) for x in p[1:4]]
    return d if d and os.path.exists(d) else None,n if n and os.path.exists(n) and 'obj' not in n else None,c
def mat(name,img=None,nrm=None,tint=(1,1,1),rough=.8,mix=0,color=(.5,.5,.5),mask=0,alpha=False,gam=1,dust=0,sat=1,led=0,scale=0):
    '''every material carries four pictures to bake: colour, alpha, roughness+mask, and its normal'''
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;N.clear()
    out=N.new('ShaderNodeOutputMaterial');uv=N.new('ShaderNodeUVMap');uv.uv_map='src'
    col=N.new('ShaderNodeRGB');col.outputs[0].default_value=(*color,1);c=col.outputs[0];al=None
    if img:
        t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(img,check_existing=True);L.new(uv.outputs[0],t.inputs[0]);c=t.outputs[0];al=t.outputs[1]
        if scale:
            mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(scale,)*3;L.new(uv.outputs[0],mp.inputs[0]);L.new(mp.outputs[0],t.inputs[0])
        h=N.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;L.new(c,h.inputs['Color']);g=N.new('ShaderNodeGamma');g.inputs[1].default_value=gam;L.new(h.outputs[0],g.inputs[0]);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L.new(g.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*tint,1);c=mx.outputs[2]
    # playa dust: fine and uneven, thicker near the ground
    geo=N.new('ShaderNodeNewGeometry');sx=N.new('ShaderNodeSeparateXYZ');L.new(geo.outputs['Position'],sx.inputs[0]);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=.55;mr.inputs[2].default_value=0;mr.inputs[3].default_value=.10+dust*.2;mr.inputs[4].default_value=.62+dust*.2;L.new(sx.outputs[2],mr.inputs[0]);nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=14;nz.inputs['Detail'].default_value=6;L.new(geo.outputs['Position'],nz.inputs['Vector']);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(mr.outputs[0],mu.inputs[0]);p=N.new('ShaderNodeMapRange');p.inputs[1].default_value=.35;p.inputs[2].default_value=.65;p.inputs[3].default_value=.35;p.inputs[4].default_value=1.15;L.new(nz.outputs['Fac'],p.inputs[0]);L.new(p.outputs[0],mu.inputs[1])
    k=N.new('ShaderNodeMath');k.operation='MULTIPLY';L.new(mu.outputs[0],k.inputs[0]);k.inputs[1].default_value=0 if name in('eyes','led','lens') else (.35 if name in('skin','hair','brow') else 1);d=N.new('ShaderNodeMix');d.data_type='RGBA';L.new(k.outputs[0],d.inputs[0]);L.new(c,d.inputs[6]);d.inputs[7].default_value=(.50,.41,.31,1)
    em=N.new('ShaderNodeEmission');L.new(d.outputs[2],em.inputs[0]);ea=N.new('ShaderNodeEmission');
    if alpha and al:L.new(al,ea.inputs[0])
    else:ea.inputs[0].default_value=(1,1,1,1)
    er=N.new('ShaderNodeEmission');er.inputs[0].default_value=(rough,mask,0,1)
    df=N.new('ShaderNodeBsdfDiffuse')
    if nrm:
        ti=N.new('ShaderNodeTexImage');ti.image=bpy.data.images.load(nrm,check_existing=True);ti.image.colorspace_settings.name='Non-Color';L.new(uv.outputs[0],ti.inputs[0]);nm=N.new('ShaderNodeNormalMap');nm.uv_map='src';L.new(ti.outputs[0],nm.inputs['Color']);L.new(nm.outputs[0],df.inputs['Normal'])
    else:
        # weave and creases for what came without a normal picture
        if name not in('eyes','led','lens','lash','brow'):
            bn=N.new('ShaderNodeTexNoise');bn.inputs['Scale'].default_value={'skin':260,'hair':60}.get(name,22);bn.inputs['Detail'].default_value=5;L.new(geo.outputs['Position'],bn.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Distance'].default_value={'skin':.0004,'hair':.001}.get(name,.012);bp.inputs['Strength'].default_value=.6;L.new(bn.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],df.inputs['Normal'])
    im=N.new('ShaderNodeTexImage');im.name='BAKE'
    m['o']=[out.name,em.name,ea.name,er.name,df.name];return m
def only(o):
    bpy.ops.object.select_all(action='DESELECT');o.hide_set(False);o.select_set(True);bpy.context.view_layer.objects.active=o
def applied(o,shapes=False):
    'the object as it looks, shape keys and hidden-face masks applied, weights kept'
    only(o)
    if o.data.shape_keys:bpy.ops.object.shape_key_remove(all=True,apply_mix=True)
    for m in list(o.modifiers):
        if 1:bpy.ops.object.modifier_apply(modifier=m.name)
def tris(o):o.data.calc_loop_triangles();return len(o.data.loop_triangles)
def deci(o,n):
    t=tris(o)
    if t>n*1.05:only(o);m=o.modifiers.new('d','DECIMATE');m.ratio=n/t;m.use_collapse_triangulate=True;bpy.ops.object.modifier_apply(modifier='d')
def newmesh(name,v,f,uv=None,bone='head',like=None):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(p) for p in v],[],f);o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);l=me.uv_layers.new(name='src')
    for lp in me.loops:l.data[lp.index].uv=uv[lp.vertex_index] if uv else (v[lp.vertex_index][0]+v[lp.vertex_index][1]*.31,v[lp.vertex_index][2]+v[lp.vertex_index][1]*.43)
    if bone:g=o.vertex_groups.new(name=bone);g.add(range(len(v)),1,'REPLACE')
    me.polygons.foreach_set('use_smooth',[True]*len(f));me.update();return o
def attr(o,shell=0.,led=0.,u=None):
    me=o.data
    for n,x in(('shell',shell),('led',led)):
        a=me.attributes.get(n) or me.attributes.new(n,'FLOAT','POINT');a.data.foreach_set('value',[x]*len(me.vertices))
    a=me.attributes.get('ledu') or me.attributes.new('ledu','FLOAT','POINT')
    if u is not None:a.data.foreach_set('value',u)
def tube(pts,r,closed,name,sides=5):
    'a light strip along points, keeps the weights to be filled in later'
    V=[];F=[];U=[];n=len(pts);d=0
    for i,p in enumerate(pts):
        a=pts[(i-1)%n] if closed or i else p;b=pts[(i+1)%n] if closed or i<n-1 else p;t=(b-a).normalized();s=t.orthogonal().normalized();q=t.cross(s)
        if i:d+=(p-pts[i-1]).length
        for j in range(sides):w=j/sides*math.tau;V.append(p+(s*math.cos(w)+q*math.sin(w))*r);U.append(d)
    for i in range(n if closed else n-1):
        for j in range(sides):F.append((i*sides+j,i*sides+(j+1)%sides,((i+1)%n)*sides+(j+1)%sides,((i+1)%n)*sides+j))
    o=newmesh(name,V,F,bone=None);attr(o,0,1,U);return o
def copyw(src,dst):
    'weights from the nearest part of another mesh'
    only(dst);m=dst.modifiers.new('w','DATA_TRANSFER');m.object=src;m.use_vert_data=True;m.data_types_verts={'VGROUP_WEIGHTS'};m.vert_mapping='POLYINTERP_NEAREST';m.layers_vgroup_select_src='ALL';m.layers_vgroup_select_dst='NAME'
    for g in src.vertex_groups:
        if g.name not in dst.vertex_groups:dst.vertex_groups.new(name=g.name)
    bpy.ops.object.modifier_apply(modifier='w')
def loops(o,minlen=.12):
    'open edges of a mesh as ordered point lists'
    b=bmesh.new();b.from_mesh(o.data);bmesh.ops.remove_doubles(b,verts=b.verts,dist=.0005);E={};
    for e in b.edges:
        if e.is_boundary:
            for v in e.verts:E.setdefault(v.index,[]).append(e.other_vert(v).index)
    b.verts.ensure_lookup_table();out=[];seen=set()
    for s in E:
        if s in seen:continue
        L=[s];seen.add(s);c=s
        while 1:
            n=[x for x in E[c] if x not in seen]
            if not n:break
            c=n[0];seen.add(c);L.append(c)
        P=[b.verts[i].co.copy() for i in L];ln=sum((P[i]-P[i-1]).length for i in range(1,len(P)))
        if ln>minlen:out.append((P,E[L[-1]].count(s)>0 and len(L)>4))
    b.free();return out
def resamp(P,step,closed):
    Q=P+[P[0]] if closed else P;d=[0]
    for i in range(1,len(Q)):d.append(d[-1]+(Q[i]-Q[i-1]).length)
    n=max(4,int(d[-1]/step));o=[]
    for k in range(n if closed else n+1):
        t=d[-1]*k/n;i=max(1,min(len(Q)-1,int(np.searchsorted(d,t))));a=(t-d[i-1])/max(1e-6,d[i]-d[i-1]);o.append(Q[i-1].lerp(Q[i],a))
    for _ in range(3):o=[(o[i-1]+o[i]*2+o[(i+1)%len(o)])/4 if closed or 0<i<len(o)-1 else o[i] for i in range(len(o))]
    return o
def headband(H,ez,z0,z1,off,name,tilt=0,front=None,n=36):
    'a band around the head (and hair), between two heights at the front'
    c=Vector((0,0,0));V=[];F=[];U=[]
    cs=[v for v in H['pts'] if abs(v.z-ez)<.05];c=Vector((0,(min(v.y for v in cs)+max(v.y for v in cs))/2,0))
    for i in range(n):
        w=i/n*math.tau;d=Vector((math.sin(w),-math.cos(w),0));bk=(1-math.cos(w))/2
        for j,z in enumerate((z0,(z0+z1)/2,z1)):
            o=Vector((c.x,c.y,z+tilt*bk));r=0
            for b in H['bvh']:
                h=b.ray_cast(o+d*.3,-d,.3)
                if h[0]:r=max(r,(h[0]-o).dot(d))
            V.append(o+d*((r or .08)+off+(.0025 if j==1 else 0)));U.append((i/n*4,j/2))
        for j in range(2):a=i*3+j;b2=((i+1)%n)*3+j;F.append((a,b2,b2+1,a+1))
    # even out the hair's bumps
    for _ in range(3):V=[(V[(i-3)%len(V)]+V[i]*2+V[(i+3)%len(V)])/4 for i in range(len(V))]
    return newmesh(name,V,F,U)
def person(s):
    t0=time.time();b,P,arm=build(s);bpy.context.view_layer.update();out=[]
    # hands at rest: fingers a little bent, then the fingers become part of the hand
    for q in ('_l','_r'):
        pb=arm.pose.bones;hh=pb['hand'+q].head;nrm=(pb['index_01'+q].head-hh).cross(pb['pinky_01'+q].head-hh).normalized()
        if nrm.z>0:nrm=-nrm
        for f in('index','middle','ring','pinky','thumb'):
            for k in(1,2,3):
                B=pb[f'{f}_0{k}{q}'];d=(B.tail-B.head).normalized();ax=d.cross(nrm)
                if ax.length<.05:continue
                g=math.radians({'index':16,'middle':22,'ring':27,'pinky':30,'thumb':9}[f]);B.matrix=Matrix.Translation(B.head)@Matrix.Rotation(g,4,ax.normalized())@Matrix.Translation(-B.head)@B.matrix;bpy.context.view_layer.update()
    for o in [b]+list(P.values()):applied(o,True)
    ey=P['eyes'];ez=sum((ey.matrix_world@v.co).z for v in ey.data.vertices)/len(ey.data.vertices)
    sk=f"{A}/skins/{s['skin']}";d,n,c=tex(sk,0)
    def put(o,m,shell=0,budget=None,group=None):
        me=o.data
        for g in o.vertex_groups:
            pass
        uv=me.uv_layers[0] if me.uv_layers else me.uv_layers.new(name='src');uv.name='src'
        for x in [l.name for l in me.uv_layers][1:]:me.uv_layers.remove(me.uv_layers[x])
        me.materials.clear();me.materials.append(m);me.polygons.foreach_set('material_index',[0]*len(me.polygons));me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        if 'shell' not in me.attributes:attr(o)
        if shell:me.attributes['shell'].data.foreach_set('value',[shell]*len(me.vertices))
        if budget:deci(o,budget)
        out.append(o);return o
    H={'pts':[v.co.copy() for v in b.data.vertices if v.co.z>ez-.1],'bvh':[BVHTree.FromObject(b,bpy.context.evaluated_depsgraph_get())]}
    if 'hair' in P:H['bvh'].append(BVHTree.FromObject(P['hair'],bpy.context.evaluated_depsgraph_get()))
    full=b.copy();full.data=b.data.copy();bpy.context.scene.collection.objects.link(full)
    # body: the face keeps most of its shape, the rest is thinned out
    only(b);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='DESELECT');bpy.ops.object.mode_set(mode='OBJECT')
    gi={g.index:g.name for g in b.vertex_groups}
    hv=set(v.index for v in b.data.vertices if v.co.z>ez-.115)
    for p in b.data.polygons:p.select=all(i in hv for i in p.vertices)
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.separate(type='SELECTED');bpy.ops.object.mode_set(mode='OBJECT')
    hd=[o for o in bpy.context.selected_objects if o!=b][0]
    skm=mat('skin',d,n,tint=s.get('stint',(1,1,1)),rough=.55,dust=s.get('dirt',0));put(b,skm,budget=s.get('body',2600));put(hd,skm,budget=3000)
    put(ey,mat('eyes',glob.glob(f"{A}/eyes/materials/{s.get('eye','brown')}_eye.png")[0],rough=.12))
    for k,f in(('brow',f"{A}/eyebrows/{s.get('brow','eyebrow001')}"),('lash',f'{A}/eyelashes/eyelashes01')):put(P[k],mat(k,tex(f,0)[0],rough=.9,alpha=True))
    if 'hair' in P:
        if s.get('hairpush'):
            for v in P['hair'].data.vertices:
                k=min(1,max(0,(ez-.10-v.co.z)/.08));v.co.y+=k*(.045 if v.co.y>0 else .0);v.co.x*=1+k*.12*(v.co.y<.02)
        f=f"{A}/hair/{s['hair']}";h=s.get('hairc',{});put(P['hair'],mat('hair',tex(f,0)[0],None if 'norm' in str(tex(f,0)[1]) and 0 else tex(f,0)[1],rough=.5,alpha=True,**h),budget=s.get('hairn',2600))
    for w,opt in s['wear'].items():
        o=P[w];o_=dict(opt);bud=o_.pop('n',1500);fur=o_.pop('fur',0);fat=o_.pop('fat',0);front=o_.pop('open',0);led=o_.pop('led',0);cut=o_.pop('cut',None);sk_=o_.pop('skirt',0)
        f=f'{A}/clothes/{w}';d,n,c=tex(f,0)
        if fat or front or cut:
            bm=bmesh.new();bm.from_mesh(o.data);bm.normal_update()
            if fat:
                nr={v:v.normal.copy() for v in bm.verts}
                for v in bm.verts:v.co+=nr[v]*fat
            mid=(min(v.co.y for v in bm.verts)+max(v.co.y for v in bm.verts))/2-.02
            if front:bmesh.ops.delete(bm,geom=[f for f in bm.faces if abs(f.calc_center_median().x)<front*(.8+.5*max(0,(f.calc_center_median().z-1.0)/.4)) and f.calc_center_median().y<mid+(.04 if f.calc_center_median().z>ez-.3 else 0)],context='FACES')
            if cut:bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().z<cut],context='FACES')
            bm.to_mesh(o.data);bm.free()
        if sk_:
            # cloth hangs between the legs instead of following one or the other
            hz=arm.data.bones['thigh_l'].head_local.z;kz=arm.data.bones['calf_l'].head_local.z;G={n:(o.vertex_groups.get(n) or o.vertex_groups.new(name=n)) for n in('pelvis','thigh_l','thigh_r','calf_l','calf_r')}
            hands=[g.index for g in o.vertex_groups if g.name.startswith(('hand','lowerarm','upperarm'))]
            for v in o.data.vertices:
                if v.co.z>hz+.04 or any(g.group in hands and g.weight>.2 for g in v.groups):continue
                t=min(1,max(0,(hz+.04-v.co.z)/.16));L=min(1,max(0,v.co.x/.17+.5));L=L*L*(3-2*L);c=min(1,max(0,(kz+.06-v.co.z)/.14))*.75;pe=.35*(1-t)+.45*(1-abs(2*L-1))*(1-c)*t
                for g in list(v.groups):o.vertex_groups[g.group].remove([v.index])
                for gn,w_ in(('pelvis',pe),('thigh_l',(1-pe)*L*(1-c)),('thigh_r',(1-pe)*(1-L)*(1-c)),('calf_l',(1-pe)*L*c),('calf_r',(1-pe)*(1-L)*c)):
                    if w_>.004:G[gn].add([v.index],w_,'REPLACE')
        put(o,mat(w,d if not o_.pop('plain',0) else None,n,**o_),shell=fur,budget=bud)
        if led:
            k=0
            for pts,cl in sorted(loops(o),key=lambda q:-len(q[0]))[:led]:
                t=tube([p for p in resamp(pts,.022,cl)],.0042,cl,f'led{w}{k}');copyw(o,t);put(t,mat('led',None,color=(.75,.75,.75),rough=.4));k+=1
    # what people wear on their heads
    if s.get('goggles'):
        up=s['goggles']=='up';z=ez+(.058 if up else 0);st=headband(H,ez,z-.013,z+.013,.003,'strap',tilt=-.01 if up else .008);put(st,mat('strap',None,color=s.get('gcol',(.03,.03,.03)),rough=.9))
        fr=[];V=[];F=[];V2=[];F2=[]
        for sx in(-1,1):
            o=Vector((sx*.034,0,z));y=min((h[0].y for b_ in H['bvh'] for h in [b_.ray_cast(o+Vector((0,-.5,0)),Vector((0,1,0)))] if h[0]),default=-.1);N=16;base=len(V)
            yaw=Matrix.Rotation(sx*-.22,3,'Z');cc=Vector((sx*.034,y-.004,z))
            for ring,(r,q) in enumerate(((.031,.016),(.031,-.012),(.027,-.018),(.024,-.013))):
                for i in range(N):w=i/N*math.tau;V.append(cc+yaw@Vector((math.cos(w)*r*1.12,q,math.sin(w)*r*.92)))
                if ring:
                    for i in range(N):a=base+(ring-1)*N+i;F.append((a,base+(ring-1)*N+(i+1)%N,base+ring*N+(i+1)%N,base+ring*N+i))
            b0=len(V2);V2.append(cc+yaw@Vector((0,-.017,0)))
            for i in range(N):w=i/N*math.tau;V2.append(cc+yaw@Vector((math.cos(w)*.0275,-.0125,math.sin(w)*.0225)))
            for i in range(N):F2.append((b0,b0+1+i,b0+1+(i+1)%N))
        g=newmesh('gog',V,F);put(g,mat('gog',None,color=s.get('gframe',(.25,.16,.08)),rough=.4));g=newmesh('lens',V2,F2);put(g,mat('lens',None,color=s.get('lens',(.02,.03,.05)),rough=.08))
    if s.get('scarf'):
        # a dust scarf over nose and mouth, down to the collar bones
        bm=bmesh.new();bm.from_mesh(full.data);nzv=ez-.028
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if not(ez-.20<f.calc_center_median().z<nzv+max(0,f.calc_center_median().y+.05)*.35)or abs(f.calc_center_median().x)>.10],context='FACES');bm.normal_update()
        for _ in range(45):bmesh.ops.smooth_vert(bm,verts=bm.verts,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
        bm.normal_update();nr={v:v.normal.copy() for v in bm.verts}
        for v in bm.verts:v.co+=nr[v]*(.017+.004*math.sin(v.co.z*160+v.co.x*30))
        me=bpy.data.meshes.new('scarf');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('scarf',me);bpy.context.scene.collection.objects.link(o);copyw(full,o);put(o,mat('scarf',None,color=s['scarf'],rough=.95),budget=700)
    if s.get('furhat'):
        bm=bmesh.new();bm.from_mesh(full.data);cy=sum(v.y for v in H['pts'])/len(H['pts'])
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().z<ez+.035-.05*(f.calc_center_median().y-cy)/.1],context='FACES');bm.normal_update();nr={v:v.normal.copy() for v in bm.verts}
        for v in bm.verts:v.co+=nr[v]*.028
        me=bpy.data.meshes.new('furhat');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('furhat',me);bpy.context.scene.collection.objects.link(o);g=o.vertex_groups.new(name='head');g.add(range(len(me.vertices)),1,'REPLACE');put(o,mat('furhat',None,color=s['furhat'],rough=.95,mask=1),shell=1,budget=260)
    if s.get('band'):
        o=headband(H,ez,ez+.045,ez+.085,.010,'band');put(o,mat('band',None,color=s['band'],rough=.95))
    if s.get('ledband'):
        c=headband(H,ez,ez+.05,ez+.056,.005,'x');pts=[c.data.vertices[i*3+1].co.copy() for i in range(36)];bpy.data.objects.remove(c);t=tube(pts,.004,True,'lb');g=t.vertex_groups.new(name='head');g.add(range(len(t.data.vertices)),1,'REPLACE');put(t,mat('led',None,color=(.75,.75,.75)))
    bpy.data.objects.remove(full)
    # one mesh, one picture
    for o in out:
        o.modifiers.clear();o.parent=None
    only(out[0])
    for o in out:o.select_set(True)
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);bpy.ops.object.join();o=bpy.context.object;o.name=s['id'];me=o.data
    J={}
    aw=arm.matrix_world
    for b_ in KEEP:J[b_]=[list(aw@arm.data.bones[b_].head_local),list(aw@arm.data.bones[b_].tail_local)]
    # only the bones that are kept
    par={x.name:x.parent.name if x.parent else None for x in arm.data.bones};W=np.zeros((len(me.vertices),len(KEEP)),np.float32);nm={}
    for g in o.vertex_groups:
        k=g.name
        while k and k not in KEEP:k=par.get(k) if k in par else None
        if g.name in par or g.name in KEEP:nm[g.index]=KEEP.index(k or 'pelvis')
    for v in me.vertices:
        for g in v.groups:
            if g.group in nm:W[v.index,nm[g.group]]+=g.weight
    print('unweighted',int((W.sum(1)<.01).sum()));W[W.sum(1)<.01,5]=1
    ix=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,ix,1);w/=w.sum(1,keepdims=True)
    o.vertex_groups.clear()
    for k in KEEP:o.vertex_groups.new(name=k)
    for i in range(len(ix)):
        for k in range(4):
            if w[i,k]>.004:o.vertex_groups[int(ix[i,k])].add([i],float(w[i,k]),'REPLACE')
    uv=me.uv_layers.new(name='atlas');
    for l,q in zip(uv.data,me.uv_layers['src'].data):l.uv=q.uv
    me.uv_layers.active=uv
    # the size each part gets in the picture: faces first
    # each island is scaled to its real size, then by how much it matters
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.object.mode_set(mode='OBJECT')
    uv=me.uv_layers['atlas'];mn=[m.name.split('.')[0] for m in me.materials]
    for p in me.polygons:
        z=sum(me.vertices[i].co.z for i in p.vertices)/len(p.vertices);n_=mn[p.material_index];k=1.
        if n_=='skin' and z>ez-.13:k=2.1
        elif n_=='skin':k=.8
        elif n_=='eyes':k=1.6
        elif n_=='hair':k=.8
        elif n_ in('led','strap','band'):k=.25
        elif n_ in('gog','lens'):k=1.
        for li in p.loop_indices:uv.data[li].uv*=k
    # islands of the skin that cross the neck line would tear, so split them there
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(rotate=True,scale=True,margin=.003,shape_method='CONCAVE');bpy.ops.object.mode_set(mode='OBJECT')
    print('packed',tris(o),round(time.time()-t0,1));return o,J,ez
def bake(o,s,size=2048):
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=1;sc.cycles.use_denoising=False;sc.render.bake.margin=10;sc.render.bake.use_selected_to_active=False;only(o);o.data.uv_layers.active=o.data.uv_layers['atlas'];o.data.uv_layers['src'].active_render=True;R={}
    for pas,ty in(('col','EMIT'),('alpha','EMIT'),('rough','EMIT'),('nrm','NORMAL'),('ao','AO')):
        im=bpy.data.images.new(pas,size,size,float_buffer=False);im.colorspace_settings.name='sRGB' if pas=='col' else 'Non-Color'
        for m in o.data.materials:
            N=m.node_tree.nodes;q=m['o'];out=N[q[0]];sh=N[q[{'col':1,'alpha':2,'rough':3,'nrm':4,'ao':4}[pas]]];m.node_tree.links.new(sh.outputs[0],out.inputs[0]);N['BAKE'].image=im;N.active=N['BAKE']
        sc.cycles.samples=10 if pas=='ao' else 1
        bpy.ops.object.bake(type=ty);im.filepath_raw=f"/root/hum/out/{s['id']}_{pas}.png";im.file_format='PNG';im.save()
def export(o,J,ez,s):
    'raw arrays for the page'
    me=o.data;L=[];src=o
    for lod,n in enumerate((None,2600,700)):
        x=src.copy();x.data=src.data.copy();bpy.context.scene.collection.objects.link(x)
        if n:
            # far shapes: no lashes, thin lights stay
            bm=bmesh.new();bm.from_mesh(x.data);mn=[m.name.split('.')[0] for m in x.data.materials];kill={'lash'} if lod==1 else {'lash','brow','strap','led','lens'};bmesh.ops.delete(bm,geom=[f for f in bm.faces if mn[f.material_index] in kill],context='FACES');bm.to_mesh(x.data);bm.free();deci(x,n)
        me=x.data;me.calc_loop_triangles();nl=len(me.loops);uv=np.empty(nl*2,np.float32);me.uv_layers['atlas'].data.foreach_get('uv',uv);uv=uv.reshape(-1,2);vi=np.empty(nl,np.int32);me.loops.foreach_get('vertex_index',vi)
        cn=np.empty(nl*3,np.float32);me.corner_normals.foreach_get('vector',cn);cn=cn.reshape(-1,3);co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
        at={k:np.empty(len(me.vertices),np.float32) for k in('shell','led','ledu')}
        for k in at:me.attributes[k].data.foreach_get('value',at[k])
        W=np.zeros((len(me.vertices),len(KEEP)),np.float32)
        for v in me.vertices:
            for g in v.groups:W[v.index,g.group]=g.weight
        ix=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,ix,1);w/=np.maximum(w.sum(1,keepdims=True),1e-6)
        key=np.concatenate([vi[:,None],np.round(uv*8192).astype(np.int32),np.round(cn*20).astype(np.int32)],1);_,first,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);inv=inv.ravel()
        t=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('loops',t);v=vi[first]
        np.savez(f"/root/hum/out/{s['id']}_{lod}.npz",pos=co[v],nor=cn[first],uv=uv[first],ix=ix[v],w=w[v],shell=at['shell'][v],led=at['led'][v],ledu=at['ledu'][v],tri=inv[t]);print('lod',lod,len(first),len(t)//3)
        bpy.data.objects.remove(x)
    json.dump({'joints':J,'eye':ez},open(f"/root/hum/out/{s['id']}.json",'w'))
if __name__=='__main__':
    os.makedirs('/root/hum/out',exist_ok=True)
    import traceback
    try:
        s=[p for p in SP if p['id']==sys.argv[1]][0]
        o,J,ez=person(s);bake(o,s,int(sys.argv[2]) if len(sys.argv)>2 else 2048);export(o,J,ez,s);bpy.ops.wm.save_as_mainfile(filepath=f"/root/hum/out/{s['id']}.blend",compress=True);print('DONE',flush=True)
    except BaseException:traceback.print_exc();sys.stderr.flush()
    sys.stdout.flush();os._exit(0)
