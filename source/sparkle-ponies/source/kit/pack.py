import numpy as np,json,pickle,gzip,base64,os
from PIL import Image
KEEP=['pelvis','spine_01','spine_02','spine_03','neck_01','head']+[a+s for s in('_l','_r') for a in('clavicle','upperarm','lowerarm','hand','thigh','calf','foot')]
IDS=[p['id'] for p in json.load(open('pony/ponies.json'))];O='/root/hum/pony/web';os.makedirs(O+'/tex/people',exist_ok=True);os.makedirs(O+'/models',exist_ok=True)
G=lambda v:np.stack([-v[...,1],v[...,2],-v[...,0]],-1)   # Blender to the page: forward x, up y, right z
buf=bytearray();H={'bones':KEEP,'people':[],'clips':[]}
def put(a):
    while len(buf)%4:buf.append(0)
    o=len(buf);buf.extend(a.tobytes());return o
for d in IDS:
    j=json.load(open(f'pony/out/{d}.json'));rest=G(np.array([j['joints'][k][0] for k in KEEP]));tail=G(np.array([j['joints'][k][1] for k in KEEP]));P={'id':d,'uvm':round(j['uvm'],3),'rest':rest.round(4).tolist(),'tail':tail.round(4).tolist(),'lod':[]}
    for l in(0,1,2):
        z=np.load(f'pony/out/{d}_{l}.npz');n=len(z['pos']);w=np.round(z['w']*255).astype(np.int32);w[:,0]+=255-w.sum(1)
        flag=(z['shell']>.5)*1+(z['led']>.5)*2+np.round(z['fx']).astype(int);t=z['tri'].astype(np.uint16)
        # neighbours in memory draw faster
        P['lod'].append(dict(n=n,t=len(t)//3,pos=put(np.round(G(z['pos'])*8000).astype(np.int16)),nor=put(np.concatenate([np.round(G(z['nor'])*127),np.zeros((n,1))],1).astype(np.int8)),uv=put(np.round(np.clip(np.stack([z['uv'][:,0],1-z['uv'][:,1]],1),0,1)*65535).astype(np.uint16)),ix=put(z['ix'].astype(np.uint8)),w=put(w.astype(np.uint8)),ext=put(np.stack([np.clip(z['ledu']*4000,0,65535),flag],1).astype(np.uint16)),tri=put(t)))
    H['people'].append(P)
    im=lambda k:np.asarray(Image.open(f'pony/out/{d}_{k}.png').convert('RGB')).astype(np.float32)/255
    c,a,r,n,ao=[im(k) for k in('col','alpha','rough','nrm','ao')];
    # inside fur there is no hard shade
    from PIL import ImageDraw,ImageFilter
    z=np.load(f'pony/out/{d}_0.npz');S=c.shape[0];M=Image.new('L',(S,S));dr=ImageDraw.Draw(M);uv=np.stack([z['uv'][:,0],1-z['uv'][:,1]],1)*S;sh=z['shell']>.5
    for q in z['tri'].reshape(-1,3):
        if sh[q[0]]:dr.polygon([tuple(uv[i]) for i in q],fill=255)
    M=np.asarray(M.filter(ImageFilter.MaxFilter(9))).astype(np.float32)[...,None]/255;ao=ao*(1-M)+(.72+.28*ao)*M
    c=c*(1-.62*(1-ao[...,:1]))
    # colour bleeds under the see-through parts, so hair has no dark rim
    al=a[...,:1];C=np.concatenate([c,al],-1);N=np.concatenate([n[...,:2],r[...,:1],r[...,1:2]],-1)
    for nm,x,q in(('c',C,86),('n',N,84)):
        x=Image.fromarray(np.round(np.clip(x,0,1)*255).astype(np.uint8),'RGBA')
        x.save(f'{O}/tex/people/{d}_{nm}.webp',quality=q,exact=True,alpha_quality=85,method=5)
for c in []:
    # turn quaternions the same way as the points
    q=c['Q'];x=np.stack([-q[...,1],q[...,2],-q[...,0],q[...,3]],-1);p=G(c['P']);p[:,1]-=p[:,1].mean()
    H['clips'].append(dict(name=c['name'],kind=c['kind'],n=c['n'],speed=round(c['speed'],3),bounce=round(c['bounce'],2),q=put(np.round(x*32767).astype(np.int16)),p=put(np.round(p*8000).astype(np.int16))))
h=json.dumps(H,separators=(',',':')).encode();h+=b' '*(-len(h)%4);raw=len(h).to_bytes(4,'little')+h+bytes(buf);z=gzip.compress(raw,9);open(O+'/models/ponies.bin','wb').write(z);json.dump({'glb':base64.b64encode(z).decode()},open(O+'/models/ponies.json','w'))
print(len(raw),len(z),sum(os.path.getsize(O+'/tex/people/'+f) for f in os.listdir(O+'/tex/people')),sum(c['n'] for c in H['clips']))
