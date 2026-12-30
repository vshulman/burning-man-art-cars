# renders the model from the two photo cameras, or free views, for comparison
import bpy,sys,math; sys.path.insert(0,'/root/work')
from mathutils import Vector as V, Matrix
src,out,views=sys.argv[1],sys.argv[2],sys.argv[3].split(','); spp=int(sys.argv[4]) if len(sys.argv)>4 else 24
bpy.ops.wm.open_mainfile(filepath=src); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.view_settings.view_transform='AgX'
for m in bpy.data.materials:
    if 'Principled BSDF' not in m.node_tree.nodes: continue
    nt=m.node_tree; i=nt.nodes['Principled BSDF'].inputs[0]
    a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name='tint'; x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1
    if i.links: nt.links.new(i.links[0].from_socket,x.inputs[6])
    else: x.inputs[6].default_value=i.default_value
    nt.links.new(a.outputs[0],x.inputs[7]); nt.links.new(x.outputs[2],i)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; sk=nt.nodes.new('ShaderNodeTexSky'); sk.sun_elevation=math.radians(48); sk.sun_rotation=math.radians(60); sk.sun_disc=True; nt.links.new(sk.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.05
bpy.ops.mesh.primitive_plane_add(size=300); g=bpy.context.object; m=bpy.data.materials.new('g'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.52,.40,.24,1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=1; g.data.materials.append(m)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam; cam.data.sensor_fit='HORIZONTAL'
from camfit import C1,C2
VW={'back':((-9.5,3.4,2.0),(-2.6,0,.95),40),'rear':((-9,-.8,1.7),(-3,0,.95),45),'cock':((2.9,2.6,2.6),(.9,0,.6),36),'fr':((8.6,-.6,1.9),(1.5,0,.95),45),'tb':((-.2,3.6,2.9),(-1.95,.2,2.1),50),'hood':((3.6,2.2,2.2),(-.4,.1,1.45),50),'right':((0,-10.5,1.5),(0,0,1.2),40),'fend':((5.6,3.6,1.3),(3.5,.6,.6),50),'top':((.5,3,8.5),(0,0,.5),34),'susp':((5.8,1.0,1.7),(3.5,0,.6),45)}
for n in views:
    if n in('p1','p2'):
        c=C1 if n=='p1' else C2; x,y,z,yaw,pit,rol,f,W,H=c; F=V((math.cos(pit)*math.cos(yaw),math.cos(pit)*math.sin(yaw),math.sin(pit))); R=V((math.sin(yaw),-math.cos(yaw),0)); U=R.cross(F); R,U=R*math.cos(rol)+U*math.sin(rol),U*math.cos(rol)-R*math.sin(rol)
        cam.matrix_world=Matrix.Translation((x,y,z))@Matrix((R,U,-F)).transposed().to_4x4(); cam.data.lens=36*f/W; sc.render.resolution_x=int(W); sc.render.resolution_y=int(H); sc.render.resolution_percentage=60
        sc.render.use_border=sc.render.use_crop_to_border=True; b=(220/2576,2220/2576,1-1390/1932,1-660/1932) if n=='p1' else (140/1932,1660/1932,1-1840/2576,1-960/2576); sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=b
    else:
        p,t,l=VW[n]; cam.location=p; cam.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler(); cam.data.lens=l; sc.render.use_border=False; sc.render.resolution_x,sc.render.resolution_y,sc.render.resolution_percentage=1100,700,100
    sc.render.filepath=f'{out}_{n}.png'; bpy.ops.render.render(write_still=True)
