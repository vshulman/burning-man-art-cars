# Walter the Bus: the lower body as a surface (s = metres round the outside from the middle of the nose, z = height), shared by the camera fit, the paint and the model
import numpy as np
PL=np.array([(4.83,0),(4.815,.22),(4.77,.44),(4.68,.66),(4.53,.85),(4.31,1.00),(4.02,1.11),(3.70,1.175),(3.35,1.21),(2.9,1.22),(-3.92,1.22),(-4.01,1.195),(-4.05,1.10),(-4.055,.9),(-4.055,0)],float)
def _c(p,n=14):
    q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]);q[0]=(p[1][0],-p[1][1]);o=[]
    for i in range(1,len(q)-2):
        if i>=10 or i==9: o+=[q[i]+(q[i+1]-q[i])*t for t in np.linspace(0,1,4,endpoint=False)]; continue
        for t in np.linspace(0,1,n,endpoint=False):
            a,b,c,d=q[i-1:i+3];o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[q[-2]])
PC=_c(PL);PS=np.r_[0,np.cumsum(np.hypot(*np.diff(PC,axis=0).T))]
SR=PS[np.argmin(abs(PC[:,0]+3.92)+abs(PC[:,1]-1.22))];SEND=PS[-1]
def lean(z): return np.interp(z,[0,1.2,1.7,2.22,2.5,2.75,3.0],[0,0,.05,.16,.245,.34,.45])
def surf(s,z,side=1):
    x=np.interp(s,PS,PC[:,0]);y=np.interp(s,PS,PC[:,1]);k=np.clip((x-3.0)/1.7,0,1);k=k*k*(3-2*k)
    return np.stack([x-lean(z)*k,side*y,z*np.ones_like(x)],-1)
