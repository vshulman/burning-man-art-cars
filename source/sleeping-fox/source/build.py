# python3 build.py hq|near|far|ground [spp]: makes one version of the fox, works out its light with Cycles and saves out/fox_<lod>.npz
import sys,time
from kit import *
import foxgeo as G
S=G.S;lod=sys.argv[1];spp=int(sys.argv[2]) if len(sys.argv)>2 else 64;t0=time.time();R=rng(2);th=.115;hq=lod in('hq','ground')
# parts: each (V, N per corner, F, colour, uv, em), everything with its own corners
PV=[];PN=[];PF=[];PC=[];PU=[];PE=[];nv=[0]
def put(V,N,F,C,U,em):
    V=np.asarray(V,float);n=len(V);PV.append(V);PN.append(np.broadcast_to(np.asarray(N,float),(n,3)).copy());PF.append(np.asarray(F)+nv[0]);PC.append(np.broadcast_to(np.asarray(C,float),(n,3)).copy());PU.append(np.asarray(U,float));PE.append(np.full(n,em,float));nv[0]+=n
WOOD,CLOTH,CORE=.262,.267,.272
K=dict(hq=dict(tol=.018,ds=.42),ground=dict(tol=.03,ds=.8),near=dict(tol=.055,ds=1.25,g=.2))
def skin_normal(P):
    h=.1;return G.nz(np.stack([G.solid(P+np.eye(3)[i]*h)[0]-G.solid(P-np.eye(3)[i]*h)[0] for i in range(3)],-1))
def layers():
    for z,rings in G.layers(**K[lod]):
        rings=[G.ccw(r,i==0) for i,r in enumerate(rings)];p,tr=G.tri(rings);n=len(p);zj=z+R.normal()*.004;sh=R.uniform(.84,1.10);o=R.random(2)*9
        q=np.c_[p,np.full(n,z)];c=G.paint(q,G.tail(q),R)*sh;b=np.c_[p,np.full(n,zj)]*S;t=np.c_[p,np.full(n,zj+th)]*S
        a=R.random()*.5-.25;uv=np.c_[p[:,0]*math.cos(a)+p[:,1]*math.sin(a),-p[:,0]*math.sin(a)+p[:,1]*math.cos(a)]*S+o
        put(t,(0,0,1),tr,c,uv,WOOD);put(b,(0,0,-1),tr[:,::-1],c*.9,uv,WOOD);s0=0
        for ri,r in enumerate(rings):
            k=len(r);e=np.roll(r,-1,0)-r;L=np.linalg.norm(e,axis=1);nn=np.c_[e[:,1],-e[:,0]]/np.maximum(L,1e-6)[:,None];m=G.nz(nn+np.roll(nn,1,0));m3=np.c_[m,np.zeros(k)];bd=(np.roll(nn,1,0)*nn).sum(1)<.55
            if ri==0:
                g=skin_normal(np.c_[r,np.full(k,z+th/2)]);w=(g*m3).sum(1,keepdims=True)>.15;m3=np.where(w,G.nz(m3+.55*g),m3)
            u=np.r_[0,np.cumsum(L)]*S;i=np.arange(k);j=(i+1)%k;cc=c[s0:s0+k]
            # every stretch has its own corners where the ring bends sharply
            A=m3[i].copy();B=m3[j].copy();f=np.c_[nn,np.zeros(k)];A[bd[i]]=f[bd[i]];B[bd[j]]=f[bd[j]]
            V=np.stack([b[s0+i],b[s0+j],t[s0+j],t[s0+i]],1).reshape(-1,3);N=np.stack([A,B,B,A],1).reshape(-1,3);C=np.stack([cc[i],cc[j],cc[j],cc[i]],1).reshape(-1,3)
            U=np.stack([np.c_[u[:-1],0*i],np.c_[u[1:],0*i],np.c_[u[1:],0*i+th*S],np.c_[u[:-1],0*i+th*S]],1).reshape(-1,2)+o
            put(V,N,np.concatenate([np.c_[i*4,i*4+1,i*4+2],np.c_[i*4,i*4+2,i*4+3]]),C,U,WOOD);s0+=k
