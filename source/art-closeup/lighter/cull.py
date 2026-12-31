# python3 cull.py in.glb out.glb [rays] : leaves out triangles that can't be seen from anywhere outside (both sides, light rays from several points of each). Plugs (code 82) let light through
import json,struct,sys,time,numpy as np


T0=time.time();b=open(sys.argv[1],'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);B=bytearray(b[28+n:]);pr=j['meshes'][0]['primitives'][0]
def acc(i):
    a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];t={5126:np.float32,5121:np.uint8,5125:np.uint32,5123:np.uint16}[a['componentType']];return np.frombuffer(bytes(B[v['byteOffset']:v['byteOffset']+a['count']*k*t().nbytes]),t).reshape(-1,k)
P=acc(pr['attributes']['POSITION']).astype(np.float32);pk=acc(pr['attributes']['_PACK']);I=acc(pr['indices']).reshape(-1,3).astype(np.int64)
code=pk[I[:,0],3];code=np.round(code*(255 if pk.dtype==np.float32 else 1));V=P[I];solid=code!=82

from vis import see
ar=np.linalg.norm(np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0]),axis=1);vis=see(V,solid,int(sys.argv[3]) if len(sys.argv)>3 else 400,int(sys.argv[4]) if len(sys.argv)>4 else 1);K=I[vis].astype(np.uint32).ravel();print(sys.argv[1],len(I),'->',vis.sum(),'area kept',round(float(ar[vis].sum()/ar.sum()),3))
a=j['accessors'][pr['indices']];v=j['bufferViews'][a['bufferView']];a['componentType']=5125;a['count']=len(K);d=K.tobytes();B[v['byteOffset']:v['byteOffset']+len(d)]=d;v['byteLength']=len(d)
s=json.dumps(j).encode();s+=b' '*(-len(s)%4);open(sys.argv[2],'wb').write(struct.pack('<III',0x46546C67,2,28+len(s)+len(B))+struct.pack('<II',len(s),0x4E4F534A)+s+struct.pack('<II',len(B),0x004E4942)+bytes(B))
