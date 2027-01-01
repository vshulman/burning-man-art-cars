# sway of each dance: how far the back leans and how fast hips move
import json,struct,base64,numpy as np
H=json.load(open('/root/H.json'));b=open('/root/H.bin','rb').read();D=4+struct.unpack('<I',b[:4])[0]
def up(q):
    x,y,z,w=(q/np.linalg.norm(q,axis=-1,keepdims=True)).T;return np.stack([2*(x*y-w*z),1-2*(x*x+z*z),2*(y*z+w*x)],-1)
for c in H['clips']:
    if c['kind']=='walk':continue
    n=c['n'];Q=np.frombuffer(b,'<i2',n*80,D+c['q']).reshape(n,20,4).astype(float);P=np.frombuffer(b,'<i2',n*3,D+c['p']).reshape(n,3)/8000
    L=[np.degrees(np.arccos(np.clip(up(Q[:,j])[:,1],-1,1))) for j in(0,3,10,17)]
    print(c['name'],c['kind'],n/20,'lean pelvis %.0f/%.0f chest %.0f/%.0f'%(L[0].mean(),L[0].max(),L[1].mean(),L[1].max()),'thigh max %.0f %.0f'%(L[2].max(),L[3].max()),'hips',np.ptp(P,0).round(2),'speed',(np.linalg.norm(np.diff(P,axis=0),axis=1).mean()*20).round(2))
