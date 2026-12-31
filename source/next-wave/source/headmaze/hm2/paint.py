# paints the cloth: four pictures (face, left side, right side, back and crown). No photo goes in: traced shapes, own colours, own wrinkles -> tex/hm<k>_a,b.png, and the plain colours for the light versions
from scipy.spatial import cKDTree
import numpy as np,cv2,sys
from scipy.ndimage import gaussian_filter,gaussian_filter1d,map_coordinates
from rend import M;from fair import gridF
from patches import *
FW,FH=2200,900;SS=3;rng=np.random.default_rng(27);NS=.62
CT,ST_=np.cos(np.radians(12)),np.sin(np.radians(12))
# charts: place -> layer picture. (axis pointing out, u, v)
def chart(k,P):
    x,y,z=P[...,0],P[...,1],P[...,2]
    if k==0:return y/9.4+.5,(z*CT+x*ST_+.05-0.0)/9.9
    if k==1:return .985-(x+10.1)/12.3*.97,z/12.3+.004     # seen from the left the face looks left
    if k==2:return .015+(x+10.1)/12.3*.97,z/12.3+.004
    if k==3:return .5-y/11.2*.97,.004+z/9.6*.54            # back
    return .5-y/12.8*.97,.57+(x+11.2)/14.6*.425              # crown
OUT=[(CT,0,-ST_),(0,1,0),(0,-1,0),(-1,0,0),(0,0,1)];LAY=[0,1,2,3,3]
def rays(k,S):
    v,u=np.mgrid[:S,:S];u=(u+.5)/S;v=(v+.5)/S;O=np.zeros((S,S,3));m=np.ones((S,S),bool)
    if k==0:s=v*9.9-.05;y=(u-.5)*9.4;h=20;O[...,0]=h*CT+s*ST_;O[...,1]=y;O[...,2]=s*CT-h*ST_
    if k==1:O[...,0]=(.985-u)/.97*12.3-10.1;O[...,1]=20;O[...,2]=(v-.004)*12.3
    if k==2:O[...,0]=(u-.015)/.97*12.3-10.1;O[...,1]=-20;O[...,2]=(v-.004)*12.3
    if k==3:O[...,0]=-30;O[...,1]=(.5-u)/.97*11.2;O[...,2]=(v-.004)/.54*9.6;m=v<.555
    if k==4:O[...,0]=(v-.57)/.425*14.6-11.2;O[...,1]=(.5-u)/.97*12.8;O[...,2]=30;m=v>=.555
    return O,-np.array(OUT[k]),m
def flatuv(P):  # place -> the flat view the pieces were traced in
    x,y,z=P[...,0]+1.5,P[...,1],P[...,2];r=np.hypot(x,y);el=np.arctan2(np.maximum(z-8.,0),r);zz=np.where(z>8.,8.+el/np.radians(80)*4.3,z);return (np.arctan2(y,x)+np.pi)/(2*np.pi)*(FW-1),(1-zz/12.3)*(FH-1)
def soft_(q,t):   # small dark pieces in the face are shade in the photos, not cloth
    q=np.array(q,float);a=abs(np.dot(q[:,0],np.roll(q[:,1],1))-np.dot(q[:,1],np.roll(q[:,0],1)))/2;c=q.mean(0);return t<.8 and a<5200 and 780<c[0]<1720 and 395<c[1]<860
