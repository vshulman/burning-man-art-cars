import bpy,sys,math
from mathutils import Vector as V
a=sys.argv[1:]; src,out,views,spp,W,Ht=a[0],a[1],a[2].split(','),int(a[3]),int(a[4]),int(a[5])
bpy.ops.wm.open_mainfile(filepath=src); sc=bpy.context.scene
sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.render.resolution_x=W; sc.render.resolution_y=Ht; sc.view_settings.view_transform='AgX'
for m in bpy.data.materials:
    if not m.use_nodes or 'Principled BSDF' not in m.node_tree.nodes: continue
    nt=m.node_tree; i=nt.nodes['Principled BSDF'].inputs[0]
    if not any('tint' in o.data.color_attributes for o in sc.objects if o.type=='MESH' and m.name in o.data.materials): continue
    a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name='tint'; x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1
    if i.links: nt.links.new(i.links[0].from_socket,x.inputs[6])
    else: x.inputs[6].default_value=i.default_value
    nt.links.new(a.outputs[0],x.inputs[7]); nt.links.new(x.outputs[2],i)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; sk=nt.nodes.new('ShaderNodeTexSky')
try: sk.sky_type='MULTIPLE_SCATTERING'
except: pass
sk.sun_elevation=math.radians(14); sk.sun_rotation=math.radians(130); sk.sun_disc=True; nt.links.new(sk.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.12
bpy.ops.mesh.primitive_plane_add(size=200); g=bpy.context.object; m=bpy.data.materials.new('g'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.55,.46,.36,1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=1; g.data.materials.append(m)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam
VW={'g1':((3,26,3.2),(1,0,5),44),'g2':((22,15,2.6),(1.5,0,4.6),40),'g3':((-14,-20,6),(0,0,4.8),42),'g4':((3,9,5),(0,0,6),58),'k1':((5.6,5.2,1.6),(0,0,1.45),44),'k2':((-6,-4.4,2.4),(0,0,1.4),44),'s1':((9,8.5,1.7),(.6,0,1.25),44),'s2':((.2,13,1.8),(.1,0,1.4),42),'s3':((9.5,1.4,1.7),(3.0,0,1.4),50),'s4':((-9,-7,2.6),(-.6,0,1.3),44),'c1':((16,15,2.0),(1.0,0,6.0),36),'c2':((-14,-13,2.0),(-.5,0,5.8),36),'c3':((13,6.5,2.4),(5.6,0,3.7),42),'c4':((1,24,2),(1.2,0,6.3),40),'v1':((9.5,8.5,1.8),(.2,0,3.5),40),'v2':((8.5,-9.5,1.8),(.2,0,3.5),40),'v3':((-10,8,2.2),(-.5,0,3.7),40),'v4':((5.2,5.0,2.6),(1.6,.6,3.0),40),'m1':((4.5,22,1.8),(0,0,4.1),46),'m2':((15,11,1.8),(2.2,0,3.7),44),'m3':((12,3.5,2.4),(5.5,0,2.9),44),'m4':((5.5,8,2.6),(3.6,1,2.6),44),'h1':((1.5,17,2.2),(0,0,4.0),44),'h2':((12,11,1.8),(.6,0,3.9),46),'h3':((5.5,6.5,2.2),(1.4,1,2.2),42),'h4':((-13,9,2.6),(-1,0,3.9),48),'q3':((6.0,-4.6,2.0),(.1,0,1.55),50),'lq':((3.4,5.8,1.9),(-.1,0,1.5),50),'side':((0,9,1.7),(0,0,1.5),50),'q':((6.2,5.2,2.2),(.15,0,1.5),50),'front':((8.5,.6,1.7),(0,0,1.5),50),'back':((-6.3,-5,2.6),(0,0,1.5),50),'cock':((2.6,2.6,2.5),(.5,0,1.2),40),'head':((4.0,-2.4,1.9),(1.6,0,1.3),60),'close':((1.2,-3.6,1.7),(-.9,-.6,1.2),40),'e1':((12.5,-9.5,1.7),(.3,0,3.75),50),'e2':((12.5,4.2,1.7),(.4,0,3.8),52),'e3':((-11,-8,3),(-.2,0,3.7),52),'e4':((6,-3.2,1.6),(1.8,0,1.3),45),'e5':((7,-1.2,4.2),(0,0,5.9),70),'right':((0,-10,1.6),(0,0,1.65),62)}
for n in views:
    p,t,l=VW[n]; cam.location=p; cam.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler(); cam.data.lens=l
    sc.render.filepath=f'{out}_{n}.png'; bpy.ops.render.render(write_still=True)
