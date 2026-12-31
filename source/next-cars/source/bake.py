import bpy,sys,os
src,out,dist=sys.argv[1],sys.argv[2],float(sys.argv[3])
bpy.ops.wm.open_mainfile(filepath=src); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=48
w=bpy.data.worlds.new('w'); sc.world=w; w.light_settings.distance=dist
obs=[o for o in sc.objects if o.type=='MESH']
multi=len(sys.argv)>4
if multi: # spread separate props so they do not occlude each other
    for i,r in enumerate([o for o in sc.objects if o.parent is None and o.type=='EMPTY']): r.location=(i*60,0,0)
bpy.ops.mesh.primitive_plane_add(size=4000); g=bpy.context.object
sc.render.bake.target='VERTEX_COLORS'
done=set()
for o in obs:
    if o.data.name in done: continue
    done.add(o.data.name)
    if any(k in o.name for k in('neon','light','bulb','jar','lamp','cone','glow','_red','sign','dots','neo','axn','axw','mosaic')) and 'black' not in o.name: continue
    a=o.data.color_attributes.new('ao','BYTE_COLOR','CORNER'); o.data.color_attributes.active_color=a; o.data.color_attributes.render_color_index=o.data.color_attributes.active_color_index
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.bake(type='AO')
    import numpy as np
    n=len(a.data); c=np.empty(n*4,np.float32); a.data.foreach_get('color',c); c=c.reshape(-1,4)
    vi=np.empty(n,int); o.data.loops.foreach_get('vertex_index',vi)
    s=np.zeros(len(o.data.vertices)); k=np.zeros(len(o.data.vertices)); np.add.at(s,vi,c[:,0]); np.add.at(k,vi,1); v=(s/np.maximum(k,1))[vi]
    v=.10+.90*np.clip(v*1.12,0,1)**.9
    if 'bplperf' in o.name: v=np.full_like(v,.80)   # big flat sheets: only their corners are measured, and those sit under the frame
    elif any(q in o.name for q in('buleye','bulled','bulflood','leds','walled','wallamp','walamb','rhiled','marled','marlamp','marred','cupwire','serpoly','serlens','sereye','serslit','sergem')): v=np.ones_like(v)
    elif any(q in o.name for q in('hevled','hevlamp','hevball','hevsign')): v=np.ones_like(v)
    elif any(q in o.name for q in('hevwhite','hevsail','hevcloth')): v=.82+.18*v
    elif 'hevplate' in o.name: v=.62+.38*v
    elif 'hev' in o.name: v=.36+.64*v
    elif any(q in o.name for q in('walbody','walblue','walalu','rhi','mar','cup','ser')): v=.42+.58*v
    elif 'bulhide' in o.name or 'bulcol' in o.name: v=.40+.60*v
    elif 'abeye' in o.name or 'abflood' in o.name: v=np.ones_like(v)
    elif any(k in o.name for k in('abskin','abtab','abcop','abwing')): v=.40+.60*v
    elif any(k in o.name for k in('bplskin','_alu','wpd')): v=.42+.58*v
    c[:,:3]=v[:,None]; c[:,3]=1
    ti=o.data.color_attributes.get('tint')
    if ti:
        q=np.empty(len(ti.data)*4,np.float32); ti.data.foreach_get('color',q); c[:,:3]*=q.reshape(-1,4)[vi,:3]; o.data.color_attributes.remove(ti); a=o.data.color_attributes['ao']; o.data.color_attributes.active_color=a
    a.data.foreach_set('color',c.ravel())
bpy.data.objects.remove(g)
if multi:
    for r in [o for o in sc.objects if o.parent is None and o.type=='EMPTY']: r.location=(0,0,0)
bpy.ops.export_scene.gltf(filepath=out,export_format='GLB',export_image_format='WEBP',export_image_quality=88,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_yup=True,export_tangents=False)
print('BAKED',os.path.getsize(out)/1e6)
