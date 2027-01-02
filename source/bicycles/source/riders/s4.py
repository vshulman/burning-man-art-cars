# s4.py <w|m> join   -> out/<id>_s4.blend, two meshes (head, body), each with its own picture, and their raw arrays
# s4.py <w|m> bake <head|body> <c,r,n,o>  -> out/<id>_<head|body>_<pass>.png
import bpy,sys,json,math,time,bmesh;sys.path[:0]=['/root/hum/hero']
import numpy as np
from mathutils import *
from spec import *
id_,what=sys.argv[1:3];t0=time.time();R=int(2048)
def only(*o):
    bpy.ops.object.select_all(action='DESELECT')
    for x in o:x.hide_set(False);x.select_set(True)
    bpy.context.view_layer.objects.active=o[0]
def arrays(o,s,tag=''):
    me=o.data
    par=json.load(open('/root/hum/out/parents.json'));W=np.zeros((len(me.vertices),20),np.float32);nm={}
    for g in o.vertex_groups:
        k=g.name
        if k not in par:continue
        while k and k not in KEEP:k=par.get(k)
        nm[g.index]=KEEP.index(k or 'pelvis')
    for v in me.vertices:
        for g in v.groups:
            if g.group in nm:W[v.index,nm[g.group]]+=g.weight
    bad=W.sum(1)<.01;print(s,'unweighted',int(bad.sum()));W[bad,5 if s=='head' else 2]=1;ix=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,ix,1);w/=w.sum(1,keepdims=True)
    me.calc_loop_triangles();nl=len(me.loops);uv=np.empty(nl*2,np.float32);me.uv_layers['atlas'].data.foreach_get('uv',uv);uv=uv.reshape(-1,2);gr=np.empty(nl*2,np.float32);me.uv_layers['grain'].data.foreach_get('uv',gr);gr=gr.reshape(-1,2);vi=np.empty(nl,np.int32);me.loops.foreach_get('vertex_index',vi);cn=np.empty(nl*3,np.float32);me.corner_normals.foreach_get('vector',cn);cn=cn.reshape(-1,3);co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3);kd=np.empty(len(me.vertices),np.float32);me.attributes['kind'].data.foreach_get('value',kd)
    key=np.concatenate([vi[:,None],np.round(uv*8192).astype(np.int32),np.round(cn*24).astype(np.int32)],1);_,first,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();t=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('loops',t);v=vi[first]
    np.savez(f'/root/hum/out/{id_}_{s}{tag}.npz',pos=co[v],nor=cn[first],uv=uv[first],gr=gr[first],ix=ix[v],w=w[v],kind=kd[v],tri=inv[t]);print(s,'points',len(first),'tris',len(t)//3)
if what=='join':
    bpy.ops.wm.open_mainfile(filepath=f'/root/hum/out/{id_}_s3.blend');sc=bpy.context.scene;HEAD={'brow','lash','eyes','hair','strap','cup','brass','lens','foam','frame','hat','hatband','scarf'};G={'head':[],'body':[]}
    for o in list(bpy.data.objects):
        if o.type!='MESH':continue
        n=o.data.materials[0].name.split('.')[0]
        if n=='skin':
            gi={g.index:g.name for g in o.vertex_groups};hw=np.zeros(len(o.data.vertices))
            for v in o.data.vertices:hw[v.index]=sum(g.weight for g in v.groups if gi[g.group] in('head','neck_01','jaw') or 'eye' in gi[g.group])
            h=o.copy();h.data=o.data.copy();sc.collection.objects.link(h)
            for q,keep in((h,1),(o,0)):
                bm=bmesh.new();bm.from_mesh(q.data);bm.verts.ensure_lookup_table();bmesh.ops.delete(bm,geom=[f for f in bm.faces if bool(sum(hw[v.index] for v in f.verts)/len(f.verts)>.55)!=bool(keep)],context='FACES');bm.to_mesh(q.data);bm.free()
            G['head'].append(h);G['body'].append(o)
        else:G['head' if n in HEAD else 'body'].append(o)
    M=json.load(open(f'/root/hum/out/{id_}_M.json'));meta=dict(M=M)
    # what can't be seen from anywhere goes: the inside of the mouth, skin under cloth, the inner side of boots
    from mathutils.bvhtree import BVHTree
    Vv=[];Ff=[]
    for o in G['head']+G['body']:
        b=len(Vv);o.data.calc_loop_triangles();Vv+=[o.matrix_world@v.co for v in o.data.vertices]
        if 'hair' not in o.data.materials[0].name and 'lash' not in o.data.materials[0].name:Ff+=[tuple(i+b for i in t.vertices) for t in o.data.loop_triangles]
    T=BVHTree.FromPolygons(Vv,Ff);N_=60;DR=[Vector((math.cos(i*2.39996)*math.sqrt(1-z*z),math.sin(i*2.39996)*math.sqrt(1-z*z),z)) for i in range(N_) for z in[1-(2*i+1)/N_]];n0=n1=0
    for o in G['head']+G['body']:
        if o.data.materials[0].name.split('.')[0] in('hair','lash','brow','denim','tights','tank'):continue
        bm=bmesh.new();bm.from_mesh(o.data);kill=[]
        for f in bm.faces:
            c=f.calc_center_median();nn=f.normal;seen=0
            for d in DR:
                if T.ray_cast(c+nn*(.0007 if d.dot(nn)>0 else -.0007)+d*.0003,d,.45)[0] is None:
                    seen+=1
                    if seen>3:break
            if seen<4:kill.append(f)
        # a margin, so that moving arms and legs show no holes
        ks=set(kill);keep={v for f in bm.faces if f not in ks for v in f.verts};keep|={w for v in keep for e in v.link_edges for w in e.verts};kill=[f for f in kill if not any(v in keep for v in f.verts)];n0+=len(bm.faces);n1+=len(kill);bmesh.ops.delete(bm,geom=kill,context='FACES');bm.to_mesh(o.data);bm.free()
    print('unseen faces',n1,'of',n0,round(time.time()-t0,1))
    for s in G:
        for o in G[s]:
            if not len(o.data.polygons):print('gone',o.data.materials[0].name)
        G[s]=[o for o in G[s] if len(o.data.polygons)]
    for s,L in G.items():
        for o in L:
            me=o.data;k=o.data.materials[0]['kind'];a=me.attributes.new('kind','FLOAT','POINT');a.data.foreach_set('value',[float(k)]*len(me.vertices))
            # fabric grain runs along the source picture, in metres
            me.calc_loop_triangles();uv=np.array([d.uv[:] for d in me.uv_layers['src'].data]);co=np.array([v.co[:] for v in me.vertices]);T=np.array([t.loops[:] for t in me.loop_triangles]);V=np.array([t.vertices[:] for t in me.loop_triangles]);a3=np.linalg.norm(np.cross(co[V[:,1]]-co[V[:,0]],co[V[:,2]]-co[V[:,0]]),axis=1).sum();u=uv[T];d1=u[:,1]-u[:,0];d2=u[:,2]-u[:,0];a2=abs(d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0]).sum();f=math.sqrt(a3/max(a2,1e-9));l=me.uv_layers.new(name='grain');l.data.foreach_set('uv',(uv*f).astype(np.float32).ravel())
            n=me.materials[0].name.split('.')[0];w={'skin':1.5 if s=='head' else 1.0,'eyes':1.,'hair':.62,'brow':1.2,'lash':.8,'lens':.7,'brass':1.5,'cup':1.,'strap':.9,'hat':.85,'hatband':1.,'scarf':1.0,'boots':.8,'tights':.9,'denim':1.,'tank':1.,'foam':.7,'frame':1.1}.get(n,1);a=me.attributes.new('wt','FLOAT','FACE');hands=[g.index for g in o.vertex_groups if 'hand' in g.name or g.name.split('_')[0] in('thumb','index','middle','ring','pinky')] if n=='skin' else []
            hv=np.zeros(len(me.vertices))
            if hands:
                for v in me.vertices:hv[v.index]=sum(g.weight for g in v.groups if g.group in hands)
            a.data.foreach_set('value',[w*(1.5 if hv[list(p.vertices)].mean()>.5 else 1) for p in me.polygons])
        only(*L);bpy.ops.object.join();o=bpy.context.object;o.name=s;me=o.data;l=me.uv_layers.new(name='atlas')
        for a,b in zip(l.data,me.uv_layers['src'].data):a.uv=b.uv
        sd=me.attributes.get('side');l=me.uv_layers['atlas']
        if sd:
            for p in me.polygons:
                q=sd.data[p.index].value
                if q==1:
                    for i in p.loop_indices:l.data[i].uv.x+=q*9.
        me.uv_layers.active=l
        # hands get their own pieces in the picture
        bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.object.mode_set(mode='OBJECT');l=me.uv_layers['atlas'];wt=me.attributes['wt'].data
        sd=me.attributes.get('side')
        for p in me.polygons:
            for i in p.loop_indices:l.data[i].uv*=wt[p.index].value*(.4 if sd and sd.data[p.index].value==1 else 1)
        bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(rotate=True,scale=True,margin=.0025,shape_method='CONCAVE');bpy.ops.object.mode_set(mode='OBJECT')
        arrays(o,s)
    json.dump(meta,open(f'/root/hum/out/{id_}_meta.json','w'));bpy.ops.wm.save_as_mainfile(filepath=f'/root/hum/out/{id_}_s4.blend')