def box(a,b,w,h,c,up=(0,0,1),em=WOOD):
    a=np.array(a,float);b=np.array(b,float);d=G.nz(b-a);s=np.cross(d,up);s=G.nz(s) if np.linalg.norm(s)>1e-3 else np.array([1.,0,0]);t=np.cross(s,d);L=np.linalg.norm(b-a);o=R.random(2)*9
    for n,x,hw,hh,wd in((t,s,w/2,h/2,w),(-t,-s,w/2,h/2,w),(s,-t,h/2,w/2,h),(-s,t,h/2,w/2,h)):
        V=[a+n*hh-x*hw,b+n*hh-x*hw,b+n*hh+x*hw,a+n*hh+x*hw];f=[[0,2,1],[0,3,2]] if np.cross(V[1]-V[0],V[3]-V[0])@n<0 else [[0,1,2],[0,2,3]];put(V,n,f,c,[[0,0],[L,0],[L,wd],[0,wd]]+o,em)
    for p,n in((a,-d),(b,d)):V=[p-s*w/2-t*h/2,p+s*w/2-t*h/2,p+s*w/2+t*h/2,p-s*w/2+t*h/2];f=[[0,2,1],[0,3,2]] if np.cross(V[1]-V[0],V[3]-V[0])@n<0 else [[0,1,2],[0,2,3]];put(V,n,f,c,np.array([[0,0],[w,0],[w,h],[0,h]])+o,em)
def sweep(P,w,h,c,up,em=WOOD,close=False):
    P=np.asarray(P,float);n=len(P)
    for i in range(n if close else n-1):
        a,b=P[i],P[(i+1)%n];d=G.nz(b-a)*min(w,h)*.22;box(a-d,b+d,w,h,c,up if np.ndim(up)==1 else up[i],em)
