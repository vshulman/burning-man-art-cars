# sparkle pony costumes: garments grown from the body itself (so they fit), horn, ears, mane, tail, hats. Blender: front is -y, up is z
import bpy,bmesh,math,random,colorsys
len_=len
from mathutils import *
SEQ,MIR,FOIL,MANE,TAIL=4,8,16,32,64
class Kit:
    def __init__(k,G,s,full,arm,ez,H,put,P):
        k.__dict__.update(G=G,s=s,full=full,arm=arm,ez=ez,H=H,put=put,P=P);k.R=random.Random(s['seed']);B=arm.data.bones;k.J={b.name:arm.matrix_world@b.head_local for b in B};k.E={b.name:arm.matrix_world@b.tail_local for b in B}
        keep=G['KEEP'];par={x.name:x.parent.name if x.parent else None for x in B};k.dom=[]
        gn={}
        for g in full.vertex_groups:
            n=g.name
            while n and n not in keep:n=par.get(n)
            gn[g.index]=n
        for v in full.data.vertices:
            w={}
            for g in v.groups:
                n=gn.get(g.group)
                if n:w[n]=w.get(n,0)+g.weight
            k.dom.append(max(w,key=w.get) if w else 'head')
        k.bvh=BVH(full)
        k.cov=[]
        for a,o in s['kit']:getattr(k,a)(**o)
        k.hide()
    def t(k,b,p):
        'how far along a bone a point is'
        a=k.J[b];e=k.E[b] if not b.startswith(('calf','thigh','upperarm','lowerarm')) else k.J[{'calf':'foot','thigh':'calf','upperarm':'lowerarm','lowerarm':'hand'}[b[:-2]]+b[-2:]];d=e-a;return (p-a).dot(d)/d.length_squared
    def hide(k):
        'takes away the skin that lies under a costume, so that it never shows through'
        b=k.P['body'];me=b.data;sz=len(me.vertices);ok=[]
        from mathutils.kdtree import KDTree
        K=KDTree(len(k.full.data.vertices))
        for v in k.full.data.vertices:K.insert(v.co,v.index)
        K.balance()
        for v in me.vertices:
            d=k.dom[K.find(v.co)[1]];t=k.t(d,v.co);ok.append(any(f(d,v.co,t) for f in k.cov))
        bm=bmesh.new();bm.from_mesh(me);bm.verts.ensure_lookup_table();bm.normal_update();un=[v for v in bm.verts if ok[v.index]];ok=[ok[v.index] and all(ok[e.other_vert(v).index] for e in v.link_edges) for v in bm.verts]
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if all(ok[v.index] for v in f.verts)],context='FACES')
        for v,n_ in[(v,v.normal.copy()) for v in un if v.is_valid]:v.co-=n_*.008
        bm.to_mesh(me);bm.free()
    def cloth(k,name,test,off,color,fx=0,n=1200,fur=0,smooth=2,rough=.6,wav=None,flat=0,pipe=None):
        if not fur:k.cov.append(test)
        f0=k.full.data;bm=bmesh.new();bm.from_mesh(f0);bm.verts.ensure_lookup_table();bm.normal_update()
        kill=[]
        for f in bm.faces:
            c=f.calc_center_median();ds=[k.dom[v.index] for v in f.verts];b=max(set(ds),key=ds.count)
            if not test(b,c,k.t(b,c)):kill.append(f)
        if smooth:
            # the faces along the edge are divided first, so the cut follows the line and not the big faces
            K=set(kill);ed={e for e in bm.edges if len({f in K for f in e.link_faces})>1};near={e for f in {f for e in ed for v in e.verts for f in v.link_faces} for e in f.edges}
            bmesh.ops.subdivide_edges(bm,edges=list(near),cuts=1,use_grid_fill=True);bm.normal_update()
            from mathutils.kdtree import KDTree
            D=KDTree(len(f0.vertices))
            for v in f0.vertices:D.insert(v.co,v.index)
            D.balance();kill=[]
            for f in bm.faces:
                c=f.calc_center_median();b=k.dom[D.find(c)[1]]
                if not test(b,c,k.t(b,c)):kill.append(f)
        bmesh.ops.delete(bm,geom=kill,context='FACES')
        # crumbs and corners that hang on one point
        for _ in range(3):
            bad=[f for f in bm.faces if sum(e.is_boundary for e in f.edges)>=len(f.verts)-1]
            if not bad or not smooth:break
            bmesh.ops.delete(bm,geom=bad,context='FACES')
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
        # clean edges: the rim is evened out
        for it in range(36 if smooth else 10):
            rim=[v for v in bm.verts if v.is_boundary];new={}
            for v in rim:
                q=[e.other_vert(v).co for e in v.link_edges if e.is_boundary]
                if len(q)==2 and smooth:new[v]=v.co*.5+(q[0]+q[1])*.25
            for v,c in new.items():
                h=k.bvh.find_nearest(c) if smooth else None;v.co=h[0] if h and h[0] is not None and (h[0]-c).length<.02 else c
            if smooth and it%6==5:bmesh.ops.smooth_vert(bm,verts=list({w for v in rim for e in v.link_edges for w in e.verts if not w.is_boundary}),factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
        for _ in range(smooth):bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
        bm.normal_update();nr={v:v.normal.copy() for v in bm.verts}
        for v in bm.verts:v.co+=nr[v]*(off+(wav(v.co) if wav else 0))
        rim=[v.index for v in bm.verts if v.is_boundary] if bm.verts.index_update() is None else 0
        me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o)
        for g in k.full.vertex_groups:
            if g.name not in o.vertex_groups:o.vertex_groups.new(name=g.name)
        k.G['copyw'](k.full,o)
        if pipe:
            for i,(pts,cl) in enumerate(k.G['loops'](o)):
                t=k.G['tube'](k.G['resamp'](pts,.018,cl),.0042,cl,'strap'+str(i),5);k.G['copyw'](k.full,t);k.fin(t,'strap',pipe,0,None,0,.3);t.data.attributes['led'].data.foreach_set('value',[0]*len(t.data.vertices))
        if n and smooth and not fur:
            # simpler inside, but the edge keeps every point
            k.G['only'](o);g=o.vertex_groups.new(name='inner');R=set(rim);g.add([v.index for v in o.data.vertices if v.index not in R],1,'REPLACE');t=k.G['tris'](o)
            if t>n:m=o.modifiers.new('d','DECIMATE');m.ratio=n/t;m.use_collapse_triangulate=True;m.vertex_group='inner';m.vertex_group_factor=10;bpy.ops.object.modifier_apply(modifier='d')
            o.vertex_groups.remove(o.vertex_groups['inner']);n=None
        return k.fin(o,name,color,fx,n,fur,rough)
    def fin(k,o,name,color,fx=0,n=None,fur=0,rough=.6,ledu=None):
        m=k.G['mat'](name,None,color=color,rough=rough,mask=0)
        for a in('shell','led','ledu'):
            if a not in o.data.attributes:k.G['attr'](o);break
        if ledu is not None:o.data.attributes['ledu'].data.foreach_set('value',ledu)
        k.put(o,m,shell=fur,budget=n);a=o.data.attributes.get('fx') or o.data.attributes.new('fx','FLOAT','POINT');a.data.foreach_set('value',[float(fx)]*len(o.data.vertices));return o
    TOR=('pelvis','spine_01','spine_02','spine_03','clavicle_l','clavicle_r')
    def _cut(k,b,c,t,sleeve,neck,low=0):
        if b in k.TOR:return not(low and c.z>k.J['upperarm_l'].z-.05-.10*(c.y<k.J['spine_03'].y) )
        if b=='neck_01':return t<neck and not low
        if b.startswith('upperarm'):return sleeve>t*.5
        if b.startswith('lowerarm'):return sleeve>.5+t*.5
        return False
    def leotard(k,color,fx,sleeve=.97,neck=.5,low=0,pipe=None):
        cz=k.J['thigh_l'].z-.085
        def T(b,c,t):
            if b.startswith('thigh') or b=='pelvis':return c.z>cz+max(0,abs(c.x)-.035)*(1.15 if c.y<.02 else .62)
            return k._cut(b,c,t,sleeve,neck,low)
        k.cloth('suit_',T,.0055,color,fx,2200,pipe=pipe)
    def top(k,color,fx,sleeve,neck,pipe=None):
        w=k.J['spine_02'].z-.01;k.cloth('suit_',lambda b,c,t:b!='pelvis' and not b.startswith('thigh') and c.z>w-(.0 if not b.startswith(('lower','upper')) else 1) and k._cut(b,c,t,sleeve,neck),.0065,color,fx,1900,pipe=pipe)
    def tights(k,color,fx,hip=0,pipe=None):
        w=k.J['pelvis'].z+(.035 if hip else -.2);k.cloth('legs_',lambda b,c,t:b.startswith('thigh') or b.startswith('calf') and t<.97 or b in k.TOR and c.z<w,.0035,color,fx,1700,pipe=pipe)
    def shaft(k,color,fx,top):k.cloth('shaft_',lambda b,c,t:b.startswith('calf') and t>top,.010,color,fx,800,pipe=(.6,.6,.62))
    def socks(k,color,stripe):
        for i in range(5):
            a=.14+i*.15;k.cloth('sock'+str(i),lambda b,c,t:b.startswith('calf') and a<t<=a+.15,.0085,stripe if i%2==0 else color,0,None,smooth=1)
    def fluff(k,color,tip):
        # two rows of long fur, wider towards the foot
        for i,(a,e,c) in enumerate(((.16,.62,color),(.56,1.02,tip))):
            k.cloth('fluff'+str(i),lambda b,c_,t:b.startswith('calf') and a<t<e,.016,c,0,420,fur=1,wav=lambda p:.022*max(0,1-abs((p.z-(k.J['calf_l'].z*(1-(a+e)/2)+k.J['foot_l'].z*(a+e)/2))/.13)))
    def head(k,w,z,off=0):
        'a point on the head (hair included) at an angle from the front, at a height'
        cs=[v for v in k.H['pts'] if abs(v.z-k.ez)<.05];c=Vector((0,(min(v.y for v in cs)+max(v.y for v in cs))/2,z));d=Vector((math.sin(w),-math.cos(w),0));r=.06
        for b in k.H['bvh']:
            h=b.ray_cast(c+d*.3,-d,.3)
            if h[0]:r=max(r,(h[0]-c).dot(d))
        return c+d*(r+off),d
    def crown(k,f,x=0):
        'a point on the middle line of the head: f 0 forehead, .5 top, 1 nape'
        cs=[v for v in k.H['pts'] if abs(v.z-k.ez)<.05];cy=(min(v.y for v in cs)+max(v.y for v in cs))/2;a=math.radians(-62+200*f);c=Vector((x,cy,k.ez+.03));d=Vector((0,math.sin(a),math.cos(a)));best=None
        for b in k.H['bvh']:
            h=b.ray_cast(c+d*.35,-d,.35)
            if h[0] and (best is None or (h[0]-c).dot(d)>(best-c).dot(d)):best=h[0]
        return (best or c+d*.11),d
    def rigid(k,name,V,F,color,fx=0,bone='head',rough=.3,n=None,uv=None):
        o=k.G['newmesh'](name,V,F,uv,bone=bone);return k.fin(o,name,color,fx,n,0,rough)
    def horn(k,color,fx):
        p,d=k.crown(.13);ax=Vector((0,-.72,.70)).normalized();p=p-ax*.012;s=Vector((1,0,0));q=ax.cross(s);V=[];F=[];N=14;M=30;L=.25
        for i in range(M+1):
            t=i/M;r=.0215*(1-t)**.85+.0008
            for j in range(N):
                w=j/N*math.tau;g=1-.17*(.5+.5*math.cos(2*(w-t*13)))**3;V.append(p+ax*(L*t)+(s*math.cos(w)+q*math.sin(w))*r*g)
        for i in range(M):
            for j in range(N):F.append((i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j))
        k.rigid('horn',V,F,color,fx,rough=.25)
        b=k.G['headband'](k.H,k.ez,k.ez+.052,k.ez+.074,.006,'hb',tilt=-.01);k.fin(b,'hb',[c*.8 for c in color],SEQ,rough=.4)
    def ball(k,V,F,c,r,n=6):
        b=len(V);V.append(c+Vector((0,0,r)))
        for i in(1,2):
            for j in range(n):a=i/3*math.pi;w=j/n*math.tau;V.append(c+Vector((math.sin(a)*math.cos(w),math.sin(a)*math.sin(w),math.cos(a)))*r)
        V.append(c-Vector((0,0,r)))
        for j in range(n):j2=(j+1)%n;F.extend([(b,b+1+j,b+1+j2),(b+1+j,b+1+n+j,b+1+n+j2,b+1+j2),(b+1+n+j,b+1+2*n,b+1+n+j2)])
    def beads(k,color,fx):
        'strings of beads over the forehead and the temples'
        V=[];F=[]
        for i in range(-8,9):
            w=i*.155;L=(2+(i%2)) if abs(i)<5 else 4+abs(i)-4+(i%2)
            for j in range(L):
                p,d=k.head(w,k.ez+.050-j*.0095,.007);k.ball(V,F,p,.0038,5)
        k.rigid('beads',V,F,color,fx,rough=.2)
    def gems(k):
        V=[];F=[]
        for m in(-1,1):
            for x,z,r in((.050,-.012,.0034),(.044,-.020,.0028),(.036,-.025,.0024),(.056,-.002,.0030),(.058,.009,.0024)):
                o=Vector((m*x,-.5,k.ez+z));h=k.H['bvh'][0].ray_cast(o,Vector((0,1,0)))
                if h[0]:k.ball(V,F,h[0]+h[1]*.001,r,5)
        k.rigid('gems',V,F,(.8,.8,.85),MIR,rough=.15)
    def tiara(k,color,fx):
        'wire arches with stones, highest in front'
        V=[];F=[];T=k.G['tube'];pts=[];top=lambda u:.010+.046*math.exp(-(u*2.0)**2)
        def at(u,z):
            p,d=k.head(u*1.5,k.ez+.060+.010*abs(u),.006);return p+Vector((0,0,z))-d*(z*.10)
        L=[[at(i/20-1,0) for i in range(41)],[at(i/20-1,.007) for i in range(41)]]
        for i in range(-5,6):
            c=i/5.6;w=.105
            for s_,h in((1,1),(.55,.62)):L.append([at(c+w*s_*math.cos(a),h*top(c)*math.sin(a)+.006) for a in[math.pi*j/10 for j in range(11)]])
            k.ball(V,F,at(c,top(c)+.010),.0050,6);k.ball(V,F,at(c,top(c)*.34+.006),.0042,5)
        for i in range(25):k.ball(V,F,at(i/12-1,.0035)+Vector((0,-.001,0)),.0034,5)
        k.rigid('stones',V,F,color,fx,rough=.15)
        for i,l in enumerate(L):
            t=T(l,.0017,False,'tiara'+str(i),4);g=t.vertex_groups.new(name='head');g.add(range(len(t.data.vertices)),1,'REPLACE');k.fin(t,'tiara',(.80,.78,.74),FOIL*0,rough=.2)
            t.data.attributes['led'].data.foreach_set('value',[0]*len(t.data.vertices))
    def shades(k,shape,frame,lens):
        V=[];F=[];V2=[];F2=[];z=k.ez-.002;N=26
        def out(w):
            if shape=='heart':x=16*math.sin(w)**3;y=13*math.cos(w)-5*math.cos(2*w)-2*math.cos(3*w)-math.cos(4*w);return x/16*.0315,(y+2)/16*.029
            return math.sin(w)*.027,math.cos(w)*.0255
        for m in(-1,1):
            o=Vector((m*.034,-.5,z));ys=[h_[0].y for dx in(-.022,0,.022) for dz in(-.022,-.01,.012,.022) for h_ in[k.H['bvh'][0].ray_cast(o+Vector((dx*(1 if dx*m>0 else .6),0,dz)),Vector((0,1,0)))] if h_[0]];y=sorted(ys)[1]-.0055;c=Vector((m*.0345,y,z));yaw=Matrix.Rotation(m*-.16,3,'Z');b=len(V)
            for s_,dy in((1.0,.002),(1.0,-.003),(.86,-.003),(.86,.002)):
                for i in range(N):x,q=out(i/N*math.tau);V.append(c+yaw@Vector((x*s_,dy,q*s_)))
            for r in range(3):
                for i in range(N):F.append((b+r*N+i,b+r*N+(i+1)%N,b+(r+1)*N+(i+1)%N,b+(r+1)*N+i))
            b2=len(V2);V2.append(c+yaw@Vector((0,-.0035,0)))
            for i in range(N):x,q=out(i/N*math.tau);V2.append(c+yaw@Vector((x*.9,-.001,q*.9)))
            for i in range(N):F2.append((b2,b2+1+i,b2+1+(i+1)%N))
            # arm of the glasses, back to the ear
            b=len(V);e,_=k.head(m*1.45,z+.006,.002);a=c+yaw@Vector((m*.030,0,.008))
            for p in(a,e,e+Vector((0,.022,-.004))):
                for dz in(-.0022,.0022):V.append(p+Vector((m*.0015,0,dz)))
            F.extend([(b,b+2,b+3,b+1),(b+2,b+4,b+5,b+3)])
        b=len(V);y=V[0].y
        for x in(-.010,.010):
            for dz in(.004,.008):V.append(Vector((x,V[0].y-.001,z+dz)))
        F.append((b,b+2,b+3,b+1));k.rigid('frame',V,F,frame,0,rough=.25);k.rigid('lens',V2,F2,lens,FOIL,rough=.06)
    def cap(k,color,band):
        N=36;V=[];F=[];up=Vector((0,0,1));R=[k.head(i/N*math.tau,k.ez+.052,.007) for i in range(N)]
        b=k.G['headband'](k.H,k.ez,k.ez+.046,k.ez+.084,.009,'hb',tilt=-.006);k.fin(b,'hb',band,SEQ,rough=.3)
        rings=((.078,.006,0),(.092,.022,.3),(.112,.040,.8),(.121,.036,1),(.126,.012,1),(.123,-.04,1))
        for z,e,ft in rings:
            for i in range(N):p,d=R[i];f=math.cos(i/N*math.tau);V.append(Vector((p.x,p.y,k.ez+z+ft*.018*f))+d*e)
        V.append(Vector((0,sum(r[0].y for r in R)/N,k.ez+.122)))
        for r in range(len(rings)-1):
            for i in range(N):F.append((r*N+i,r*N+(i+1)%N,(r+1)*N+(i+1)%N,(r+1)*N+i))
        for i in range(N):F.append(((len(rings)-1)*N+i,(len(rings)-1)*N+(i+1)%N,len(V)-1))
        k.rigid('cap',V,F,color,SEQ,rough=.4)
        V=[];F=[];n=17
        for i in range(n):
            w=(i/(n-1)-.5)*2.3;p,d=k.head(w,k.ez+.050,.008);g=math.cos(w*.68)
            for a,(e,z) in enumerate(((0,0),(.03,-.010),(.055,-.027))):V.append(p+d*e*g+up*(z*g))
            if i:
                for a in range(2):q=(i-1)*3+a;F.append((q,q+3,q+4,q+1))
        k.rigid('visor',V,F,(.02,.02,.025),0,rough=.12)
        # badge: a little gold sun over the visor
        V=[];F=[];p,d=k.head(0,k.ez+.072,.018);V.append(p+d*.006)
        for i in range(20):w=i/20*math.tau;r=.021 if i%2 else .011;V.append(p+Vector((math.sin(w)*r,0,math.cos(w)*r)))
        for i in range(20):F.append((0,1+i,1+(i+1)%20))
        k.rigid('badge',V,F,(.78,.55,.14),MIR,rough=.2)
    def ears(k,color):
        for m in(-1,1):
            V=[];F=[];p,d=k.crown(.40,m*.052);ax=Vector((m*.28,-.10,1)).normalized();sd=Vector((1,0,0));fr=ax.cross(sd).normalized();n=9
            for i in range(n+1):
                t=i/n;w=.029*math.sin(math.pi*min(1,(t*.86+.14)))**.8*(1-t**4)+.0005
                for a in(-1,-.5,0,.5,1):V.append(p-ax*.01+ax*(.105*t)+sd*(a*w)+fr*((1-a*a)*w*.75))
                if i:
                    for j in range(4):q=(i-1)*5+j;F.append((q,q+5,q+6,q+1))
            k.rigid('ear',V,F,color,0,rough=.9)
            k.rigid('earin',[v*1-fr*.0035*-1*0+Vector((0,-.003,0)) for v in V],F,(.9,.6,.7),SEQ,rough=.5)
    # ---- hair made of yarn
    def strands(k,name,roots,col,flag,bone,r0=.0042,step=8,sides=4,end=None):
        'roots: [point, first direction, length, droop]'
        V=[];F=[];U=[];WE=[];CT=[];ID=[]
        for p,d,L,g,lim in roots:
            pts=[p.copy()];v=d.normalized();h=L/step;wob=Vector((k.R.uniform(-1,1),k.R.uniform(-1,1),0))*.12
            for i in range(step):
                v=(v+Vector((0,0,-g))+wob*math.sin(i*1.9+p.x*90)).normalized();q=pts[-1]+v*h
                b=k.bvh.find_nearest(q)
                if b[0]is not None:
                    if (q-b[0]).dot(b[1])<lim and (q-b[0]).length<.09:q=b[0]+b[1]*lim
                v=(q-pts[-1]).normalized();pts.append(q)
            base=len(V)
            for i,c in enumerate(pts):
                a=pts[max(0,i-1)];b=pts[min(step,i+1)];t=(b-a).normalized();s=t.orthogonal().normalized();q=t.cross(s);u=i/step;r=r0*(1.1-.1*u if u<.8 else 1.1-.1*u-(u-.8)*3.6)
                for j in range(sides):w=j/sides*math.tau;V.append(c+(s*math.cos(w)+q*math.sin(w))*r);U.append(min(1,u*L/.7));WE.append(u);CT+=[*c];ID.append(len_(CT)//(3*sides*(step+1))+(1 if len_(CT)%(3*sides*(step+1)) else 0))
                if i:
                    for j in range(sides):F.append((base+(i-1)*sides+j,base+(i-1)*sides+(j+1)%sides,base+i*sides+(j+1)%sides,base+i*sides+j))
        o=k.G['newmesh'](name,V,F,None,bone=None);g0=o.vertex_groups.new(name=bone);g1=o.vertex_groups.new(name=end) if end else None
        for i,u in enumerate(WE):
            w=.72*max(0,u-.15)/.85 if end else 0;g0.add([i],1-w,'REPLACE')
            if w>0:g1.add([i],w,'REPLACE')
        k.fin(o,name,col,flag,None,0,.85,U);a=o.data.attributes.new('ctr','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',CT);a=o.data.attributes.new('sid','FLOAT','POINT');a.data.foreach_set('value',[float(x) for x in ID])
    def mane(k,n,len,cols):
        L=[[] for _ in cols];R=k.R
        for i in range(n):
            f=.20+.80*(i+R.random())/n;x=R.gauss(0,.013);p,d=k.crown(f,x);rise=1-abs(f-.45)*1.3;dr=Vector((x*14+R.gauss(0,.22),.55+R.random()*.35,.0))+d*(1.25*max(.25,rise))
            L[i%__builtins__['len'](cols) if isinstance(__builtins__,dict) else i%3].append((p-d*.004,dr,len*R.uniform(.7,1.1),.34*R.uniform(.8,1.25),.012+R.random()*.022))
        for i,(c,l) in enumerate(zip(cols,L)):k.strands('yarn'+str(i),l,c,MANE,'head',end='spine_03')
    def mohawk(k,n,len):
        R=k.R;m=7
        for j in range(m):
            l=[]
            for i in range(n//m):
                f=.10+.92*(j+R.random())/m;x=R.gauss(0,.008);p,d=k.crown(f,x);l.append((p-d*.005,d+Vector((x*13+R.gauss(0,.10),.30+R.gauss(0,.12),0)),len*(.75+.35*math.sin(math.pi*min(1,f*.9+.1)))*R.uniform(.68,1.12),.085*R.uniform(.7,1.5)+.10*max(0,f-.7),.004))
            k.strands('yarn'+str(j),l,colorsys.hsv_to_rgb(.93-j/m*.92 if j else .95,.88,.80),MANE,'head',r0=.0024,step=6,sides=3)
    def tail(k,n,len,cols):
        R=k.R;z=k.J['thigh_l'].z+.075;h=k.bvh.ray_cast(Vector((0,.5,z)),Vector((0,-1,0)));p=h[0];C=[colorsys.hsv_to_rgb(i/7*.92,.88,.80) for i in range(7)] if cols=='rainbow' else cols
        for j,c in enumerate(C):
            l=[]
            for i in range(n//C.__len__()):
                a=R.uniform(0,math.tau);r=.016*math.sqrt(R.random());x=(j-(C.__len__()-1)/2)*.035 if cols=='rainbow' else R.gauss(0,.05);l.append((p+Vector((math.cos(a)*r,-.004,math.sin(a)*r)),Vector((x*3+R.gauss(0,.16),1,.50+R.gauss(0,.13))),len*R.uniform(.75,1.05),.30*R.uniform(.9,1.12),.02))
            k.strands('tail'+str(j),l,c,TAIL,'pelvis',r0=.0034,step=9,sides=3)
def BVH(o):
    from mathutils.bvhtree import BVHTree
    return BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get())
