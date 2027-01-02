# the timber as lines at a few moments: python3 dropview.py out t,t,.. 
import json,numpy as np,cv2,sys
J=json.load(open('embrace.json'));raw=open('embrace.bin','rb').read();A={k:np.frombuffer(raw,np.dtype(d),n,o) for k,(o,n,d) in J['o'].items()};n=J['n']
pc=A['pc'].reshape(-1,3)/1500;pt=A['pt'].reshape(-1,2);fr=A['fr'].reshape(n,J['kf'],7).astype(float);bo=A['bo'].reshape(J['bn'],J['bt'],7).astype(float);pb=A['pb'];PX=np.load('/tmp/px.npz');ax,hl=PX['ax'],PX['h']
def R(q):
    q=q/np.linalg.norm(q,axis=-1,keepdims=True);w,x,y,z=np.moveaxis(q,-1,0);return np.stack([1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w),2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w),2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)],-1).reshape(q.shape[:-1]+(3,3))
def at(t):
    x=min(t*J['bf'],J['bt']-1.01);i=int(x);k=x-i;b=bo[:,i]*(1-k)+bo[:,i+1]*k;Rb=R(b[:,3:])[pb];p=np.einsum('nij,nj->ni',Rb,pc)+b[pb,:3]/1000;D=np.einsum('nij,nj->ni',Rb,ax)
    s=(t-pt[:,1])/J['kd'];f=np.clip(s-1,0,J['kf']-1.001);i=f.astype(int);k=(f-i)[:,None];N=np.arange(n);q=fr[N,i]*(1-k)+fr[N,i+1]*k;u=np.clip(s,0,1)[:,None];P2=q[:,:3]/1000;D2=np.einsum('nij,nj->ni',R(q[:,3:]),ax);F=(s>0)[:,None];P=np.where(F,p*(1-u)+P2*u,p);D=np.where(F,D*(1-u)+D2*u,D);return P,D,s>0
ts=[float(x) for x in sys.argv[2].split(',')];cam=np.array(eval(sys.argv[3]) if len(sys.argv)>3 else (-18,1.8,38.5));tgt=np.array([0,7,0.]);f=(tgt-cam);f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f);ims=[]
for t in ts:
    P,D,rel=at(t);im=np.full((330,480,3),235,np.uint8)
    for e in np.argsort(-np.einsum('ni,i->n',P-cam,f)):
        a=P[e]-D[e]*hl[e];b=P[e]+D[e]*hl[e];q=[]
        for x in(a,b):
            v=x-cam;z=v@f;q.append((int(240+v@r/z*560),int(190-v@u/z*560)))
        cv2.line(im,q[0],q[1],(40,60,200) if rel[e] else (60,50,40),1,cv2.LINE_AA)
    cv2.putText(im,f'{t:.1f}',(8,20),0,.6,(0,0,0),1);ims.append(im)
c=5
while len(ims)%c:ims.append(np.full_like(ims[0],255))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(ims[i:i+c]) for i in range(0,len(ims),c)]))
