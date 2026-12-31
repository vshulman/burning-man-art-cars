# the four pictures that only the Mazu temple uses. Drawn from scratch, no photo pixels. Row 0 is v 0
import sys,numpy as np,scipy.ndimage as nd
from PIL import Image,ImageDraw,ImageFont
N=1024
src=open('art-closeup/source/texlib.py').read();i=src.index('def nor(');exec(src[i:src.index('def tank(')])
srgb=lambda c:np.where(c<.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
lin=lambda c:np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4)
def save(n,c,h,k,ro):
    nn=nor(h,k);nn[...,1]=1-nn[...,1]
    Image.fromarray((np.clip(srgb(c),0,1)*255+.5).astype(np.uint8)).save(f'tex/{n}_a.png');b=np.dstack([nn[...,0],nn[...,1],ro]);Image.fromarray((np.clip(b,0,1)*255+.5).astype(np.uint8)).save(f'tex/{n}_b.png');print(n,c.mean((0,1)).round(3))
mix=lambda a,b,t:a*(1-t[...,None])+np.array(b)*t[...,None]
def wave():
    S=2;W=N*S;H=int(N*.8)*S;rg=np.random.default_rng(5);line=np.zeros((H,W),np.float32);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    # overlapping swells, the far ones first (top row), each a stack of long arcs; some break into curls
    M=[];rows=9
    for r in range(rows+3):
        k=5;y0=H*(1.10-(r)/rows)
        for i in range(k):M.append((r,(i+.5*(r%2)+rg.uniform(-.14,.14))*W/k,y0-rg.uniform(-.02,.02)*H,W/k*rg.uniform(.60,.74),H/rows*rg.uniform(1.35,1.75),rg.random()<.45))
    for r,cx,cy,a,b,curl in M:                 # y up in the picture (row 0 at the foot), so far = high rows: draw high ones first
        dx=(xx-cx+W/2)%W-W/2;dy=yy-(cy-b*.9);d=np.sqrt((dx/a)**2+(np.clip(dy,0,None)/b)**2);m=(d<1)&(dy>0)
        n=6.5;f=(1-d)*n;edge=np.abs(f-np.round(f))  # arcs
        L=np.clip((.33-np.abs((f%1)-.42))/.05,0,1)
        core=np.clip((f-4.55)/.05,0,1);L=np.where(f>4.55,0,L)
        if curl:                                  # foam: short curls on the crest
            t=np.arctan2(dy/b,dx/a);q=((t*7+f*1.1)%1);cm=(f>2.2)&(np.abs(t-1.75)<.75);L=np.where(cm,np.clip((.30-np.abs(q-.5))/.06,0,1)*(np.abs((f*.5)%1-.5)<.44),L)
        line[m]=L[m]
    line=nd.zoom(nd.gaussian_filter(line,1.0),(.55/.8/S,1/S),order=1)[:int(N*.55),:N]
    h=np.zeros((N,N),np.float32);n0=line.shape[0];h[:n0]=line
    n1,n2=int(N*.57),int(N*.80);hl=n2-n1;YY,XX=np.mgrid[0:hl*3,0:N*3].astype(np.float32);p_=N*3/10;rw=hl*3/5.;sol=np.zeros_like(XX)
    for r in range(8,-2,-1):            # overlapping scales, the lowest row lies on top; three ribs each, gaps between
        for k in range(-1,12):
            cx=(k+.5*(r%2))*p_;cy=(r-.62)*rw;R=p_*.60;dx=XX-cx;dy=(YY-cy)/1.12;d=np.hypot(dx,dy);m=(d<R)&(dy>-rw*.2);f=d[m]/R
            sol[m]=np.where((f>.86)|((f>.55)&(f<.70))|((f>.24)&(f<.40)),1.,0.)
    fr=(XX<26)|(XX>N*3-26)|(YY<hl*3*.05)|(YY>hl*3*.95)|(((YY<hl*3*.20)&(np.abs((XX/p_)%1-.5)<.5*(1-YY/(hl*3*.20)))));sol=np.maximum(sol,fr)
    lat=nd.zoom(nd.gaussian_filter(sol,1.2),1/3,order=1)[:hl,:N]
    # the band on the posts: small fish scales running along u, in two rows of strips (v .82-.91 and .91-1.0)
    y0=int(N*.82);hh=N-y0;Y,X=np.mgrid[0:hh*2,0:N*2].astype(np.float32);bw=hh  # one strip = hh/2 px high = .10 m
    s=np.zeros_like(X);p=N*2/14;w=hh  # px of one strip
    for strip in(0,1):
        y=Y-strip*w;ins=(y>=0)&(y<w);out=np.zeros_like(X)
        for k in range(-1,16):
            for c in((w*.5,),(0,),(w,)):       # scales whose tips point along +u
                cx=(k+(0 if c[0]==w*.5 else .5))*p;R=w*.52;dx=X-cx;dy=y-c[0];d=np.sqrt(dx*dx+dy*dy);m=(d<R)&(dx>-p*.10)&ins
                out[m]=(np.clip((.31-np.abs(((R-d[m])/R*4.2)%1-.36))/.07,0,1))*(d[m]>R*.12)
        s=np.where(ins,out,s)
        fr=(y<w*.07)|(y>w*.93);s=np.where(ins&fr,1,s)
        ro=np.abs((X/(N*2)*2)%1-.5)>.487;s=np.where(ins&ro,1,s)
    h[n1:n2]=lat;h[y0:]=nd.zoom(nd.gaussian_filter(s,1.0),.5,order=1)[:hh,:N]
    gr=noise(1.2,41,(.6,26));big=noise(60,42);sp=noise(5,43)
    top=np.array([.47,.335,.165])[None,None]*(1+.10*gr+.16*big+.05*sp)[...,None];top=mix(top,(.56,.47,.34),np.clip(.30+.25*noise(28,44)+.1*sp,0,.8))
    low=np.array([.125,.125,.098])[None,None]*(1+.14*gr+.25*big)[...,None];low=mix(low,(.36,.30,.22),np.clip(.18+.22*noise(20,45),0,.7))
    low2=np.array([.23,.155,.07])[None,None]*(1+.1*gr)[...,None];z=(np.arange(N)>=y0)[:,None,None];zl=((np.arange(N)>=n1)&(np.arange(N)<n2))[:,None];low=np.where(z,low2,low)
    top=np.where(z,top*np.array([1.08,1.0,.86]),top)
    c=low*(1-h[...,None])+top*h[...,None];ao=nd.gaussian_filter(h,5);c*=(1-.35*np.clip(ao-h,0,1))[...,None]
    ro=np.clip(.74+.05*gr+.05*big+.10*(1-h),.4,1);save('mzwave',c,h*2.6+gr*.05+sp*.05,.8,np.where(zl,ro*np.clip(h*1.15,0,1),ro))
