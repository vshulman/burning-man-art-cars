import numpy as np,sys,os
from PIL import Image
a=np.load(os.path.expanduser(f'~/work/fire/b{sys.argv[1]}.npy')); pick=[1,3,6,9,12,16,21,27,34,42,52]; pick=[p for p in pick if p<len(a)]; ex=float(sys.argv[2])
o=[]
for p in pick:
    c=a[p]*ex; c=1-np.exp(-c); c=np.clip(c,0,1)**(1/2.2); o.append(c)
im=np.concatenate(o,1); Image.fromarray((im*255).astype('uint8')).resize((min(2000,im.shape[1]),int(im.shape[0]*min(2000,im.shape[1])/im.shape[1]))).save('/root/work/out/fire.png')
print(a.shape,a.max())
