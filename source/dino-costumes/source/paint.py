import numpy as np
from scipy.spatial import cKDTree as KD
from PIL import Image,ImageDraw,ImageFilter
from shapes import B,field
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mix=lambda a,b,k:a+(b-a)*(k[:,None] if np.ndim(k)==1 and np.ndim(a)>0 and np.ndim(b)>0 else k)
C=lambda *a:np.array(a,np.float32)/255
unit=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
def noise(p,f,seed=0):  # soft 3D noise, about -1 to 1
    r=np.random.default_rng(seed);q=p*f+r.uniform(0,50,3);i=np.floor(q).astype(int);u=q-i;u=u*u*(3-2*u);h=lambda x,y,z:(np.sin(x*127.1+y*311.7+z*74.7+seed*3.3)*43758.5453)%1;o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):o=o+h(i[:,0]+a,i[:,1]+b,i[:,2]+c)*(u[:,0] if a else 1-u[:,0])*(u[:,1] if b else 1-u[:,1])*(u[:,2] if c else 1-u[:,2])
    return o*2-1
fbm=lambda p,f,s=0:noise(p,f,s)*.55+noise(p,f*2.1,s+1)*.3+noise(p,f*4.3,s+2)*.15
K=1000
class Sheet:  # a drawing laid on from one side. u,v in metres
    def __init__(s,u0,v1,w,h):s.o=(u0,v1);s.im=Image.new('RGBA',(int(w*K),int(h*K)),(0,0,0,0));s.d=ImageDraw.Draw(s.im)
    def q(s,P):return[((a-s.o[0])*K,(s.o[1]-b)*K) for a,b in P]
    def poly(s,P,c):s.d.polygon(s.q(P),fill=tuple(c)+(255,))
    def oval(s,x,y,a,b,c,rot=0):t=np.linspace(0,2*np.pi,60);co,si=np.cos(rot),np.sin(rot);s.poly([(x+a*np.cos(k)*co-b*np.sin(k)*si,y+a*np.cos(k)*si+b*np.sin(k)*co) for k in t],c)
    def brush(s,P,w,c):  # a stroke that swells and tapers. w: widths at the points
        P=np.array(P,float);n=len(P);t=np.linspace(0,n-1,n*16);i=np.clip(t.astype(int),0,n-2);u=t-i;g=lambda k:P[np.clip(k,0,n-1)];u=u[:,None];X=.5*(2*g(i)+(g(i+1)-g(i-1))*u+(2*g(i-1)-5*g(i)+4*g(i+1)-g(i+2))*u**2+(3*g(i)-g(i-1)-3*g(i+1)+g(i+2))*u**3);W=np.interp(t,np.arange(n),w)
        d=np.gradient(X,axis=0);d=unit(d);m=np.stack([-d[:,1],d[:,0]],1)*W[:,None]/2;s.poly(np.concatenate([X+m,(X-m)[::-1]]).tolist(),c)
    def get(s,u,v,blur=.7):
        im=np.asarray(s.im.filter(ImageFilter.GaussianBlur(blur))).astype(np.float32)/255;x=((u-s.o[0])*K).astype(int);y=((s.o[1]-v)*K).astype(int);ok=(x>=0)&(y>=0)&(x<im.shape[1])&(y<im.shape[0]);o=np.zeros((len(u),4),np.float32);o[ok]=im[y[ok],x[ok]];return o
def lay(col,im,k=1):
    a=im[:,3]*k;rgb=im[:,:3]/np.maximum(im[:,3:],1e-3);return mix(col,np.clip(rgb,0,1),a)
def stamps(p,v,hn,pick,size,rng,down=(0,-1,0)):  # marks spread over the skin: for every dot the place inside its nearest mark, in units of its size
    c=v[pick];n=hn[pick];o=rng.permutation(len(c));keep=[];t=KD(c);dead=np.zeros(len(c),bool)
    for i in o:
        if dead[i]:continue
        keep.append(i);dead[t.query_ball_point(c[i],size)]=True
    c=c[keep];n=n[keep];d=np.array(down,float)-n*(n@np.array(down,float))[:,None];d=unit(d+1e-6);s=np.cross(n,d);a=rng.uniform(-.5,.5,len(c));ca,sa=np.cos(a)[:,None],np.sin(a)[:,None];d,s=d*ca+s*sa,s*ca-d*sa;q,i=KD(c).query(p,k=1,workers=-1);r=p-c[i];return (r*s[i]).sum(1)/size,(r*d[i]).sum(1)/size,i,rng.uniform(0,1,(len(c),4))[i]
