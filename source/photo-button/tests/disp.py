import numpy as np,sys
from PIL import Image
for n in sys.argv[1:]:
  a=np.asarray(Image.open(n).convert('L'),float)
  for nm,(x0,y0,x1,y1) in {'ground':(0,1200,380,1560),'ground2':(900,1300,1200,1560),'car':(450,60,800,360),'mount':(0,20,400,230)}.items():
    S=[[a[j::3,i::3] for i in range(3)] for j in range(3)];r=S[1][1];gy,gx=np.gradient(r);sl=np.s_[y0//3:y1//3,x0//3:x1//3];out=[]
    for j in range(3):
      for i in range(3):
        d=(S[j][i]-r)[sl].ravel();A=np.stack([gx[sl].ravel(),gy[sl].ravel(),np.ones(d.size)],1);q=np.linalg.lstsq(A,d,rcond=None)[0];out.append('%.2f,%.2f'%(q[0]*3,q[1]*3))
    print(n[-14:-4],nm,' '.join(out))