elif what=='lo':
    bpy.ops.wm.open_mainfile(filepath=f'/root/hum/out/{id_}_s4.blend')
    for s,n in(('head',20000),('body',24000)):
        o=bpy.data.objects[s];only(o);o.data.uv_layers.active=o.data.uv_layers['atlas'];o.data.calc_loop_triangles();m=o.modifiers.new('d','DECIMATE');m.ratio=n/len(o.data.loop_triangles);m.delimit={'UV'};m.use_collapse_triangulate=True;bpy.ops.object.modifier_apply(modifier='d');arrays(o,s,'_lo')
else:
    s,pas=sys.argv[3:5];bpy.ops.wm.open_mainfile(filepath=f'/root/hum/out/{id_}_s4.blend');sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.use_denoising=False;sc.render.bake.margin=8;sc.render.threads_mode='FIXED';sc.render.threads=2;o=bpy.data.objects[s];only(o);o.data.uv_layers.active=o.data.uv_layers['atlas'];o.data.uv_layers['src'].active_render=True
    for p in pas.split(','):
        im=bpy.data.images.new(p,R,R,float_buffer=False);im.colorspace_settings.name='sRGB' if p=='c' else 'Non-Color'
        for m in o.data.materials:
            if p=='o':
                N=m.node_tree.nodes;N.clear();d=N.new('ShaderNodeBsdfDiffuse');q=N.new('ShaderNodeOutputMaterial');m.node_tree.links.new(d.outputs[0],q.inputs[0]);b=N.new('ShaderNodeTexImage');b.image=im;N.active=b;continue
            N=m.node_tree.nodes;out,bs=m['o'];sh=N[bs if p in'no' else {'c':'Ec','r':'Er','a':'Ea'}[p]];m.node_tree.links.new(sh.outputs[0],N[out].inputs[0]);N['BAKE'].image=im;N.active=N['BAKE']
        sc.world=sc.world or bpy.data.worlds.new('w');sc.world.light_settings.distance=.25;sc.cycles.samples={'c':5,'r':3,'a':1,'n':2,'o':14}[p];bpy.ops.object.bake(type={'n':'NORMAL','o':'AO'}.get(p,'EMIT'));im.filepath_raw=f'/root/hum/out/{id_}_{s}_{p}.png';im.file_format='PNG';im.save();print('pass',p,round(time.time()-t0,1),flush=True)
print('OK4',round(time.time()-t0,1))
