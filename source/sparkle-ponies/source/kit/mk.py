# builds one sparkle pony: people/source/make.py with the costume kit put in
import sys;sys.path[:0]=['/root/hum/pony','/root/hum']
S=open('/root/hum/make.py').read()
def r(a,b,n=1):
    global S
    assert S.count(a)==n,(S.count(a),a);S=S.replace(a,b)
r("/root/hum/people.json","/root/hum/pony/ponies.json");r("/root/hum/out/","/root/hum/pony/out/",4);r("'/root/hum/out'","'/root/hum/pony/out'")
r("    bpy.data.objects.remove(full)\n    # one mesh","    from kit import Kit;Kit(globals(),s,full,arm,ez,H,put,P)\n    bpy.data.objects.remove(full)\n    # one mesh")
# the coat: cut at a height that depends on the knee, sequins, fur along every open edge
r("sk_=o_.pop('skirt',0)","sk_=o_.pop('skirt',0);fxn=o_.pop('fx',0);trim=o_.pop('trim',None);ck=o_.pop('cutk',None);cw=o_.pop('cutw',None)\n        if ck:cut=arm.data.bones['calf_l'].head_local.z*ck\n        if cw:cut=arm.data.bones['spine_01'].head_local.z+cw")
r("        if led:\n            k=0","""        if fxn:a_=o.data.attributes.new('fx','FLOAT','POINT');a_.data.foreach_set('value',[float(fxn)]*len(o.data.vertices))
        if trim:
            k=0
            for pts,cl in sorted(loops(o),key=lambda q:-len(q[0]))[:5]:
                t=tube([p for p in resamp(pts,.045,cl)],.030,cl,f'trim{k}',sides=7);attr(t,1,0);copyw(o,t);put(t,mat('trim',None,color=trim,rough=.95),shell=1);k+=1
        if led:
            k=0""")
r("'afro01'","'afro01'",0) if 0 else None
r("1 if name in('skin'","",0) if 0 else None
r("else 1);d=N.new('ShaderNodeMix')","else .30);d=N.new('ShaderNodeMix')")
r("elif n_ in('led','strap','band'):k=.25","elif n_ in('led','strap','band'):k=.25\n        elif n_.startswith(('yarn','tail')):k=.28\n        elif n_.startswith(('fluff','trim','toigo_fisherman')):k=.62")
r("uv.data[li].uv*=k","uv.data[li].uv*=k\n    us=[uv.data[l].uv.copy() for l in range(len(uv.data))]")
r("pack_islands(rotate=True","pack_islands(rotate=False")
r("for k in('shell','led','ledu')}","for k in('shell','led','ledu','fx')}")
r("ledu=at['ledu'][v],","ledu=at['ledu'][v],fx=at['fx'][v],")
r("(None,2600,700)","(None,5800,1500)");r("kill={'lash'} if","kill={'lash','gems'} if");r("'led','lens'}","'led','gems','beads'}")
r("    # one mesh, one picture\n","    for o in out:\n        if 'fx' not in o.data.attributes:o.data.attributes.new('fx','FLOAT','POINT')\n")
r("    for o in [b]+list(P.values()):applied(o,True)","    f0=b.copy();f0.data=b.data.copy();bpy.context.scene.collection.objects.link(f0)\n    for m in list(f0.modifiers):\n        if m.type=='MASK' and 'body' not in m.name.lower() and 'helper' not in m.name.lower():f0.modifiers.remove(m)\n    print('masks',[m.name for m in b.modifiers])\n    for o in [b,f0]+list(P.values()):applied(o,True)")
r("    full=b.copy();full.data=b.data.copy();bpy.context.scene.collection.objects.link(full)","    full=f0")
r("    put(ey,mat('eyes'","    P['body']=b;put(ey,mat('eyes'")
# the rims of a cut coat are evened out, and it stands off the legs
r("            bm.to_mesh(o.data);bm.free()\n        if sk_:","            for _ in range(7):\n                new={}\n                for v in bm.verts:\n                    q=[e.other_vert(v).co for e in v.link_edges if e.is_boundary]\n                    if len(q)==2:new[v]=v.co*.4+(q[0]+q[1])*.3\n                for v,c in new.items():v.co=c\n            if ck:\n                hz=arm.data.bones['thigh_l'].head_local.z+.10\n                for v in bm.verts:\n                    k_=min(1,max(0,(hz-v.co.z)/.35))\n                    if abs(v.co.x)<.34:v.co.y+=(-.05 if v.co.y<0 else .03)*k_;v.co.x*=1+.16*k_\n            bm.to_mesh(o.data);bm.free()\n        if sk_:")
r("            for pts,cl in sorted(loops(o),key=lambda q:-len(q[0]))[:5]:","            for pts,cl in sorted(loops(o),key=lambda q:-len(q[0]))[:6]:\n                mx=sum(p.x for p in pts)/len(pts);my=sum(p.y for p in pts)/len(pts);ln=sum((pts[i]-pts[i-1]).length for i in range(1,len(pts)))\n                if abs(mx)<.1 and (ln<.9 and my>-.03 or max(abs(p.x) for p in pts)<.13 and my>0):continue")
# far shapes: fewer and thicker strands
r("bm.to_mesh(x.data);bm.free();deci(x,n)","ct=bm.verts.layers.float_vector.get('ctr');sd=bm.verts.layers.float.get('sid')\n            if ct:\n                q,w_=(2,1.45) if lod==1 else (5,2.5);ys={i for i,m_ in enumerate(mn) if m_.startswith(('yarn','tail'))};bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index in ys and round(f.verts[0][sd])%q],context='FACES')\n                for v in bm.verts:\n                    if v[sd]>.5:c=Vector(v[ct]);v.co=c+(v.co-c)*w_\n            bm.to_mesh(x.data);bm.free();deci(x,n)")
r("    print('packed',tris(o)","    a3=sum(p.area for p in me.polygons if mn[p.material_index].startswith(('suit_','legs_','donitz','skin')) and me.vertices[p.vertices[0]].co.z<ez-.2);import itertools\n    def ua(p):\n        q=[uv.data[l].uv for l in p.loop_indices];return abs(sum(q[i-1].x*q[i].y-q[i].x*q[i-1].y for i in range(len(q))))/2\n    uv=me.uv_layers['atlas'];a2=sum(ua(p) for p in me.polygons if mn[p.material_index].startswith(('suit_','legs_','donitz','skin')) and me.vertices[p.vertices[0]].co.z<ez-.2);o['uvm']=(a3/a2)**.5;print('uvm',o['uvm'])\n    print('packed',tris(o)")
r("json.dump({'joints':J,'eye':ez}","json.dump({'joints':J,'eye':ez,'uvm':src['uvm']}")
exec(compile(S,'make_pony','exec'),{'__name__':'__main__','__builtins__':__builtins__})
