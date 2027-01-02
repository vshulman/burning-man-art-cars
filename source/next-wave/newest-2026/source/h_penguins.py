# Playa Penguins (Paula Aranda, 2026): seventeen king penguins, black skins, white lacquered fronts, sprayed collars. Places and sizes worked out from one photo (39 mm lens, level horizon)
from sculpt import *
NZ=N3()
ip=lambda z,T:np.interp(z,[t[0] for t in T],[t[1] for t in T])
from scipy.interpolate import PchipInterpolator as PC
def smth(T):p=PC([t[0] for t in T],[t[1] for t in T]);lo,hi=T[0][0],T[-1][0];return lambda z:p(np.clip(z,lo,hi))
# tall bird, metres. z: middle forward/back (y), half depth, half width
TALL=dict(H=1.95,cy=smth([(0,.0),(.2,-.01),(.5,-.02),(.9,-.02),(1.2,-.005),(1.42,.005),(1.6,-.01),(1.72,-.04),(1.84,-.05),(1.95,-.05)]),hy=smth([(0,.17),(.12,.185),(.25,.20),(.5,.245),(.8,.285),(1.1,.285),(1.35,.235),(1.52,.170),(1.66,.140),(1.76,.150),(1.86,.132),(1.93,.07),(1.95,.005)]),hx=smth([(0,.17),(.12,.18),(.25,.19),(.5,.225),(.8,.25),(1.1,.25),(1.35,.215),(1.52,.145),(1.66,.122),(1.76,.134),(1.86,.120),(1.93,.065),(1.95,.005)]),fl=(1.46,.50),bk=1.79,bl=(.30,1.53),sh=1.38)
SMALL=dict(H=1.40,cy=smth([(0,.0),(.2,-.01),(.5,-.02),(.8,-.01),(.98,.0),(1.1,-.01),(1.2,-.03),(1.3,-.04),(1.4,-.04)]),hy=smth([(0,.17),(.1,.185),(.22,.205),(.45,.245),(.7,.25),(.9,.21),(1.02,.155),(1.12,.130),(1.22,.138),(1.32,.118),(1.38,.062),(1.40,.005)]),hx=smth([(0,.17),(.1,.18),(.22,.20),(.45,.235),(.7,.235),(.9,.20),(1.02,.14),(1.12,.115),(1.22,.124),(1.32,.110),(1.38,.057),(1.40,.005)]),fl=(1.02,.28),bk=1.255,bl=(.17,1.055),sh=.95)
def shape(Q,jaw):
    B_,H_=Q['bk'],Q['H'];f1,f0=Q['fl']
    def f(P):
        x,y,z=P;cy,hy,hx=Q['cy'](z),Q['hy'](z),Q['hx'](z);ax=np.abs(x);dy=y-cy
        # flatter in front, rounder behind
        k=L2(x/hx,dy/hy);d=(k-1)*np.minimum(hx,hy)*.92;d=smax(d,np.maximum(z-H_+.0,-z+.0),.03)
        d=d+.006*NZ(P,.30)+.0006*NZ(P,.07)
        # shoulders and flippers: flat paddles that hang at the sides and stand off at the bottom
        L=f1-f0;t=np.clip((f1-z)/L,0,1);w=np.interp(t,[0,.12,.35,.6,.85,1],[.05,.10,.135,.125,.085,.035]);th=np.interp(t,[0,.2,.7,1],[.05,.045,.028,.020]);ox=Q['hx'](np.clip(z,Q['sh']*.8,9))*0+np.interp(t,[0,.15,.45,.8,1],[.13,.205,.262,.285,.315])*(1. if H_>1.6 else .93);oy=np.interp(t,[0,.3,.7,1],[.0,.035,.03,.045])
        u=(ax-ox);vv=(dy+Q['cy'](z)-oy);u=u+vv*vv*1.1;e=L2(np.maximum(np.abs(u)-th*.25,0),np.maximum(np.abs(vv)-(w-th*.75),0))-th*.75;zz=np.maximum(f0-z,z-f1);e=smax(e,zz,.05);e=e-.010*np.exp(-((vv+w-.02)/.018)**2)*np.clip(1-t*.3,0,1)
        d=smin(d,e,.030+.05*np.exp(-((z-f1)/.10)**2))
        d=d+.010*np.exp(-((ax-hx*.86)/.012)**2)*0
        # feet, with toes, and the stub of a tail
        for s_ in(-1,1):
            h=cap(P,(s_*.11,-.05,.07),(s_*.135,-.20,.045),.072,.055);h=smin(h,cap(P,(s_*.135,-.20,.04),(s_*.15,-.33,.018),.055,.022),.05)
            for q in(-1,1):h=smin(h,cap(P,(s_*.13+q*.025,-.17,.04),(s_*.15+q*.065,-.315,.014),.035,.018),.03)
            d=smin(d,smax(h,-z,.01),.05)
        d=smin(d,smax(cap(P,(0,.14,.08),(0,.27,.02),.07,.03),-z,.01),.06)
        d=smin(d,smax(L2(x/1.05,y)-.20-.02*NZ(P,.14),np.abs(z-.0)-.022,.02),.06)
        # head: the beak comes out of a brow, hangs a little at its tip
        b=cap(P,(0,-.10,B_),(0,-.225,B_-.030),.072,.040);b=smin(b,cap(P,(0,-.225,B_-.030),(0,-.315,B_-.085),.040,.016),.03);d=smin(d,b,.055)
        if jaw:  # open throat below the beak with the lower half hanging down
            t_=ell(P,(0,-.185,B_-.155),(.040,.055,.115));d=smax(d,-t_,.018)
            d=smin(d,cap(P,(0,-.13,B_-.13),(0,-.205,B_-.27),.034,.010),.012)
        else:d=smin(d,cap(P,(0,-.12,B_-.05),(0,-.265,B_-.085),.040,.012),.012);d=d-0
        for s_ in(-1,1):  # the eye is a fine ring
            e0=L2(y+.085,z-(B_+.035));d=np.where((np.sign(x)==s_)&(z>B_-.1)&(ax>.04),d-.0035*np.exp(-((e0-.019)/.0035)**2),d)
        return d
    return f
