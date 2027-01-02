# python3 look.py beater side|q34|front|rear|... out.png  (backfaces show bright magenta with BF=1)
import bpy,sys,os,math
from mathutils import Vector as V
W,view,out=sys.argv[1:4]; bpy.ops.wm.open_mainfile(filepath=os.path.abspath(f'out/{W}_raw.blend')); sc=bpy.context.scene
cams=dict(side=((0,-6,.75),(0,0,.52),1.95),left=((0,6,.75),(0,0,.52),1.95),q34=((3.2,-4.2,1.7),(0,0,.55),1.95),rq=((-3.4,-3.6,1.9),(-.05,0,.6),1.95),front=((6,-.9,1.2),(0,0,.6),1.4),
 bars=((2.2,-2.6,2.2),(.33,0,.95),.85),seat=((-1.6,-3,1.9),(-.35,0,.80),.95),drive=((-.2,-4,.9),(-.25,0,.34),.95),fwheel=((1.6,-3.4,.9),(.50,0,.38),.9),rlow=((-2.6,2.9,1.0),(-.40,0,.38),.95))
p,t,s=cams[view]; c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); o.location=p; o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler(); c.type='ORTHO'; c.ortho_scale=s; sc.camera=o
if os.environ.get('BF'):
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        n=m.node_tree; O=[x for x in n.nodes if x.type=='OUTPUT_MATERIAL'][0]; L=O.inputs['Surface'].links[0].from_socket; g=n.nodes.new('ShaderNodeNewGeometry'); e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,0,1,1); e.inputs[1].default_value=3; x=n.nodes.new('ShaderNodeMixShader'); n.links.new(g.outputs['Backfacing'],x.inputs[0]); n.links.new(L,x.inputs[1]); n.links.new(e.outputs[0],x.inputs[2]); n.links.new(x.outputs[0],O.inputs['Surface'])
for m in bpy.data.materials:
    if m.use_nodes and not os.environ.get('BF'):
        n=m.node_tree; b=n.nodes.get('Principled BSDF')
        if not b: continue
        i=b.inputs['Base Color']; x=n.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; a=n.nodes.new('ShaderNodeVertexColor'); a.layer_name='tint'; A=[q for q in x.inputs if q.name=='A' and q.type=='RGBA'][0]; B=[q for q in x.inputs if q.name=='B' and q.type=='RGBA'][0]
        if i.links: n.links.new(i.links[0].from_socket,A)
        else: A.default_value=i.default_value
        n.links.new(a.outputs[0],B); n.links.new([q for q in x.outputs if q.type=='RGBA'][0],i)
bpy.ops.mesh.primitive_plane_add(size=60); pm=bpy.data.materials.new('pl'); pm.use_nodes=True; b=pm.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.52,.46,.38,1); b.inputs['Roughness'].default_value=.95; bpy.context.object.data.materials.append(pm)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.74,.95,1); w.node_tree.nodes['Background'].inputs[1].default_value=.75
l=bpy.data.lights.new('s','SUN'); l.energy=3.6; l.angle=.01; l.color=(1,.93,.82); lo=bpy.data.objects.new('s',l); lo.rotation_euler=(math.radians(48),0,math.radians(28)); sc.collection.objects.link(lo)
sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.cycles.use_denoising=True; sc.render.resolution_x=1100; sc.render.resolution_y=800; sc.view_settings.view_transform='AgX'; sc.render.threads_mode='FIXED'; sc.render.threads=max(1,os.cpu_count()//4); sc.render.filepath=os.path.abspath(out); bpy.ops.render.render(write_still=True)
