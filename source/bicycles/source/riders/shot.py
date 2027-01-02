def shoot(out,views,w=500,h=640,lens=60,spp=10):
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=spp;sc.cycles.use_denoising=True;sc.render.resolution_x=w;sc.render.resolution_y=h;sc.view_settings.view_transform='AgX'
    wo=bpy.data.worlds.new('w');sc.world=wo;wo.use_nodes=True;wo.node_tree.nodes['Background'].inputs[0].default_value=(.6,.68,.8,1);wo.node_tree.nodes['Background'].inputs[1].default_value=.8
    L=bpy.data.lights.new('s','SUN');L.energy=3.2;L.angle=.02;L.color=(1,.93,.82);o=bpy.data.objects.new('s',L);sc.collection.objects.link(o);o.rotation_euler=(.85,.1,.6)
    cd=bpy.data.cameras.new('c');cd.lens=lens;cam=bpy.data.objects.new('c',cd);sc.collection.objects.link(cam);sc.camera=cam
    for i,(a,z,d,*r) in enumerate(views):
        a=math.radians(a);c=Vector((0,(r[0] if r else 0),z));p=c+Vector((math.sin(a)*d,-math.cos(a)*d,.15*d));cam.location=p;cam.rotation_euler=(c-p).to_track_quat('-Z','Y').to_euler();sc.render.filepath=f'{out}_{i}.png';bpy.ops.render.render(write_still=True)
