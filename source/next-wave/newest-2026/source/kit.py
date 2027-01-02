# helpers shared by these six pieces, on top of herolib
from herolib import *
import cv2
from PIL import Image,ImageDraw,ImageFont
Z=V((0,0,1));UP=Z
R2=lambda d:math.radians(d)
def pol(r,a,z=0):a=R2(a);return V((r*math.cos(a),r*math.sin(a),z))
def sstep(a,b,x):t=max(0,min(1,(x-a)/(b-a)));return t*t*(3-2*t)
class K(H):
    # beam glued from boards: flat painted faces to the sides, the board edges show on the other two. u: the direction the flat faces look at
    def lamb(s,mf,me,a,b,w,h,u,tf=(1,1,1),te=(1,1,1),seg=.3,cap=True):
        a,b=V(a),V(b);d=b-a;L=d.length;x=d/L;u=V(u);u=(u-x*u.dot(x)).normalized();v=x.cross(u);n=max(1,int(L/(seg*(1,2.5,99)[LOD])));q=.006 if not LOD else 0
        ou,ov=random.random()*5,random.random()*5
        for sg_,(p,o,hp,ho,m,t) in enumerate(((u,v,w/2,h/2,mf,tf),(-u,-v,w/2,h/2,mf,tf),(v,-u,h/2,w/2,me,te),(-v,u,h/2,w/2,me,te))):
            P=[];U=[];F=[];nn=(1,1,1)[LOD] if ho<.3 else 2
            for i in range(n+1):
                for j in range(nn+1):
                    y=(j/nn*2-1)*(ho-q);P.append(a+x*(L*i/n)+p*hp+o*y);U.append((L*i/n+ou,y+ov+sg_*.7) if m==me else (L*i/n+ou,y+ov+sg_*.7))
            for i in range(n):
                for j in range(nn):k=i*(nn+1)+j;F.append((k,k+nn+1,k+nn+2,k+1))
            nf=(P[F[0][1]]-P[F[0][0]]).cross(P[F[0][2]]-P[F[0][0]])
            if nf.dot(p)<0:F=[f[::-1] for f in F]
            s.tint=t;s.add(m,P,F,U,False)
            if q:  # small chamfer
                P=[a+p*hp+o*(ho-q),b+p*hp+o*(ho-q),b+p*(hp-q)+o*ho,a+p*(hp-q)+o*ho];f=(0,1,2,3);nf=(P[1]-P[0]).cross(P[2]-P[0]);s.add(m,P,[f if nf.dot(p+o)>0 else f[::-1]],[(0,ov),(L,ov),(L,ov+.01),(0,ov+.01)],False)
        if cap:
            for e,dd in((a,-x),(b,x)):
                P=[e+u*w/2*i+v*h/2*j for i,j in((-1,-1),(1,-1),(1,1),(-1,1))];f=(0,1,2,3);nf=(P[1]-P[0]).cross(P[2]-P[0]);s.tint=te;s.add(me,P,[f if nf.dot(dd)>0 else f[::-1]],[(0,0),(w,0),(w,h),(0,h)],False)
    # flat shape with holes standing on a plane o,x,y, thick by t
    def slab(s,m,o,x,y,loops,t,ms=None,tint=None,ts=None,step=.3,back=False,skip=False):
        o=V(o);x=V(x).normalized();y=V(y).normalized();z=x.cross(y)
        if tint is not None:s.tint=tint
        ti=s.tint;s.panel(m,lambda a,b:o+x*a+y*b+z*t,loops[0],loops[1:],step=step)
        if back:s.panel(m,lambda a,b:o+x*a+y*b,loops[0],loops[1:],step=step,flip=True)
        if skip or LOD==2:return
        if ts is not None:s.tint=ts
        for L in loops:
            ar=sum(L[i][0]*L[(i+1)%len(L)][1]-L[(i+1)%len(L)][0]*L[i][1] for i in range(len(L)))
            if L is loops[0] and ar<0 or L is not loops[0] and ar>0:L=L[::-1]
            l=0;n=len(L)
            for i in range(n):
                a,b_=L[i],L[(i+1)%n];d=math.dist(a,b_);P=[o+x*a[0]+y*a[1],o+x*b_[0]+y*b_[1]];P+=[P[1]+z*t,P[0]+z*t];s.add(ms or m,P,[(0,1,2,3)],[(l,0),(l+d,0),(l+d,t),(l,t)],False);l+=d
        s.tint=ti
def contours(mask,px,tol=.6,minpx=60):  # picture (0..255) -> outlines in metres, y up, centred. [[outer,hole..],..]
    from skimage.measure import find_contours,approximate_polygon
    H_,W_=mask.shape;M_=np.pad(mask.astype(float),2);tol*=(1,2.2,4)[LOD];C=[]
    for c in find_contours(M_,127.5):
        if len(c)<minpx:continue
        q=approximate_polygon(c,tol)[:-1]
        if len(q)>2:C.append([((p[1]-2-W_/2)*px,(H_/2-p[0]+2)*px) for p in q])
    ar=lambda L:sum(L[i][0]*L[(i+1)%len(L)][1]-L[(i+1)%len(L)][0]*L[i][1] for i in range(len(L)))/2
    def ins(p,L):
        c=False
        for i in range(len(L)):
            a,b=L[i],L[(i+1)%len(L)]
            if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]:c=not c
        return c
    C.sort(key=lambda L:-abs(ar(L)));O=[]
    for L in C:
        h=next((o for o in O if ins(L[0],o[0])),None)
        if h and not any(ins(L[0],x) for x in h[1:]):h.append(L if ar(L)<0 else L[::-1])
        else:O.append([L if ar(L)>0 else L[::-1]])
    return O
def words(t,font,size,track=0,emb=0,grow=0):  # letters as a picture, 400 px a metre. emb: bolder by, grow: outline around by (metres)
    k=400;f=ImageFont.truetype(font,int(size*k));w=[f.getlength(c)+track*k for c in t];im=Image.new('L',(int(sum(w)+k*.8),int(size*k*1.9)),0);d=ImageDraw.Draw(im);x=k*.4
    for c,q in zip(t,w):d.text((x,im.size[1]/2),c,fill=255,font=f,anchor='lm');x+=q
    a=np.asarray(im)
    def dil(a,r):
        D=cv2.distanceTransform((a<128).astype(np.uint8),cv2.DIST_L2,5);return np.clip((r-D+.5)*255*.5+64,0,255)
    b=dil(a,emb*k) if emb else a.astype(float);g=dil(a,(emb+grow)*k) if grow else None
    return b,g,1/k