def cells(p,size,v,rng,stretch=None):
    q=p if stretch is None else p*stretch;vv=v if stretch is None else v*stretch;n=int(4.5/size**2);c=vv[rng.choice(len(vv),min(n,len(vv)),replace=False)];
    for _ in range(2): # even them out
        d,i=KD(c).query(vv,workers=-1);k=np.bincount(i,minlength=len(c)).clip(1);c=np.stack([np.bincount(i,vv[:,j],len(c))/k for j in range(3)],1)
    d,i=KD(c).query(q,k=2,workers=-1);return(d[:,1]-d[:,0])/size,i[:,0]
def make(N,o):
    p,r,n,D,part,rng=o['p'],o['r'],o['n'],o['D'],o['part'],o['rng'];x,y,z=r[:,0],r[:,1],np.abs(r[:,2]);L=len(p);rough=np.full(L,.52,np.float32);crs=np.ones(L,np.float32);bump=np.zeros((L,3),np.float32);is_=lambda *k:np.isin(part,[a+b for a in k for b in('','L','R')]);side=np.abs(n[:,2])
    wob=fbm(r,7,4)*.012
    if N=='raptor':
        MAUVE,NAVY,GREY,RED=C(128,103,124),C(38,33,56),C(150,152,157),C(150,14,38)
        col=np.tile(MAUVE,(L,1))*(1+.07*fbm(r,5,1))[:,None]
        # silver front: from the strap down and along the belly
        edge=np.interp(y,[.50,.62,.75,.90,1.05,1.20,1.30],[-.45,.02,.30,.44,.54,.60,.62])+wob*.3;g=(x>edge)&is_('chest','neck','rump')&(y<1.245);g|=is_('rump')&(y<.66);col[g]=GREY*(1+.05*fbm(r,6,2)[g])[:,None]
        # dark back: saddle cloth, tail with a toothed edge, back of the neck
        saw=np.abs(((x*9)%1)-.5)*2;low=np.interp(x,[-1,-.62,-.28,-.12,.12,.25,.42,.56,.70],[1.02,.955,.90,.74,.70,.86,1.04,1.16,1.26])+np.where(x<-.22,saw*.05-.01,0);d=(y>low+wob*.3)&is_('rump','chest','tailA','tailB','thigh')&(x<np.interp(y,[.9,1.05,1.3],[.36,.48,.64]));ax=.76+(y-1.24)*.36;d|=is_('neck')&(x<ax-.055-.012*np.sin(y*30)-.25*np.maximum(z-.05,0));d|=is_('upper')&(x<.79+wob)&(y<1.72-.5*z)
        col[d]=NAVY*(1+.12*fbm(r,6,3)[d])[:,None]
        m=is_('navy');col[m]=C(40,54,88)*(1+.15*fbm(r,8,5)[m])[:,None];m=is_('boot');col[m]=C(104,68,50)*(1+.12*fbm(r,8,6)[m])[:,None]
        m=(is_('upper')&(n[:,1]<-.50)&(x>.93)&(y<1.50+(x-.95)*.10+.035))|(is_('lower')&(n[:,1]>.50)&(x>.90)&(y>1.43-(x-.95)*.34-.040));m|=is_('neck')&(x>.93)&(y>1.40)&(y<1.53);col[m]=RED*(1+.06*fbm(r,6,7)[m])[:,None];rough[m]=.6
        s=Sheet(.8,1.95,1.1,.6);K0=(20,17,24);s.brush([(.92,1.655),(1.0,1.73),(1.10,1.735),(1.20,1.705),(1.33,1.705)],[.01,.03,.03,.022,.002],K0);s.poly([(.915,1.66),(.945,1.72),(1.01,1.748),(1.08,1.745),(1.16,1.712),(1.13,1.675),(1.06,1.635),(.98,1.625)],K0);s.oval(1.035,1.69,.048,.042,(74,134,92));s.oval(1.035,1.69,.030,.027,(120,176,126));s.oval(1.04,1.69,.013,.024,(12,20,14));s.oval(1.018,1.707,.012,.011,(250,252,250));s.oval(1.065,1.675,.007,.006,(240,244,240))
        t=np.linspace(0,1,22);a=np.radians(200-520*t);R=.075-.055*t;s.brush([(1.625+R[i]*np.cos(a[i])*1.05,1.70+R[i]*np.sin(a[i])*.50) for i in range(22)],np.interp(t,[0,.3,.8,1],[.006,.022,.018,.004]),K0)
        col=lay(col,s.get(x,y),is_('upper')*ss(.25,.5,side))
    if N=='trex':
        LIGHT,DARK=C(116,130,84),C(24,36,28);ed,ci=cells(r,.034,o['v'],rng,np.array([1.3,.85,1.3]));tone=rng.uniform(.72,1.15,9000)[ci%9000];bl=fbm(r,4.5,1);k=ss(.06,.42,ed);base=mix(np.tile(DARK,(L,1)),LIGHT*tone[:,None]*(.80+.35*bl)[:,None],k)
        head=is_('upper');b2=fbm(r,6,8)+.35*fbm(r,17,9);H=mix(np.tile(C(38,54,42),(L,1)),C(116,130,90)*np.ones((L,1)),ss(-.35,.75,b2));H=H*(.86+.14*k)[:,None];H=mix(H,C(140,148,104)*np.ones((L,1)),ss(.15,.6,fbm(r,3.2,12))*ss(.9,.2,n[:,1])*.45);H=mix(H,C(30,44,36)*np.ones((L,1)),ss(.35,.9,n[:,1])*.55)
        col=np.where(head[:,None],H,base);a=np.radians(-56);qx,qy=x-.50,y-1.06;w=-qx*np.sin(a)+qy*np.cos(a);nw=-n[:,0]*np.sin(a)+n[:,1]*np.cos(a)
        m=(is_('lower')&(nw>.55)&(w>-.05))|(is_('upper')&(n[:,1]<-.55)&(x>.5)&(y<1.16))|(is_('neck','chest')&(x>.52)&(y<1.15)&(y>.93));col[m]=C(66,30,31)*(1+.14*fbm(r,5,3)[m])[:,None];rough[m]=.55
        m=is_('stump');col[m]=C(60,42,36);m=is_('boot');sole=ss(.655,.640,y+.03*(x-.05)*0+wob*.4)+ss(.235,.25,x);col[m]=mix(C(172,112,66)*(1+.16*fbm(r,9,6))[:,None],C(62,38,30)*np.ones((L,1)),np.clip(sole,0,1))[m]
        s=Sheet(.3,1.7,1.0,.7);s.oval(.60,1.345,.072,.060,(22,30,34));s.oval(.60,1.345,.056,.047,(34,74,170));s.oval(.60,1.345,.036,.032,(70,128,214));s.oval(.605,1.345,.011,.031,(8,10,14));s.oval(.585,1.362,.011,.010,(244,248,252));s.oval(1.09,1.315,.030,.021,(16,22,18),.5)
        for i in range(9):s.brush([(.69+i*.035,1.245+.01*np.sin(i)),(.70+i*.035,1.215)],[.018,.003],(24,36,28))
        col=lay(col,s.get(x,y),is_('upper')*ss(.3,.55,side))
        # white tulle over the back, gathered at the waist
        ang=np.arctan2(r[:,2],-(x+.02));rad=np.hypot(x+.02,z);g=np.sin(ang*46+3*noise(r,9,5))+.6*np.sin(ang*83+2*noise(r,14,6));m=is_('rump','chest')&(y>1.02-.03*np.cos(ang))&(x<.20);col[m]=(mix(C(232,222,232)*np.ones((L,1)),C(236,170,196)*np.ones((L,1)),ss(.2,1.2,g+.5*fbm(r,12,7))*.5)*(1+.09*g)[:,None])[m];tg=np.stack([np.sin(ang),0*ang,np.cos(ang)*np.sign(1)],1);gg=np.cos(ang*46+3*noise(r,9,5));bump[m]+=(np.stack([np.sin(ang),np.zeros(L),np.cos(ang)],1)*gg[:,None]*.35)[m];rough[m]=.95
    if N=='horned':
        BASE,SLATE,INK=C(124,108,108),C(62,63,70),C(22,20,23);col=np.tile(BASE,(L,1))*(1+.07*fbm(r,4,1)+.05*fbm(r,14,2))[:,None];v,hn=o['v'],o['hn'];hd=is_('head');body=is_('belly','hump','upperarm','forearm','tailA','tailB','thigh')
        # comma marks on the back, the sides and the arms
        pk=(v[:,1]>.5)&~((hn[:,0]>.45)&(v[:,1]<1.2));u,w,i,h=stamps(r,v,hn,pk,.080,rng);q=np.hypot(u,(w+.18));a=np.arctan2(u,w+.18);th=.125*(1-(np.abs(a)/(.7+.5*h[:,0]))**2);mk=ss(0,.03,th-np.abs(q-.38))*(np.abs(a)<1.2)*(h[:,1]>.25);mk*=ss(-.35,.15,fbm(r,2.6,5)+.25);back=ss(.45,.15,n[:,0]);col=mix(col,INK*np.ones((L,1)),mk*body*np.where(y<1.1,ss(.35,.0,n[:,0]),1)*.95)
        # long ovals, far apart
        u,w,i,h=stamps(r,v,hn,(v[:,1]>1.05)&(hn[:,0]<.3),.26,rng);q=np.hypot(u/.13,w/.24);mk=ss(.16,.05,np.abs(q-1+.3*np.sin(np.arctan2(u,w)+h[:,2]*6))-.17-.10*np.cos(np.arctan2(u,w)))*(h[:,0]>.3);col=mix(col,INK*np.ones((L,1)),mk*is_('hump')*.95)
        # broken spots down the flanks
        u,w,i,h=stamps(r,v,hn,(np.abs(v[:,2])>.22)&(v[:,1]>.42)&(v[:,1]<1.15),.085,rng);q=np.hypot(u/.20,w/.32)+.35*fbm(r,30,8);col=mix(col,INK*np.ones((L,1)),ss(1.0,.85,q)*is_('belly')*(h[:,0]>.3)*ss(.1,.35,n[:,0]+.3))
        # belly lines: they run down and branch
        s=Sheet(-.5,1.3,1.0,1.3);I=(28,26,29)
        for g in(1,-1):
            for P,W in[([(.015,.99),(.03,.86),(.075,.74),(.115,.62),(.16,.53)],[.014,.022,.020,.016,.003]),([(.03,.92),(.075,.84),(.11,.76),(.13,.68)],[.016,.018,.014,.003]),([(.045,1.0),(.08,.93),(.13,.86),(.15,.80)],[.006,.020,.016,.003]),([(.06,.77),(.10,.71),(.125,.65)],[.006,.016,.003]),([(.115,1.0),(.16,.91),(.19,.80),(.235,.71)],[.006,.018,.016,.003]),([(.17,.64),(.20,.57),(.23,.50)],[.006,.016,.003]),([(.065,.58),(.075,.52),(.085,.47)],[.006,.014,.003]),([(.02,.90),(.008,.80),(.022,.70)],[.004,.014,.003])]:s.brush([(g*a+.006*np.sin(b*40),b) for a,b in P],W,I)
            for j in range(7):y0=.43-j*.035;s.brush([(g*(.03+.02*(j%2)),y0-.02),(g*.12,y0),(g*(.22+.02*(j%3)),y0+.03)],[.003,.013,.002],I)
        col=lay(col,s.get(r[:,2],y),is_('belly','thigh','shin')*ss(.15,.4,n[:,0]))
        # the face, drawn from the side
        fx,fy=x,y;low=mix(1.,0,ss(.0,.02,fy-(1.02+.0*fx)));t=(x-.27)*.75-(y-1.42)*.66;sn=ss(.33,.40,t+.03*fbm(r,9,3));SL=SLATE*(1+.16*fbm(r,7,4)+.10*fbm(r,22,5))[:,None]
        col=mix(col,SL,hd*sn*.92);br=hd*ss(.10,.13,(x-.27)*.66+(y-1.42)*.75-.16+.02*fbm(r,10,6))*ss(.47,.43,x+.02*fbm(r,12,1))*ss(.24,.20,z+.02*fbm(r,11,7));col=mix(col,SL*1.12,br*.8)
        col=mix(col,C(178,156,156)*np.ones((L,1)),hd*ss(1.25,.95,np.hypot(r[:,2]/.055*(1+.35*np.sin(y*55)),(y-1.03)/.13)+.25*fbm(r,16,8))*ss(.3,.6,n[:,0]))
        s=Sheet(-.1,1.8,1.15,1.1);S_=(66,67,74)
        s.poly([(.30,1.30),(.40,1.33),(.48,1.26),(.50,1.14),(.46,1.00),(.36,.92),(.27,.97),(.31,1.08),(.27,1.20)],S_)
        s.brush([(.40,1.47),(.46,1.53),(.55,1.53),(.63,1.46),(.66,1.38)],[.01,.045,.055,.035,.004],I);s.oval(.515,1.452,.092,.072,I,-.25);s.oval(.518,1.455,.046,.042,(186,170,48));s.oval(.518,1.455,.034,.031,(226,212,84));s.oval(.52,1.455,.014,.017,(14,14,12));s.oval(.506,1.470,.010,.009,(252,252,248))
        for j in range(4):b=.085+j*.018;ph=np.radians(np.linspace(200+j*8,345-j*6,9));s.brush([(.515+b*np.cos(k)*1.1,1.450+b*.86*np.sin(k)) for k in ph],[.002,.006,.008,.009,.009,.008,.007,.005,.002],I)
        for j in range(8):X=.405+j*.030;s.oval(X,1.335-.006*j+.01*np.sin(j*2),.012,.011,(178,160,158))
        s.oval(.735,1.17,.026,.020,(22,21,24),-.4);s.brush([(.70,1.215),(.755,1.205),(.785,1.165)],[.003,.010,.002],I)
        s.brush([(.95,.90),(.84,.855),(.70,.885),(.57,.94),(.50,1.00),(.47,1.07)],[.07,.075,.060,.045,.030,.004],I)
        for j in range(26):X=.52+j*.016;Y=np.interp(X,[.50,.57,.70,.84,.95],[1.0,.94,.885,.855,.90]);g=1 if j%2 else -1;s.brush([(X,Y),(X+.006,Y+g*.045),(X+.014*((j%3)-1),Y+g*(.065+.02*(j%4)/3))],[.018,.010,.001],I)
        for j in range(16):a0=.9-j*.10;s.brush([(.60+.17*np.cos(a0+.4)+.012*(j%3),1.16+.17*np.sin(a0+.4)),(.60+.20*np.cos(a0)+.01*(j%2),1.16+.20*np.sin(a0)),(.60+.19*np.cos(a0-.35),1.16+.19*np.sin(a0-.35))],[.001,.006,.001],I)
        for j in range(22):X=.14+(j*.137%1)*.34;Y=.84+(j*.293%1)*.30;s.brush([(X,Y),(X+.018,Y-.022),(X+.045,Y-.026)],[.002,.009,.001],I)
        col=lay(col,s.get(x,y),hd*ss(.12,.34,side))
        # lines across the brow
        ln=np.abs(np.sin((y-.4*x)*95+4*fbm(r,8,9)));col=mix(col,INK*np.ones((L,1)),hd*ss(.10,.02,ln)*ss(.1,.5,fbm(r,9,10)+.15)*ss(.3,.15,z)*(y>1.2)*.7)
        m=is_('nosehorn');col=np.where(m[:,None],mix(SL*.8,C(132,116,114)*np.ones((L,1)),ss(.02,.06,(.84-x)*.5+(y-1.33)*.30+.03*fbm(r,12,3))),col);m=is_('browhorn');ck=np.abs(np.sin(((y*.8+x*.45)*60)+3*fbm(r,10,4)));col=np.where(m[:,None],mix(BASE*(1+.08*fbm(r,8,2))[:,None],INK*np.ones((L,1)),ss(.16,.05,ck)*ss(-.2,.3,fbm(r,16,6))*.9),col)
        m=is_('foot');col=np.where(m[:,None],C(70,72,79)*(1+.20*fbm(r,7,5)+.12*fbm(r,24,6))[:,None],col);m=is_('thigh','shin');ln=np.abs(np.sin((y+.25*x*np.sign(.1))*88+3*fbm(r,7,7)));col=mix(col,INK*np.ones((L,1)),m*ss(.13,.03,ln)*ss(0,.4,fbm(r,8,8)+.1)*.85)
        # rust from the zips, a dirty seam
        st=ss(.35,.85,fbm(r,5.5,20))*ss(.03,.0,np.abs(y-1.22-.25*(x+.1))-.02)*is_('hump','belly');col=mix(col,C(150,92,56)*np.ones((L,1)),st*.5)
    # weave, creases that caught the light, dust from below
    col=col*(1+.035*noise(r,160,30))[:,None];cr=o['crease']*(o['cav']>-.004);col=col*(1+.10*cr)[:,None]
    du=ss(.34,.02,y+.10*fbm(r,6,11))*.55+.10*ss(.0,.7,n[:,1])+.05;col=mix(col,C(188,170,146)*np.ones((L,1)),np.clip(du,0,1)*(.85+.3*fbm(r,11,12)));rough=np.clip(rough+du*.5,0,.97);return np.clip(col,0,1),rough,crs,bump
