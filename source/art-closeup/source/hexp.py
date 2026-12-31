# python hexp.py name : bakes soft shading into out/<name>_0.blend (LOD=1,2: the lighter ones) and writes compact .glb files.
# _0 -> out/<name>_hq.glb for the close-up shader, _1 and _2 -> out/<name>.glb, out/<name>far.glb for the page's "solid" shader
import bpy,sys,os,json,struct,numpy as np
name,lod=sys.argv[1],int(sys.argv[2]);bpy.ops.wm.open_mainfile(filepath=f'out/{name}_{lod}.blend');sc=bpy.context.scene
CFG=json.load(open(f'{name}.hq.json'));SL=CFG['surfaces']
# material: surface, metres one picture covers, roughness offset, metal, glow code, [near version: mean colour, roughness, surface code]
MT={'steel':('steel',1.9,0,.92,0,(.46,.43,.385),.36,2),'paint':('paint',1.5,0,.10,0,(.78,.78,.78),.36,0),'tyre':('tyre',1,0,0,0,(.14,.12,.094),.9,0),'rubb':('frame',1.2,.2,0,0,(.095,.095,.095),.85,0),'frame':('frame',1.1,.06,.35,0,(.095,.097,.10),.6,0),'iron':('iron',1.3,0,.55,0,(.155,.12,.104),.6,3),'shield':('shield',.42,0,.95,0,(.48,.466,.43),.3,0),
 'chrome':(None,1,.10,1,0,(.62,.62,.61),.12,0),'mirr':(None,1,.02,1,0,(.85,.86,.88),.05,0),'glas':(None,1,.05,0,0,(1,1,1),.06,0),'flat':(None,1,.62,0,0,(1,1,1),.6,0),'lred':(None,1,.16,0,.5,(1,1,1),.3,.85),'lamb':(None,1,.16,0,.3,(1,1,1),.3,.7),'lhed':(None,1,.08,0,.7,(1,1,1),.2,.35)}
MT.update({k:tuple(v) for k,v in CFG.get('materials',{}).items()})
OWN=CFG.get('own',[]);obs=[o for o in sc.objects if o.type=='MESH'];mn=lambda o:o.data.materials[0].name.split('.')[0]
sc.render.engine='CYCLES';sc.cycles.samples=(48,40,24)[lod];w=bpy.data.worlds.new('w');sc.world=w;w.light_settings.distance=CFG.get('reach',2.4);sc.render.bake.target='VERTEX_COLORS';bpy.ops.mesh.primitive_plane_add(size=400);g=bpy.context.object
GR={}
for o in obs:
    m=mn(o);me=o.data;nl=len(me.loops);gk=m if m in OWN else 'main';A,off=GR.setdefault(gk,[[[],[],[],[],[],[]],0]);vi=np.empty(nl,int);me.loops.foreach_get('vertex_index',vi)
    if m=='leaf':ao=np.ones(nl)
    a=me.color_attributes.new('ao','BYTE_COLOR','CORNER');me.color_attributes.active_color=a
    for x in bpy.context.selected_objects:x.select_set(False)
    o.select_set(True);bpy.context.view_layer.objects.active=o;m=='leaf' or bpy.ops.object.bake(type='AO');c=np.empty(nl*4,np.float32);a.data.foreach_get('color',c);v=c.reshape(-1,4)[:,0]
    n=np.empty(nl*3,np.float32);me.corner_normals.foreach_get('vector',n);n=n.reshape(-1,3)
    co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)[vi]
    # corners that share a place and a direction share their shading
    k=np.concatenate([np.round(co*400),np.round(n*3)],1).astype(np.int64);_,inv=np.unique(k,axis=0,return_inverse=True);inv=inv.ravel();ao=(np.bincount(inv,v)/np.bincount(inv))[inv];print(m,round(float(ao.mean()),2),end=' ');ao=.08+.92*np.clip(ao,0,1)**.62
    if m in CFG.get('lit',{}):ao=np.maximum(ao,CFG['lit'][m])
    t=np.empty(len(me.vertices)*4,np.float32);me.color_attributes['tint'].data.foreach_get('color',t);t=t.reshape(-1,4)[:,:3][vi]
    uv=np.empty(nl*2,np.float32);me.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,2)
    if m in OWN:
        pv=np.empty(len(me.vertices)*4,np.float32);me.color_attributes['pv'].data.foreach_get('color',pv);pk=pv.reshape(-1,4)[vi].copy()
        if m=='leaf':
            c0=np.array(CFG['leaf_center']);d=np.linalg.norm((co-c0)*[1,1,1.05],axis=1);ao=np.clip(.30+.75*((d-CFG.get('leaf_ao',[2.2,3.6])[0])/CFG.get('leaf_ao',[2.2,3.6])[1]),.3,1);nn=(co-c0)/np.maximum(d,.1)[:,None];w=(.40,.60,.60)[lod];n=n*(1-w*.75)+nn*w;n/=np.linalg.norm(n,axis=1)[:,None];pk[:,1]=ao;ao=np.where(ao>0,ao,1)
        elif m=='birds':pk[:,0]=ao
        elif m=='scr':pk[:]=(.85,0,0,.25)  # the game's screen is drawn by the page
        else:pk[:,3]=ao
        col=np.concatenate([np.sqrt(np.clip(t*(1 if m=='birds' or m in CFG.get('raw',[]) else ao[:,None]),0,1)),np.ones((nl,1))],1)
        me.calc_loop_triangles();tr=np.empty(len(me.loop_triangles)*3,int);me.loop_triangles.foreach_get('loops',tr)
        for L,x in zip(A,(co,n,uv,col,pk,tr+off)):L.append(x)
        GR[gk][1]+=nl;continue
    sf,ts,ro,mt,em,mean,r1,code=MT[m]
    if lod==0 and CFG.get('norm') and sf:  # the picture's own colour is taken out, so that the paint keeps the tint it was given
        from PIL import Image;q=np.asarray(Image.open(f'/root/site/tex/hq/{sf}_a.webp').convert('RGB').resize((64,64)))/255.;mc=(q**2).mean((0,1));t=np.clip(t/np.maximum(mc,.12),0,2)
    if lod==0:
        col=np.concatenate([np.sqrt(np.clip(t/2,0,1)),ao[:,None]],1);pk=np.tile([.5+ro/2 if sf else ro,mt,((SL.index(sf)+1) if sf else 0)/15,em],(nl,1));uv=uv/ts
    else:
        a2=.12+.88*np.clip(ao*1.12,0,1)**.9;col=np.concatenate([np.sqrt(np.clip(t*np.array(mean)*a2[:,None],0,1)),np.ones((nl,1))],1);pk=np.tile([r1,mt,0 if em else code/3,code if em else 0],(nl,1))
    me.calc_loop_triangles();tr=np.empty(len(me.loop_triangles)*3,int);me.loop_triangles.foreach_get('loops',tr)
    for L,x in zip(A,(co,n,uv,col,pk,tr+off)):L.append(x)
    GR[gk][1]+=nl
