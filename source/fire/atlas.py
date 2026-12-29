# atlas.py <seedA> <seedB>: pack two simulations into frame sheets plus a small table of heights and light
import numpy as np,json,os,sys
from PIL import Image
O=os.path.expanduser('~/site/tex/'); C,Rr=8,7; meta=dict(n=56,c=C,r=Rr,fps=32,w=4.4,h=7.6,y0=.02,v=[])
for k,s in enumerate(sys.argv[1:3]):
    a=np.load(os.path.expanduser(f'~/work/fire/b{s}.npy'))[:56]; n,h,w,_=a.shape; mx=np.percentile(a.max(-1)[a.max(-1)>.02],99.7); a=np.clip(a/mx,0,1); r=a[...,:1]+1e-6; g=np.clip(a[...,1:2]/r,0,2); b=np.clip(a[...,2:]/r,0,2); a=np.where(b<1.,np.concatenate([r,r*g**1.55,r*b**1.5],-1),a).clip(0,1)
    xx=np.abs(np.linspace(-1,1,w)); m=np.clip((1-xx)/.30,0,1); m=m*m*(3-2*m); a=np.clip(a-(1-m)[None,None,:,None]*.35*(a.max(-1,keepdims=True)>.0),0,1)*m[None,None,:,None]
    a[:,:3]=0;a[:,:,:2]=0;a[:,:,-2:]=0
    top=[];lum=[]
    for f in a:
        row=np.where(f.max(-1).max(1)>.03)[0]; top.append(float((h-row[0])/h) if len(row) else .02); lum.append(float(f.sum()))
    top=np.maximum.accumulate(np.array(top)); top=np.convolve(np.pad(top,2,'edge'),np.ones(5)/5,'valid'); lum=np.array(lum)/max(lum)
    sh=np.zeros((h*Rr,w*C,3)); 
    for i,f in enumerate(a): r,c=divmod(i,C); sh[r*h:(r+1)*h,c*w:(c+1)*w]=np.sqrt(f)
    im=Image.fromarray((sh*255+.5).astype('uint8')); im.save(O+f'fire{k}.jpg',quality=88,subsampling=0); print(im.size,os.path.getsize(O+f'fire{k}.jpg'),mx)
    meta['v'].append(dict(top=[round(float(x),4) for x in top],lum=[round(float(x),4) for x in lum]))
open(os.path.expanduser('~/site/firemeta.js'),'w').write('export default '+json.dumps(meta)+';\n')
