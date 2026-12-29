import numpy as np
from PIL import Image,ImageDraw
from tri import *
from scipy.ndimage import map_coordinates
F={0:'b05.jpg',1:'b06.jpg',2:'b02.jpg'}
def rect(c,y,u0,u1,z0,z1,s,out,sub=.5): # y in new coords (mid=0), z new (ground=0)
    im=np.asarray(Image.open(F[c]).convert('RGB')).astype(float); W,Ht=int((u1-u0)*s),int((z1-z0)*s); U,Z=np.meshgrid(u0+(np.arange(W)+.5)/s,z1-(np.arange(Ht)+.5)/s)
    X=np.stack([-U.ravel(),np.full(U.size,y-1.25),Z.ravel()-.45],1); q=(X-C[c][3:6])@R.from_rotvec(C[c][:3]).as_matrix().T; p=C[c][6]*1000*q[:,:2]/q[:,2:]+pp
    o=np.stack([map_coordinates(im[...,k],[p[:,1],p[:,0]],order=1) for k in range(3)],1).reshape(Ht,W,3); o=Image.fromarray(np.clip(o*1.25+8,0,255).astype('uint8')); d=ImageDraw.Draw(o)
    for i in np.arange(np.ceil(u0/sub)*sub,u1,sub): x=(i-u0)*s; m=abs(i-round(i))<.01; d.line([(x,0),(x,Ht)],fill=(0,255,255) if m else (0,110,140)); m and d.text((x+2,2),f'{i:.0f}',fill='yellow')
    for i in np.arange(np.ceil(z0/sub)*sub,z1,sub): yy=(z1-i)*s; m=abs(i-round(i))<.01; d.line([(0,yy),(W,yy)],fill=(0,255,255) if m else (0,110,140)); m and d.text((2,yy+1),f'{i:.0f}',fill='yellow')
    o.save(out,quality=92)
rect(2,-1.0,-4.5,4.5,3.5,13.6,150,'r_tower.jpg')
rect(2,2.8,-9,9,1.4,5,100,'r_hull.jpg')
rect(0,1.75,-6.5,12,-.2,5,95,'r_side.jpg')
rect(2,1.65,-9,12,1.8,5,95,'r_back2.jpg')
