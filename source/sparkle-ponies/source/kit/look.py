# picture of a finished pony from its .blend : look.py id
import bpy,sys,math,os
i=sys.argv[1];bpy.ops.wm.open_mainfile(filepath=f'/root/hum/pony/out/{i}.blend');sc=bpy.context.scene
for o in list(bpy.data.objects):
    if o.name!=i:bpy.data.objects.remove(o)
o=bpy.data.objects[i];m=bpy.data.materials.new('f');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'/root/hum/pony/out/{i}_col.png');u=N.new('ShaderNodeUVMap');u.uv_map='atlas';L.new(u.outputs[0],t.inputs[0]);b=N['Principled BSDF'];L.new(t.outputs[0],b.inputs['Base Color']);al=N.new('ShaderNodeTexImage');al.image=bpy.data.images.load(f'/root/hum/pony/out/{i}_alpha.png');L.new(u.outputs[0],al.inputs[0]);L.new(al.outputs[0],b.inputs['Alpha']);o.data.materials.clear();o.data.materials.append(m);o.data.polygons.foreach_set('material_index',[0]*len(o.data.polygons))
sc.render.engine='CYCLES';sc.cycles.samples=6;sc.cycles.use_denoising=True;sc.render.resolution_x=420;sc.render.resolution_y=800;sc.render.resolution_percentage=100;sc.render.threads_mode='FIXED';sc.render.threads=1
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.9,1);l=bpy.data.lights.new('s','SUN');l.energy=3;x=bpy.data.objects.new('s',l);sc.collection.objects.link(x);x.rotation_euler=(.9,0,.6);c=bpy.data.cameras.new('c');c.lens=72;x=bpy.data.objects.new('c',c);sc.collection.objects.link(x);sc.camera=x
for k,a in enumerate((.45,2.5)):x.location=(4.6*math.sin(a),-4.6*math.cos(a),1.05);x.rotation_euler=(math.pi/2-.02,0,a);sc.render.filepath=f'/root/hum/pony/out/{i}_v{k}.png';bpy.ops.render.render(write_still=True)
c.lens=260;a=.6;x.location=(4.6*math.sin(a),-4.6*math.cos(a),1.7);x.rotation_euler=(math.pi/2-.01,0,a);sc.render.resolution_y=420;sc.render.filepath=f'/root/hum/pony/out/{i}_v2.png';bpy.ops.render.render(write_still=True)
os._exit(0)
