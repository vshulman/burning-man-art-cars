import json,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
O=json.load(open('o.json'));F,a=plt.subplots(4,1,figsize=(13,12))
for i,w in enumerate('123'):
    d=np.array(O['60_'+w])
    for k,n in enumerate(('front','rear','head')):
        v=d[:,k]-d[:,k].mean();V=np.abs(np.fft.rfft(v))**2;f=np.fft.rfftfreq(len(v),1/60);print(w,n,'rms %.1f max+%.0f min%.0f'%(v.std(),v.max(),v.min()),[round(V[(f>=p)&(f<q)].sum()/V[1:].sum(),2) for p,q in((0,2),(2,4),(4,6),(6,9),(9,14),(14,30))])
        a[i].plot(np.arange(300)/60,d[:300,k],label=n)
    a[i].plot(np.arange(300)/60,d[:300,4]*3-60,label='bar x3');print('  nod rms %.2f max %.1f bar max %.1f  25fps front rms %.1f'%(d[:,3].std(),abs(d[:,3]).max(),abs(d[:,4]).max(),np.array(O['25_'+w])[:,0].std()));a[i].legend();a[i].grid()
plt.tight_layout();plt.savefig('o.png',dpi=65)
