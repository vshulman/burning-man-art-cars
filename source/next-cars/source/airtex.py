# Airpusher's pictures, all generated: weathered planks, rope, chipped white truck paint with rows of welds and hinges, the winged badge, wallpaper, pressed tin
import numpy as np,random,math
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
rg=np.random.default_rng(21); random.seed(21)
lin=lambda c:np.where(np.array(c)/255<=.04045,np.array(c)/255/12.92,((np.array(c)/255+.055)/1.055)**2.4); enc=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055)
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def noise(sy,sx=None,h=1024,w=None): m=gaussian_filter(rg.standard_normal((h,w or h)).astype('f4'),(sy,sx or sy),mode='wrap');return m/m.std()
def mix(c,col,k): return c+(np.array(col)-c)*np.clip(k,0,1)[...,None]
def save(c,f,q=88): Image.fromarray((enc(np.clip(c,0,1))*255+.5).clip(0,255).astype('uint8')).save(f'tex/{f}.jpg',quality=q)
def nor(h,g,f,k=1.): gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*g)*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*g)*k; nz=1/np.sqrt(gx**2+gy**2+1); Image.fromarray(((np.stack([-gx*nz,gy*nz,nz],-1)*.5+.5)*255+.5).clip(0,255).astype('uint8')).save(f'tex/{f}.jpg',quality=90)
# ---------------------------------------------------------------- planks: 4 m long tile, eight planks of 18 cm. Row 7 is reserved for darker, older wood
N=1024; PH=N//8; yy,xx=np.mgrid[0:N,0:N]; row=yy//PH; fy=(yy%PH+.5)/PH
c=np.zeros((N,N,3)); h=np.zeros((N,N)); joint=np.zeros((N,N))
seg=np.zeros((N,N),int); n=0; cuts=[]
for r in range(8):
    x0=random.randint(0,N); L=[]; x=0
    while x<N-230: L.append((x+x0)%N); x+=random.randint(380,620)
    L=sorted(L); cuts.append(L)
    if N-L[-1]+L[0]<200: L.pop()
    ids=np.searchsorted(np.array(L),np.arange(N))%len(L); seg[r*PH:(r+1)*PH]=ids+n; n+=len(L)
    for a in L: d=np.abs((np.arange(N)-a+N/2)%N-N/2); joint[r*PH:(r+1)*PH]=np.maximum(joint[r*PH:(r+1)*PH],np.exp(-(d/1.3)**2)[None])
rnd=lambda a,b,s:np.random.default_rng(s).uniform(a,b,n+1)[seg]
grain=noise(1.1,60)*.6+noise(2.6,120)*.5+noise(.6,26)*.35; ring=np.sin((fy*rnd(5,11,1)+noise(22,190)*.55+rnd(0,6,2))*6.28)
big=noise(26,90); blot=noise(12,34); fine=noise(.8); drip=noise(34,5)
base=np.stack([np.interp(rnd(0,1,3),[0,.35,.7,1],lin([v])[0]*np.ones(4)*0+np.array([lin(q)[k] for q in((150,84,46),(172,99,55),(158,96,62),(186,118,72))])) for k,v in enumerate((0,0,0))],-1)
c=base*np.exp(rnd(-.22,.18,4)+grain*.10+ring*.055+big*.09+fine*.03)[...,None]
wear=sm(big*.55+blot*.55+grain*.35+rnd(-.6,.6,5),.45,1.6); c=mix(c,lin((190,160,134)),wear*.72)                           # varnish gone, bare dusty wood
grey=sm(noise(40,130)+grain*.25+rnd(-.9,.7,6),.9,2.); c=mix(c,lin((140,122,112)),grey*.55)                                 # silvered
c=mix(c,lin((120,44,20)),sm(blot*.8+drip*.5+rnd(-.5,.5,7),1.2,2.4)*.50)                                                   # red stain left in the wood
c=mix(c,lin((74,48,32)),sm(-drip*.6-blot*.6,1.2,2.6)*.45)
c*=(1-.55*np.exp(-((1-fy)/.05)**2)-.18*np.exp(-(fy/.07)**2))[...,None]; c=mix(c,lin((206,184,158)),np.exp(-((fy-.93)/.022)**2)*sm(noise(3,40),-.2,1.4)*.45) # shaded lap, rubbed edge
c*=(1-.8*joint)[...,None]
scr=noise(.55,16); c=mix(c,lin((214,188,158)),sm(scr+blot*.3,2.2,3.)*.45)
nails=np.zeros((N,N)); 
for r,L in enumerate(cuts):
    for a in L:
        for dx in(-9,9):
            for f in(.22,.78): d2=((xx-(a+dx)%N)**2+(yy-(r+f)*PH)**2); nails=np.maximum(nails,np.exp(-d2/3.2))