COL=dict(w=(.640,.610,.660),v=(.550,.515,.605),b=(.590,.535,.580),c=(.70,.675,.660),s=(.515,.495,.600),d=(.475,.450,.525))   # greyer than at first: dusty violet by day
def noise(sh,s,seed,an=1):
    r=np.random.default_rng(seed)
    if s>=6 and an==1:
        f=max(1,int(s/3));a=gaussian_filter(r.standard_normal((sh[0]//f+1,sh[1]//f+1)),s/f,mode='wrap');a=cv2.resize(a,(sh[1],sh[0]),interpolation=cv2.INTER_CUBIC);return a/a.std()
    a=gaussian_filter(r.standard_normal(sh),(s,s*an),mode='wrap');return a/a.std()
def pieces():
    H,W=FH*SS,FW*SS;tone=np.zeros((H,W),np.float32)+1.;col=np.zeros((H,W,3),np.float32)+COL['w'];pid=np.zeros((H,W),np.int32);edge=np.zeros((H,W),np.float32);th=np.zeros((H,W),np.float32)
    L=[]
    # made-up pieces fill what no photo shows and break up the large bare areas
    cen=[];
    for _ in range(9000):
        x,y=rng.uniform(0,FW),rng.uniform(5,FH-15);seen=230<x<1990
        face=840<x<1290 and 290<y<780
        d=52 if not seen else 74
        if face or 1335<x<1810 and 150<y<430 or any((a-x)**2+((b-y)*1.1)**2<d*d for a,b in cen):continue
        cen.append((x,y));w,h=rng.uniform(26,50)*(1 if not seen else .9),rng.uniform(26,54);t=rng.normal(0,.10);q=[]
        for sx,sy in((-1,-1),(0,-1.04),(1,-1),(1.05,0),(1,1),(0,1.03),(-1,1),(-1.04,0)):
            a,b=sx*w+rng.normal(0,3),sy*h+rng.normal(0,3);q.append((x+a*np.cos(t)-b*np.sin(t),y+a*np.sin(t)+b*np.cos(t)))
        L.append((q,float(rng.choice([1.10,1.0,.9,.78,.62],p=[.2,.3,.25,.17,.08]) if not seen else rng.choice([1.07,1.,.93,.86])),str(rng.choice(['w','v','b','c','s'],p=[.25,.3,.2,.12,.13]) if not seen else rng.choice(['w','v','b'],p=[.4,.4,.2]))))
    n0=len(L);L+=[(q,(1-(1-t)*.3 if soft_(q,t) else t),c) for q,t,c in T];n1=len(L)
    warpx=noise((H//4,W//4),5,1)*2.2+noise((H//4,W//4),1.6,2)*.55;warpy=noise((H//4,W//4),5,3)*2.2+noise((H//4,W//4),1.6,4)*.55;warpx,warpy=(cv2.resize(a.astype(np.float32),(W,H)) for a in(warpx,warpy));gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));mx,my=gx+warpx*1.3,gy+warpy*1.3
    def lay(mask,t,c,i,soft=1.):
        nonlocal tone,col
        ys,xs=np.where(mask>.02)
        if not len(ys):return
        a,b,c0,d=max(ys.min()-6,0),ys.max()+7,max(xs.min()-6,0),xs.max()+7;m=mask[a:b,c0:d,None];k=np.array(COL[c])*rng.uniform(.97,1.03,3);col[a:b,c0:d]=col[a:b,c0:d]*(1-m*.94)+k*m*.94;tone[a:b,c0:d]=tone[a:b,c0:d]*(1-m[...,0])+t*m[...,0];p=pid[a:b,c0:d];p[m[...,0]>.5]=i
        e=np.exp(-((m[...,0]-.5)/.33)**2)*(m[...,0]>.03);edge[a:b,c0:d]=np.maximum(edge[a:b,c0:d]*(1-m[...,0]),e);th[a:b,c0:d]+=m[...,0]*.5
    def ras(f):
        m=np.zeros((H,W),np.uint8);f(m);b=cv2.boundingRect(cv2.findNonZero(m)) if m.any() else None
        if b is None:return None
        x,y,w,h=b;x0,y0,x1,y1=max(x-16,0),max(y-16,0),min(x+w+16,W),min(y+h+16,H);o=np.zeros((H,W),np.float32);s=cv2.remap(m,mx[y0:y1,x0:x1],my[y0:y1,x0:x1],cv2.INTER_LINEAR).astype(np.float32)/255;o[y0:y1,x0:x1]=cv2.GaussianBlur(s,(0,0),1.1);return o
    for i,(q,t,c) in enumerate(L):
        q=np.array(q)*SS;m=ras(lambda a:cv2.fillPoly(a,[(q*8).astype(np.int32)],255,cv2.LINE_AA,3))
        if m is not None:lay(m,t,c,i+1)
    for i,(q,w) in enumerate(ST):
        q=np.array(q,float)*SS;j=0
        for a,b in zip(q,q[1:]):
            k=max(1,int(np.linalg.norm(b-a)/(70*SS)))
            for s in range(k):  # glued on in lengths
                p0,p1=a+(b-a)*s/k,a+(b-a)*(s+1.06)/k;d=(p1-p0)/np.linalg.norm(p1-p0);nn=np.array([-d[1],d[0]])*w*SS/2;ww=rng.uniform(.85,1.15,4);pl=np.array([p0+nn*ww[0],p1+nn*ww[1],p1-nn*ww[2],p0-nn*ww[3]]);m=ras(lambda x:cv2.fillPoly(x,[(pl*8).astype(np.int32)],255,cv2.LINE_AA,3))
                if m is not None:lay(m,rng.uniform(1.02,1.14),str(rng.choice(['w','v'])),n1+1+i*20+j);j+=1
    dark=np.zeros((H,W),np.uint8);q0=[]
    for q,w in SE:cv2.polylines(dark,[(np.array(q,float)*SS*8).astype(np.int32)],False,255,max(1,round(w*SS*.62)),cv2.LINE_AA,3)
    dark=cv2.remap(dark,mx,my,cv2.INTER_LINEAR);
    for q in BLK:cv2.fillPoly(dark,[(np.array(q)*SS).astype(np.int32)],255)
    return tone,col,pid,edge,th,dark.astype(np.float32)/255
def wrinkles(S,seed):  # one sheet per direction: bunches of thin sharp creases that come and go
    o=[]
    for i in range(10):
        r=np.random.default_rng(seed*100+i);a=0
        for lo,la,g in((26,1.7,.50),(48,3.0,.85),(90,6.5,1.0)):
            n=gaussian_filter1d(gaussian_filter1d(r.standard_normal((S,S)).astype(np.float32),lo,axis=1,mode='wrap'),la,axis=0,mode='wrap');n/=n.std();bend=noise((S,S),95,seed*77+i).astype(np.float32);bend/=bend.std();yy,xx=np.mgrid[:S,:S].astype(np.float32);n=cv2.remap(n,xx,yy+bend*30,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP);mk=noise((S,S),22,seed*91+i).astype(np.float32);mk=np.clip(mk/mk.std()*.8+.15,0,1.6);a=a+g*np.maximum(0,1-np.abs(n)*1.9)**1.6*mk*(la/2.2)
        t=i*18.;R=cv2.getRotationMatrix2D((S/2,S/2),t,1.);o.append(cv2.warpAffine(a,R,(S,S),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP))
    return o
if __name__=='__main__':
    S=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdigit() else 2048
    D=np.load('cloth.npz');m=M(D['P'],gridF(*map(int,D['sh'])));tone,col,pid,edge,th,dark=pieces();np.savez_compressed('painted.npz',tone=tone[::2,::2].astype(np.float16),col=col[::2,::2].astype(np.float16),dark=dark[::2,::2].astype(np.float16));print('pieces',pid.max())
    CD=np.load('cloth.npz');TR_=cKDTree(CD['P'][::3]);A3=CD['ao'][::3];CRN=CD['P'][-int(CD['sh'][1]):].mean(0)
    def AO_(P):
        s_=P[::4,::4].reshape(-1,3).astype(np.float32);d,i=TR_.query(s_,3,workers=2);w=1/(d+.01);a=(A3[i]*w).sum(1)/w.sum(1);return cv2.resize(a.reshape(P[::4,::4].shape[:2]).astype(np.float32),(P.shape[1],P.shape[0]),interpolation=cv2.INTER_LINEAR)
    A=[None]*4;Bn=[None]*4;prm=np.random.default_rng(8);dirs=prm.integers(0,10,600);amp=prm.uniform(.25,1.25,600)
    ks=[int(a[1:]) for a in sys.argv if a[0]=='k'] or range(5)
    for k in ks:
        O,d,ms=rays(k,S);p,t,u_,v_=m.cast(O.reshape(-1,3),np.repeat(d[None],S*S,0));hit=(p>=0);t=np.where(hit,t,0);P=(O.reshape(-1,3)+t[:,None]*d).reshape(S,S,3)
        # fill beyond the outline by the nearest place
        h2=hit.reshape(S,S)&ms;ds,ix=cv2.distanceTransformWithLabels((~h2).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);yy,xx=np.where(h2);src=np.zeros(ix.max()+1,int);src[ix[yy,xx]]=np.arange(len(yy));P=P[yy,xx][src[ix]]
        fu,fv=flatuv(P);fx,fy=(fu*SS).astype(np.float32),(fv*SS).astype(np.float32);g=lambda a:cv2.remap(a.astype(np.float32),fx,fy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        to_,ed,tk,dk=g(tone),g(edge),g(th),g(dark);c=np.stack([g(col[...,i]) for i in range(3)],-1)
        ao=AO_(P);so=np.clip((P[...,0]-.8)/1.2,0,1)*np.clip((P[...,2]-5.3)/.5,0,1)*np.clip((8.6-P[...,2])/.5,0,1)*np.clip((4.6-np.abs(P[...,1]))/.6,0,1)   # the eye sockets: shade does it, patches only a little
        to_=to_*(1-so)+np.clip(to_,.05,3)**.6*so;c=c*np.array([1.02,1.0,.97])**so[...,None]
        to_=np.where(to_<1,1-(1-to_)*.62,to_);pw=np.clip(1.5-np.hypot(P[...,0]-CRN[0],P[...,1]-CRN[1]),0,1);pw=pw*pw*(3-2*pw);to_=to_*(1-pw)+1.02*pw;c=c*(1-pw[...,None])+np.array([.605,.575,.64])*pw[...,None];ed=ed*(1-pw);dk=dk*(1-pw);pi_=pid[np.clip(fy.round().astype(int),0,pid.shape[0]-1),np.clip(fx.round().astype(int),0,pid.shape[1]-1)]
        # a little painted shade deepens the hollows over and under the eyes and below the cheekbones, the ridge above it stays light
        for q_,r_,g_ in(((2.45,2.05,7.45),.80,-.24),((2.9,1.0,6.6),.55,-.16),((2.15,2.4,5.30),.55,-.11),((3.35,2.55,3.35),.85,-.20),((3.75,1.75,4.75),.50,.07)):
            for sy in(-1,1):to_=to_*(1+g_*np.exp(-((P[...,0]-q_[0])**2+(P[...,1]-sy*q_[1])**2+(P[...,2]-q_[2])**2)/(r_*r_)))
        W_=wrinkles(S,k+1);wr=np.zeros((S,S),np.float32)
        for i in range(10):q=dirs[pi_%600]==i;wr[q]=W_[i][q]
        wr*=amp[pi_%600];x,y,z=P[...,0],P[...,1],P[...,2]
        lid=np.clip((x-1)/1.2,0,1)*np.exp(-((z-6.6)/.55)**2)*(np.abs(np.abs(y)-2.1)<1.3);wr*=1-.6*lid
        # crumpled like thin leather: creases that wander, stronger in some pieces and in bunches
        def crump(sc,sd):
            w1,w2=noise((S,S),sc*2.2,sd)*sc*1.5,noise((S,S),sc*2.2,sd+1)*sc*1.5;yy_,xx_=np.mgrid[:S,:S].astype(np.float32);n=noise((S,S),sc,sd+2).astype(np.float32);n=cv2.remap(n,xx_+w1.astype(np.float32),yy_+w2.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP);return np.maximum(0,1-np.abs(n)*1.5)**1.5
        bun=np.clip(noise((S,S),45,k+301)*.7+.55,0,1.5)*(.35+.65*amp[(pi_*7+3)%600]);cr=(crump(5.5,k*10+400)*.5+crump(11,k*10+500)*.9+crump(3.,k*10+600)*.25)*bun;wr=wr*.62+cr*.56
        big=noise((S,S),60,k+11);mid=noise((S,S),17,k+21);fine=noise((S,S),3.2,k+31);fib=noise((S,S),1.0,k+41);run=noise((S,S),2.2,k+51,1);run=gaussian_filter1d(noise((S,S),1.6,k+61),70,axis=0,mode='wrap');run/=run.std()
        # colour: washes of thin paint, dust, runs of dirt, glue
        L=to_*(1+.04*big+.05*mid+.05*fine+.03*fib);L*=1+.17*np.clip(wr-.25,-.25,1.1)-.10*np.clip(gaussian_filter(wr,3.)-.45,0,1);L*=1-.16*np.clip(run-.9,0,1.4)*np.clip((9-z)/6,.15,1);L*=1+.16*(ed>.35)*np.clip(ed,0,1)*np.sign(mid*.5+.5)
        blot=np.clip(noise((S,S),26,k+71)*.55+noise((S,S),7,k+75)*.35+(wr-.4)*.8+noise((S,S),2.,k+81)*.18-.95,0,1)*np.clip(amp[pi_%600]*1.6-.7,0,1);hu=noise((S,S),48,k+91)[...,None];hv=noise((S,S),36,k+95)[...,None]
        c=c*L[...,None]*np.clip(1+hu*np.array([.020,-.010,.006])+hv*np.array([-.03,-.010,.028]),.7,1.3)
        c=c*(1-blot[...,None]*.55)+np.array([.74,.70,.58])*blot[...,None]*.55
        gd=np.clip(np.exp(-z/.55)*(1.0+.35*mid),0,1)[...,None]*.62;c=c*(1-gd)+np.array([.60,.545,.475])*gd        # dust from below
        c=c*(1-dk[...,None]*.90)+np.array([.03,.028,.034])*dk[...,None]*.90
        g_=c.mean(-1,keepdims=True);c=np.clip(g_+(c-g_)*1.36,.01,None)*np.array([.66,.67,.80])
        a_=np.clip(ao,.05,1)[...,None];c=c*a_**np.array([1.15,1.2,1.0])*(1+.10*np.clip(P[...,2:3]-8,0,3)/3)
        c=np.clip(c,.012,.9)
        px=S/(9.6 if k==0 else 12.3);H_=wr*.030+gaussian_filter(np.minimum(tk,2.5)*1.,.8)*.006+ed*.004+gaussian_filter(mid,2)*.010+fine*.0014+fib*.0004-dk*.03+big*.02
        gyy,gxx=np.gradient(H_*px);nx,ny=-gxx,-gyy;nx,ny=nx*NS,ny*NS;l=np.sqrt(nx*nx+ny*ny+1);rg=np.clip(.82+.05*mid-.22*blot-.08*np.clip(wr,0,1),.4,1)
        a=np.clip(c,0,1);a=np.where(a<.0031308,a*12.92,1.055*a**(1/2.4)-.055);b=np.stack([.5+.5*nx/l,.5+.5*ny/l,rg],-1);j=LAY[k]
        for n_,q in(('a',a),('b',b)):cv2.imwrite(f'pt{k}_{n_}.png',cv2.resize((np.clip(q,0,1)*255).round().astype(np.uint8)[::-1,:,::-1],(1024,1024),interpolation=cv2.INTER_AREA))
        print(k,'mean',np.clip(c,0,1).reshape(-1,3).mean(0).round(3),'slope',l.mean().round(3))