# ---- everything sewn on
def bw(n,**k):
    W=np.zeros((n,20),np.float32)
    for a,b in k.items():W[:,B[a]]=b
    return W
def ray(D,o,d,names,far=.6,step=.004):  # from outside in: the first point of the named parts
    t=np.arange(far,-.01,-step)[:,None];q=(np.array(o)+t*np.array(d)).astype(np.float32);_,X,E=D(q);i=[j for j,e in enumerate(E) if e[0] in names];h=np.nonzero(X[:,i].min(1)<0)[0];return q[h[0]] if len(h) else q[-1]
def grid(rows,c,w,n=None,flip=False):  # rows of points joined to a strip
    a,b=len(rows),len(rows[0]);p=np.concatenate(rows).astype(np.float32);t=[]
    for i in range(a-1):
        for j in range(b-1):k=i*b+j;t+=[[k,k+1,k+b],[k+1,k+b+1,k+b]] if not flip else[[k,k+b,k+1],[k+1,k+b,k+b+1]]
    return dict(p=p,t=np.array(t),c=c,w=w,n=n)
def teeth(rim,out,down,c,size,step,w,rng,flare=.35):  # felt points along a rim
    rim=np.array(rim);L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(rim,axis=0),axis=1))]);n=max(3,int(L[-1]/step));at=lambda t,A:np.stack([np.interp(t,L,np.array(A)[:,k]) for k in range(3)],-1);P=[];T=[]
    for i in range(n):
        a,b=i/n*L[-1],(i+1)/n*L[-1];m=(a+b)/2;h=size*rng.uniform(.75,1.15)*np.interp(min(i,n-1-i),[0,3],[.6,1]);o=unit(at(m,out));d=unit(np.broadcast_to(down,(3,)) if np.ndim(down)==1 else at(m,down));u=o*.006
        k=len(P);P+=[at(a,rim)+u-d*.018,at(b,rim)+u-d*.018,at(a,rim)+u+o*.002,at(b,rim)+u+o*.002,at(m+rng.uniform(-.15,.15)*step,rim)+u+d*h+o*h*flare*rng.uniform(.6,1.3)];T+=[[k,k+1,k+2],[k+1,k+3,k+2],[k+2,k+3,k+4]]
    P=np.array(P,np.float32);return dict(p=P,t=np.array(T),c=c,w=bw(len(P),**w))
