import numpy as np,sys,gzip,json
a=np.load(f'/w/jet{sys.argv[1]}.npz');o=a['o'][:,0].astype('f4');v=a['v'];N,I=96,40 # frames, first loop frame
q=o[:N].copy()
for i in range(12):
    k=(i+1)/13;k=k*k*(3-2*k);q[N-12+i]=q[N-12+i]*(1-k)+o[I-12+i]*k
q[:,0]=q[:,-1]=0;q[:,:,0]=q[:,:,-1]=0;q[...,-1]=0;q[...,0]=q[...,1]
u=np.clip(q-.07,0,1)/.93;top=[float(np.max(np.nonzero((f>.12).any((0,1)))[0],initial=1)/104) for f in u]
lum=(np.clip(u-.12,0,1)**1.5).sum((1,2,3));u8=np.round(np.clip(u,0,1)*127).astype('u1')*2
u8=u8[...,:104];u8[...,-1]=0;np.save('/w/vol.npy',u8)
b=u8.transpose(0,3,2,1) # frame,z,y,x
g=gzip.compress(b.tobytes(),9);d=np.diff(b.astype('i2'),axis=0,prepend=0).astype('u1');g2=gzip.compress(d.tobytes(),9)
print(u8.shape,'gz',len(g)/1e6,'delta',len(g2)/1e6,'max',u8.max(),'fill',(u8>0).mean());vz=v[40:].mean(0)
print('vz',vz[::21].round(1).tolist());print('top',np.round(top[::8],2).tolist());print('lum',np.round(lum[::8]).tolist())
json.dump(dict(top=[round(x,3) for x in top],lum=[round(float(x/lum[40:].mean()),3) for x in lum]),open('/w/meta.json','w'))
import base64;m=json.load(open('/w/meta.json'));m.update(n=96,loop=40,c=12,r=8,x=48,y=104,fps=30,w=2.6,h=round(104*2*2.6/128,4),z=base64.b64encode(g).decode());json.dump(m,open('/w/flame.json','w'),separators=(',',':'))
