# quick look at clothes and hair on one body: look.py <out.png> <g> <skin> <hair|-> piece piece ...
import sys;sys.path.insert(0,'/root/hum')
from human import *
out,g,skin,hair,*wear=sys.argv[1:]
g=float(g);s=dict(seed=5,g=g,race=[.1,.8,.1],skin=skin,wear=wear,hair=None if hair=='-' else hair,var=.25,mus=.62 if g>.5 else .55)
b,P,arm=build(s)
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=12;sc.cycles.use_denoising=True;sc.render.resolution_x=520;sc.render.resolution_y=900;sc.render.threads_mode='FIXED';sc.render.threads=2
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.9,1)
L=bpy.data.lights.new('s','SUN');L.energy=3;L.angle=.05;o=bpy.data.objects.new('s',L);sc.collection.objects.link(o);o.rotation_euler=(.9,0,.6)
c=bpy.data.cameras.new('c');c.lens=70;o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);sc.camera=o
for i,a in enumerate((.5,3.6)):
    o.location=(4.6*math.sin(a),-4.6*math.cos(a),1.1);o.rotation_euler=(math.pi/2-.03,0,a);sc.render.filepath=out+f'_{i}.png';bpy.ops.render.render(write_still=True)
print('OK')
