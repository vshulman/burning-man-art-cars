# python hexp.py name : bakes soft shading into out/<name>_0.blend (LOD=1,2: the lighter ones) and writes compact .glb files.
# _0 -> out/<name>_hq.glb for the close-up shader, _1 and _2 -> out/<name>.glb, out/<name>far.glb for the page's "solid" shader
import bpy,sys,os,json,struct,math,numpy as np
from mathutils import Vector
name,lod=sys.argv[1],int(sys.argv[2]);bpy.ops.wm.open_mainfile(filepath=f'out/{name}_{lod}.blend');sc=bpy.context.scene
CFG=json.load(open(f'{name}.hq.json'));SL=CFG['surfaces']
# material: surface, metres one picture covers, roughness offset, metal, glow code, [near version: mean colour, roughness, surface code]
MT={'steel':('steel',1.9,0,.92,0,(.46,.43,.385),.36,2),'paint':('paint',1.5,0,.10,0,(.78,.78,.78),.36,0),'tyre':('tyre',1,0,0,0,(.14,.12,.094),.9,0),'rubb':('frame',1.2,.2,0,0,(.095,.095,.095),.85,0),'frame':('frame',1.1,.06,.35,0,(.095,.097,.10),.6,0),'iron':('iron',1.3,0,.55,0,(.155,.12,.104),.6,3),'shield':('shield',.42,0,.95,0,(.48,.466,.43),.3,0),
 'chrome':(None,1,.10,1,0,(.62,.62,.61),.12,0),'mirr':(None,1,.02,1,0,(.85,.86,.88),.05,0),'glas':(None,1,.05,0,0,(1,1,1),.06,0),'flat':(None,1,.62,0,0,(1,1,1),.6,0),'lred':(None,1,.16,0,.5,(1,1,1),.3,.85),'lamb':(None,1,.16,0,.3,(1,1,1),.3,.7),'lhed':(None,1,.08,0,.7,(1,1,1),.2,.35)}
MT.update({k:tuple(v) for k,v in CFG.get('materials',{}).items()})
obs=[o for o in sc.objects if o.type=='MESH'];mn=lambda o:o.data.materials[0].name.split('.')[0]
sc.render.engine='CYCLES';sc.cycles.samples=(CFG.get("spp",96),48,24)[lod];w=bpy.data.worlds.new('w');sc.world=w;w.light_settings.distance=CFG.get('reach',2.4);sc.render.bake.target='VERTEX_COLORS';bpy.ops.mesh.primitive_plane_add(size=400);g=bpy.context.object
m_=lambda o:o.data.materials[0].name.split('.')[0]
NT=CFG.get('night');NK=CFG.get('night_max',3.0)
def nlights(on):
    for o in [o for o in sc.objects if o.type=='LIGHT']:bpy.data.objects.remove(o)
    if on:
        for i,L in enumerate(NT if isinstance(NT,list) else json.load(open(NT))):
            if L.get('tube') and i%3:continue
            l=bpy.data.lights.new('n','SPOT' if 'd' in L else 'POINT');l.energy=L['e'];l.color=L['c'];l.shadow_soft_size=L.get('r',.05)
            if 'd' in L:l.spot_size=math.radians(L.get('a',90));l.spot_blend=L.get('b',.6)
            o=bpy.data.objects.new('n',l);sc.collection.objects.link(o);o.location=L['p']
            if 'd' in L:o.rotation_euler=Vector(L['d']).to_track_quat('-Z','Y').to_euler()
    w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0 if on else 1
LT=np.array(json.load(open(CFG['lights']))) if CFG.get('lights') else None
def lit(co,n):  # what the coloured lamps throw on each corner: they shine away from their own snake, onto the others
    o=np.zeros((len(co),3));u,ix,inv=np.unique(np.round(np.concatenate([co*50,n*6],1)),axis=0,return_index=True,return_inverse=True);c,m=co[ix],n[ix];s=np.zeros((len(c),3))
    for L in LT:
        d=L[:3]+L[3:6]*.05-c;r2=(d*d).sum(1);r=np.sqrt(r2)+1e-3;a=(d*m).sum(1)/r;e=-(d*L[3:6]).sum(1)/r;s+=(np.clip(a*.9+.1,0,1)*np.clip(e*.75+.25,0,1)**1.3/(r2+.17)*np.clip(1-r/3.6,0,1)**1.3+.07*np.clip(a*.6+.4,0,1)*np.clip(e*.4+.6,0,1)/(r2+.55)*np.clip(1-r/6.5,0,1)**1.2)[:,None]*L[6:9]
    g=s.mean(1,keepdims=True);s=np.clip(g+(s-g)*2.3,0,None);return s[inv.ravel()]
