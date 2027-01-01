# skin.py <name>: light shapes with a picture on them: folds, crumpled nylon, paint; teeth, claws, tutu and shoes; which part moves each corner
import bpy,sys,numpy as np,time
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from scipy.spatial import cKDTree as KD
from PIL import Image,ImageDraw,ImageFilter
from shapes import*
import paint
N=sys.argv[1];c=S[N]();z=np.load(f'out/{N}_hi.npz');v,f,s=z['v'],z['f'],z['s'];T=1024;t0=time.time();rng=np.random.default_rng(5)
TRI=int(sys.argv[2]) if len(sys.argv)>2 else 9000
unit=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
tri=np.concatenate([f[:,[0,1,2]],f[:,[0,2,3]]]) if f.shape[1]==4 else f
def vnorm(v,t):
    n=np.zeros_like(v);q=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])
    for i in range(3):np.add.at(n,t[:,i],q)
    return unit(n)
hn=vnorm(v,tri)
# hollows and ridges: how far a corner lies from the average of those around it
e=np.concatenate([tri[:,[0,1]],tri[:,[1,2]],tri[:,[2,0]]]);sv=v.copy()
for _ in range(10):
    a=np.zeros_like(v);k=np.zeros(len(v));np.add.at(a,e[:,0],sv[e[:,1]]);np.add.at(k,e[:,0],1);sv=a/k[:,None]
cav=((v-sv)*hn).sum(1)
def decim(v,f,n,uv=None):
    me=bpy.data.meshes.new('l');me.from_pydata(v.tolist(),[],f.tolist());ob=bpy.data.objects.new('l',me);bpy.context.scene.collection.objects.link(ob);bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=ob;ob.select_set(True)
    m=ob.modifiers.new('d','DECIMATE');m.ratio=n/(len(f)*(2 if f.shape[1]==4 else 1));bpy.ops.object.modifier_apply(modifier='d');return ob
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete()
# the light shape follows the big folds, the picture carries the fine ones
ob=decim(.5*v+.5*sv,f,TRI);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.quads_convert_to_tris();bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.004,area_weight=.3);bpy.ops.object.mode_set(mode='OBJECT')
def read(ob):
    me=ob.data;me.calc_loop_triangles();lt=np.array([t.loops[:] for t in me.loop_triangles]);lv=np.array([l.vertex_index for l in me.loops]);co=np.array([x.co[:] for x in me.vertices],np.float32);uv=np.array([x.uv[:] for x in me.uv_layers[0].data],np.float32);return co,lv,lt,uv
def build(ob):
    co,lv,lt,uv=read(ob);uv=uv*.965+.004;uv[:,1]=1-uv[:,1];nn=vnorm(co,lv[lt]);key=np.concatenate([lv[:,None],np.round(uv*16384).astype(int)],1);u,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);return co[lv[ix]],nn[lv[ix]],uv[ix],inv.reshape(-1)[lt]
P0,N0,U0,T0=build(ob);print(N,'light',len(P0),len(T0))
# ---- fill the picture: which point of the shape is under each dot
A=P0[T0];UV=U0[T0]*T;pos=np.zeros((T,T,3),np.float32);nor=np.zeros((T,T,3),np.float32);gu=np.zeros((T,T,3),np.float32);gv=np.zeros((T,T,3),np.float32);hit=np.zeros((T,T),bool)
for i in range(len(T0)):
    a,b,d=UV[i];x0,y0=np.floor(UV[i].min(0)-1).astype(int);x1,y1=np.ceil(UV[i].max(0)+1).astype(int);x0=max(x0,0);y0=max(y0,0);x1=min(x1,T-1);y1=min(y1,T-1)
    X,Y=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5);D=(b[0]-a[0])*(d[1]-a[1])-(d[0]-a[0])*(b[1]-a[1])
    if abs(D)<1e-9:continue
    w1=((X-a[0])*(d[1]-a[1])-(d[0]-a[0])*(Y-a[1]))/D;w2=((b[0]-a[0])*(Y-a[1])-(X-a[0])*(b[1]-a[1]))/D;w0=1-w1-w2;m=(w0>-.03)&(w1>-.03)&(w2>-.03)
    sub=hit[y0:y1+1,x0:x1+1];inside=(w0>=0)&(w1>=0)&(w2>=0);m=m&(~sub|inside)
    if not m.any():continue
    W=np.stack([w0,w1,w2],-1)[m];q=T0[i];yy,xx=np.nonzero(m);yy+=y0;xx+=x0;pos[yy,xx]=W@P0[q];nor[yy,xx]=W@N0[q];hit[yy,xx]=True
    E1,E2=A[i][1]-A[i][0],A[i][2]-A[i][0];n=np.cross(E1,E2);L=(n@n)+1e-20
    # slope of u and v over the face
    du=(np.cross(E2,n)*(b[0]-a[0])+np.cross(n,E1)*(d[0]-a[0]))/L;dv=(np.cross(E2,n)*(b[1]-a[1])+np.cross(n,E1)*(d[1]-a[1]))/L;gu[yy,xx]=du;gv[yy,xx]=dv
M=hit;p=pos[M];n=unit(nor[M]);kd=KD(v);dd,ii=kd.query(p,k=5,workers=-1);w=1/(dd+.002)**2;w/=w.sum(1,keepdims=True)
hnn=unit((hn[ii]*w[...,None]).sum(1));cv=(cav[ii]*w).sum(1);rest=(s[ii]*w[...,None]).sum(1)
# crumpled nylon: small flat facets, each tilted a little, with a crease between them
def crumple(size,amt,seed):
    r=np.random.default_rng(seed);k=max(50,int(4.2/size**2));pts=v[r.choice(len(v),min(k,len(v)),replace=False)]+r.normal(0,size*.2,(min(k,len(v)),3));q,i=KD(pts).query(p,k=2,workers=-1);tl=r.normal(0,1,(len(pts),3))*amt;g=np.clip((q[:,1]-q[:,0])/(size*.35),0,1)[:,None];return tl[i[:,0]]*(.5+.5*g)+tl[i[:,1]]*(.5-.5*g),np.exp(-((q[:,1]-q[:,0])/(size*.05))**2)
