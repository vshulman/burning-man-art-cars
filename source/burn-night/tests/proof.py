# proof.py out.jpg "title" dir "shot:label" ... [--strip shot frame] : how much the picture changes inside the flames from one frame to the next, and eight frames in a row
import sys,cv2,numpy as np;from jump import series
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from concurrent.futures import ProcessPoolExecutor as E
out,title,D=sys.argv[1:4];A=sys.argv[4:];st=None
if '--strip' in A:i=A.index('--strip');st=(A[i+1],int(A[i+2]));A=A[:i]
def f(s):return series([cv2.imread(f'{D}/a/{x.strip()}') for x in open(D+'/l.txt') if x[0]==s])[1:,0]
if __name__=='__main__':
    L=[a.split(':') for a in A]
    with E(6) as e:S=list(e.map(f,[a[0] for a in L]))
    fig,ax=plt.subplots(len(L),1,figsize=(13,1.75*len(L)+.8),squeeze=False)
    for x,(k,n),d in zip(ax[:,0],L,S):
        m=np.array([np.median(d[max(0,i-6):i+7]) for i in range(len(d))]);q=d/np.maximum(m,.5);x.plot(np.arange(len(d))/30,q,color='#1f7a4d',lw=1.5);x.axhline(1.5,color='#c0392b',lw=.8,ls=':');x.set_ylim(0,3);x.set_xlim(0,len(d)/30);x.set_title(f'{n}: largest change {q.max():.2f} times the usual',loc='left',fontsize=11)
        for s in('top','right'):x.spines[s].set_visible(False)
    ax[-1,0].set_xlabel('seconds. Above the dotted line a jump would be visible');fig.suptitle(title,x=.05,ha='left',fontsize=13);fig.tight_layout();fig.savefig('/tmp/w/pr.png',dpi=110);im=cv2.imread('/tmp/w/pr.png')
    if st:
        F=[cv2.resize(cv2.imread(f'{D}/a/{st[0]}_{st[1]+i:05d}.jpg'),None,fx=im.shape[1]/4/1600,fy=im.shape[1]/4/1600,interpolation=cv2.INTER_AREA) for i in range(8)];r=np.vstack([np.hstack(F[:4]),np.hstack(F[4:])]);r=cv2.resize(r,(im.shape[1],int(r.shape[0]*im.shape[1]/r.shape[1])));im=np.vstack([im,r])
    cv2.imwrite(out,im,[1,90])