def spike(a,b,r,c,w,k=7,flat=.6,up=(0,1,0)):  # a stuffed point
    a=np.array(a,float);b=np.array(b,float);d=unit(b-a);s=unit(np.cross(d,up));u=np.cross(s,d);rows=[]
    for t,q in((-.15,.75),(.15,1),(.5,.72),(.82,.32),(1,.02)):rows.append([a+(b-a)*t+(s*np.cos(j/k*6.2832)+u*flat*np.sin(j/k*6.2832))*r*q for j in range(k+1)])
    g=grid(rows,c,bw(5*(k+1),**w),flip=True);return g
def rimpts(D,part,ctr,dirs):
    P=[];O=[]
    for o,d in zip(ctr,dirs):
        d=unit(np.array(d,float));P.append(ray(D,o,d,part,.5));O.append(d)
    return P,O
def mir(a,f=(1,1,-1)):return[(np.array(x)*np.array(f)) for x in a]
def extras(N,c,l,sim,D):
    X=[];rng=np.random.default_rng(9);W=C(238,238,236)**2.2;lin=lambda *a:C(*a)**2.2
    if N=='raptor':
        for part,bone,x0,xt,pl,dn,sz in((['upper'],'head',1.02,1.68,lambda x:1.50+(x-.95)*.10+.022,(0,-1,0),.045),(['lower'],'jaw',1.04,1.62,lambda x:1.43-(x-.95)*.34-.018,(.32,.95,0),.046)):
            xs=np.linspace(x0,xt,14);ct=[(a,pl(a),0) for a in xs];ds=[(0,0,1)]*14;fa=np.radians([72,52,34,16,0]);ct+=[(xt,pl(xt),0)]*5;ds+=[(np.cos(a),0,np.sin(a)) for a in fa];P,O=rimpts(D,part,ct,ds);P=list(sim(np.array(P)));P=P+mir(P[:-1])[::-1];O=O+mir(O[:-1])[::-1];X.append(teeth(P,O,np.array(dn,float),W,sz,.052,{bone:1},rng,.25))
        for s,t in((-1,'L'),(1,'R')):
            for d in(-.045,0,.045):X.append(spike((.215,.055,s*(.174+d)),(.325,.018,s*(.174+d*1.5)),.027,W,{'fo'+t:1},5 if l else 7,.75))
            for a,b in(((1.06,.545,.225),(1.15,.50,.205)),((1.07,.55,.26),(1.17,.525,.27)),((1.03,.53,.29),(1.10,.47,.315)),((.90,.655,.262),(.885,.745,.265))):X.append(spike((a[0],a[1],s*a[2]),(b[0],b[1],s*b[2]),.022,lin(222,222,226),{'la'+t:1},5,.55))
        # the strap round the neck
        ctr=np.array([.745,1.215,0]);ax=unit(np.array([.50,1,0.]));e1=unit(np.cross(ax,[0,0,1.]));e2=np.cross(ax,e1);k=20 if l else 44;rows=[]
        for h in(-.028,-.01,.01,.028):rows.append([ray(D,ctr+ax*h,e1*np.cos(a)+e2*np.sin(a),['chest','neck'],.45)+(e1*np.cos(a)+e2*np.sin(a))*(.010+.007*(abs(h)<.02)+.004*np.sin(a*9+h*80)) for a in np.linspace(0,2*np.pi,k+1)])
        g=grid(rows,lin(70,42,30),bw(4*(k+1),body=.5,neck=.5));g['p']=sim(g['p']).astype(np.float32)*.6+g['p']*.4;X.append(g)
    if N=='trex':
        pl=lambda x:1.125+(x-.5)*.02+.02;xs=np.linspace(.60,.98,10);ct=[(a,pl(a),0) for a in xs];ds=[(0,0,1)]*10;fa=np.radians([75,60,45,30,15,0]);ct+=[(.95,pl(.95),0)]*6;ds+=[(np.cos(a),0,np.sin(a)) for a in fa];P,O=rimpts(D,['upper'],ct,ds);P=list(sim(np.array(P)));P=P+mir(P[:-1])[::-1];O=O+mir(O[:-1])[::-1];X.append(teeth(P,O,np.array((.05,-1,0.)),W,.058,.054,{'head':1},rng,.35))
        a=np.radians(-56);u=np.array([np.cos(a),np.sin(a),0]);w=np.array([-np.sin(a),np.cos(a),0]);o=np.array([.50,1.06,0]);us=np.linspace(.12,.42,8);ct=[o+u*k+w*-.022 for k in us];ds=[(0,0,1.)]*8;ct+=[o+u*.36+w*-.022]*7
        ds+=[u*np.cos(k)+np.array([0,0,1.])*np.sin(k) for k in np.radians([72,58,45,33,22,11,0])];P,O=rimpts(D,['lower'],ct,ds);P=list(sim(np.array(P)));P=P+mir(P[:-1])[::-1];O=O+mir(O[:-1])[::-1];X.append(teeth(P,O,w,W,.056,.054,{'jaw':1},rng,.55))
        # a red tongue, one piece of cloth
        k=6 if l else 12;rows=[]
        for t in np.linspace(0,1,k+1):
            hw=.085+.050*np.sin(min(1,t*1.15)*np.pi*.62);hw*=np.sqrt(max(.0,1-max(0,(t-.72)/.285)**2.2));q=o+u*(.03+.37*t)+w*(.088+.060*np.sin(t*np.pi)*(1-t*.3)+.060*t*t);rows.append([q+np.array([0,0,hw*z])+w*(.020*(1-z*z)*-1+.008*np.sin(t*9+z*3)) for z in np.linspace(-1,1,7)])
        W_=bw((k+1)*7,jaw=1);X.append(grid(rows,lin(214,14,20),W_))
        for s,t in((-1,'L'),(1,'R')):
            for d in(-.062,0,.062):X.append(spike((.215-abs(d)*.5,.088,s*(.212+d)),(.305-abs(d)*.6,.040,s*(.212+d*1.4)),.034,lin(34,34,38),{'fo'+t:1},5 if l else 8,.85))
        # tutu: rows of gathered tulle round the back and the sides, lower towards the front
        n=72 if l else 288;R=5 if l else 10;wv=12 if l else 34
        for i in range(R):
            f=i/(R-1);ph=np.linspace(np.radians(38),np.radians(322),n+1);rows=[[],[],[]];cs=[[],[],[]];nn=[[],[],[]];wf=rng.uniform(0,9,4);cach={}
            aa=np.linspace(ph[0],ph[-1],31);yb=lambda a:1.075-.27*f-.12*(.5+.5*np.cos(a))**1.2*(1+.3*f);pj=np.cumsum(np.convolve(rng.uniform(.25,1.75,n+9),np.ones(9)/9,'valid')[:n+1]);pj=pj/pj[-1]*wv*6.2832;base=np.array([ray(D,(-.02,yb(a),0),(np.cos(a),0,np.sin(a)),['rump','chest','thighL','thighR'],.6) for a in aa]);hh=np.stack([np.convolve(rng.normal(0,2.2,n+9),np.ones(9)/9,'valid')[:n+1] for _ in range(3)],1)
            for j,a in enumerate(ph):
                b=np.array([np.interp(a,aa,base[:,q]) for q in range(3)]);d=np.array([np.cos(a),0,np.sin(a)]);sd=np.array([-np.sin(a),0,np.cos(a)]);z=np.sin(pj[j])*1.05+.2*np.sin(pj[j]*.43+i);en=np.interp(min(j,n-j)/n,[0,.04],[.35,1]);ln=(.125+.022*np.sin(a*5+wf[0])+.006*hh[j,0])*en;out=.80+.18*np.sin(a*7+wf[1])+.14*np.sin(a*19+wf[2]);amp=.017
                rows[0].append(b+d*.004);rows[1].append(b+d*(ln*out*.75+.5*z*amp)+np.array([0,-ln*.10+.004*z,0])+sd*hh[j,1]*.004);rows[2].append(b+d*(ln*out+.010+z*amp*(1+.3*hh[j,2]))+np.array([0,-ln*.50+.007*z+.005*hh[j,1]+.012*np.cos(pj[j]*.37+i*2),0])+sd*(hh[j,2]*.003+.016*np.cos(pj[j])))
                for q,(k0,k1) in enumerate(((.50,0),(.82,.10),(1.0,.38))):
                    v=np.clip((.96+.06*z+.05*hh[j,0])*k0,0,1.1);cs[q].append((lin(232,84,130)*(1-k1)+lin(250,176,200)*k1)*v);nn[q].append(unit(d*.8+np.array([0,.55,0])+sd*np.cos(pj[j])*.45))
            W_=np.concatenate([bw(n+1,body=1,tutu=0),bw(n+1,body=.55,tutu=.45),bw(n+1,body=.05,tutu=.95)]);X.append(grid(rows,np.concatenate(cs).astype(np.float32),W_,np.concatenate(nn).astype(np.float32)))
    if N=='horned':
        for s,t in((-1,'L'),(1,'R')):
            k=10 if l else 16;rows=[];cs=[]
            for h,q,cc in((0,.02,(92,84,72)),(0,.94,(96,88,76)),(.022,1,(120,110,96)),(.024,.95,(206,200,188)),(.05,.93,(214,208,196)),(.075,.70,(212,206,194)),(.09,.25,(210,204,192))):rows.append([(.085+.155*q*np.cos(j/k*6.2832)*(1 if np.cos(j/k*6.2832)>0 else .8),h,s*.155+.052*q*np.sin(j/k*6.2832)) for j in range(k+1)]);cs+=[lin(*cc)]*(k+1)
            X.append(grid([np.array(r) for r in rows],np.array(cs,np.float32),bw(7*(k+1),**{'fo'+t:1}),flip=True))
    return X
