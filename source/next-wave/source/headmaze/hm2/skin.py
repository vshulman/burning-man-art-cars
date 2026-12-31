# the cloth-covered head as three meshes with their places in the four painted pictures -> skin_0,1,2.npz ; python3 skin.py
import numpy as np,json,sys,bpy,bmesh,cv2
sys.argv=sys.argv[:1]+['-t']
from rend import M,proj;from fair import gridF,X,to
from paint import chart,flatuv,OUT,LAY,FW,FH
from scipy.spatial import cKDTree
D=np.load('cloth.npz');P=D['P'].copy();F=gridF(*map(int,D['sh']));nr,nt=map(int,D['sh']);m=M(P,F);N=m.N
FO=np.einsum('ij,ij->i',np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),m.FN)
if FO.mean()<0:F=F[:,[0,2,1]]
# crown: close the last ring
c=len(P);ring=np.arange((nr-1)*nt,nr*nt);P=np.r_[P,[P[ring].mean(0)]];N=np.r_[N,[[0,0,1.]]];cap=np.c_[ring,np.roll(ring,-1),np.full(nt,c)];n0=np.cross(P[cap[0,1]]-P[cap[0,0]],P[cap[0,2]]-P[cap[0,0]]);cap=cap if n0[2]>0 else cap[:,[1,0,2]];F=np.r_[F,cap]
rng=np.random.default_rng(12)
def onflat(u,v):   # place in the flat view -> on the head
    th=u/(FW-1)*2*np.pi-np.pi;zz=(1-v/(FH-1))*12.3;el=np.clip((zz-8.)/4.3,0,1)*np.radians(80);d=np.stack([np.cos(th)*np.cos(el),np.sin(th)*np.cos(el),np.sin(el)],-1);o=np.stack([0*th-1.5,0*th,np.minimum(zz,8.)],-1)+d*25;p,t,_,_=m.cast(o,-d);return o-d*t[:,None]
def torn(Q,st,amp):
    o=[]
    for a,b in zip(Q,np.roll(Q,-1,0)):
        k=max(1,int(np.linalg.norm(b-a)/st))
        for i in range(k):o.append(a+(b-a)*i/k)
    o=np.array(o);w=rng.normal(0,1,o.shape);w=(w+np.roll(w,1,0)+np.roll(w,-1,0))/1.7+rng.normal(0,.5,o.shape);return o+w*amp
def sd(poly,q):   # distance to an outline, negative inside
    p=poly.astype(np.float32).reshape(-1,1,2);x0,y0=poly.min(0)-8;x1,y1=poly.max(0)+8;d=np.full(len(q),9.);g=np.where((q[:,0]>x0)&(q[:,0]<x1)&(q[:,1]>y0)&(q[:,1]<y1))[0];d[g]=[-cv2.pointPolygonTest(p,(float(a),float(b)),True) for a,b in q[g]];return d
fl=np.stack(flatuv(P),-1);hq_=np.stack(flatuv(np.array([X[f'h{i}'] for i in range(1,26)])),-1);nj=len([k for k in X if k[0]=='j' and k[1:].isdigit()]);jq=np.stack(flatuv(np.array([X[f'j{i}'] for i in range(nj)])),-1);jq[:,0]=(jq[:,0]+FW/2)%FW;fs=fl.copy();fs[:,0]=(fs[:,0]+FW/2)%FW
HO=torn(hq_,5,.9);JO=torn(jq,7,1.0);S_=sd(HO,fl);S_=np.minimum(S_,np.where(P[:,0]<0,sd(JO,fs),9.));NOS=[]
yy,ss,hh=to(P);ys=np.stack([yy,ss],-1)*100
for s_ in('','_'):
    q=np.array([X[n+s_] for n in('n1','n2','n3','n4')]);a,b,_=to(q);q=np.stack([a,b],-1)*100;c_=q.mean(0);q=c_+(q-c_)*1.12;q=torn(q,5,.5);S_=np.minimum(S_,np.where((P[:,0]>3.2)&(hh>0),sd(q,ys),9.));NOS.append(q)
S_[np.abs(S_)<.05]=.05
i3=S_[F]<0;keep=F[~i3.any(1)];cr=F[i3.any(1)&~i3.all(1)];nv=[];nn=[];ed={};out=[]
def mid(a,b):
    k=(min(a,b),max(a,b))
    if k not in ed:t=S_[a]/(S_[a]-S_[b]);ed[k]=len(P)+len(nv);nv.append(P[a]+(P[b]-P[a])*t);nn.append(N[a]+(N[b]-N[a])*t)
    return ed[k]
for t in cr:
    q=[]
    for a,b in zip(t,np.roll(t,-1)):
        if S_[a]>=0:q.append(a)
        if (S_[a]<0)!=(S_[b]<0):q.append(mid(a,b))
    for i in range(1,len(q)-1):out.append((q[0],q[i],q[i+1]))