AA={};AF=CFG.get('ao_from',{});KT={}
obs.sort(key=lambda o:m_(o) in AF)
for o in obs:
    if m_(o) in AF:o.hide_render=True   # thin pieces lying on something take their shade from what is under them
from mathutils.kdtree import KDTree
for o in obs:
    tn='M' if m_(o)==CFG.get('mirror') else '_9' if o.name.startswith('head') else '_'+o.name[2] if o.name.startswith('mv') else '';A,off=AA.setdefault(tn,([[],[],[],[],[],[],[]],[0]))
    m=mn(o);me=o.data;nl=len(me.loops);vi=np.empty(nl,int);me.loops.foreach_get('vertex_index',vi)
    a=me.color_attributes.new('ao','BYTE_COLOR','CORNER');me.color_attributes.active_color=a
    for x in bpy.context.selected_objects:x.select_set(False)
    o.select_set(True);bpy.context.view_layer.objects.active=o;m in AF or bpy.ops.object.bake(type='AO');c=np.empty(nl*4,np.float32);a.data.foreach_get('color',c);v=c.reshape(-1,4)[:,0].copy()
    nv=None
    if NT:
        nlights(1);b0=me.color_attributes.new('nite','FLOAT_COLOR','CORNER');me.color_attributes.active_color=b0;sc.cycles.samples=(CFG.get('night_spp',64),64,48)[lod];sc.render.bake.use_pass_direct=True;sc.render.bake.use_pass_indirect=True;sc.render.bake.use_pass_color=False;bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'});c=np.empty(nl*4,np.float32);b0.data.foreach_get('color',c);nv=c.reshape(-1,4)[:,:3].copy();nlights(0);sc.cycles.samples=(CFG.get("spp",96),48,24)[lod]
    if NT and m in CFG.get('thru',{}):  # lamps behind thin plastic shine through it
        cq=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',cq);cq=cq.reshape(-1,3)[vi];nq=np.empty(nl*3,np.float32);me.corner_normals.foreach_get('vector',nq);nq=nq.reshape(-1,3)
        for L in (NT if isinstance(NT,list) else json.load(open(NT))):
            if 'd' in L:continue
            dv=np.array(L['p'])-cq;r2=(dv*dv).sum(1);r=np.sqrt(r2)+1e-4;nv+=(CFG['thru'][m]*L['e']/39.5/(r2+(.05 if L.get('tube') else .12))*(.45+.55*np.clip(-(dv*nq).sum(1)/r,0,1))*np.exp(-r/(.45 if L.get('tube') else 2.2)))[:,None]*np.array(L['c'])
    n=np.empty(nl*3,np.float32);me.corner_normals.foreach_get('vector',n);n=n.reshape(-1,3)
    co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)[vi]
    if m in AF.values():
        u,ix=np.unique(np.round(np.concatenate([co*50,n*4],1)),axis=0,return_index=True);kd=KDTree(len(ix));[kd.insert(co[j],int(j)) for j in ix];kd.balance();KT[m]=(kd,n.copy(),v.copy())
    if m in AF:
        kd,nb,vb=KT[AF[m]];_,ix,iv=np.unique(np.round(np.concatenate([co*100,n*4],1)),axis=0,return_index=True,return_inverse=True);w=np.zeros(len(ix))
        for q,j in enumerate(ix):
            r=[(d,vb[i]) for _,i,d in kd.find_n(co[j],14) if nb[i]@n[j]>.6][:6] or [(1,vb[kd.find(co[j])[1]])];k=[1/(d+.03)**2 for d,_ in r];w[q]=sum(a_*b_ for a_,(_,b_) in zip(k,r))/sum(k)
        v=w[iv.ravel()]
    # corners that share a place and a direction share their shading
    k=np.concatenate([np.round(co*400),np.round(n*3)],1).astype(np.int64);_,inv=np.unique(k,axis=0,return_inverse=True);inv=inv.ravel();ao=(np.bincount(inv,v)/np.bincount(inv))[inv]
    if NT:nv=np.stack([(np.bincount(inv,nv[:,q])/np.bincount(inv))[inv] for q in range(3)],1)
    else:nv=np.zeros((nl,3))
    print(m,round(float(ao.mean()),2),end=' ');ao=np.round((.08+.92*np.clip(ao,0,1)**.62)*64)/64
    t=np.empty(len(me.vertices)*4,np.float32);me.color_attributes['tint'].data.foreach_get('color',t);t=t.reshape(-1,4)[:,:3][vi]
    t=t*np.array(CFG.get('mul',{}).get(m,1));g_=t.mean(1,keepdims=True);t=np.clip(g_+(t-g_)*CFG.get('sat',{}).get(m,1),0,2)
    uv=np.empty(nl*2,np.float32);me.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,2)
    sf,ts,ro,mt,em,mean,r1,code=MT[m]
    if lod==0:
        col=np.concatenate([np.sqrt(np.clip(t/2,0,1)),ao[:,None]],1);pk=np.tile([.5+ro/2 if sf else ro,mt,((SL.index(sf)+1) if sf else 0)/15,em],(nl,1));uv=uv/ts
        if m==CFG.get('mirror'):col[:,:3]=np.sqrt(np.clip(t,0,1));uv=uv*ts
    else:
        a2=.12+.88*np.clip(ao*1.12,0,1)**.9;col=np.concatenate([np.sqrt(np.clip(t*np.array(mean)*a2[:,None],0,1)),np.ones((nl,1))],1);pk=np.tile([r1,mt,0 if em else code/3,code if em else 0],(nl,1))
        if m==CFG.get('mirror'):col[:,:3]=np.sqrt(np.clip(t,0,1))
    if LT is not None and (.255<em<.30 if lod==0 else .31<code<.34):
        q=pk if lod==0 else pk;q[:,:3]=np.sqrt(np.clip(lit(co,n)/2.6,0,1));q[:,3]=em if lod==0 else code
    me.calc_loop_triangles();tr=np.empty(len(me.loop_triangles)*3,int);me.loop_triangles.foreach_get('loops',tr)
    for L,x in zip(A,(co,n,uv,col,pk,tr+off[0],np.round(np.sqrt(np.clip(nv*CFG.get('night_gain',{}).get(m,1)/NK,0,1))*51)/51)):L.append(x)
    off[0]+=nl
