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
    if '_gon' in o.name: v=.30+.70*v if not any(q in o.name for q in('gonled','gonlamp','gonclaw')) else(np.ones_like(v) if 'claw' not in o.name else .6+.4*v)
    elif '_tit' in o.name: v=np.ones_like(v) if any(q in o.name for q in('titled','titsign')) else .72+.28*v if 'titpanel' in o.name else .62+.38*v if 'titsail' in o.name else .34+.66*v
    elif 'bplperf' in o.name: v=np.full_like(v,.80)   # big flat sheets: only their corners are measured, and those sit under the frame
    elif any(q in o.name for q in('buleye','bulled','bulflood','leds','walled','wallamp','walamb','rhiled','marled','marlamp','marred','cupwire','serpoly','serlens','sereye','serslit','sergem')): v=np.ones_like(v)
    elif '_airled' in o.name: v=np.ones_like(v)
    elif '_airfab' in o.name or '_airumb' in o.name: v=.84+.16*v
    elif any(q in o.name for q in('nauled','naulens','naulamp','naupane')): v=np.ones_like(v)
    elif 'naucanv' in o.name: v=.55+.45*v
    elif '_nau' in o.name: v=.32+.68*v
    elif '_air' in o.name: v=.50+.50*v if ('rust' in o.name or 'pulpots' in o.name) else .34+.66*v
    elif any(q in o.name for q in('hevled','hevlamp','hevball','hevsign')): v=np.ones_like(v)
    elif any(q in o.name for q in('hevwhite','hevsail','hevcloth')): v=.82+.18*v
    elif 'hevplate' in o.name: v=.62+.38*v
    elif 'hev' in o.name: v=.36+.64*v
    elif any(q in o.name for q in('walbody','walblue','walalu','rhi','mar','cup','ser')): v=.42+.58*v
    elif 'bulhide' in o.name or 'bulcol' in o.name: v=.40+.60*v
    elif 'abeye' in o.name or 'abflood' in o.name: v=np.ones_like(v)
    elif any(k in o.name for k in('abskin','abtab','abcop','abwing')): v=.40+.60*v
    elif any(k in o.name for k in('bplskin','_alu','wpd')): v=.42+.58*v
    if 'mayan_raw' in src: v=.46+.54*v if 'may' in o.name else .34+.66*v
    if 'robot_raw' in src: v=np.ones_like(v) if 'rhled' in o.name else .50+.50*v if any(q in o.name for q in('rhflw','rhhorn','graf','rhin','rhcase')) else .42+.58*v
    if 'galaxy_raw' in src: v=.44+.56*v
    if 'baaahs_raw' in src and ('baapanel' in o.name or 'baamesh' in o.name): v=.52+.48*v
    if 'retro_raw' in src: v=.62+.38*v if 'pacbk' in o.name else .40+.60*v
    if 'ghost_raw' in src: v=.70+.30*v if 'gho' in o.name.replace('ghost','') else .40+.60*v
    if 'dontpanic_raw' in src: v=np.maximum(v,.80) if 'dpside' in o.name else .55+.45*v if any(q in o.name for q in('dpbody','dpfoil','dpduct','dpnet','dpdull')) else .36+.64*v
    if 'pulpo_raw' in src: v=.50+.50*v if ('rust' in o.name or 'pulpots' in o.name) else .34+.66*v
    if 'lucy_raw' in src: v=.60+.40*v if 'lucyskin' in o.name else .42+.58*v
    if 'la_raw' in src: v=.46+.54*v if any(q in o.name for q in('contim','confg')) else .38+.62*v
    c[:,:3]=v[:,None]; c[:,3]=1
    if ('_gon' in o.name and not any(q in o.name for q in('gonled','gonlamp','gonrub'))) or ('_tit' in o.name and not any(q in o.name for q in('titled','titrub','titsign'))): # how much light the car's own LED lines throw on each point, kept in the alpha of the vertex colour
        TI='_tit' in o.name; LL=np.load('out/titanic_led.npy' if TI else 'out/gonkirin_led.npy'); M=np.array(o.matrix_world); nv=len(o.data.vertices); P=np.empty(nv*3,np.float32); o.data.vertices.foreach_get('co',P); P=P.reshape(-1,3)@M[:3,:3].T+M[:3,3]; Nn=np.empty(nv*3,np.float32); o.data.vertex_normals.foreach_get('vector',Nn); Nn=Nn.reshape(-1,3)@M[:3,:3].T; E=np.zeros(nv)
        for i in range(0,nv,2000): D=LL[None,:,:3]-P[i:i+2000,None]; r2=(D**2).sum(-1); cs=(D*Nn[i:i+2000,None]).sum(-1)/np.sqrt(r2+1e-6); E[i:i+2000]=((.10+.90*np.maximum(cs,0)+.22*np.maximum(-cs,0))*LL[None,:,3]/(r2+.03)/(1+r2*.35)).sum(1) if not TI else (np.maximum(cs,0)*(.12+.88*np.maximum(-(D*LL[None,:,4:7]).sum(-1)/np.sqrt(r2+1e-6),0))*LL[None,:,3]/(r2+.05)).sum(1)
        E*=.030; print('LIT',o.name,np.percentile(E,[5,50,90,99]).round(2)); c[:,3]=(E/(1+E))[vi]
    ti=o.data.color_attributes.get('tint')
    if ti:
        q=np.empty(len(ti.data)*4,np.float32); ti.data.foreach_get('color',q); c[:,:3]*=q.reshape(-1,4)[vi,:3]; c[:,3]=q.reshape(-1,4)[vi,3] if any(k_ in o.name for k_ in('mayface','maycloth')) else c[:,3]; o.data.color_attributes.remove(ti); a=o.data.color_attributes['ao']; o.data.color_attributes.active_color=a
    a.data.foreach_set('color',c.ravel())
bpy.data.objects.remove(g)
if multi:
    for r in [o for o in sc.objects if o.parent is None and o.type=='EMPTY']: r.location=(0,0,0)
bpy.ops.export_scene.gltf(filepath=out,export_format='GLB',export_image_format='WEBP',export_image_quality=88,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_yup=True,export_tangents=False)
print('BAKED',os.path.getsize(out)/1e6)