PC=np.r_[P,nv];NC=np.r_[N,nn];FC=np.r_[keep,np.array(out)];print('cut',len(F),len(FC))
def deci(P,F,n,closed=False):
    me=bpy.data.meshes.new('a');u,inv=np.unique(F,return_inverse=True);me.from_pydata(P[u].tolist(),[],inv.reshape(-1,3).tolist());o=bpy.data.objects.new('a',me);bpy.context.collection.objects.link(o);bpy.context.view_layer.objects.active=o
    md=o.modifiers.new('d','DECIMATE');md.ratio=n/len(F);dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg).to_mesh();V=np.empty(len(e.vertices)*3);e.vertices.foreach_get('co',V);e.calc_loop_triangles();T=np.empty(len(e.loop_triangles)*3,int);e.loop_triangles.foreach_get('vertices',T);bpy.data.objects.remove(o);return V.reshape(-1,3),T.reshape(-1,3)
md=M(P,F,N)
def normals(V,T):   # from the fine mesh, so that light versions are lit alike
    m2=M(V,T);n=m2.N*1.;nf=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);n=np.zeros_like(V)
    for i in range(3):np.add.at(n,T[:,i],nf)
    n/=np.linalg.norm(n,axis=1)[:,None]+1e-12;p,t,u,v=md.cast(V+n*.35,-n);g=(p>=0)&(t<.7);f=F[np.where(g,p,0)];q=N[f[:,0]]*(1-u-v)[:,None]+N[f[:,1]]*u[:,None]+N[f[:,2]]*v[:,None];q/=np.linalg.norm(q,axis=1)[:,None]+1e-9;g&=np.einsum('ij,ij->i',q,n)>.25;return np.where(g[:,None],q,n),nf/(np.linalg.norm(nf,axis=1)[:,None]+1e-12)
A=np.load('painted.npz');tone,col,dark=A['tone'].astype(np.float32),A['col'].astype(np.float32),A['dark'].astype(np.float32)
def colour(V):
    a,b=flatuv(V);k=1.5;g=lambda q:cv2.remap(cv2.GaussianBlur(q,(0,0),4),(a*k).astype(np.float32).reshape(-1,1),(b*k).astype(np.float32).reshape(-1,1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[:,0]
    c=np.stack([g(col[...,i]) for i in range(3)],-1)*g(tone)[:,None]*np.array([.97,.97,1.03]);gd=np.clip(np.exp(-V[:,2]/.55),0,1)[:,None]*.62;return (c*(1-gd)+np.array([.60,.545,.475])*gd)*(1-g(dark)[:,None]*.7)
for lod,n in enumerate((52000,11000,2300)):
    V,T=deci(PC,FC,n);Nn,fn=normals(V,T);ce=V[T].mean(1);sc=np.stack([fn@np.array(o) for o in OUT],1)
    y,s,h=to(ce);sc[:,0]+=.22;sc[(np.abs(y)>4.6)|(s>9.75)|(s<0)|(h<0),0]=-9;sc[:,1]-=((ce[:,0]<-9.9)|(ce[:,0]>2.0))*9;sc[:,2]-=((ce[:,0]<-9.9)|(ce[:,0]>2.0))*9;sc[:,3]-=.18+9*((np.abs(ce[:,1])>5.5)|(ce[:,2]>9.4));sc[:,4]-=np.where(ce[:,2]>9.0,.12,9)
    k=sc.argmax(1);e={}
    for i,t in enumerate(T):
        for a,b in((0,1),(1,2),(2,0)):e.setdefault((min(t[a],t[b]),max(t[a],t[b])),[]).append(i)
    pr=np.array([q for q in e.values() if len(q)==2])
    for _ in range(4):
        w=np.zeros((len(T),5));np.add.at(w,(pr[:,0],k[pr[:,1]]),1);np.add.at(w,(pr[:,1],k[pr[:,0]]),1);k=(sc+w*.17).argmax(1)
    bad=(sc[np.arange(len(k)),k]<-3);print(lod,'tris',len(T),'charts',np.bincount(k,minlength=5),'no chart',bad.sum())
    o={}
    for j in range(5):
        t=T[k==j]
        if not len(t):continue
        u,inv=np.unique(t,return_inverse=True);a,b=chart(j,V[u]);o[f'V{j}']=V[u];o[f'N{j}']=Nn[u];o[f'F{j}']=inv.reshape(-1,3);o[f'U{j}']=np.stack([a,b],-1);o[f'C{j}']=colour(V[u])
    np.savez(f'skin_{lod}.npz',**o)
Vc,Tc=deci(P,F,16000);Vs,Ts=deci(PC,FC,3000);Ns,_=normals(Vs,Ts)
b3=lambda q:onflat(q[:,0],q[:,1]);jj=JO.copy();jj[:,0]=(jj[:,0]-FW/2)%FW
from fair import fro
nos=[]
for q in NOS:
    y,s=q[:,0]/100,q[:,1]/100;o=fro(y,s,np.full(len(y),20.));d=np.repeat([[-np.cos(np.radians(12)),0,np.sin(np.radians(12))]],len(y),0);p,t,_,_=m.cast(o,d);nos.append(o+d*t[:,None])
c_=Vs[Ts].mean(1);Ts=Ts[~((c_[:,0]>2.)&(c_[:,2]<4.9))]
np.savez('closed.npz',P=Vc,F=Tc,Vs=Vs-Ns*.30,Ts=Ts,H=b3(HO),J=b3(jj),N1=nos[0],N2=nos[1],g=P[:nt][::12],JX=np.array([X[f'j{i}'] for i in range(nj)]),cam=D['cam'])
