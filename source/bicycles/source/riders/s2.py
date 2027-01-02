# s2.py <w|m>: into the saddle. Bones come from the page's own riding pose, cloth falls into folds on the way -> out/<id>_s2.blend
import bpy,sys,json,math,time;sys.path[:0]=['/root/hum/hero']
import numpy as np
from mathutils import *
from spec import *
id_=sys.argv[1];t0=time.time();bpy.ops.wm.open_mainfile(filepath=f'/root/hum/out/{id_}_s1.blend');sc=bpy.context.scene;VL=bpy.context.view_layer
for o in list(bpy.data.objects):
    if o.type in('LIGHT','CAMERA') or o.name.startswith('Cylinder'):bpy.data.objects.remove(o)
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0];part={o['part']:o for o in bpy.data.objects if 'part' in o};body=part['body']
P=json.load(open(f'/root/hum/out/pose_{id_}_b.json'));RE=json.load(open(f'/root/hum/out/{id_}_rest.json'))['rest']
C=Matrix(((0,-1,0),(0,0,1),(-1,0,0)));Ci=C.transposed();toB=lambda v:Ci@Vector(v)   # page <-> Blender
aw=arm.matrix_world;awi=aw.inverted();pb=arm.pose.bones
def key(f):
    for b in pb:
        b.rotation_mode='QUATERNION'
        for c in('location','rotation_quaternion'):b.keyframe_insert(c,frame=f)
F0,F1,F2=1,40,58
key(F0);M={}
order=sorted(range(20),key=lambda i:len(pb[KEEP[i]].parent_recursive))
for i in order:
    b=pb[KEEP[i]];x,y,z,w=P['q'][i];R=Ci@Quaternion((w,x,y,z)).to_matrix()@C;T=Matrix.Translation(toB(P['j'][i]))@R.to_4x4()@Matrix.Translation(-toB(RE[i]));M[i]=T
    b.matrix=awi@T@aw@b.bone.matrix_local;VL.update()
# feet and hands keep their place even when the limbs are a millimetre off
key(F1);json.dump({str(k):[list(r) for r in v] for k,v in M.items()},open(f'/root/hum/out/{id_}_M.json','w'))
for o in part.values():
    for m in o.modifiers:
        if m.type=='ARMATURE':m.use_deform_preserve_volume=True
def only(o):
    bpy.ops.object.select_all(action='DESELECT');o.hide_set(False);o.select_set(True);VL.objects.active=o
def freeze(o,skip=()):
    only(o)
    if o.data.shape_keys:bpy.ops.object.shape_key_remove(all=True,apply_mix=True)
    for m in list(o.modifiers):
        if m.type in skip:o.modifiers.remove(m)
        elif m.type!='ARMATURE':bpy.ops.object.modifier_apply(modifier=m.name)
# the whole body, also what clothes hide, is what the cloth lies on
freeze(body,())if 0 else None
col=body.copy();col.data=body.data.copy();sc.collection.objects.link(col);col.name='col';only(col)
if col.data.shape_keys:bpy.ops.object.shape_key_remove(all=True,apply_mix=True)
hv=col.vertex_groups.get('body');
for m in list(col.modifiers):
    if m.type=='MASK' and m.name!='Hide helpers' and 'helper' not in m.name.lower():col.modifiers.remove(m)
    elif m.type=='MASK':bpy.ops.object.modifier_apply(modifier=m.name)
print('col',len(col.data.vertices),[m.type for m in col.modifiers],[ (m.name,m.type) for m in body.modifiers])
col.modifiers.new('c','COLLISION');col.collision.thickness_outer=.004;col.collision.thickness_inner=.02;col.collision.cloth_friction=12;col.hide_render=True
sims={'w':{'toigo_keyhole_tank_top':dict(sub=2,pin=.25,air=1,mass=.18,bend=.12,ten=12,hold=lambda c,o:.9 if c.z>TOP-.03 else 0)},
 'm':{'male_worksuit01':dict(sub=1,pin=.35,mass=.3,bend=2,ten=22,hold=None)}}[id_]
for n,q in sims.items():
    o=part[n];freeze(o);only(o)
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=.0009);bpy.ops.object.mode_set(mode='OBJECT')
    m=o.modifiers.new('s','SUBSURF');m.levels=q['sub'];m.render_levels=q['sub'];m.boundary_smooth='PRESERVE_CORNERS';bpy.ops.object.modifier_move_to_index(modifier='s',index=0);bpy.ops.object.modifier_apply(modifier='s')
    g=o.vertex_groups.new(name='pin');me=o.data
    # islands: small ones (buttons, buckles, straps) are carried, large ones fall
    import bmesh;bm=bmesh.new();bm.from_mesh(me);bm.verts.ensure_lookup_table();isl=[-1]*len(bm.verts);sz=[]
    for v in bm.verts:
        if isl[v.index]>=0:continue
        k=len(sz);st=[v];isl[v.index]=k;c=0
        while st:
            a=st.pop();c+=1
            for e in a.link_edges:
                b=e.other_vert(a)
                if isl[b.index]<0:isl[b.index]=k;st.append(b)
        sz.append(c)
    print(n,len(me.vertices),'islands',sorted(sz)[::-1][:12])
    TEE=[0]*len(me.vertices)
    if n=='male_worksuit01':
        k=[i for i,c in enumerate(sz) if c>max(sz)*.3];zm={i:np.mean([me.vertices[j].co.z for j in range(len(isl)) if isl[j]==i]) for i in k};t=max(zm,key=zm.get);TEE=[int(x==t) for x in isl];print('tee',zm)
    TOP=max((o.matrix_world@v.co).z for v in me.vertices)
    for v in me.vertices:
        big=sz[isl[v.index]]>max(sz)*.3;w=(q['pin'] if n!='male_worksuit01' or not TEE[v.index] else .12) if big else 1
        if big and q['hold']:w=max(w,q['hold'](o.matrix_world@v.co,o))
        g.add([v.index],w,'REPLACE')
    bm.free()
    m=o.modifiers.new('cloth','CLOTH');s=m.settings;s.quality=7;s.mass=q['mass'];s.tension_stiffness=s.compression_stiffness=q['ten'];s.shear_stiffness=q['ten']*.5;s.bending_stiffness=q['bend'];s.tension_damping=s.compression_damping=8;s.vertex_group_mass='pin';s.pin_stiffness=1;s.air_damping=2
    m.collision_settings.distance_min=.004;m.collision_settings.collision_quality=3;m.collision_settings.use_self_collision=False;m.point_cache.frame_start=F0;m.point_cache.frame_end=F2
    if 'shrink' in q:s.shrink_min=q['shrink']
for f in range(F0,F2+1):sc.frame_set(f)
print('sim',round(time.time()-t0,1))
body.modifiers[:] if 0 else None
m=body.modifiers.new('cs','CORRECTIVE_SMOOTH');m.iterations=6;m.factor=.5;m.use_only_smooth=True;m.rest_source='ORCO'
body.modifiers.remove(m)
bpy.ops.wm.save_as_mainfile(filepath=f'/root/hum/out/{id_}_s2.blend')
exec(open('/root/hum/hero/shot.py').read())
shoot(f'/tmp/s2{id_}',[(35,1.05,3.4,.2),(-60,1.1,3.4,.2),(150,1.15,3.4,.2)],460,620);print('OK2',round(time.time()-t0,1))
