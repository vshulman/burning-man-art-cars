import bpy,sys,math,json
from mathutils import *
id_=sys.argv[1];bpy.ops.wm.open_mainfile(filepath=f'/root/hum/out/{id_}_s3.blend');sc=bpy.context.scene;exec(open('/root/hum/hero/shot.py').read())
j=json.load(open(f'/root/hum/out/pose_{id_}_b.json'))['j'];h=j[5];hy=-h[0]
V={'l':([(20,.75,1.5,0.1),(-70,.75,1.5,.1),(160,.8,1.5,.1)],620,620,60,12),'n':([(20,j[9][1],.5,-j[9][0]),(180,j[9][1]+.1,.5,-j[9][0])],620,620,60,12),'h':([(30,h[1]+.05,.95,hy),(-75,h[1]+.05,.95,hy),(160,h[1],.95,hy)],620,620,60,12),'b':([(35,1.05,3.4,.2),(-60,1.1,3.4,.2),(150,1.15,3.4,.2)],520,760,75,12)}
for k in sys.argv[2]:shoot(f'/tmp/v3{id_}{k}',*V[k])
