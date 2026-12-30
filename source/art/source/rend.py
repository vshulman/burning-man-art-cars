# quick look at a raw .blend: python rend.py name view(az,el,dist,tx,ty,tz,fov) out
import bpy,sys,math
from mathutils import Vector as V
f,out=sys.argv[1],sys.argv[2];bpy.ops.wm.open_mainfile(filepath=f);sc=bpy.context.scene
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.68,.9,1);w.node_tree.nodes['Background'].inputs[1].default_value=.8
l=bpy.data.lights.new('s','SUN');l.energy=3.5;l.angle=.01;o=bpy.data.objects.new('s',l);o.rotation_euler=(.9,.2,.6);sc.collection.objects.link(o)
bpy.ops.mesh.primitive_plane_add(size=900);g=bpy.context.object;m=bpy.data.materials.new('g');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.6,.52,.42,1);g.data.materials.append(m)
for m in bpy.data.materials:
    pass
for o in sc.objects:
    if o.type=='MESH' and 'tint' in o.data.color_attributes:
        for m in o.data.materials:
            nt=m.node_tree;b=nt.nodes['Principled BSDF']
            if nt.nodes.get('TT'):continue
            a=nt.nodes.new('ShaderNodeVertexColor');a.name='TT';a.layer_name='tint';mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1
            i=b.inputs['Base Color']
            if i.is_linked:nt.links.new(i.links[0].from_socket,mx.inputs[6])
            else:mx.inputs[6].default_value=i.default_value
            nt.links.new(a.outputs[0],mx.inputs[7]);nt.links.new(mx.outputs[2],i)
sc.render.engine='CYCLES';sc.cycles.samples=12;sc.cycles.use_denoising=True;sc.view_settings.view_transform='AgX'
sc.render.resolution_x,sc.render.resolution_y=640,640;cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc.collection.objects.link(cam);sc.camera=cam
from PIL import Image
ims=[]
for i,v in enumerate(sys.argv[3:]):
    az,el,d,x,y,z,fv=map(float,v.split(','));t=V((x,y,z));a,e=math.radians(az),math.radians(el);cam.location=t+V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))*d;cam.rotation_euler=(t-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.angle=math.radians(fv);cam.data.clip_end=2000
    sc.render.filepath=f'/tmp/r{i}.png';bpy.ops.render.render(write_still=True);ims.append(Image.open(f'/tmp/r{i}.png').convert('RGB'))
S=Image.new('RGB',(640*len(ims),640));[S.paste(m,(640*i,0)) for i,m in enumerate(ims)];S.save(out)
