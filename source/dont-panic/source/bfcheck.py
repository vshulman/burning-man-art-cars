import bpy,sys,math
from mathutils import Vector as V
bpy.ops.wm.open_mainfile(filepath='out/dontpanic_raw.blend'); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=10; sc.cycles.use_denoising=False
for m in bpy.data.materials:
    if not m.node_tree: continue
    nt=m.node_tree; b=nt.nodes.get('Principled BSDF'); o=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0]
    g=nt.nodes.new('ShaderNodeNewGeometry'); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,0,0,1); x=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(g.outputs['Backfacing'],x.inputs[0]); nt.links.new(b.outputs[0],x.inputs[1]); nt.links.new(e.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],o.inputs[0]); b.inputs['Emission Strength'].default_value=.3
    if m.name.split('.')[0] in('paint','dpduct','cloth','wood','alu','steel','matte') and 'dp' not in m.name[:0]:
        t=nt.nodes.new('ShaderNodeVertexColor'); t.layer_name='tint'; c=b.inputs['Base Color']
        for l in list(c.links): nt.links.remove(l)
        nt.links.new(t.outputs[0],c)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.6,.7,1); w.node_tree.nodes['Background'].inputs[1].default_value=.8
s=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); s.data.energy=3; s.rotation_euler=(.7,-.3,.4) ; sc.collection.objects.link(s)
bpy.ops.mesh.primitive_plane_add(size=80)
c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera=c; sc.render.resolution_x=1100; sc.render.resolution_y=720
for i,(p,t,l) in enumerate([((9,-9.5,2.0),(0,0,2.1),34),((0,-15,2.2),(0,0,2.2),42),((8.5,7,3.4),(.6,0,2.2),34),((-9,6,4.5),(-.8,0,2.4),34),((5.5,-4.2,2.6),(2.3,-.3,2.4),30),((-6.5,-7,6),(-.5,0,2.8),34)]):
    if len(sys.argv)>1 and str(i) not in sys.argv[1]: continue
    c.location=p; c.data.lens=l; c.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'/root/work/out/bf{i}.png'; bpy.ops.render.render(write_still=True)
