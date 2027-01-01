b.make('body'); L=np.array([tuple(p)[:3]+(4.,) for p in LED],np.float32); np.save('out/jet_led.npy',L)
from collections import Counter; C=Counter()
for o in bpy.data.objects:
    if o.type=='MESH': C[o.data.materials[0].name]+=sum(len(p.vertices)-2 for p in o.data.polygons)
print('TRIS',sum(C.values()),dict(C),'LED',len(LED)); bpy.ops.wm.save_as_mainfile(filepath='out/jet_raw.blend')
