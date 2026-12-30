# python exp.py name [far] : bakes soft shading into the vertices and writes one compact .glb: a single solid mesh plus the special ones (glass, leaves, birds, mirror)
import bpy,sys,os,json,struct,numpy as np
name=sys.argv[1];far=sys.argv[2] if len(sys.argv)>2 else '';bpy.ops.wm.open_mainfile(filepath=f'out/{name}{far}_raw.blend');sc=bpy.context.scene
P={'alu':(.27,1,2,0),'stl':(.42,.85,3,0),'chr':(.12,1,0,0),'rub':(.9,0,0,0),'blk':(.55,.3,0,0),'pnt':(.30,0,0,0),'gls':(.05,0,0,0),'plk':(.86,0,1,0),'plain':(.8,0,0,0),'bark':(.88,0,0,0),'rust':(.8,.3,3,0),'cop':(.34,1,3,0),'tth':(.32,.7,0,0),'port':(.3,0,0,1),'amb':(.3,0,0,.7),'red':(.3,0,0,.85),'eye':(.3,0,0,.5),'sgl':(.2,0,0,.35),'pen':(.52,.60,1.5,0),'sid':(.86,0,.6,0),'neo':(.4,0,0,.92),'pan':(.62,0,0,0),'gap':(.95,0,0,.12),'sut':(.40,.88,0,0),'scr':(.85,0,0,.25),'skn':(.8,0,.24,0)}
SP=('stain','leaf','birds','mir','glow','cut','sign','led','dic')
obs=[o for o in sc.objects if o.type=='MESH'];mn=lambda o:o.data.materials[0].name.split('.')[0]
sc.render.engine='CYCLES';sc.cycles.samples=40;w=bpy.data.worlds.new('w');sc.world=w;w.light_settings.distance=2.2 if name!='the-orb' else 8;sc.render.bake.target='VERTEX_COLORS'
bpy.ops.mesh.primitive_plane_add(size=400);g=bpy.context.object
ex={}
if name=='space-whale':ex['stain']=np.load(f'out/whale_b{far}.npy')
EX=f'out/{name}{far}_ex.npy'
if os.path.exists(EX):EXA=np.load(EX)
if name=='tree-of-tenere':ex['leaf']=np.load(f'out/tree_id{far}.npy')
acc={}
for o in obs:
    m=mn(o);me=o.data;nl=len(me.loops);vi=np.empty(nl,int);me.loops.foreach_get('vertex_index',vi);ao=np.ones(nl)
    if m not in('leaf','mir','led','dic') and not(m in P and P[m][3] and m!='gap'):
        a=me.color_attributes.new('ao','BYTE_COLOR','CORNER');me.color_attributes.active_color=a
        for x in bpy.context.selected_objects:x.select_set(False)
        o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.bake(type='AO');c=np.empty(nl*4,np.float32);a.data.foreach_get('color',c);v=c.reshape(-1,4)[:,0]
        # average over loops that share a place and a direction
        s=np.zeros(len(me.vertices));k=np.zeros(len(me.vertices));np.add.at(s,vi,v);np.add.at(k,vi,1);v=(s/np.maximum(k,1))[vi];ao=.12+.88*np.clip(v*1.12,0,1)**.9
    t=np.empty(len(me.vertices)*4,np.float32);me.color_attributes['tint'].data.foreach_get('color',t);t=t.reshape(-1,4)[:,:3][vi]
    co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)[vi];mw=np.array(o.matrix_world);co=co@mw[:3,:3].T+mw[:3,3]
    n=np.empty(nl*3,np.float32);me.corner_normals.foreach_get('vector',n);n=n.reshape(-1,3);uv=np.empty(nl*2,np.float32);me.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,2)
    if m=='leaf':
        c0=np.array([0,0,4.6]);d=np.linalg.norm((co-c0)*[1,1,1.05],axis=1);ao=np.clip(.30+.75*((d-2.2)/3.6),.3,1);nn=(co-c0)/np.maximum(d,.1)[:,None];n=n*.55+nn*.6;n/=np.linalg.norm(n,axis=1)[:,None]
    if name=='embrace' and not far and m in('plain','gap'):  # one shade per strip keeps the file small
        ff=np.arange(nl)//1;ps=np.empty(len(me.polygons),int);me.polygons.foreach_get('loop_start',ps);pt=np.empty(len(me.polygons),int);me.polygons.foreach_get('loop_total',pt)
        for a_,k_ in zip(ps,pt):
            if k_==4:ao[a_:a_+4]=round(ao[a_:a_+4].mean()*24)/24;uv[a_:a_+4]=np.round(uv[a_:a_+4]*8)/8
    col=np.sqrt(np.clip(t*ao[:,None],0,1));pk=np.zeros((nl,4))
    if m in P:pk[:]=(P[m][0],P[m][1],P[m][2]/3,P[m][3])
    if m=='stain':pk[:,:3]=np.sqrt(np.clip(ex['stain'][vi],0,1));pk[:,3]=ao
    if m=='leaf':pk[:,0]=ex['leaf'][vi];pk[:,1]=ao
    if m=='birds':pk[:,0]=ao
    if m in('glow','cut','sign'):pk[:,:3]=EXA[vi];pk[:,3]=ao
    if m=='led':pk[:]=EXA[vi]
    if m=='dic':pk[:]=np.load(f'out/{name}{far}_dx.npy')[vi]
    me.calc_loop_triangles();tr=np.empty(len(me.loop_triangles)*3,int);me.loop_triangles.foreach_get('loops',tr)
    # uv in metres for the solid mesh; keep small by dropping whole turns per connected bit is not needed at 12 bits, floats are packed later
    k=m if m in SP else 'solid';A=acc.setdefault(k,[[],[],[],[],[],[],0]);A[0].append(co);A[1].append(n);A[2].append(uv);A[3].append(col);A[4].append(pk);A[5].append(tr+A[6]);A[6]+=nl