def front(v,Q):  # <0: the white front
    z0,z1=Q['bl'];x=np.abs(v[:,0]);z=v[:,2];t=np.clip((z-z0)/(z1-z0),0,1);w=np.interp(t,[0,.06,.2,.45,.75,.92,1.],[.02,.085,.145,.172,.160,.125,.11]);o=np.where(v[:,1]-Q['cy'](z)>.02,.3,0);return np.maximum(x-w,np.maximum(z0-z,z-z1))+o
def collar(v,Q):
    z1=Q['bl'][1];yy=v[:,1]-Q['cy'](v[:,2]);h=(v[:,2]-z1)-np.clip((yy+.06)/.20,0,1)*.17;return np.maximum(np.maximum(-.11-h,h-.115),np.maximum(yy-.125,np.abs(v[:,0])-.23))
belly=front
def skin(v,n,Q):  # colours of the painted skin, linear
    P=[v[:,0],v[:,1],v[:,2]];z=v[:,2];c=np.array([.046,.047,.052])*np.clip(1+.16*NZ(P,.31)+.10*NZ(P,.11),.55,1.6)[:,None]
    z1=Q['bl'][1];yy=v[:,1]-Q['cy'](z);side=np.clip((yy+.02)/.16,0,1)   # the collar climbs to the back of the cheeks
    h=(z-z1)-np.clip((yy+.06)/.20,0,1)*.17;nk=(np.abs(v[:,0])<.21)&(z>z1-.16)&(yy<.10)
    b_=lambda e0,e1,w:np.clip((h-e0)/w,0,1)*np.clip((e1-h)/w,0,1)
    fd=np.clip((.10-yy)/.05,0,1)*nk;yel=np.clip(b_(-.085,.050,.036),0,1)*fd*(1-.35*side);red=np.clip(b_(.010,.088,.030),0,1)*fd
    y_=np.array([.80,.46,.010]);r_=np.array([.80,.12,.012]);c=mixn(c,y_,np.clip(yel,0,1)**.7);return mixn(c,r_,np.clip(red,0,1)**.8)