c=mix(c,lin((44,30,24)),nails*.85); c=mix(c,lin((96,52,30)),gaussian_filter(np.roll(nails,5,0),(7,1.6),mode='wrap')*14*.3)
c[7*PH:]*=np.array([.42,.36,.33]); save(c,'airwood_c')
h=grain*.00035+ring*.0002-joint*.004+noise(60,200)*.0012+rnd(-.0006,.0006,8)-nails*.0015; nor(h[::2,::2],4/512,'airwood_n',1.6)
# ---------------------------------------------------------------- rope: thick braid, one tile is 0.30 m long and once round
n=256; y,x=np.mgrid[0:n,0:n]/n; hh=np.zeros((n,n)); K=4
def strand(sg,ph):
    u=(x*3+sg*y*2+ph)%1; w=np.abs(u-.5)*2; return np.sqrt(np.clip(1-(w/.96)**2,0,1))
a,b=strand(1,0),strand(-1,.25); over=np.sin(6.2832*(x*3))*np.sin(6.2832*y*2); hh=np.maximum(a*(.72+.28*np.tanh(over*4)),b*(.72-.28*np.tanh(over*4)))
wh=over>0; fib=np.where(wh,np.sin((x*3+y*2)*0+ (x*46-y*60)*6.2832*.5),np.sin((x*46+y*60)*6.2832*.5)); fz=noise(.7,h=n)*.5+noise(1.5,h=n)*.5
c=np.broadcast_to(lin((184,162,128)),(n,n,3))*np.exp((hh-.75)*1.5+fib*.10+fz*.14+noise(20,h=n)*.10)[...,None]; c=mix(c,lin((222,206,176)),sm(hh+fz*.06,.86,1.05)*.4); c=mix(c,lin((96,74,52)),sm(-hh,-.45,-.05)*.8); save(c,'airrope_c',90)
nor(hh*.012+fib*.0009+fz*.0006,.30/n,'airrope_n',1.1)
# ---------------------------------------------------------------- truck: chipped white over rust, a tile of 1 m
n=512; f1,f2,f3=noise(40,h=n),noise(12,h=n),noise(3,h=n); c=np.broadcast_to(lin((222,221,214)),(n,n,3))*np.exp(f1*.05+f2*.04+noise(1,h=n)*.03)[...,None]
c=mix(c,lin((176,158,134)),sm(f1*.7+f2*.5,.5,2.2)*.40); c=mix(c,lin((196,188,176)),sm(noise(2,30,h=n),1.2,2.4)*.35)
chip=sm(f3+f2*.7+f1*.35,2.35,2.75); halo=gaussian_filter(chip,3,mode='wrap'); c=mix(c,lin((168,112,70)),halo*.75); c=mix(c,lin((84,50,36)),chip*.9); c=mix(c,lin((130,80,50)),gaussian_filter(np.roll(chip,9,0),(9,1.2),mode='wrap')*.6); save(c,'airpnt_c')
# the flank of the truck, x -3.10 .. 2.70 m, z 0.30 .. 1.75 m, 176 pixels a metre: rows of old welds, rust plates, door gaps
W,H=1024,256; S=W/5.8; X=lambda v:(v+3.1)*S; Z=lambda v:(1.75-v)*S
t=np.tile(c,(1,3,1))[:H,:W].copy(); t=np.where(sm(noise(9,14,h=H,w=W),1.7,2.2)[...,None]>.5,t*.93,t)
im=Image.new('L',(W*4,H*4)); D=ImageDraw.Draw(im); d2=Image.new('L',(W*4,H*4)); D2=ImageDraw.Draw(d2); gp=Image.new('L',(W*4,H*4)); D3=ImageDraw.Draw(gp)
def weld(P):
    for a,b in zip(P,P[1:]):
        L=math.dist(a,b); m=max(2,int(L/.021))
        for i in range(m):
            q=i/m; x_,z_=a[0]+(b[0]-a[0])*q+random.uniform(-.004,.004),a[1]+(b[1]-a[1])*q+random.uniform(-.005,.005); r=random.choice((1.5,2.2,3.2,5)); D.ellipse([X(x_)*4-r,Z(z_)*4-r,X(x_)*4+r,Z(z_)*4+r],fill=random.randint(120,255))