def perf():  # steel sheet full of round holes, seven-sided neighbours: 40 x 46 in half a metre. Behind the holes it is dark
    S=2;Y,X=np.mgrid[0:N*S,0:N*S]/(N*S);a=X*40;b=Y*46;d=np.full(X.shape,9.)
    for r0 in(0,1):
        rr=np.round((b-r0)/2)*2+r0;cc=np.round(a-.5*r0)+.5*r0;d=np.minimum(d,np.hypot((a-cc)/40,(b-rr)/46)*40)
    hole=np.clip((.335-d)/.05,0,1).reshape(N,S,N,S).mean((1,3))
    g=1+.10*noise(50,61)+.05*noise(9,62)+.06*noise(1,63,(.6,18));c=np.array([.43,.405,.345])[None,None]*g[...,None];c=mix(c,(.40,.28,.16),np.clip(noise(30,64)*.5+.3*noise(5,65)-.7,0,.5));c=mix(c,(.50,.45,.36),np.clip(.22+.2*noise(40,66),0,.6))
    c=mix(c,(.045,.042,.038),hole);h=(1-hole)
    save('perf',c,h*1.1+noise(16,67)*.5,.8,np.clip(.40+.06*noise(12,68)+.5*hole,.2,1))
def lotus():  # one petal, u across (0 and 1 are its edges), v from foot to tip
    v,u=np.mgrid[0:N,0:N]/N;v=v+.5/N;u=u+.5/N;x=(u-.5)*2;wid=np.interp(v,[0,.15,.35,.55,.75,.9,1],[.45,.80,1.0,.97,.72,.38,.06])  # part of the full width, for the width of the lines
    P=np.zeros((N,N))
    for i,(p,e,w) in enumerate([(0,.40,.0135),(.24,.55,.012),(-.24,.50,.012),(.47,.44,.014),(-.47,.47,.014),(.70,.40,.015),(-.70,.42,.015)]):
        wob=noise(120,80+i)[:,512:513]*.006;q=w*(.45+.75*np.clip((v-e)/.4,0,1))/wid;P=np.maximum(P,np.clip((q-np.abs(x-p*(.93+.07*v)-wob))/(.004/wid)+.5,0,1)*np.clip((v-e)/.2,0,1)*.9)
    ed=np.clip((np.abs(x)-(1-.045/wid*np.clip((v-.12)/.5,.15,1)))/(.006/wid)+.5,0,1)*np.clip((v-.06)/.3,0,1);tip=np.clip((v-.955)/.03,0,1);P=np.maximum(P,np.maximum(ed,tip))
    seam=np.zeros((N,N))
    for s in(.17,.33,.50,.67,.83):seam=np.maximum(seam,np.exp(-((v-s-.004*np.sin(x*3))/.0022)**2))
    seam=np.maximum(seam,.7*np.exp(-((np.abs(x)-.62)/(.0035/wid))**2)*(v<.8))
    c=np.array([.80,.745,.63])[None,None]*(1+.035*noise(70,90)+.02*noise(9,91)+.015*noise(1,92))[...,None]
    c=mix(c,(.52,.44,.32),np.clip(.62*np.exp(-v/.13)+.14*np.clip(noise(26,93,(2,.6))-.2,0,2)*(1.1-v),0,.8));c*=(1-.13*seam)[...,None]
    pk=np.array([.60,.115,.135])*(1+.10*noise(8,94))[...,None];wear=np.clip(1-.35*np.clip(noise(3,95)-1,0,1),0,1);a=(P*wear*.92)[...,None];c=c*(1-a)+pk*a
    save('lotus',c,-seam*2.2+noise(40,96)*1.8+noise(1.1,97)*.10,.8,np.clip(.55+.05*noise(22,98)-.10*P,.3,1))