mixn=lambda a,b,t:a+(b-a)*np.asarray(t)[:,None]
def white(v,Q):
    P=[v[:,0],v[:,1],v[:,2]];z=v[:,2];z1=Q['bl'][1];c=np.array([.70,.73,.71])*np.ones((len(v),1));k=np.clip((z-(z1-.135)+.02*NZ(P,.10))/.06,0,1);c=mixn(c,np.array([.84,.50,.008]),sstepn(k))
    c=mixn(c,np.array([.89,.17,.012]),sstepn(np.clip((z-(z1-.005))/.03,0,1))*(front(v,Q)<0));bk=np.clip((Q['cy'](z)-v[:,1]-Q['hy'](z)*np.sqrt(np.clip(1-(v[:,0]/Q['hx'](z))**2,0,1))-.014)/.012,0,1)*(z>z1-.16);return mixn(c,np.array([.05,.05,.056]),bk)
sstepn=lambda t:(lambda q:q*q*(3-2*q))(np.clip(t,0,1))
b=K();MS,MW=np.array([.40,.40,.41]),np.array([.78,.78,.78])
NT=(14500,2300,270)[LOD];VX=(.0165,.014,.02)[LOD];KIND={}
for nm,Q,j in(('T',TALL,1),('t',TALL,0),('S',SMALL,1),('s',SMALL,0)):
    f=shape(Q,j);v,t=mc(f,(-.48,-.46,-.03),(.48,.44,Q['H']+.03),VX);
    if LOD==0:  # even triangles: put the corners exactly on the shape before thinning
        for _ in range(3):g_=grad(f,v);v=v-g_*np.clip(f([v[:,0],v[:,1],v[:,2]]),-.006,.006)[:,None]*.9
    v,t=deci(v,t,int(NT*(1 if Q is TALL else .78)))
    n=grad(f,v) if LOD<2 else vnorm(v,t);v,A,B_=cutline(v,t,belly(v,Q));n=grad(f,v) if LOD<2 else vnorm(v,np.concatenate([A,B_]));uv=np.stack([np.arctan2(v[:,0],-v[:,1])*.24,v[:,2]],1)
    # the seam of the picture runs up the back: triangles across it get their own corners
    KIND[nm]=(v,A,B_,n,uv,np.minimum(skin(v,n,Q)/MS,2),white(v,Q)/MW,Q);print(nm,len(t))
def seam(v,f,n,uv,c):
    a=uv[f][:,:,0];w=a.max(1)-a.min(1)>.6;f=f.copy();v,n,uv,c=v,n,uv,c;ad=[];m={};L=len(v)
    for i in np.where(w)[0]:
        for k in range(3):
            j=f[i,k]
            if uv[j,0]<0:
                if j not in m:m[j]=L+len(ad);ad.append(j)
                f[i,k]=m[j]
    if ad:u2=uv[ad].copy();u2[:,0]+=2*pi*.24;v=np.vstack([v,v[ad]]);n=np.vstack([n,n[ad]]);uv=np.vstack([uv,u2]);c=np.vstack([c,c[ad]])
    return v,f,n,uv,c
# where they stand: picture x, height in the picture, foot in the picture, kind, which way they look (degrees, 0 towards us, + to the right)
HOR,FPX,CAM=1055,2326,1.97
PL=[(140,1360,'S',35),(290,1233,'s',-80),(395,1310,'T',-38),(468,1225,'s',170),(525,1275,'S',-25),(647,1226,'s',-82),(832,1252,'t',165),(857,1246,'T',190),(825,1280,'S',8),(1000,1230,'s',150),(1080,1300,'s',95),(1110,1412,'s',176),(1255,1222,'T',180),(1440,1280,'T',14),(1632,1297,'s',-170),(1683,1250,'s',82),(1810,1350,'t',80)]
S_=[];YM=0
for x,ft,k,a in PL:
    d=FPX*CAM/(ft-HOR);S_.append(((x-966)*d/FPX,d,k,a))