def plate(x_,z_,w=.10,h_=.055):
    D2.rectangle([X(x_-w/2)*4,Z(z_+h_/2)*4,X(x_+w/2)*4,Z(z_-h_/2)*4],fill=230); r=5; D.ellipse([X(x_)*4-r,Z(z_)*4-r,X(x_)*4+r,Z(z_)*4+r],fill=255)
for z_ in(.60,.71,.90,1.0): weld([(.10,z_),(1.0,z_+.01)])
weld([(.10,1.0),(.10,.55)]); weld([(1.06,1.02),(1.5,.99),(1.95,.96),(2.4,.93)]); weld([(1.06,.92),(1.45,.88),(1.75,.90),(2.4,.86)]); weld([(1.10,.88),(1.12,.62),(1.02,.58),(.92,.66)])
for x_ in(2.08,2.16,2.38): weld([(x_,.95),(x_+.01,.72),(x_-.02,.52)])
weld([(2.08,.52),(2.3,.50)]); weld([(-1.15,.95),(-1.02,.95),(-1.02,.66)]); weld([(-3.0,.92),(-2.35,.94)]); weld([(-3.0,.60),(-2.4,.60)]); weld([(-2.7,.94),(-2.7,.60)])
for q in((.27,.80),(.35,.67),(.55,.53),(1.62,.80),(1.55,.44),(-2.92,.76),(-2.62,.76),(-2.66,.5)): plate(*q)
for P in([(1.02,1.24),(1.02,.44)],[(.03,1.24),(.03,.44)],[(.03,.44),(1.02,.44)],[(-2.45,1.0),(-2.45,.5)],[(-2.95,.97),(-2.47,.97)],[(-2.95,.55),(-2.47,.55)]): D3.line([(X(a)*4,Z(b)*4) for a,b in P],fill=255,width=7)
g=lambda i:np.asarray(i.resize((W,H),Image.LANCZOS),float)/255
wl,pl,ga=g(im),g(d2),g(gp); t=mix(t,lin((150,104,72)),gaussian_filter(wl,1.5)*.55); t=mix(t,lin((60,40,34)),wl*.95); t=mix(t,lin((126,72,46)),pl*.85); t=mix(t,lin((120,82,56)),gaussian_filter(np.roll(pl+wl*.5,6,0),(7,1.2))*.45); t=mix(t,lin((26,22,20)),ga*.95)
low=np.linspace(1.75,.30,H)[:,None]; t=mix(t,lin((168,146,118)),np.broadcast_to(sm(-low,-.75,-.36)*.45,(H,W))); save(t,'airside_c',90)
# ---------------------------------------------------------------- the winged badge (white on black), 256
im=Image.new('L',(1024,1024)); D=ImageDraw.Draw(im); P=lambda q:[(512+x_*512,512-y_*512) for x_,y_ in q]
def bez(p,n=24):
    p=[np.array(q,float) for q in p]; return [tuple(sum(math.comb(len(p)-1,k)*(1-t)**(len(p)-1-k)*t**k*p[k] for k in range(len(p)))) for t in np.linspace(0,1,n)]
for s in(-1,1):
    f=lambda L:[(s*x_,y_+.10) for x_,y_ in L]
    # arm of the wing and its long top feather, then five shorter feathers fanning below it
    D.polygon(P(f(bez([(.22,-.02),(.34,.06),(.20,.30),(.34,.40)])+bez([(.34,.40),(.62,.46),(.86,.52),(.98,.80)])+bez([(.98,.80),(.84,.66),(.62,.60),(.40,.52)])+bez([(.40,.52),(.10,.46),(.24,.14),(.14,.06)]))),fill=255)
    for k,(tx,ty) in enumerate(((.90,.50),(.80,.36),(.69,.23),(.57,.12),(.44,.05))):
        a=(.33-.012*k,.40-.062*k); D.polygon(P(f(bez([a,(lambda t:(a[0]*.45+tx*.55,a[1]*.5+ty*.5+.035))(0),(tx,ty)])+bez([(tx,ty),(a[0]*.45+tx*.55,a[1]*.5+ty*.5-.055),(a[0]-.01,a[1]-.055)]))),fill=255)
    # a horn below each side
    D.polygon(P(f(bez([(.16,-.30),(.26,-.42),(.32,-.52),(.30,-.76)])+bez([(.30,-.76),(.46,-.74),(.56,-.62),(.60,-.48)])+bez([(.60,-.48),(.42,-.44),(.32,-.36),(.22,-.24)]))),fill=255)
    for a,b_ in(((.24,-.36),(.38,-.70)),((.25,-.33),(.50,-.62))): D.line(P(f([a,b_])),fill=0,width=8)
