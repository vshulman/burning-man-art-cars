# renders the model through the two photos' own cameras
import bpy,sys,numpy as np; sys.path.insert(0,'/root/work')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import fit
from mathutils import Matrix,Vector as V
q=np.load('/root/work/cams.npy'); w=sys.argv[1]
bpy.ops.wm.open_mainfile(filepath='out/bull_raw.blend'); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=20; sc.cycles.use_denoising=False
W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.9,1); W.node_tree.nodes['Background'].inputs[1].default_value=.7
for o in sc.objects:
    if o.type=='MESH' and o.data.color_attributes.get('tint'):
        m=o.data.materials[0]; nt=m.node_tree; b=nt.nodes['Principled BSDF']
        if nt.nodes.get('TT'): continue
        a=nt.nodes.new('ShaderNodeAttribute'); a.name='TT'; a.attribute_name='tint'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; i=b.inputs['Base Color']
        if i.links: nt.links.new(i.links[0].from_socket,mx.inputs[6])
        else: mx.inputs[6].default_value=i.default_value
        nt.links.new(a.outputs[0],mx.inputs[7]); nt.links.new(mx.outputs[2],i)
bpy.ops.mesh.primitive_plane_add(size=300); g=bpy.data.materials.new('g'); g.use_nodes=True; g.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.4,.33,.26,1); bpy.context.object.data.materials.append(g)
s=bpy.data.lights.new('s','SUN'); s.energy=2.5; s.angle=.05; so=bpy.data.objects.new('s',s); sc.collection.objects.link(so)
P,p=(fit.A,q[2:9]) if w=='A' else (fit.B,q[9:16]); 
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); sc.camera=co; X,Y=P['sz']; c.sensor_fit='HORIZONTAL'; c.sensor_width=36; c.clip_end=500
if w in 'AB':
    f,C,fw,r,u=fit.cam(p); c.lens=f/X*36; co.matrix_world=Matrix.Translation(C)@Matrix((r,u,-fw)).transposed().to_4x4(); k=1 if w=='A' else 1.6; sc.render.resolution_x=int(X*k); sc.render.resolution_y=int(Y*k); d=V(fw)
else:
    e=[float(a) for a in w.split(',')]; co.location=e[:3]; d=(V(e[3:6])-V(e[:3])).normalized(); co.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); c.lens=e[6] if len(e)>6 else 45; sc.render.resolution_x=900; sc.render.resolution_y=700
so.rotation_euler=(Matrix.Rotation(.5,3,'Z')@(d+V((0,0,-.6)))).to_track_quat('-Z','Y').to_euler(); sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=.2
sc.render.filepath='/tmp/c/r_'+sys.argv[2]+'.png'; bpy.ops.render.render(write_still=True)
