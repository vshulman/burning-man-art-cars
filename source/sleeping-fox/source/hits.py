# circles cars bump into: everything a car can't get to, leaving the two doorways and the room inside free
import numpy as np,json,foxgeo as G
from scipy.ndimage import distance_transform_edt as edt,label
S=G.S;g=.12;x=np.arange(-17,17,g);y=np.arange(-20,16,g);X,Y=np.meshgrid(x,y,indexing='ij');occ=np.zeros(X.shape,bool)
for z in(.25,.8,1.5,2.2):occ|=G.cut(np.stack([X,Y,np.full_like(X,z)],-1))[0]<0
free=edt(~occ)*g*S;lb,_=label(free>1.25);ok=lb==lb[0,0];reach=edt(~ok)*g*S<1.25;room=reach[np.argmin(abs(x)),np.argmin(abs(y))];print('room can be reached',room)
sol=~reach;D=edt(np.pad(sol,1))[1:-1,1:-1]*g*S;left=sol.copy();H=[]
while left.sum()*(g*S)**2>6 and len(H)<90:
    # the circle that covers most of what is left
    c=np.argwhere(left&(D>.3));best=None
    for i in c[np.random.default_rng(len(H)).integers(0,len(c),160)]:
        r=min(D[tuple(i)]+.12,6);n=(left&((X-X[tuple(i)])**2+(Y-Y[tuple(i)])**2<(r/S)**2)).sum()
        if best is None or n>best[0]:best=(n,i,r)
    n,i,r=best;H.append([round(float(X[tuple(i)]*S),2),round(float(-Y[tuple(i)]*S),2),round(float(r),2)]);left&=~((X-X[tuple(i)])**2+(Y-Y[tuple(i)])**2<(r/S)**2)
# the feet of the door arches
for a,h,w in G.DOORS:
    q=np.array([np.cos(np.radians(a)),np.sin(np.radians(a))]);t=np.array([-q[1],q[0]]);lo=G.door_out(a,h,w)
    for k in(-1,1):e=(q*(lo+.15)+t*k*(w+.24))*S;H.append([round(float(e[0]),2),round(float(-e[1]),2),.3])
H.append([0,.65,12.5,4.9]);json.dump(H,open('out/hits.json','w'));print(len(H),'circles, left',left.sum()*(g*S)**2,'m2')