def extras():
    near=lod=='near'
    for e in G.eyes():
        if near and len(e)>3:e=e[::2]
        # lids are tapered: thick in the middle
        k=len(e);u=np.linspace(-1,1,k)
        for i in range(k-1):
            w=(.175*(1-.55*abs(u[i]+u[i+1])/2) if k>3 else .085-.02*i)*S;d=G.nz(e[i+1]-e[i])*.02*S;box(e[i]*S-d,e[i+1]*S+d,w,.14*S,np.array((.030,.019,.014))*R.uniform(.8,1.25),tuple(G.FW))
    # three arches of bent wood stand in each doorway
    for a,h,w in G.DOORS:
        q=np.array([math.cos(math.radians(a)),math.sin(math.radians(a))]);s=np.array([-q[1],q[0]])
        lo=G.door_out(a,h,w);sg=14 if near else 36
        # each arch is glued from three curved boards, the outer one the deepest
        for k,off in enumerate((.15,-.75,-1.65)[:1 if near else 3]):
            for r0,r1,dp,cc in((.06,.17,.20,(.50,.27,.10)),(.17,.29,.34,(.66,.40,.17)),(.29,.37,.24,(.50,.27,.10)))if not near else((.06,.37,.34,(.60,.35,.145)),):
                x=np.linspace(0,pi,sg);zl=np.linspace(0,h-w,2)[:-1];o=np.r_[-np.ones(len(zl)),-np.cos(x),np.ones(len(zl))];zz=np.r_[zl,np.full(sg,h-w),zl[::-1]];up=np.r_[0*zl,np.sin(x),0*zl]
                pt=lambda r,d:np.c_[(q*(lo+off+d))[None]+s*(o*(w+r))[:,None],zz+up*(w+r)]*S
                nr=np.c_[s*o[:,None],up];n=len(o);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pt(r1,0),axis=0),axis=1))];oo=R.random(2)*9;cv=np.array(cc)*R.uniform(.92,1.08)
                for A,B,nn,wd in((pt(r1,-dp/2),pt(r1,dp/2),nr,dp),(pt(r0,dp/2),pt(r0,-dp/2),-nr,dp),(pt(r1,dp/2),pt(r0,dp/2),np.tile([*q,0.],(n,1)),r1-r0),(pt(r0,-dp/2),pt(r1,-dp/2),np.tile([*-q,0.],(n,1)),r1-r0)):
                    V=np.r_[A,B];i_=np.arange(n-1);f=np.r_[np.c_[i_,i_+1,i_+n+1],np.c_[i_,i_+n+1,i_+n]]
                    if np.cross(V[f[0,1]]-V[f[0,0]],V[f[0,2]]-V[f[0,0]])@nn[0]<0:f=f[:,::-1]
                    put(V,np.r_[nn,nn],f,cv,np.r_[np.c_[L,0*L],np.c_[L,0*L+wd*S]]+oo,WOOD)
    # the heart: a lantern of nested wooden rings around a soft core
    H=G.HEART*S;rad=1.28;n=24 if hq else 12;a=np.arange(n)/n*2*pi
    zs=np.linspace(-.92,.92,11 if hq else 7)
    for iz,z in enumerate(zs):
        r=rad*math.sqrt(1-z*z)+.06;P=H+np.c_[np.cos(a)*r,np.sin(a)*r,np.full(n,z*rad)];sweep(P,.17,.045,(.62,.20,.05),(0,0,1),WOOD,True)
    for x in np.arange(4)/4*2*pi:sweep(H+np.stack([[math.cos(x)*math.cos(t)*rad*.97,math.sin(x)*math.cos(t)*rad*.97,math.sin(t)*rad] for t in np.linspace(-1.3,1.3,8 if hq else 5)]),.06,.05,(.10,.05,.03),(-math.sin(x),math.cos(x),0))
    m=(20,12) if hq else (10,7);V=[];N=[];F=[]
    for i in range(m[1]+1):
        for j in range(m[0]):t=pi*i/m[1];f=2*pi*j/m[0];d=np.array([math.sin(t)*math.cos(f),math.sin(t)*math.sin(f),math.cos(t)]);V.append(H+d*.86);N.append(d)
    for i in range(m[1]):
        for j in range(m[0]):p,q=i*m[0]+j,i*m[0]+(j+1)%m[0];F+=[[p,p+m[0],q+m[0]],[p,q+m[0],q]]
    put(V,N,F,(1,.8,.6),np.zeros((len(V),2)),CORE)
    for x in np.arange(3)/3*2*pi+.4:box(H+[math.cos(x)*.5,math.sin(x)*.5,rad*.9],np.array([G.OCU[0]+math.cos(x)*(G.OCU[2]+.15),G.OCU[1]+math.sin(x)*(G.OCU[2]+.15),5.95])*S,.035,.035,(.05,.04,.035))
    # lanterns along the wall inside
    for p in LAN:
        x,y=p*S
        for b,t,w,c,em in((0,.07,.34,(.10,.05,.025),WOOD),(.07,.50,.24,(1,.72,.42),CORE),(.50,.57,.36,(.10,.05,.025),WOOD)):box((x,y,b),(x,y,t),w,w,c,(1,0,0),em)
# where the lanterns stand: a line .55 inside the wall, not in the doorways
def lanterns():
    o=[]
    for a in np.arange(0,360,11.):
        q=np.array([math.cos(math.radians(a)),math.sin(math.radians(a))]);l=np.linspace(4,15,400);P=np.c_[l[:,None]*q,np.full(400,.35)];d,_=G.cut(P);bd=G.body(P);w=np.where((d<0)&(l>7))[0]
        if not len(w):continue
        r=l[w[0]]-.45;p=q*r
        if all(abs(G.dcoord(np.array([*p,0]),b)[1])>h+.4 or G.dcoord(np.array([*p,0]),b)[0]<0 for b,_,h in G.DOORS):o.append(p)
    return np.array(o)
