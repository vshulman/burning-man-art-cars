# grow.py <name>: volume -> skin -> fabric under air pressure, a little too large for its seams
import bpy,sys,numpy as np,time
from skimage import measure
from shapes import*
N=sys.argv[1];c=S[N]();t=time.time();h=.0125
ax=[np.arange(c['lo'][i],c['hi'][i],h,dtype=np.float32) for i in range(3)];g=np.stack(np.meshgrid(*ax,indexing='ij'),-1);d=field(c,g)
v,f,_,_=measure.marching_cubes(d,0,spacing=(h,)*3);v=v.astype(np.float32)+np.array(c['lo'],np.float32);f=f[:,::-1]
me=bpy.data.meshes.new('m');me.from_pydata(v.tolist(),[],f.tolist());ob=bpy.data.objects.new('m',me);bpy.context.scene.collection.objects.link(ob);bpy.context.view_layer.objects.active=ob;ob.select_set(True)
def mod(k,**a):
    m=ob.modifiers.new(k,k);[setattr(m,x,y) for x,y in a.items()];bpy.ops.object.modifier_apply(modifier=m.name)
mod('SMOOTH',iterations=2,factor=.5);mod('REMESH',mode='VOXEL',voxel_size=h,use_smooth_shade=True)
n=len(me.vertices);v=np.empty(n*3,np.float32);me.vertices.foreach_get('co',v);v=v.reshape(-1,3);smooth=v.copy()
_,D,E=field(c,v,True);o=np.sort(D,1);seam=np.exp(-((o[:,1]-o[:,0])/.012)**2)*(o[:,1]<.02)
name=[e[0] for e in E];near=D.argmin(1)
mid=(~((N=='trex')&(near==name.index('lower') if 'lower' in name else False)))*np.isin(near,[i for i,x in enumerate(name) if x in('rump','chest','neck','upper','lower','belly','hump','head','tailA','tailB')]);seam=np.maximum(seam,mid*np.exp(-(v[:,2]/.008)**2))
# a few seams that run round things
rng=np.random.default_rng(3)
gs=ob.vertex_groups.new(name='seam');gp=ob.vertex_groups.new(name='pin')
for i in np.nonzero(seam>.05)[0]:gs.add([int(i)],float(seam[i]),'REPLACE')
for i in np.nonzero(seam>.4)[0]:gp.add([int(i)],float(min(1,seam[i])),'REPLACE')
# small unevenness, so that it does not buckle in the same way everywhere
ph=v*17;jit=(np.sin(ph[:,0]+2*np.sin(ph[:,1]))+np.sin(1.3*ph[:,1]+2*np.sin(ph[:,2]*.9))+np.sin(1.1*ph[:,2]+2*np.sin(ph[:,0]*.8)))*.0012+rng.normal(0,.0008,n)
no=np.empty(n*3,np.float32);me.vertices.foreach_get('normal',no);no=no.reshape(-1,3);me.vertices.foreach_set('co',(v+no*jit[:,None]).astype(np.float32).ravel())
bpy.context.scene.gravity=(0,0,0);m=ob.modifiers.new('c','CLOTH');s=m.settings;s.quality=5;s.mass=.15;s.tension_stiffness=s.compression_stiffness=25;s.shear_stiffness=12;s.bending_stiffness=.05;s.tension_damping=s.compression_damping=s.shear_damping=8;s.air_damping=4
s.use_pressure=True;s.uniform_pressure_force=5;s.vertex_group_mass='pin';s.pin_stiffness=3;s.shrink_min=-.055;s.vertex_group_shrink='seam';s.shrink_max=.02;m.collision_settings.use_collision=False;m.collision_settings.use_self_collision=False
F=18;m.point_cache.frame_end=F
for k in range(1,F+1):bpy.context.scene.frame_set(k)
dg=bpy.context.evaluated_depsgraph_get();e=ob.evaluated_get(dg).to_mesh();q=np.empty(n*3,np.float32);e.vertices.foreach_get('co',q);q=q.reshape(-1,3)
p4=np.array([list(p.vertices) for p in e.polygons]);print(N,n,'moved',np.abs(q-smooth).max().round(3),np.linalg.norm(q-smooth,axis=1).mean().round(4),'%.0f s'%(time.time()-t))
np.savez(f'out/{N}_hi.npz',v=q,f=p4,s=smooth,seam=seam)
