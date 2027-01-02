# NO DANCING: house paint on old billboard vinyl, pulled over steel frames (ovred, all nine letters, 2048), and rotary-cut plywood of the lamp boxes (ovply, 1 m). Drawn from scratch, no photo pixels
import numpy as np,scipy.ndimage as nd,math
from PIL import Image,ImageDraw
exec(open('mtex.py').read().split('def base(')[0])
import ov_geo as g
L=lambda *c:np.array(c,float)
def mixc(a,b,t):return a*(1-t[...,None])+b*t[...,None]
def red(tile):
    global N
    N=1024;rg=np.random.default_rng(11+tile);K=g.K;M=Image.new('L',(N,N),0);dr=ImageDraw.Draw(M)
    px=lambda i,p:(lambda u,v:(u*N,v*N))(*g.UV(i,*p))       # picture row = height here, flipped when saved
    for i,(_,o,h) in enumerate(g.LET):
        if g.TL[i]!=tile:continue
        dr.polygon([px(i,p) for p in o],fill=255)
        for q in h:dr.polygon([px(i,p) for p in q],fill=0)
    M=np.array(M)>127;D=nd.distance_transform_edt(M)/K       # metres from the edge
    H=np.zeros((N,N),np.float32);CR=np.zeros((N,N),np.float32)
    def crease(x,y,a,ln,w,amp,bend):   # a fold that starts at the edge and dies out towards the middle
        r=int(ln*K)+30;x0,x1,y0,y1=max(0,int(x-r)),min(N,int(x+r)),max(0,int(y-r)),min(N,int(y+r))
        if x1-x0<4 or y1-y0<4:return
        Y,X=np.mgrid[y0:y1,x0:x1];dx=(X-x)/K;dy=(Y-y)/K;u=dx*math.cos(a)+dy*math.sin(a);v=-dx*math.sin(a)+dy*math.cos(a)-bend*u*u;t=u/ln;f=np.clip((t+.04)/.06,0,1)*np.clip(1-t,0,1)**1.1;ww=w*(.45+1.1*np.clip(t,0,1));s=v/ww
        H[y0:y1,x0:x1]+=(amp*f*(np.exp(-s*s)*1.0-.55*np.exp(-(s-1.5)**2)-.35*np.exp(-(s+1.7)**2))).astype(np.float32);CR[y0:y1,x0:x1]=np.maximum(CR[y0:y1,x0:x1],(f*np.exp(-(s*1.6)**2)*min(1,amp/.006)).astype(np.float32))
    for i,(nm,o,hs) in enumerate(g.LET):
        if g.TL[i]!=tile:continue
        for kq,q in enumerate([o]+hs):
            q=[np.array(px(i,p)) for p in q];n=len(q);ar=sum(q[k][0]*q[(k+1)%n][1]-q[(k+1)%n][0]*q[k][1] for k in range(n))
            for k in range(n):
                a,b=q[k],q[(k+1)%n];e=b-a;le=np.hypot(*e)/K
                if le<.02:continue
                nr=np.array([-e[1],e[0]])/np.hypot(*e)*(1 if ar>0 else -1)*(-1 if kq else 1);an=math.atan2(nr[1],nr[0]);curv=le<.62
                # short gathers where the vinyl turns over the frame: many on the round edges, where it had to be pleated, few on the straight ones
                for _ in range(rg.poisson(le*(8.5 if curv else 3.0)*(1.25 if kq else 1))):
                    t=rg.uniform(.02,.98);p=a+e*t;crease(p[0],p[1],an+rg.normal(0,.28 if curv else .5),rg.uniform(.10,.34)*(1.25 if curv else 1)*(1.9 if rg.random()<.14 else 1),rg.uniform(.006,.016),rg.uniform(.0015,.0055),rg.normal(0,.35))
                # long pulls out of the corners
                c=q[(k-1)%n]-a;ca=np.dot(c,e)/(np.hypot(*c)*np.hypot(*e))
                if abs(ca)<.93:
                    c_=c/np.hypot(*c)+e/np.hypot(*e);a2=math.atan2(c_[1],c_[0]);ins=M[int(np.clip(a[1]+c_[1]*12,0,N-1)),int(np.clip(a[0]+c_[0]*12,0,N-1))]
                    for _ in range(rg.integers(5,10)):crease(a[0],a[1],(a2 if ins else a2+math.pi)+rg.normal(0,.5 if ins else .8),rg.uniform(.35,1.0),rg.uniform(.010,.026),rg.uniform(.003,.008),rg.normal(0,.18))
        # broad slack across the strokes
        for _ in range(16):
            x0,z0,x1,z1=g.bb[i];p=px(i,(rg.uniform(x0,x1),rg.uniform(z0,z1)));crease(p[0],p[1],rg.uniform(0,6.28),rg.uniform(.5,1.3),rg.uniform(.02,.06),rg.uniform(.002,.006),rg.normal(0,.2))
    big=noise(70,3+40*tile)*.006+noise(26,4+40*tile)*.0016;H+=big*np.clip(D/.10,0,1);H*=M;H+=np.where(M,-.010*np.exp(-D/.014),-.010)          # rounds over at the edge
    fine=noise(1.2,5+40*tile);br=noise(1.3,6+40*tile,(1,18))*.45+noise(1.3,7+40*tile,(16,1))*.3      # weave of the vinyl, brush and roller
    c=np.broadcast_to(L(.40,.0001,.0065),(N,N,3)).copy();c=mixc(c,L(.25,.0001,.0045),np.clip(.30+.5*noise(40,8+40*tile)+.10*br,0,.9)*.75);c=mixc(c,L(.50,.0003,.008),np.clip(noise(22,9+40*tile)*.8+noise(7,10+40*tile)*.4-.55,0,1)*.7)
    # where paint has come off: on folds and edges, and in scattered blotches, the paler old print shows
    sc=noise(1.9,12+40*tile)*.55+noise(.8,13+40*tile)*.55;bl=np.zeros((N,N),np.float32);Y,X=np.mgrid[0:N,0:N]
    for _ in range(38):
        x,y=rg.uniform(0,N,2);r=rg.uniform(.04,.17)*K*(1.7 if rg.random()<.12 else 1);x0,x1,y0,y1=[int(np.clip(v,0,N)) for v in(x-3*r,x+3*r,y-3*r,y+3*r)];d=((X[y0:y1,x0:x1]-x)**2+((Y[y0:y1,x0:x1]-y)*rg.uniform(.7,1.5))**2)/(r*r);bl[y0:y1,x0:x1]=np.maximum(bl[y0:y1,x0:x1],np.exp(-d)*rg.uniform(.5,1))
    bl*=np.clip(.75+.55*noise(7,21+40*tile),0,1.3)
    chip=np.clip((bl*1.15+CR*.75+.55*np.exp(-D/.018)+sc*.85-1.22)*2.6,0,1);c=mixc(c,L(.63,.20,.135),chip*.72)
    hi=Image.new('L',(N,N),0);hd=ImageDraw.Draw(hi)
    for _ in range(230):   # curly scratches from folding and carrying
        x,y=rg.uniform(0,N,2);a=rg.uniform(0,6.28);q=[(x,y)]
        for _ in range(rg.integers(2,7)):a+=rg.normal(0,.55);s=rg.uniform(3,13);x+=s*math.cos(a);y+=s*math.sin(a);q.append((x,y))
        hd.line(q,fill=int(rg.uniform(70,230)),width=1)
    c=mixc(c,L(.66,.27,.20),nd.gaussian_filter(np.array(hi)/255.,.45)*.75*np.clip(.6+.5*noise(3,14+40*tile),0,1))
    # dirt: dust settled in the folds and along the lower edges, black where old print peeps out at the turn
    low=np.clip(-nd.sobel(nd.gaussian_filter(H,2),0)*K*.10,0,1);c=mixc(c,L(.40,.245,.175),np.clip(.03+.10*np.clip(noise(55,16+40*tile),0,2)+low*.35+.06*noise(5,17+40*tile),0,.42)*.34)
    c=mixc(c,L(.035,.010,.012),np.clip(1.3-D/.012+noise(9,18+40*tile)*.9-.9,0,1)*(D<.05)*.85);c=mixc(c,L(.17,.003,.006),np.clip(-nd.gaussian_laplace(H,2.2)*-900,0,1)*.35)
    c*=(1+.045*fine+.03*br)[...,None];c=np.where(M[...,None],c,nd.gaussian_filter(c,(3,3,0)))
    hh=H*K*.62+fine*.030+br*.035-chip*.16;ro=np.clip(.66+.07*noise(30,19+40*tile)+.05*noise(4,20+40*tile)+chip*.25-.05*br*.5,.24,.9)
    np.save(f'tex/ovred{tile}_h.npy',H[::2,::2].astype(np.float32));save(f'ovred{tile}',np.clip(c,0,1),hh,.92,ro);print('mean inside',c[M].mean(0).round(3))