LAN=lanterns();print('lanterns',len(LAN))
if lod=='far':
    from skimage import measure
    g=.42;x=np.arange(-17,17,g);y=np.arange(-20,16,g);z=np.arange(-.21,12.6,g);P=np.stack(np.meshgrid(x,y,z,indexing='ij'),-1);d=G.solid(P)[0]
    for a,h,w in G.DOORS:l,o=G.dcoord(P,a);d=np.maximum(d,-np.maximum(G.arch(o,P[...,2],h,w),l*0+8.5-l))
    V,F,N,_=measure.marching_cubes(d,0,gradient_direction='ascent');V=V*g+[x[0],y[0],z[0]];V[:,2]=np.maximum(V[:,2],0);a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]];N=np.zeros_like(V);fn=np.cross(b-a,c-a);[np.add.at(N,F[:,i],fn) for i in range(3)];N=G.nz(N)
    dd=(G.solid(V+N*.2)[0]-G.solid(V-N*.2)[0]);print('outward',(dd>0).mean());V=V.copy()
    if (dd>0).mean()<.5:F=F[:,::-1];N=-N
    ok=~((V[F][:,:,2]<.02).all(1));put(V*S,N,F[ok],G.paint(V,G.tail(V),R),V[:,:2],WOOD)
    for e in G.eyes():
        if len(e)>3:
            e=e[::3]
            for i in range(len(e)-1):box(e[i]*S,e[i+1]*S,.22*S,.2*S,(.014,.011,.011),tuple(G.FW))
else:
    layers();extras()
    # the lining: cloth stretched in the middle of the walls. It hides what is behind and glows through the gaps
    from skimage import measure
    g=.5 if lod=='hq' else .6;x=np.arange(-17,17,g);y=np.arange(-20,16,g);z=np.arange(-.5,12.6,g);P=np.stack(np.meshgrid(x,y,z,indexing='ij'),-1);b_=G.smin(G.body(P),G.head(P),.35);t_=G.tail(P);d=np.minimum(b_,t_)+.30
    Vl,Fl,_,_=measure.marching_cubes(d,0);Vl=Vl*g+[x[0],y[0],z[0]];Vl[:,2]=np.maximum(Vl[:,2],0);a,b,c=(Vl[Fl[:,i]] for i in range(3));fn=np.cross(b-a,c-a);Nl=np.zeros_like(Vl);[np.add.at(Nl,Fl[:,i],fn) for i in range(3)];Nl=G.nz(Nl)
    if (G.solid(Vl+Nl*.2)[0]-G.solid(Vl-Nl*.2)[0]>0).mean()<.5:Fl=Fl[:,::-1];Nl=-Nl
    m=(a+b+c)/3;ok=(m[:,2]>.03)&~((np.hypot(m[:,0]-G.OCU[0],m[:,1]-G.OCU[1])<G.OCU[2]+.35)&(m[:,2]>3))
    for an,h,w in G.DOORS:l,o=G.dcoord(m,an);ok&=~((G.arch(o,m[:,2],h,w)<.25)&(l>3))
    if lod!='ground':us=np.unique(Fl[ok]);rm=np.zeros(len(Vl),int);rm[us]=np.arange(len(us));put(Vl[us]*S,Nl[us],rm[Fl[ok]],(.50,.22,.09),Vl[us][:,:2],CLOTH);print('lining',ok.sum())
V=np.concatenate(PV);N=np.concatenate(PN);F=np.concatenate(PF);C=np.concatenate(PC);U=np.concatenate(PU);E=np.concatenate(PE);print(lod,'tris',len(F),'verts',len(V),'size',np.ptp(V,0),round(time.time()-t0,1))
# ---- light
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=spp;sc.cycles.max_bounces=4;sc.cycles.diffuse_bounces=3;sc.cycles.use_denoising=False
def vmat(name):
    k=N_(name);v=k.n('VertexColor');v.layer_name='Col';k.l(v.outputs[0],k.b.inputs['Base Color']);k.b.inputs['Roughness'].default_value=1;k.b.inputs['Specular IOR Level'].default_value=0;return k.m