bin_=b'';js={'asset':{'version':'2.0','generator':'exp.py'},'scene':0,'scenes':[{'nodes':[]}],'nodes':[],'meshes':[],'accessors':[],'bufferViews':[],'buffers':[],'materials':[]}
def acs(a,ct,ty,norm=False,tgt=34962,mm=False):
    global bin_
    while len(bin_)%4:bin_+=b'\0'
    d=a.tobytes();st=a.itemsize*(a.shape[1] if a.ndim>1 else 1);bv={'buffer':0,'byteOffset':len(bin_),'byteLength':len(d),'target':tgt};js['bufferViews'].append(bv);bin_+=d
    q={'bufferView':len(js['bufferViews'])-1,'componentType':ct,'count':len(a),'type':ty}
    if norm:q['normalized']=True
    if mm:q['min']=a.min(0).tolist();q['max']=a.max(0).tolist()
    js['accessors'].append(q);return len(js['accessors'])-1
tot=0
for k,(co,n,uv,col,pk,tr,_) in acc.items():
    co,n,uv,col,pk,tr=[np.concatenate(x) for x in(co,n,uv,col,pk,tr)];co=co[:,[0,2,1]]*[1,1,-1];n=n[:,[0,2,1]]*[1,1,-1]
    u8=lambda a:np.clip(np.round(a*255),0,255).astype(np.uint8)
    if k=='solid':uv=np.round(uv*1024)/1024
    key=np.concatenate([np.round(co*2000).astype(np.int64),np.round(n*60).astype(np.int64),np.round(uv*1024).astype(np.int64),u8(col).astype(np.int64)//3,u8(pk).astype(np.int64)],1)
    _,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);ix2=inv.ravel()[tr]
    c4=np.concatenate([u8(col[ix]),np.full((len(ix),1),255,np.uint8)],1)
    at={'POSITION':acs(co[ix].astype(np.float32),5126,'VEC3',mm=True),'NORMAL':acs(n[ix].astype(np.float32),5126,'VEC3'),'TEXCOORD_0':acs(uv[ix].astype(np.float32),5126,'VEC2'),'COLOR_0':acs(c4,5121,'VEC4',True),'_PACK':acs(u8(pk[ix]),5121,'VEC4',True)}
    I=acs(ix2.astype(np.uint32),5125,'SCALAR',tgt=34963);js['materials'].append({'name':k});js['meshes'].append({'name':k,'primitives':[{'attributes':at,'indices':I,'material':len(js['materials'])-1}]});js['nodes'].append({'name':k,'mesh':len(js['meshes'])-1});js['scenes'][0]['nodes'].append(len(js['nodes'])-1);tot+=len(tr)//3;print('MESH',name,far,k,'tris',len(tr)//3,'verts',len(ix))
while len(bin_)%4:bin_+=b'\0'
js['buffers']=[{'byteLength':len(bin_)}];h=json.dumps(js).encode();h+=b' '*(-len(h)%4)
open(f'out/{name}{far}.glb','wb').write(struct.pack('<III',0x46546C67,2,12+8+len(h)+8+len(bin_))+struct.pack('<II',len(h),0x4E4F534A)+h+struct.pack('<II',len(bin_),0x4E4942)+bin_)
