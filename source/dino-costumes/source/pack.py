import numpy as np,json,gzip,base64,os,sys
from PIL import Image
from shapes import S,expand
O='/root/w/pkg';os.makedirs(O+'/models',exist_ok=True);os.makedirs(O+'/tex/people',exist_ok=True);buf=bytearray();H={'suits':[]}
def put(a):
    while len(buf)%4:buf.append(0)
    o=len(buf);buf.extend(a.tobytes());return o
for n in('trex','horned','raptor'):
    z=np.load(f'out/{n}_lo.npz');q={'id':n,'person':S[n]()['person'],'lod':[]}
    for l in '01':
        p=z['p'+l];k=len(p);w=np.round(z['w'+l]*255).astype(int);w[:,0]+=255-w.sum(1);t=z['t'+l].astype(np.uint16);assert k<65536
        q['lod'].append(dict(n=k,t=len(t),pos=put(np.round(p*8000).astype(np.int16)),nor=put(np.concatenate([np.round(z['n'+l]*127),np.zeros((k,1))],1).astype(np.int8)),uv=put(np.round(np.clip(z['u'+l],0,1)*65535).astype(np.uint16)),col=put(np.concatenate([np.round(np.clip(z['k'+l],0,1)*255),np.zeros((k,1))],1).astype(np.uint8)),ix=put(z['i'+l].astype(np.uint8)),w=put(w.astype(np.uint8)),tri=put(t)))
    H['suits'].append(q)
    for k,qq in(('c',82),('n',80)):Image.open(f'out/{n}_{k}.png').save(f'{O}/tex/people/dino-{n}_{k}.webp',quality=qq,method=6)
h=json.dumps(H,separators=(',',':')).encode();h+=b' '*(-len(h)%4);raw=len(h).to_bytes(4,'little')+h+bytes(buf);g=gzip.compress(raw,9);json.dump({'glb':base64.b64encode(g).decode()},open(O+'/models/costumes.json','w'))
print('model KB',len(g)//1024,'pictures KB',{f:os.path.getsize(O+'/tex/people/'+f)//1024 for f in os.listdir(O+'/tex/people')})