def ply():
    global N
    N=1024;Y,X=np.mgrid[0:N,0:N].astype(float);w=noise(150,31,(1.6,.45))*1.0+noise(46,32,(2.4,.5))*.36;f=(X/N*5+w*2.3);ph=f-np.floor(f);late=np.clip((ph-.55)/.40,0,1)**2*np.clip((1-ph)/.05,0,1);gr=noise(1.2,33,(20,.6));po=np.clip(noise(1.1,34,(9,.5))-1.7,0,1)
    c=np.broadcast_to(L(.60,.44,.255),(N,N,3)).copy();c=mixc(c,L(.43,.245,.105),np.clip(late*(.55+.35*noise(60,35)),0,1)*.62);c=mixc(c,L(.68,.53,.34),np.clip(.3*gr+.3*noise(70,36),0,1)*.5);c=mixc(c,L(.27,.15,.07),po*.45)
    for x,y,r in((300,420,13),(760,800,9),(620,180,7)):d=np.hypot(X-x,(Y-y)*.7);c=mixc(c,L(.24,.115,.045),np.clip((r-d)/4,0,1)*.8);c=mixc(c,L(.40,.21,.09),np.clip(1-np.abs(d-r*1.5)/(r*.8),0,1)*.45)
    c=mixc(c,L(.50,.44,.36),np.clip(.18+.28*noise(80,37)+.1*noise(6,38),0,.6));c*=(1+.05*gr)[...,None]
    save('ovply',np.clip(c,0,1),late*.5+gr*.35-po*1.2,.35,np.clip(.66+.05*gr-.08*late,.4,1))
red(0);red(1);ply()
