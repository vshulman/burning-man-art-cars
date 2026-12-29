import numpy as np,sys,gzip,json,base64
import torch,torch.nn.functional as F
a=np.load(f'/w/hi{sys.argv[1]}.npz');o=a['o'][:,0].astype('f4');out,xy,yy=sys.argv[4],int(sys.argv[5]),int(sys.argv[6]);o=F.interpolate(torch.tensor(o)[:,None],size=(xy,xy,yy),mode='area')[:,0].numpy();vz=a['v'][45:].mean(0);print('gas speed',vz[::24].round(1))
I=int(sys.argv[2]);N=int(sys.argv[3]);B=10
q=o[:N].copy()
for i in range(B):
    k=(i+1)/(B+1);k=k*k*(3-2*k);q[N-B+i]=q[N-B+i]*(1-k)+o[I-B+i]*k
print('edge heat',float(q[:,0].max()),float(q[:,:,0].max()))
X,Y=q.shape[1],q.shape[3]
w=np.minimum(np.minimum(np.arange(X),X-1-np.arange(X))/4,1.);q*=w[None,:,None,None]*w[None,None,:,None];q*=np.minimum((Y-1-np.arange(Y))/8,1.);q[...,0]=q[...,1]
u=np.clip(q-.07,0,1)/.93*float(sys.argv[7]);top=[float(np.max(np.nonzero((f>.12).any((0,1)))[0],initial=1)/Y) for f in u];lum=(np.clip(u-.12,0,1)**1.5).sum((1,2,3))
b=(np.round(np.clip(u,0,1)*127).astype('u1')*2).transpose(0,3,2,1);g=gzip.compress(b.tobytes(),9)
json.dump(dict(top=[round(x,3) for x in top],lum=[round(float(x/lum[I:].mean()),3) for x in lum],n=N,loop=I,c=10,r=N//10,x=X,y=Y,fps=30,w=round(2.6/115*96,4),h=round(6.825/316*240,4),z=base64.b64encode(g).decode()),open('/w/'+out+'.json','w'),separators=(',',':'))
print(b.shape,b.nbytes/1e6,'gz MB',len(g)/1e6,np.round(top[::8],2),np.round(lum[::8]/lum[I:].mean(),2))
