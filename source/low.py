# lowest points of every car: what dips under the ground, by material
import json,base64,struct,sys,os,glob
import numpy as np
S=os.path.expanduser('~/site/models/')
def mat(n):
    if 'matrix' in n: return np.array(n['matrix']).reshape(4,4).T
    t=n.get('translation',[0,0,0]);x,y,z,w=n.get('rotation',[0,0,0,1]);s=n.get('scale',[1,1,1])
    R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
    M=np.eye(4);M[:3,:3]=R*np.array(s);M[:3,3]=t;return M
D={5120:'i1',5121:'u1',5122:'i2',5123:'u2',5126:'f4',5125:'u4'}
for f in sorted(glob.glob(S+'*.json')):
    n=os.path.basename(f)[:-5]
    if n=='playa' or (len(sys.argv)>1 and n not in sys.argv[1:]): continue
    b=base64.b64decode(json.load(open(f))['glb']);L=struct.unpack('<I',b[12:16])[0];g=json.loads(b[20:20+L]);B=b[28+L:];out=[]
    def walk(i,M):
        nd=g['nodes'][i];M=M@mat(nd)
        if 'mesh' in nd:
            for p in g['meshes'][nd['mesh']]['primitives']:
                a=g['accessors'][p['attributes']['POSITION']];v=g['bufferViews'][a['bufferView']];dt=np.dtype('<'+D[a['componentType']]);st=v.get('byteStride',dt.itemsize*3);o=v.get('byteOffset',0)+a.get('byteOffset',0)
                P=np.ndarray((a['count'],3),dt,B,o,(st,dt.itemsize)).astype(float)
                if a.get('normalized'): P/=np.iinfo(dt).max
                Q=P@M[:3,:3].T+M[:3,3];y=Q[:,1];m=y<.03
                if m.any(): out.append((round(y.min(),3),nd.get('name'),g['materials'][p['material']]['name'],int((y<-.005).sum()),[round(q,2) for q in Q[y.argmin()]]))
        for c in nd.get('children',[]): walk(c,M)
    for r in g['scenes'][0]['nodes']: walk(r,np.eye(4))
    print(n,sorted(out)[:9])
