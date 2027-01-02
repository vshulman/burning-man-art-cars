import numpy as np,sys
from PIL import Image
def box(a,r):
  c=np.cumsum(np.pad(a,((r+1,r),(0,0)),'edge'),0);a=(c[2*r+1:]-c[:-2*r-1])/(2*r+1)
  c=np.cumsum(np.pad(a,((0,0),(r+1,r)),'edge'),1);return (c[:,2*r+1:]-c[:,:-2*r-1])/(2*r+1)
def comb(a,k=3,R=2,T=1e9):  # correction: class mean of (pixel - k box), robust
  B=box(a,k//2);D=a-B;W=(np.abs(D)<T).astype(float);O=np.zeros_like(a)
  for j in range(k):
    for i in range(k):
      d=D[j::k,i::k];w=W[j::k,i::k];O[j::k,i::k]=box(d*w,R)/np.maximum(box(w,R),.25)
  return O
if __name__=='__main__':
  ims=[]
  for n in sys.argv[1:]:
    a=np.asarray(Image.open(n).convert('L'),float);a=a[:a.shape[0]//3*3,:a.shape[1]//3*3];O=np.abs(comb(a));B=48
    m=[(O[y:y+B,x:x+B].mean(),x,y) for y in range(0,a.shape[0]-B,B) for x in range(0,a.shape[1]-B,B)];m.sort(reverse=True)
    print(n[-16:],'mean',O.mean().round(2),[(round(v,1),x,y) for v,x,y in m[:5]])
    ims.append(Image.fromarray(np.clip(O*12,0,255).astype('uint8')).resize((408,527)))
  s=Image.new('L',(408*len(ims),527));[s.paste(i,(408*k,0)) for k,i in enumerate(ims)];s.save('/tmp/cm.png')
