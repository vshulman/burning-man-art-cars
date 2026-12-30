import pickle,numpy as np,json
from scipy.spatial.transform import Rotation as Ro, Slerp
R=pickle.load(open('/root/hum/mc/raw.pkl','rb'));FPS=20;out=[]
def yawof(q): # heading of the pelvis, from where its front (-Y) points
    f=Ro.from_quat(q).apply([0,-1,0]);return np.unwrap(np.arctan2(f[...,1],f[...,0]))
def nl(a,b,w):
    b=b*np.where((a*b).sum(-1,keepdims=True)<0,-1,1);c=a*(1-w)+b*w;return c/np.linalg.norm(c,axis=-1,keepdims=True)
USE='104_19 07_01 132_34 55_02 143_35 111_05 120_06 113_04 61_01 120_05 111_28 140_07 113_21'.split()
for f in USE:
    r=R[f]
    Q,P,k=r['Q'],r['P'],r['kind'];n=len(Q);lo,hi={'walk':(18,30),'dance':(56,150),'idle':(80,170)}[k];B=6 if k=='walk' else 9
    V=np.diff(Q,axis=0,append=Q[-1:]);best=(9e9,)
    y=yawof(Q[:,0])
    for a in range(B+4,n-lo-2):
        for L in range(lo,min(hi,n-a-2)):
            b=a+L;dy=y[b]-y[a]
            if k!='dance' and abs(dy)>.25:continue
            # compare poses after taking out the turn
            qb=(Ro.from_euler('z',-dy)*Ro.from_quat(Q[b])).as_quat();d=(1-np.abs((qb*Q[a]).sum(-1)));vb=Q[b+1]-Q[b];c=d.sum()*6+np.abs(P[b,2]-P[a,2])*4+np.abs((P[b+1,2]-P[b,2])-(P[a+1,2]-P[a,2]))*20
            if k=='dance':c+=abs(dy)*.10+np.ptp(P[a:b,:2],0).max()*.35-L*.004
            if k=='idle':c+=-L*.003+np.ptp(P[a:b,:2],0).max()
            if c<best[0]:best=(c,a,L)
    c,a,L=best;b=a+L;dy=y[b]-y[a]
    q=Q[a-B:b].copy();p=P[a-B:b].copy();t=(np.arange(a-B,b)-a)/L
    if k=='walk':
        v=(P[b]-P[a]);h=np.arctan2(v[1],v[0]);sp=np.hypot(v[0],v[1])/(L/FPS)
    else:h=y[a:b].mean();sp=0
    # turn the clip so it faces -Y, take out drift
    rot=Ro.from_euler('z',(-h-np.pi/2-(dy*t if k!='walk' else 0*t))[:,None]);p[:,:2]-=P[a,:2]+np.outer(t,(P[b]-P[a])[:2]);p[:,2]-=t*(P[b,2]-P[a,2]);
    p=Ro.from_euler('z',-h-np.pi/2).apply(p)
    for j in range(20):q[:,j]=(rot*Ro.from_quat(q[:,j])).as_quat()
    if k=='dance':p[:,:2]-=p[:,:2].mean(0)
    # the last frames flow into the first
    for i in range(B):w=(i+1)/(B+1);w=w*w*(3-2*w);e=len(q)-B+i;q[e]=nl(q[e],q[i],w);p[e]=p[e]*(1-w)+p[i]*w
    q=q[B:];p=p[B:]
    for i in range(1,len(q)):q[i]*=np.where((q[i]*q[i-1]).sum(-1,keepdims=True)<0,-1,1)
    # how often the body bounces: sets how the clip is matched to the music
    z=p[:,2]-p[:,2].mean();S=np.abs(np.fft.rfft(np.tile(z,4)*1));fr=np.fft.rfftfreq(len(z)*4,1/FPS);m=(fr>.8)&(fr<3.2);bf=fr[m][np.argmax(S[m])]
    print(f,k,'cost %.2f'%c,'len %.2f s'%(L/FPS),'speed %.2f'%sp,'bounce %.2f Hz'%bf,'range',np.ptp(p,0).round(2),'turn %.2f'%dy)
    out.append(dict(name=f,kind=k,n=L,speed=float(sp),bounce=float(bf),Q=q,P=p,cost=c))
pickle.dump(out,open('/root/hum/mc/loops.pkl','wb'))