cx,cy_=512,512-int(.0*512); 
for i in range(8):
    t=i*math.pi/4; u=(math.cos(t),math.sin(t)); D.line([cx+u[0]*110,cy_+u[1]*110,cx+u[0]*172,cy_+u[1]*172],fill=255,width=20); q=(cx+u[0]*168,cy_+u[1]*168); D.ellipse([q[0]-15,q[1]-15,q[0]+15,q[1]+15],fill=255)
D.ellipse([cx-128,cy_-128,cx+128,cy_+128],fill=255); D.ellipse([cx-86,cy_-86,cx+86,cy_+86],fill=0)
im.resize((256,256),Image.LANCZOS).convert('RGB').save('tex/airlogo_c.jpg',quality=90)
# ---------------------------------------------------------------- 512 sheet: wallpaper | pressed tin / framed badge | small oval frames
s=256; A=np.zeros((512,512,3)); y,x=np.mgrid[0:s,0:s]/s
m=np.zeros((s,s))
for ox,oy in((0,0),(.5,.5),(1,0),(0,1),(1,1),(.5,-.5),(.5,1.5),(-.5,.5),(1.5,.5)):
    dx,dy=(x-ox)*1.0,(y-oy); r=np.hypot(dx*1.5,dy); an=np.arctan2(dy,dx*1.5); m=np.maximum(m,((r<.20+.10*np.cos(an*4)+.05*np.cos(an*10))&(r>.07+.035*np.cos(an*6))).astype(float)); m=np.maximum(m,(np.abs(r-.44-.02*np.cos(an*8))<.018)*1.)
m=gaussian_filter(m,.8); A[:s,:s]=mix(np.broadcast_to(lin((70,62,50)),(s,s,3)),lin((168,152,116)),m*.8)*np.exp(noise(20,h=s)*.12+noise(1,h=s)*.05)[...,None]
q=np.minimum(np.abs(((x*2)%1)-.5),np.abs(((y*2)%1)-.5)); r=np.hypot(((x*2)%1)-.5,((y*2)%1)-.5); an=np.arctan2(((y*2)%1)-.5,((x*2)%1)-.5); t=.5+.35*np.cos(r*26+.8*np.cos(an*8))*(r<.42)+.4*(np.maximum(np.abs(((x*2)%1)-.5),np.abs(((y*2)%1)-.5))>.46); gx=np.gradient(gaussian_filter(t,1.2),axis=0)*9
A[:s,s:]=np.broadcast_to(lin((150,132,84)),(s,s,3))*np.exp(-gx+noise(18,h=s)*.15-(1-t)*.5)[...,None]
fr=Image.new('RGB',(1024,1024),(24,22,20)); D=ImageDraw.Draw(fr)
for i in range(110): k=i/110; v=.45+.55*abs(math.sin(k*9.4)); D.rectangle([i,i,1023-i,1023-i],outline=(int(176*v),int(134*v),int(66*v)))
em=im.resize((640,640)); fr.paste(Image.new('RGB',(640,640),(196,160,92)),(192,192),em); A[s:,:s]=lin(np.asarray(fr.resize((s,s),Image.LANCZOS),float).reshape(-1,3)).reshape(s,s,3)*np.exp(noise(6,h=s)*.12)[...,None]
fr=Image.new('RGB',(1024,1024),(118,70,42)); D=ImageDraw.Draw(fr)
for i in range(3):
    for j in range(2):
        cx,cy=180+i*332,260+j*504; [D.ellipse([cx-150+k,cy-215+k,cx+150-k,cy+215-k],fill=(int(150+60*math.sin(k*.35)),int(142+58*math.sin(k*.35)),int(128+54*math.sin(k*.35)))) for k in range(0,44,2)]; D.ellipse([cx-100,cy-165,cx+100,cy+165],fill=(62,54,46)); D.ellipse([cx-42,cy-95,cx+42,cy+15],fill=(150,134,112)); D.pieslice([cx-88,cy+15,cx+88,cy+250],180,360,fill=(112,98,82))
A[s:,s:]=lin(np.asarray(fr.resize((s,s),Image.LANCZOS),float).reshape(-1,3)).reshape(s,s,3); save(A,'airart_c')
