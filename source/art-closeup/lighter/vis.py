# vis.py base rays : which triangles can be seen from anywhere outside; writes base.k
# as a module: see(V, solid, rays). A look downward counts when it reaches knee height at a spot that itself is outside (from there a person can look up), so flat undersides stay and the inside of bodies open at the bottom goes
import sys,numpy as np
from embreex import rtcore_scene as rs
from embreex.mesh_construction import TriangleMesh
def see(V,sol,R,T=1):  # T: how often it has to be seen; 1 % of the looks skips what shows only through a crack
    V=V.astype(np.float32);S=rs.EmbreeScene();TriangleMesh(S,V[sol]);rng=np.random.default_rng(1);vis=~sol;n=np.zeros(len(V),int)
    e1,e2=V[:,1]-V[:,0],V[:,2]-V[:,0];N=np.cross(e1,e2);N/=np.maximum(np.linalg.norm(N,axis=1),1e-12)[:,None]
    def dist(o,d):return np.asarray(S.run(o.astype(np.float32),d.astype(np.float32),query='DISTANCE'))
    for r in range(R):
        w=np.where(~vis)[0]
        if not len(w):break
        k=rng.random((2,len(w)));f=k.sum(0)>1;k[:,f]=1-k[:,f]
        if r%3==0:k=k*.06+np.stack([rng.integers(0,2,len(w))*.92,np.zeros(len(w))])
        s=1 if r%2 else -1;d=rng.normal(size=(len(w),3));d/=np.linalg.norm(d,axis=1)[:,None];nn=N[w]*s;q=(d*nn).sum(1);d-=np.where(q<0,2*q,0)[:,None]*nn;o=V[w,0]+e1[w]*k[0][:,None]+e2[w]*k[1][:,None]+nn*.0015
        t=dist(o,d);dn=d[:,1]<-.02;ok=(t>1e6)&~dn
        i=np.where(dn)[0];h=np.minimum(.3,np.maximum(o[i,1],.01)*.5);l=(o[i,1]-h)/-d[i,1];i,l=i[(t[i]>l)],l[(t[i]>l)]
        for _ in range(4):
            if not len(i):break
            u=rng.normal(size=(len(i),3));u[:,1]=np.abs(u[:,1])*.35;u/=np.linalg.norm(u,axis=1)[:,None];g=dist(o[i]+d[i]*l[:,None],u)>1e6;ok[i[g]]=True;i,l=i[~g],l[~g]
        n[w[ok]]+=1;vis|=n>=T
    return vis
if __name__=='__main__':
    b=sys.argv[1];P=np.fromfile(b+'.v',np.float32).reshape(-1,3);I=np.fromfile(b+'.i',np.uint32).reshape(-1,3).astype(int);see(P[I],np.fromfile(b+'.c',np.uint8)!=82,int(sys.argv[2])).astype(np.uint8).tofile(b+'.k')
