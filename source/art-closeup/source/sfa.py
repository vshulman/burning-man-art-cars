import numpy as np,json
from PIL import Image
b=open('sf/f.ply','rb').read();h=b.index(b'end_header\n')+11;print(b[:h].decode())
n=int([l for l in b[:h].decode().split('\n') if 'vertex' in l][0].split()[-1]);props=[l.split()[1:] for l in b[:h].decode().split('\n') if l.startswith('property')]
dt=np.dtype([(p[1],{'float':'<f4','uchar':'u1','double':'<f8'}[p[0]]) for p in props]);a=np.frombuffer(b[h:h+n*dt.itemsize],dt)
P=np.stack([a['x'],a['y'],a['z']],1).astype(float);C=np.stack([a['red'],a['green'],a['blue']],1)
J=json.load(open('sf/cams.json'));X=[];cc={};fw=[]
for k,v in J.items():M=np.array(v['M']);X.append(M[0,:3]);cc[k]=-M[:,:3].T@M[:,3];fw.append(M[2,:3])
u=np.linalg.svd(np.array(X))[2][-1];dn=np.mean([np.array(v['M'])[1,:3] for v in J.values()],0);u=u if u@dn<0 else -u
f=np.cross(u,[1,0,0]);f/=np.linalg.norm(f);r=np.cross(f,u);R=np.stack([r,f,u]);Q=P@R.T
np.savez('sf/a.npz',Q=Q,C=C,R=R)
cx={k:R@c for k,c in cc.items()};print({k:np.round(v,2).tolist() for k,v in cx.items()})
print(np.percentile(Q,[1,5,25,50,75,95,99],0).round(2))
def ortho(Q,C,i,j,s,fn,lo,hi,W=1100,dep=None,sg=1):
    k=dep;q=((Q[:,i]>lo[0])&(Q[:,i]<hi[0])&(Q[:,j]>lo[1])&(Q[:,j]<hi[1]));A=Q[q];c=C[q];o=np.argsort(A[:,k]*sg);A,c=A[o],c[o];sc=W/(hi[0]-lo[0]);H=int((hi[1]-lo[1])*sc);im=np.zeros((H,W,3),np.uint8);x=((A[:,i]-lo[0])*sc).astype(int).clip(0,W-1);y=(H-1-(A[:,j]-lo[1])*sc).astype(int).clip(0,H-1)
    for dx in(0,1):
        for dy in(0,1):im[(y+dy).clip(0,H-1),(x+dx).clip(0,W-1)]=c
    Image.fromarray(im).save(fn)
if __name__=='__main__':
    m=np.median(Q,0);ortho(Q,C,0,1,1,'/tmp/o.png',m[:2]-3,m[:2]+3,1100,2,1)
