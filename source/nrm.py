import bpy,sys,numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[1])
for o in bpy.context.scene.objects:
    if o.type=='MESH' and any(k in o.name for k in sys.argv[2:]):
        me=o.data; c=np.mean([v.co[:] for v in me.vertices],0); print(o.name,round(float(np.mean([np.dot(p.normal,np.array(p.center)-c)>0 for p in me.polygons])),2))
