from trk import *
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
F,P,bg=run('38683324.mp4',84,156,1280,dict(front=(628,192,16),rear=(985,190,16)),(0,120,440,330),1.0,2.5,'k')
f,r=P['front'],P['rear'];wb=np.hypot(*(f-r).T);print('wb',wb[0],wb[-1],f[-1],r[-1]);n=len(f);t=np.arange(n)/60.
im=F[-1].copy()
for p in(f,r):cv2.circle(im,tuple(int(v) for v in p[-1]),8,(0,0,255),2)
cv2.imwrite('k_end.jpg',im)
s=1.02/wb # nearly side on
def det(v,o=4):x=np.linspace(-1,1,len(v));return v-np.polyval(np.polyfit(x,v,o),x)
Y={k:-det(P[k][:,1]-bg)*s*1000*1.1 for k in P};fig,a=plt.subplots(3,1,figsize=(10,9))
for k in Y:
    v=Y[k];print(k,'rms mm',v.std().round(1),'max',abs(v).max().round(1));a[0].plot(t,v,label=k)
    V=np.abs(np.fft.rfft(v*np.hanning(n)))**2;fr=np.fft.rfftfreq(n,1/60);print([ (lo,hi,round(V[(fr>=lo)&(fr<hi)].sum()/V.sum(),2)) for lo,hi in((0,2),(2,4),(4,6),(6,9),(9,14),(14,30))]);a[1].semilogy(fr,V)
a[0].legend();a[0].grid()
b=np.diff(Y['front']);c=np.diff(Y['rear']);cc=[np.corrcoef(b[:len(b)-l],c[l:])[0,1] for l in range(0,20)];a[2].plot(np.arange(20)/60,cc);a[2].grid();print('lag',np.argmax(cc[2:])+2,max(cc[2:]))
print('pitch deg rms',np.degrees(np.std((Y['front']-Y['rear'])/1020)))
plt.savefig('k_t.png',dpi=70)