import kit;N_=kit.N
if lod=='far':np.savez('out/fox_far.npz',V=V,N=N,F=F,C=C,U=U,E=E);sys.exit()
core=E==CORE;solid=~core[F[:,0]]&(E[F[:,0]]!=CLOTH)
o=mesh('fox',V,F[solid],vmat('w'),None,C);g=mesh('g',[(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)],plain('g',(.42,.34,.25),1),[(0,0),(1,0),(1,1),(0,1)])
me=o.data;nl=len(me.loops);vi=np.empty(nl,int);me.loops.foreach_get('vertex_index',vi);at=me.color_attributes.new('bk','FLOAT_COLOR','CORNER');me.color_attributes.active_color=at
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0;w.light_settings.distance=14
HT=G.HEART*S;W1=(1,1,1)
def grp(k):
    if k==0:lamp(tuple(HT),3000,W1,1.1)
    if k==1:
        for p in LAN:lamp((p[0]*S,p[1]*S,.75),75,W1,.16)
        for f,s,u,e in((0,0,.2,420),(2.9,0,-.75,110),(-.5,2.05,2.6,70),(-.5,-2.05,2.6,70)):lamp(tuple(G.hw(f,s,u)*S),e,W1,.25)
        for a in range(178,248,11):x,y=G.arc(11.9+(a-180)*.034,a);lamp((x*S,y*S,1.7*S),170,W1,.35)
    if k==2:
        spot((-9,-33,.3),tuple(G.hw(1,0,.9)*S),5200,W1,48,.6);spot((7,-35,.3),tuple(G.hw(-.3,0,2.5)*S),3600,W1,44,.6);spot((-30,-16,.3),(-9,-4,8.),5200,W1,62,.6)
        spot((31,-16,.3),(8,-2,9),5200,W1,62,.6);spot((27,24,.3),(6,8,8),5200,W1,62,.6);spot((-20,29,.3),(-5,9,8),5200,W1,62,.6)
def clear():
    for x in [x for x in sc.objects if x.type=='LIGHT']:bpy.data.objects.remove(x)
if lod=='ground':
    im=bpy.data.images.new('b',256,256,float_buffer=True);m=g.data.materials[0];t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=im;m.node_tree.nodes.active=t;g.select_set(True);bpy.context.view_layer.objects.active=g;sc.render.bake.target='IMAGE_TEXTURES';sc.render.bake.margin=0;R_=[]
    g.scale=(.6,.6,1)   # 72 m across
    for k in(0,1,2):clear();grp(k);bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'});a=np.empty(256*256*4,np.float32);im.pixels.foreach_get(a);R_.append(a.reshape(256,256,4)[...,0].copy());print('ground',k,R_[-1].max(),round(time.time()-t0))
    bpy.ops.object.bake(type='AO');a=np.empty(256*256*4,np.float32);im.pixels.foreach_get(a);R_.append(a.reshape(256,256,4)[...,0].copy());np.savez('out/fox_ground.npz',L=np.stack(R_));sys.exit()
o.select_set(True);bpy.context.view_layer.objects.active=o;sc.render.bake.target='VERTEX_COLORS';res=[]
key=np.concatenate([np.round(V*200),np.round(N*3)],1).astype(np.int64);_,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel()
def avg(c):  # per vertex, corners in one place and direction share
    s=np.bincount(inv[vi],c,inv.max()+1);n=np.bincount(inv[vi],minlength=inv.max()+1);return (s/np.maximum(n,1))[inv]
for k in(0,1,2,3):
    clear()
    if k<3:grp(k);bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'})
    else:bpy.ops.object.bake(type='AO')
    c=np.empty(nl*4,np.float32);at.data.foreach_get('color',c);v=avg(c.reshape(-1,4)[:,0]);res.append(v);print('bake',k,'mean',round(float(v.mean()),3),'99%',round(float(np.percentile(v,99)),2),round(time.time()-t0))
np.savez(f'out/fox_{lod}.npz',V=V,N=N,F=F,C=C,U=U,E=E,L=np.stack(res))