def lantern():
    c=np.zeros((N,N,3));H=int(N*.70);v=(np.arange(H)+.5)[:,None]/H*np.ones((1,N));rib=(v*27)%1;red=np.array([.50,.022,.018])
    base=red[None,None]*(1+.10*noise(60,70)+.05*noise(6,71))[:H,:,None];dust=np.clip(.10+.16*np.clip((v-.45)/.5,0,1)+.08*noise(30,72)[:H],0,.5);base=mix(base,(.60,.25,.17),dust)
    im=Image.new('L',(N,H),0);d=ImageDraw.Draw(im);f=ImageFont.truetype('font/kai.ttf',122);ye=Image.new('L',(N,H),0);dy=ImageDraw.Draw(ye)
    for i,t in enumerate(['夢想社區','臺灣媽祖','夢想社區','臺灣媽祖']):
        cx=128+i*256
        for j,ch in enumerate(t):
            g=Image.new('L',(150,150),0);ImageDraw.Draw(g).text((75,75),ch,font=f,fill=255,anchor='mm',stroke_width=4);g=g.resize((128,118));im.paste(255,(cx-64,int(H*.155)+j*124-6),g)
        for s in(-1,1):
            x=cx+s*84;y=H*.20
            while y<H*.72:dy.rounded_rectangle((x-3,y,x+3,y+17),2,fill=255);y+=25
        for s in(-1,1):   # gold clouds near the foot
            x=cx+s*62
            for a_,b_,r in((0,0,20),(-16,12,13),(17,11,14),(0,20,16)):dy.ellipse((x+a_-r,H*.835+b_-r*.8,x+a_+r,H*.835+b_+r*.8),fill=255)
    tx=np.asarray(im)[::-1]/255.;yl=np.asarray(ye)[::-1]/255.
    wr=1-.25*np.clip(noise(4,73)[:H]-.6,0,1);base=base*(1-(yl*wr)[...,None])+np.array([.72,.42,.035])*(yl*wr)[...,None];base=base*(1-(tx*wr*.93)[...,None])+np.array([.022,.014,.014])*(tx*wr*.93)[...,None]
    rl=np.abs(rib-.5)*2;base*=(1-.30*np.clip((rl-.72)/.28,0,1))[...,None];c[:H]=base;h=np.zeros((N,N));h[:H]=np.sqrt(np.clip(1-rl**2,0,1))*5
    # one side of a square lantern on its post: white paper, brown cut-out frame with a flower window
    y0=int(N*.72);n=N-y0;Y,X=np.mgrid[0:n,0:n]/n*2-1;w=np.clip(np.array([.74,.70,.61])[None,None]*(1+.05*noise(12,74))[:n,:n,None],0,1);r=np.hypot(X,Y);a=np.arctan2(Y,X)
    F=(np.maximum(abs(X),abs(Y))>.90)|(np.abs(r-(.60+.07*np.cos(4*a)))<.035)|(np.abs(np.hypot(abs(X)-.90,abs(Y)-.90)-.42)<.032)|(np.abs(np.hypot(abs(X)-.90,abs(Y)-.90)-.24)<.03)|((np.abs(r-.80)<.028)&(np.abs(np.sin(2*a))<.5))|((np.minimum(abs(X),abs(Y))<.022)&(r>.66))
    F=nd.gaussian_filter(F.astype(float),.8);w=w*(1-F[...,None])+np.array([.17,.115,.075])*F[...,None];c[y0:,:n]=w;h[y0:,:n]=F*2
    # gold fringe
    x0=n+16;fr=noise(1,75,(30,.9))[y0:,x0:x0+300];g=np.array([.62,.36,.05])[None,None]*np.clip(1+.38*fr,.3,1.7)[...,None];c[y0:,x0:x0+300]=g;h[y0:,x0:x0+300]=fr*.8
    c[y0:,x0+310:]=np.array([.16,.10,.065])*(1+.15*noise(1.2,76,(1,20))[y0:,x0+310:,None])
    c[H:y0]=c[H-1:H]
    save('lantern',c,h,.8,np.clip(.52+.05*noise(9,77)+.2*(h<.01),.2,1))
for f in(sys.argv[1:] or['wave','perf','lotus','lantern']):globals()[f]()
