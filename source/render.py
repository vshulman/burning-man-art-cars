import bpy,sys,math
from mathutils import Vector as V
a=sys.argv[1:]; src,out,views,spp,W,Ht=a[0],a[1],a[2].split(','),int(a[3]),int(a[4]),int(a[5])
bpy.ops.wm.open_mainfile(filepath=src); sc=bpy.context.scene
sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.render.resolution_x=W; sc.render.resolution_y=Ht; sc.view_settings.view_transform='AgX'
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; sk=nt.nodes.new('ShaderNodeTexSky')
try: sk.sky_type='MULTIPLE_SCATTERING'
except: pass
sk.sun_elevation=math.radians(14); sk.sun_rotation=math.radians(130); sk.sun_disc=True; nt.links.new(sk.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.12
bpy.ops.mesh.primitive_plane_add(size=200); g=bpy.context.object; m=bpy.data.materials.new('g'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.55,.46,.36,1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=1; g.data.materials.append(m)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam
VW={'q3':((6.0,-4.6,2.0),(.1,0,1.55),50),'lq':((3.4,5.8,1.9),(-.1,0,1.5),50),'side':((0,9,1.7),(0,0,1.5),50),'q':((6.2,5.2,2.2),(.15,0,1.5),50),'front':((8.5,.6,1.7),(0,0,1.5),50),'back':((-6.3,-5,2.6),(0,0,1.5),50),'cock':((2.6,2.6,2.5),(.5,0,1.2),40),'head':((4.0,-2.4,1.9),(1.6,0,1.3),60),'close':((1.2,-3.6,1.7),(-.9,-.6,1.2),40),'right':((0,-10,1.6),(0,0,1.65),62)}
for n in views:
    p,t,l=VW[n]; cam.location=p; cam.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler(); cam.data.lens=l
    sc.render.filepath=f'{out}_{n}.png'; bpy.ops.render.render(write_still=True)
