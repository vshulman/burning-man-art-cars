# pack.py <w|m> : geometry and pictures in one file per rider and size. rider-w.json for computers, rider-w-s.json for phones
import numpy as np,json,gzip,base64,io,sys,os
from PIL import Image
id_=sys.argv[1];O='/root/hum/web/models';os.makedirs(O,exist_ok=True);P='/root/hum/out/'
C=np.array([[0,-1,0],[0,0,1],[-1,0,0]],float);G=lambda v:v@C.T
C4=np.eye(4);C4[:3,:3]=C;M=json.load(open(P+f'{id_}_meta.json'))['M'];RE=json.load(open(P+f'{id_}_rest.json'))
inv=[np.linalg.inv(C4@np.array(M[str(i)])@C4.T).T.ravel().round(6).tolist() for i in range(20)]
gr=[]
for g in RE['grip']:
    f=np.array(g['f']);n=np.array(g['n']);n=n-f*(n@f);n/=np.linalg.norm(n);c=np.array(g['c'])-np.array(g['o']);gr.append([f.round(5).tolist(),n.round(5).tolist(),round(c@f,5),round(c@n,5),round(c@np.cross(f,n),5)])
for tag,sz,q in(('',2048,(88,90)),('-s',1024,(86,88))):
    buf=bytearray();H=dict(rest=RE['rest'],tail=RE['tail'],eye=RE['eye'],inv=inv,gr=gr,parts=[])
    def put(b):
        while len(buf)%4:buf.append(0)
        o=len(buf);buf.extend(b);return[o,len(b)]
    for s in('head','body'):
        z=np.load(P+f"{id_}_{s}{'_lo' if tag else ''}.npz");n=len(z['pos']);w=np.round(z['w']*255).astype(int);w[:,0]+=255-w.sum(1);p=G(z['pos']);nn=G(z['nor'])
        d=dict(name=s,n=n,t=len(z['tri'])//3,pos=put(np.concatenate([np.round(p*16000),np.round(z['kind'])[:,None]],1).astype(np.int16).tobytes()),nor=put(np.concatenate([np.round(nn*127),np.zeros((n,1))],1).astype(np.int8).tobytes()),uv=put(np.round(np.clip(np.stack([z['uv'][:,0],1-z['uv'][:,1]],1),0,1)*65535).astype(np.uint16).tobytes()),ix=put(z['ix'].astype(np.uint8).tobytes()),w=put(w.astype(np.uint8).tobytes()),tri=put(z['tri'].astype(np.uint32 if n>65535 else np.uint16).tobytes()))
        im=lambda k:np.asarray(Image.open(P+f'{id_}_{s}_{k}.png').convert('RGB')).astype(np.float32)/255
        c,r,a,nr,ao=[im(k) for k in'cranо'.replace('о','o')]
        if id_=='m' and s=='body': # the lap's folds were baked shut; on the taller bike they open, so what is black in them takes the cloth around it
            from scipy.ndimage import gaussian_filter as g1,binary_dilation as bd
            l=c.mean(-1);ok=(a[...,0]>.5)&(l>.13);far=g1(l*ok,24)/np.maximum(g1(ok*1.,24),1e-4);bad=bd(ao[...,0]<.25,iterations=3)
            W=sum(g1((ok&~bad)*1.,q_)*k_ for q_,k_ in((4,1),(14,.05),(40,.002)))+1e-9;S_=lambda x:np.stack([sum(g1(x[...,j]*(ok&~bad),q_)*k_ for q_,k_ in((4,1),(14,.05),(40,.002)))/W for j in range(3)],-1)
            c=np.where(l[...,None]<.02,S_(c),c);ao=np.where(bad[...,None],np.maximum(ao,np.minimum(S_(ao),.55)),ao);print('folds',bad.mean())
            if not tag:Image.fromarray((c*255).astype('uint8')).save('/tmp/mc.png')
        for nm,x,ql in(('c',np.concatenate([c,a[...,:1]],-1),q[0]),('m',np.concatenate([nr[...,:2],r[...,:1],ao[...,:1]],-1),q[1])):
            i=Image.fromarray(np.round(np.clip(x,0,1)*255).astype(np.uint8),'RGBA')
            if sz!=2048:i=i.resize((sz,sz),Image.LANCZOS)
            b=io.BytesIO();i.save(b,'WEBP',quality=ql,exact=True,alpha_quality=88,method=5,use_sharp_yuv=True);d[nm]=put(b.getvalue())
        H['parts'].append(d)
    h=json.dumps(H,separators=(',',':')).encode();h+=b' '*(-len(h)%4);raw=len(h).to_bytes(4,'little')+h+bytes(buf);z=gzip.compress(raw,9);f=f'{O}/rider-{id_}{tag}.json';json.dump({'glb':base64.b64encode(z).decode()},open(f,'w'));print(f,len(z),[(d['n'],d['t'],d['c'][1],d['m'][1]) for d in H['parts']])