b=b'';js={'asset':{'version':'2.0','generator':'hexp.py'},'scene':0,'scenes':[{'nodes':list(range(len(AA)))}],'nodes':[],'meshes':[],'accessors':[],'bufferViews':[],'materials':[{'name':'hq' if lod==0 else 'solid'}]}
def acs(a,ct,ty,norm=False,tgt=34962,mm=False):
    global b
    b+=b'\0'*(-len(b)%4);d=a.tobytes();js['bufferViews'].append({'buffer':0,'byteOffset':len(b),'byteLength':len(d),'target':tgt});b+=d;q={'bufferView':len(js['bufferViews'])-1,'componentType':ct,'count':len(a),'type':ty}
    if norm:q['normalized']=True
    if mm:q['min']=a.min(0).tolist();q['max']=a.max(0).tolist()
    js['accessors'].append(q);return len(js['accessors'])-1
tt=0
for tn,(A,_) in AA.items():
    nm=('hq' if lod==0 else 'solid')+tn if tn!='M' else 'mir'
    co,n,uv,col,pk,tr,ni=[np.concatenate(x) for x in A];co=co[:,[0,2,1]]*[1,1,-1];n=n[:,[0,2,1]]*[1,1,-1];u8=lambda a:np.clip(np.round(a*255),0,255).astype(np.uint8)
    key=np.concatenate([np.round(co*4000).astype(np.int64),np.round(n*50).astype(np.int64),np.round(uv*2048).astype(np.int64),u8(col).astype(np.int64)//3,u8(pk).astype(np.int64),u8(ni).astype(np.int64)//4],1);_,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);I=inv.ravel()[tr].reshape(-1,3)
    I=I[(I[:,0]!=I[:,1])&(I[:,1]!=I[:,2])&(I[:,0]!=I[:,2])].ravel()
    f=lambda x:x[ix].astype(np.float32)
    at={'POSITION':acs(f(co),5126,'VEC3',mm=True),'NORMAL':acs(f(n),5126,'VEC3'),'TEXCOORD_0':acs(f(uv),5126,'VEC2'),'COLOR_0':acs(u8(col[ix]),5121,'VEC4',True),'_PACK':acs(u8(pk[ix]),5121,'VEC4',True),**({'_NIGHT':acs(np.concatenate([u8(ni[ix]),np.full((len(ix),1),255,np.uint8)],1),5121,'VEC4',True)} if NT else {})}
    js['nodes'].append({'name':nm,'mesh':len(js['meshes'])});js['meshes'].append({'name':nm,'primitives':[{'attributes':at,'indices':acs(I.astype(np.uint32),5125,'SCALAR',tgt=34963),'material':0}]});
    tt+=len(I)//3
b+=b'\0'*(-len(b)%4);js['buffers']=[{'byteLength':len(b)}];h=json.dumps(js).encode();h+=b' '*(-len(h)%4)
open(f"out/{name}{('_hq','','far')[lod]}.glb",'wb').write(struct.pack('<III',0x46546C67,2,28+len(h)+len(b))+struct.pack('<II',len(h),0x4E4F534A)+h+struct.pack('<II',len(b),0x4E4942)+b);print('MESH',name,lod,'tris',tt,'verts',len(ix),'ao',round(float(ao.mean()),2))
