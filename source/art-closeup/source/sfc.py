import numpy as np,sys
from PIL import Image,ImageDraw
z=np.load('sf/b.npz');P,C=z['P'],z['C'];AX=2.62
f=(P[:,1]>2.24)&(P[:,2]>.88)&(P[:,2]<1.6)&(P[:,0]<.33)&(P[:,0]>-.42)&(P[:,1]<2.86);P,C=P[f],C[f]
ph=np.degrees(np.arctan2(P[:,0],-(P[:,1]-AX)));r=np.hypot(P[:,0],P[:,1]-AX);np.savez('sf/cyl.npz',ph=ph,z=P[:,2],r=r,C=C)
a0,a1,z0,z1,S=-120,30,.9,1.58,13
W=int((a1-a0)*S);k=W/(np.radians(a1-a0)*.30);H=int((z1-z0)*k*1.0);im=np.zeros((H,W,3),np.uint8);o=np.argsort(r);x=((ph-a0)*S).astype(int);y=(H-1-(P[:,2]-z0)*k).astype(int);q=(x>=0)&(x<W-6)&(y>=0)&(y<H-6);o=o[q[o]]
for a in range(6):
    for b in range(6):
        e=im[(y[o]+b),(x[o]+a)];m=e.sum(1)==0
        if a<2 and b<2:m[:]=True
        im[(y[o]+b)[m],(x[o]+a)[m]]=C[o][m]
I=Image.fromarray(im);d=ImageDraw.Draw(I)
for g in range(a0,a1,10):
    d.line([((g-a0)*S,0),((g-a0)*S,H)],fill=(0,130,200));d.text(((g-a0)*S+2,2),str(g),fill=(255,255,0))
for g in np.arange(.9,1.58,.05):yy=H-1-(g-z0)*k;d.line([(0,yy),(W,yy)],fill=(0,130,200));d.text((2,yy-11),f'{g:.2f}',fill=(255,0,0))
I.save('/tmp/o.png');print(I.size)
