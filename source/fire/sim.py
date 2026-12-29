# propane burst: Mantaflow gas sim. usage: sim.py <name> <res> <frames> <seed>
import bpy,sys,os,time,math
name,res,fr,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.fps=32; sc.frame_start=1; sc.frame_end=fr
def act(o): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
W,H=4.2,7.0
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,H/2)); dom=bpy.context.object; dom.scale=(W,W,H); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
act(dom); bpy.ops.object.modifier_add(type='FLUID'); m=dom.modifiers[-1]; m.fluid_type='DOMAIN'; d=m.domain_settings; d.domain_type='GAS'
d.resolution_max=res; d.use_adaptive_domain=False; d.use_adaptive_timesteps=True; d.cfl_condition=3; d.timesteps_max=5; d.timesteps_min=1
d.alpha=1.2; d.beta=3.2; d.vorticity=.35; d.burning_rate=.42; d.flame_smoke=.35; d.flame_vorticity=.75; d.flame_ignition=1.4; d.flame_max_temp=2.6; d.use_dissolve_smoke=True; d.dissolve_speed=22
d.time_scale=1.0; d.use_noise=False
for a in('use_collision_border_front','use_collision_border_back','use_collision_border_left','use_collision_border_right','use_collision_border_top','use_collision_border_bottom'): setattr(d,a,False)
d.cache_directory=os.path.expanduser('~/work/fire/cache_'+name); d.cache_type=os.environ.get('CT','MODULAR'); d.cache_frame_start=1; d.cache_frame_end=fr; d.cache_data_format='OPENVDB'
bpy.ops.mesh.primitive_uv_sphere_add(radius=.17,location=(0,0,.30)); e=bpy.context.object; act(e); bpy.ops.object.modifier_add(type='FLUID'); f=e.modifiers[-1]; f.fluid_type='FLOW'; s=f.flow_settings
s.flow_type='FIRE'; s.flow_behavior='INFLOW'; s.fuel_amount=2.0; s.temperature=1.5; s.use_initial_velocity=True; s.velocity_coord=(0,0,9.0); s.velocity_normal=.6; s.surface_distance=1.2
s.use_inflow=True; off=int(fr*.30)+(seed%3)*3
for k,v in((1,True),(off,True),(off+1,False)): s.use_inflow=v; s.keyframe_insert('use_inflow',frame=k)
import random; random.seed(seed)
for k in range(1,off+4,2): e.location=(random.uniform(-.07,.07),random.uniform(-.07,.07),.30); e.keyframe_insert('location',frame=k); s.velocity_coord=(random.uniform(-1.6,1.6),random.uniform(-1.6,1.6),random.uniform(7.5,10.5)); s.keyframe_insert('velocity_coord',frame=k)
act(dom); t=time.time(); print((bpy.ops.fluid.bake_data() if d.cache_type=='MODULAR' else bpy.ops.fluid.bake_all()),'%.0fs'%(time.time()-t)); 
bpy.ops.wm.save_as_mainfile(filepath=os.path.expanduser(f'~/work/fire/{name}.blend'))
