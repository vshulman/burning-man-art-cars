import cv2,numpy as np,sys,json
def run(f,a,b,w,pts,bgbox,wbm,slow,name):
    # pts: name:(x,y,half) in width-w picture at frame a
    c=cv2.VideoCapture(f);F=[]
    i=0
    while i<b:
        ok,im=c.read()
        if not ok:break
        if i>=a:h=im.shape[0]*w//im.shape[1];F.append(cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA))
        i+=1
    G=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in F];P={k:[v[:2]] for k,v in pts.items()};lk=dict(winSize=(31,31),maxLevel=4,criteria=(3,40,.005))
    bg=[0.]
    for i in range(1,len(G)):
        for k,v in pts.items():
            x,y=P[k][-1];h=v[2];g=np.linspace(-h,h,7);p=np.float32([[x+u,y+t] for u in g for t in g if u*u+t*t<=h*h*1.1]).reshape(-1,1,2)
            q,s,_=cv2.calcOpticalFlowPyrLK(G[i-1],G[i],p,None,**lk);r,_,_=cv2.calcOpticalFlowPyrLK(G[i],G[i-1],q,None,**lk)
            ok=(np.abs(r-p).max(2)[:,0]<.6)&(s[:,0]>0);d=(q-p)[:,0][ok] if ok.sum()>5 else (q-p)[:,0]
            P[k].append((x+float(np.median(d[:,0])),y+float(np.median(d[:,1]))))
        m=np.zeros_like(G[0]);x0,y0,x1,y1=bgbox;m[y0:y1,x0:x1]=255
        p=cv2.goodFeaturesToTrack(G[i-1],300,.01,8,mask=m)
        # the bike is masked out by taking the median of what moves with the background
        q,s,_=cv2.calcOpticalFlowPyrLK(G[i-1],G[i],p,None,**lk);d=(q-p)[:,0][s[:,0]>0];bg.append(bg[-1]+float(np.median(d[:,1])))
    return F,{k:np.array(v) for k,v in P.items()},np.array(bg)
