# distance pictures of the four plates: .5 is the edge, steel above. 2 x 2 in one sheet of 2048 (hex, sq / tri, pent), and the plain masks for the version seen from further away
import numpy as np,sys
from PIL import Image
from scipy.ndimage import distance_transform_edt as E
from hy_pat import mask
S=1024;K=4;RG=12.;M=1.02;T=[]
for n in('hex','sq','tri','pent'):
    a=np.asarray(mask(n,S*K,M)[0])>127;d=np.where(a,E(a)-.5,-(E(~a)-.5))/K;d=d.reshape(S,K,S,K).mean((1,3));T.append(np.clip(np.round(127.5+d/RG*127.5),0,255).astype(np.uint8))
o=np.concatenate([np.concatenate(T[:2],1),np.concatenate(T[2:],1)]);i=Image.fromarray(o)
i.save(sys.argv[1],lossless=True,quality=100,method=6)
import os;print(os.path.getsize(sys.argv[1])//1024,'KB');q=np.asarray(Image.open(sys.argv[1]).convert('L')).astype(int);print('error px',np.abs(q-o)[(o>40)&(o<215)].max()/127.5*RG)