cx=sum(p[0] for p in S_)/len(S_);cy=sum(p[1] for p in S_)/len(S_);HT=[]
for i,(x,d,k,a) in enumerate(S_):
    x-=cx;y=(d-cy);R=Matrix.Translation((x,y,.045))@Matrix.Rotation(R2(a),4,'Z')@Matrix.Scale((1.0,.985,1.02)[i%3],4);v,A,B_,n,uv,cs,cw,Q=KIND[k];HT.append([round(x,2),round(-y,2)]);g=(.92,1.06,1.,1.12,.86)[i%5]
    vv,ff,nn,uu,cc=seam(v,B_,n,uv+np.array([i*.37,i*.61]),cs*np.where((cs*MS).max(1)[:,None]>.25,1,g));put(b,'skin_',vv,ff,nn,cc,uu/1,R);put(b,'whit',v,A,n,cw,uv+np.array([i*.23,i*.41]),R)
    # ring of the air valve near the foot, board with sawn edges and four bolts
    RM=R.to_3x3();P0=V((x,y,0));rr_=random.Random(i).uniform(-4,4);RB=Matrix.Rotation(R2(a+rr_),3,'Z')
    if LOD<2:
        q=V((0,0,0));s_=1 if i%2 else -1;zc=.235;yy=.10;xx=s_*(float(Q['hx'](zc))*math.sqrt(max(0,1-((yy-float(Q['cy'](zc)))/float(Q['hy'](zc)))**2))+.004);nv=V((xx*1.1,yy*.9,0)).normalized();c=V((xx,yy,zc));u=nv.cross(Z).normalized();b.tint=(.75,.75,.75);b.tube('skin_',[R@(c+u*math.cos(j/16*2*pi)*.036+Z*math.sin(j/16*2*pi)*.042) for j in range((16,8)[LOD])] if LOD==0 else [R@(c+u*math.cos(j/8*2*pi)*.036+Z*math.sin(j/8*2*pi)*.042) for j in range(8)],.007,6,closed=True)
    w=.38;b.tint=(1,1,1);hh=.045
    ou=i*.7;C=[P0+RB@V(p) for p in((-w,-w-.02,hh),(w,-w-.02,hh),(w,w-.02,hh),(-w,w-.02,hh))];nu=(6,3,1)[LOD];P=[C[0].lerp(C[1],q/nu).lerp(C[3].lerp(C[2],q/nu),r/nu) for r in range(nu+1) for q in range(nu+1)];g=(.8,.95,.7)[i%3];b.tint=(g,g,g*1.02)
    b.add('bord',P,[(r*(nu+1)+q,r*(nu+1)+q+1,(r+1)*(nu+1)+q+1,(r+1)*(nu+1)+q) for r in range(nu) for q in range(nu)],[(q/nu*w*2+ou,r/nu*w*2+ou*1.3) for r in range(nu+1) for q in range(nu+1)],False)
    b.tint=(.95,.9,.85)
    for j in range(4):p,q=C[j],C[(j+1)%4];b.add('edg',[p,V((p.x,p.y,-.03)),V((q.x,q.y,-.03)),q],[(0,1,2,3)],[(ou,.075),(ou,0),(ou+.76,0),(ou+.76,.075)],False)
    if LOD==0:
        for sx in(-1,1):
            for sy in(-1,1):
                p=P0+RB@V((sx*(w-.07),sy*(w-.07)-.02,hh));b.tint=(3,3,3);b.lathe('stl',p,Z,[(0,.034),(.003,.034),(.003,.012)],14);b.tint=(2,2,2);b.bolt('stl',p+Z*.003,Z,.014,.010)
json=__import__('json');json.dump(HT,open('penguin_hit.json','w'));print('HIT',HT);hdone(b,'penguins')
