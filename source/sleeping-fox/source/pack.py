# python3 pack.py : the three versions as .glb for hpack.mjs. Light is kept in the last attribute: red the heart, green the lanterns, blue the lamps outside
import numpy as np,json,struct
from scipy.spatial import cKDTree
import foxgeo as G
LM=np.array([4.2,3.2,.60]);WM=np.array([.306,.252,.19]);D={k:dict(np.load(f'out/fox_{k}.npz')) for k in('hq','near','far')}
u8=lambda a:np.clip(np.round(a*255),0,255).astype(np.uint8)
h=D['hq'];d=G.solid(h['V']/G.S)[0];wd=np.abs(h['E']-.262)<.002;out=(d>-.06)&wd;inn=wd&(d<-.35)&(h['N'][:,2]<.5);f=D['far'];q=f['V']
def near_(m,k):
    t=cKDTree(h['V'][m]);r,i=t.query(q,24);w=1/(r+.3)**2;return (h['L'][k][m][i]*w).sum(1)/w.sum(1)
f['L']=np.stack([near_(inn,0),near_(inn,1),near_(out&(np.abs(h['N'][:,2])<.5),2),near_(out&(np.abs(h['N'][:,2])<.5),3)])
for k in('hq','near'):
    c=np.abs(D[k]['E']-.267)<.002;q=D[k]['V'][c];D[k]['L'][:,c]=np.stack([near_(inn,0),near_(inn,1),near_(out,2)*0,near_(out&(np.abs(h['N'][:,2])<.5),3)*.5])
for k,s in(('hq','_hq'),('near',''),('far','far')):
    m=D[k];V,N,F,C,U,E=(m[x] for x in 'VNFCUE');L=np.sqrt(np.clip(m['L'][:3].T/LM,0,1));ao=.08+.92*np.clip(m['L'][3],0,1)**.62;n=len(V);core=E>.27;cl=np.abs(E-.267)<.002
    if k=='hq':col=np.c_[np.sqrt(np.clip(C/WM/2,0,1)),ao];pk=np.c_[L,E];pk[core,:3]=1;col[core]=np.c_[np.sqrt(np.clip(C[core]/2,0,1)),np.ones(core.sum())];U=U/1.4
    else:
        a2=(.12+.88*np.clip(ao*1.12,0,1)**.9)[:,None];col=np.c_[np.sqrt(np.clip(C*np.where(core[:,None],1,a2),0,1)),np.ones(n)];pk=np.c_[L,np.where(core,.340,np.where(cl,.3255,.3176 if k=='far' else .3137))];pk[core,:3]=1
    print(k,'over',(m['L'][:3].T>LM).mean(0).round(4),'mean',L.mean(0).round(2))
    co=V[:,[0,2,1]]*[1,1,-1];no=N[:,[0,2,1]]*[1,1,-1];b=b'';js={'asset':{'version':'2.0'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'name':'hq' if k=='hq' else 'solid','mesh':0}],'meshes':[],'accessors':[],'bufferViews':[],'materials':[{'name':'m'}]}
    key=np.concatenate([np.round(co*4000).astype(np.int64),np.round(no*50).astype(np.int64),np.round(U*2048).astype(np.int64) if k=='hq' else np.zeros((n,2),np.int64),u8(col).astype(np.int64)//3,u8(pk).astype(np.int64)//3],1);_,ix,iv=np.unique(key,axis=0,return_index=True,return_inverse=True);I=iv.ravel()[F].reshape(-1,3);I=I[(I[:,0]!=I[:,1])&(I[:,1]!=I[:,2])&(I[:,0]!=I[:,2])]
    def acs(a,ct,ty,norm=False,tgt=34962,mm=False):
        global b
        b+=b'\0'*(-len(b)%4);dd=a.tobytes();js['bufferViews'].append({'buffer':0,'byteOffset':len(b),'byteLength':len(dd),'target':tgt});b+=dd;q_={'bufferView':len(js['bufferViews'])-1,'componentType':ct,'count':len(a),'type':ty}
        if norm:q_['normalized']=True
        if mm:q_['min']=a.min(0).tolist();q_['max']=a.max(0).tolist()
        js['accessors'].append(q_);return len(js['accessors'])-1
    fl=lambda x:x[ix].astype(np.float32);at={'POSITION':acs(fl(co),5126,'VEC3',mm=True),'NORMAL':acs(fl(no),5126,'VEC3'),'TEXCOORD_0':acs(fl(U),5126,'VEC2'),'COLOR_0':acs(u8(col[ix]),5121,'VEC4',True),'_PACK':acs(u8(pk[ix]),5121,'VEC4',True)}
    js['meshes'].append({'name':js['nodes'][0]['name'],'primitives':[{'attributes':at,'indices':acs(I.ravel().astype(np.uint32),5125,'SCALAR',tgt=34963),'material':0}]})
    b+=b'\0'*(-len(b)%4);js['buffers']=[{'byteLength':len(b)}];hd=json.dumps(js).encode();hd+=b' '*(-len(hd)%4);open(f'out/sleeping-fox{s}.glb','wb').write(struct.pack('<III',0x46546C67,2,28+len(hd)+len(b))+struct.pack('<II',len(hd),0x4E4F534A)+hd+struct.pack('<II',len(b),0x4E4942)+b);print(k,len(I),'tris',len(ix),'verts')
g=np.load('out/fox_ground.npz')['L'];print('ground max',[round(float(np.percentile(x,99.8)),2) for x in g]);from scipy.ndimage import gaussian_filter as gf;from PIL import Image
g=[gf(x,.8) for x in g[:3]]+[g[3]];GM=(2.2,2.4,.9);a=np.stack([np.sqrt(np.clip(g[i]/GM[i],0,1)) for i in range(3)],-1);b=np.repeat(np.clip(g[3],0,1)[...,None],3,-1);Image.fromarray(u8(np.concatenate([a,b],1))).save('out/art_fox.webp',quality=92)