b=b'';js={'asset':{'version':'2.0','generator':'hexp.py'},'scene':0,'scenes':[{'nodes':[]}],'nodes':[],'accessors':[],'bufferViews':[],'materials':[],'meshes':[]}
def acs(a,ct,ty,norm=False,tgt=34962,mm=False):
    global b
    b+=b'\0'*(-len(b)%4);d=a.tobytes();js['bufferViews'].append({'buffer':0,'byteOffset':len(b),'byteLength':len(d),'target':tgt});b+=d;q={'bufferView':len(js['bufferViews'])-1,'componentType':ct,'count':len(a),'type':ty}
    if norm:q['normalized']=True
    if mm:q['min']=a.min(0).tolist();q['max']=a.max(0).tolist()
    js['accessors'].append(q);return len(js['accessors'])-1
for gk in sorted(GR,key=lambda k:k!='main'):
    A=GR[gk][0]
    co,n,uv,col,pk,tr=[np.concatenate(x) for x in A];co=co[:,[0,2,1]]*[1,1,-1];n=n[:,[0,2,1]]*[1,1,-1];u8=lambda a:np.clip(np.round(a*255),0,255).astype(np.uint8)
    if gk=='main' and CFG.get('uvq'):uv=np.round(uv*CFG['uvq'])/CFG['uvq']
    key=np.concatenate([np.round(co*4000).astype(np.int64),np.round(n*50).astype(np.int64),np.round(uv*2048).astype(np.int64),u8(col).astype(np.int64)//3,u8(pk).astype(np.int64)],1);_,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);I=inv.ravel()[tr].reshape(-1,3)
    I=I[(I[:,0]!=I[:,1])&(I[:,1]!=I[:,2])&(I[:,0]!=I[:,2])].ravel()
    f=lambda x:x[ix].astype(np.float32)
    at={'POSITION':acs(f(co),5126,'VEC3',mm=True),'NORMAL':acs(f(n),5126,'VEC3'),'TEXCOORD_0':acs(f(uv),5126,'VEC2'),'COLOR_0':acs(u8(col[ix]),5121,'VEC4',True),'_PACK':acs(u8(pk[ix]),5121,'VEC4',True)}
    nm=('hq' if lod==0 else 'solid') if gk=='main' else 'solid' if gk=='scr' else gk;q=len(js['meshes']);js['materials'].append({'name':nm});js['nodes'].append({'name':nm,'mesh':q});js['scenes'][0]['nodes'].append(q);js['meshes'].append({'name':nm,'primitives':[{'attributes':at,'indices':acs(I.astype(np.uint32),5125,'SCALAR',tgt=34963),'material':q}]});print('MESH',name,lod,nm,'tris',len(I)//3,'verts',len(ix),'ao',round(float(ao.mean()),2))
b+=b'\0'*(-len(b)%4);js['buffers']=[{'byteLength':len(b)}];h=json.dumps(js).encode();h+=b' '*(-len(h)%4)
open(f"out/{name}{('_hq','','far')[lod]}.glb",'wb').write(struct.pack('<III',0x46546C67,2,28+len(h)+len(b))+struct.pack('<II',len(h),0x4E4F534A)+h+struct.pack('<II',len(b),0x4E4942)+b)