c1,k1=crumple(.055,.085,1);c2,k2=crumple(.022,.055,2)
_,D,E=field(c,rest.astype(np.float32),True);near=D.argmin(1);name=np.array([e[0] for e in E])
col,rough,crs,bump=paint.make(N,dict(p=p,r=rest,n=hnn,D=D,part=name[near],cav=cv,rng=rng,v=v,hn=hn,crease=np.maximum(k1,k2*.6)))
def ao_(P,Nn,far=.6,k=40):
    t=BVHTree.FromPolygons(v[::1].tolist(),tri.tolist());o=np.zeros(len(P));ga=2.399963;ds=np.array([[np.sqrt((i+.5)/k)*np.cos(i*ga),np.sqrt((i+.5)/k)*np.sin(i*ga),np.sqrt(1-(i+.5)/k)] for i in range(k)])
    for i in range(len(P)):
        m=Nn[i];a=np.cross(m,[0,1,0] if abs(m[1])<.9 else [1,0,0]);a/=np.linalg.norm(a);b=np.cross(m,a);q=Vector(P[i]+m*.012)
        for d in ds:
            h=t.ray_cast(q,Vector(a*d[0]+b*d[1]+m*d[2]),far)
            if h[0] is not None:o[i]+=1-h[3]/far*.7
    return np.clip(1-o/k,0,1)
ao=ao_(P0,N0,k=28);ga=KD(P0).query(p,k=4,workers=-1);wa=1/(ga[0]+.004);aot=(ao[ga[1]]*wa).sum(1)/wa.sum(1)
col=col*(1-.55*(1-aot))[:,None]*np.clip(1+cv*22,.72,1.14)[:,None]
tn=unit(hnn+(c1+c2)*crs[:,None]+bump);tn=unit(tn+hnn*0)
g1=gu[M]-n*(gu[M]*n).sum(1,keepdims=True);g2=gv[M]-n*(gv[M]*n).sum(1,keepdims=True);sc=np.maximum(np.linalg.norm(g1,axis=1),np.linalg.norm(g2,axis=1))[:,None]+1e-9;g1/=sc;g2/=sc
m=np.stack([(tn*g1).sum(1),(tn*g2).sum(1)],1)
C=np.zeros((T,T,3),np.float32);R=np.zeros((T,T,3),np.float32);R[...,:2]=.5;R[...,2]=.6;srgb=lambda a:np.clip(a,0,1);C[M]=srgb(col);R[M]=np.stack([m[:,0]*.5+.5,m[:,1]*.5+.5,rough],1)
# spread past the edges of every piece
from scipy.ndimage import distance_transform_edt as edt
q=edt(~M,return_distances=False,return_indices=True);C=C[q[0],q[1]];R=R[q[0],q[1]];k=int(T*.974);C[:,k:]=1;R[:,k:]=[.5,.5,.85]
Image.fromarray((C*255).round().astype(np.uint8)).save(f'out/{N}_c.png');Image.fromarray((np.clip(R,0,1)*255).round().astype(np.uint8)).save(f'out/{N}_n.png')
# ---- who moves what
def weigh(P):
    d,i=kd.query(P,k=3);q=s[i].mean(1).astype(np.float32);_,D,E=field(c,q,True);W=np.zeros((len(P),20),np.float32);w=np.exp(-np.maximum(D-D.min(1,keepdims=True),0)/.028)
    for j,e in enumerate(E):W[:,B[e[1]]]+=w[:,j]
    return W
def top4(W):
    i=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,i,1);w/=w.sum(1,keepdims=True);return i.astype(np.uint8),w
lods=[]
ob2=ob.copy();ob2.data=ob.data.copy();bpy.context.scene.collection.objects.link(ob2);bpy.context.view_layer.objects.active=ob2;md=ob2.modifiers.new('d','DECIMATE');md.ratio=.27;bpy.ops.object.modifier_apply(modifier='d')
snap=KD(s)
def sim(q):d,i=snap.query(q,k=4);return q+(v[i]-s[i]).mean(1)
for l,o in((0,ob),(1,ob2)):
    Pp,Nn,Uu,Tt=build(o) if l else(P0,N0,U0,T0);W=weigh(Pp);K=np.ones((len(Pp),3),np.float32)
    X=paint.extras(N,c,l,sim,lambda q:field(c,q,True));o0=len(Pp)
    for x in X:
        Tt=np.concatenate([Tt,x['t']+len(Pp)]);Pp=np.concatenate([Pp,x['p']]);Nn=np.concatenate([Nn,x['n'] if x.get('n') is not None else vnorm(x['p'],x['t'])]);Uu=np.concatenate([Uu,np.full((len(x['p']),2),.988,np.float32)]);K=np.concatenate([K,np.broadcast_to(x['c'],(len(x['p']),3))]);W=np.concatenate([W,x['w']])
    i4,w4=top4(W);lods.append(dict(p=Pp,n=Nn,u=Uu,t=Tt,k=K,i=i4,w=w4));print(N,'level',l,len(Pp),len(Tt))
np.savez(f'out/{N}_lo.npz',**{f'{k}{l}':x for l,q in enumerate(lods) for k,x in q.items()});print(N,'%.0f s'%(time.time()-t0))
