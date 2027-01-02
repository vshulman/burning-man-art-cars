# the painting of the Mayan Warrior's mask, laid out as a flat map: 400 dots a metre, u back from the nose line, z down from the top of the brow
import sys; sys.path.insert(0,'up'); from flames import *
import os; SC=int(os.environ.get('SC','2')); S=2048*SC; K=400*SC; p=Pic(S,S,SC); ZT=3.99
# places on the mask are read off a three-quarter view and turned into metres
fu=lambda x:np.interp(x,[300,370,600,700,1000,1240,1330,1475,1640,1870,1930],[.05,.30,.62,.98,2.15,2.95,3.25,3.85,4.45,5.02,5.12]); bu=lambda x:np.interp(x,[280,440,480,1340,1470,1560],[0,.34,.46,3.05,3.45,3.75]); fz=lambda y:1.25+(1130-y)/390
def F(q,f=fu): return [(f(x)*K,(ZT-fz(y))*K) for x,y in q]
B=lambda q:F(q,bu)
H0=int(1216*SC)
# the grain runs along the boards, down the nose, and round the ear in the crescent
yy,xx=np.mgrid[0:H0,0:S].astype(np.float32); U_=xx/K; Z_=ZT-yy/K; wv=(noise(H0,S,5,4,301,2)-.5)*.7; ax,ay=np.cos(wv),np.sin(wv)
ex,ey=U_-3.85,-(Z_-2.34); er_=np.hypot(ex,ey)+1e-3; k_=ss(.45,.75,er_)*ss(2.9,3.5,U_+.35*np.clip(2.3-Z_,0,1))*ss(3.05,2.85,Z_); tx,ty=-ey/er_,ex/er_; sg_=-1.; ax,ay=ax*(1-k_)+tx*sg_*k_,ay*(1-k_)+ty*sg_*k_
k_=ss(.62,.40,U_)*ss(3.1,2.95,Z_); ax,ay=ax*(1-k_)+.25*k_,ay*(1-k_)-.97*k_; l_=np.hypot(ax,ay)+1e-4; ax/=l_; ay/=l_
carved(p,(0,0,S,H0),(142,106,77),5,flow=(ax,ay)); del xx,yy,U_,Z_,ex,ey,er_,tx,ty,k_; carved(p,(0,H0,S,S),(142,106,77),25,warm=.0)
# ---- brow: sun with a face in the middle, flames with eyes inside the tube
def seam(q,w=7,**k): line(p,q,w*SC,**k)
yb=(ZT-3.12)*K
sc_=(0,(ZT-3.53)*K); r0=.155*K
for i in range(9):
    a=-math.pi/2+i*math.pi/8; L=(.335 if i%2==0 else .29)*K; d=np.array([math.cos(a),math.sin(a)*1.12]); n=np.array([-d[1],d[0]]); w=.10*(1 if i%2==0 else -1)
    flame(p,[np.array(sc_)+d*r0*.8,np.array(sc_)+d*(r0+L)*.5+n*L*w,np.array(sc_)+d*L*.80-n*L*w*.5,np.array(sc_)+d*L*1.02],.045*K,n=0,tip=.8,seed=60+i,edge=.7,smooth=.05)
# the sun's face, drawn whole and cut by the middle line, so both halves join
R0=(0,int(sc_[1]-.26*K),int(.2*K),int(sc_[1]+.26*K)); x0,y0,x1,y1=R0; yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); X=xx/K; Y2=(yy-sc_[1])/K; q=np.sqrt((X/.150)**2+((Y2)/.200)**2); m=ss(1.03,.97,q)
col=ramp(np.clip(1-q*q*.75+.10*noise(y1-y0,x1-x0,6,8,71),0,1),[(0,(196,100,34)),(.35,(232,152,48)),(.8,(246,188,78)),(1,(250,204,104))])
def dk(c,a): 
    global col; col=lerp(col,np.array(c,np.float32),np.clip(a,0,1)[...,None])
ex=(X-.060)/.034; ey=(Y2+.025)/.016; eo=ex*ex+(ey/(1-.45*np.clip(np.abs(ex),0,1)))**2; dk((150,62,30),.8*np.exp(-np.abs(eo-1)*2.2)); dk((244,222,178),ss(1.,.8,eo)); dk((120,44,22),ss(.5,.4,np.hypot(X-.060,Y2+.025)/.026)); dk((30,14,10),ss(.25,.18,np.hypot(X-.060,Y2+.025)/.026))
dk((150,66,28),.75*np.exp(-((Y2+.066+.9*(X-.05)**2*6)/.007)**2)*ss(.018,.03,X)*ss(.115,.09,X)); dk((170,84,34),.6*np.exp(-((X-.022-.05*np.clip(Y2+.03,0,1))/.008)**2)*ss(-.05,0.,Y2)*ss(.062,.045,Y2)); dk((120,48,24),.8*np.exp(-(((X-.016)/.009)**2+((Y2-.055)/.005)**2)))
sm_=.100-.55*X*X*1.6; dk((134,40,26),.9*np.exp(-((Y2-sm_)/.0055)**2)*ss(.072,.055,X)); dk((206,98,52),.7*np.exp(-((Y2-sm_-.013)/.009)**2)*ss(.055,.03,X)); dk((206,98,52),.6*np.exp(-((Y2-sm_+.010)/.007)**2)*ss(.055,.03,X)); dk((188,92,36),.5*np.exp(-((np.hypot(X-.088,Y2-.06)-.03)/.007)**2)*ss(.06,.09,X)); dk((150,62,30),.8*np.exp(-np.abs((X/.013)**2+((Y2+.105)/.03)**2-1)*2)); dk((110,36,20),ss(.35,.2,(X/.013)**2+((Y2+.105)/.03)**2)); dk((150,70,28),.75*np.exp(-((q-.99)/.03)**2))
p.over(R0,m,col)
seam([(.34*K,0),(.34*K,yb)],9); 
# rolled brown edge along the top of the brow

# the big one, then two smaller ones behind it
flame(p,B([(545,310),(590,245),(690,225),(850,245),(1010,235),(1200,205)]),62*SC,n=8,L=1.15,seed=4,wp=[(0,.35),(.15,.72),(.4,1.),(.7,.72),(.9,.35),(1,.06)],curl=.8)
eye(p,B([(640,262),(720,230),(850,232),(985,232)]),38*SC,seed=5,at=.36,fr=1.45,n=7)
flame(p,B([(1140,300),(1180,262),(1260,272),(1370,250),(1450,225)]),44*SC,n=5,L=1.3,seed=7,curl=.8,wp=[(0,.3),(.2,.85),(.45,1),(.75,.6),(1,.06)]); eye(p,B([(1200,270),(1270,275),(1350,262)]),20*SC,seed=8,fr=1.5,n=5)
flame(p,B([(1350,385),(1400,345),(1450,335),(1510,305)]),44*SC,n=4,L=1.2,seed=9,curl=.8); eye(p,B([(1392,352),(1445,340),(1500,322)]),20*SC,seed=10,fr=1.5,n=5)
# arm of flame round the underside of the ear and up behind it
flame(p,F([(1235,760),(1300,848),(1390,890),(1480,900),(1570,870),(1630,800),(1650,720),(1640,630),(1622,540)]),36*SC,n=12,L=1.25,seed=16,wp=[(0,1.2),(.3,.95),(.6,1.),(.85,.6),(1,.06)],curl=.8,hot=.1)
# ---- face: a river of flame under the brow, turning down round the ear
flame(p,F([(610,440),(700,372),(880,352),(1100,345),(1230,350),(1290,410),(1285,500),(1250,620),(1240,760),(1262,880),(1300,980),(1330,1060),(1350,1125)]),34*SC,n=15,L=1.5,seed=12,sides=(1,-1),wp=[(0,.1),(.2,.7),(.45,1.25),(.62,1.3),(.8,1.15),(.93,.75),(1,.3)],curl=.8,hot=.18)
flame(p,F([(440,390),(490,340),(560,345),(640,352),(760,345)]),30*SC,n=5,L=1.5,seed=13,sides=(-1,1),curl=.8)
# small eyes swimming in it
for q,w in((((1235,660),(1252,640),(1272,625)),13),(((1225,790),(1240,770),(1256,750)),12)): eye(p,F(q),w*SC,seed=14,fr=1.25,n=3,ribs=5)
# ---- the lit panel: one flame above the screen, the great one below it, a small one under that, a stem up the nose side
flame(p,F([(640,610),(680,560),(760,520),(880,490),(1010,440),(1190,395)]),60*SC,n=8,L=1.25,seed=21,curl=.85,wp=[(0,.35),(.18,.8),(.42,1.),(.72,.62),(1,.05)])
eye(p,F([(708,552),(790,520),(900,500),(1000,462)]),34*SC,seed=22,fr=1.45,n=6)
flame(p,F([(790,1160),(660,1030),(610,850),(618,740),(628,620),(625,500),(690,420)]),34*SC,n=10,L=1.3,seed=23,wp=[(0,.3),(.25,.9),(.6,.7),(.85,.8),(1,.1)],curl=.85,hot=.1); eye(p,F([(632,930),(640,890),(650,850)]),10*SC,seed=24,fr=1.3,n=3,ribs=5)
flame(p,F([(745,1085),(800,1060),(880,1005),(970,960),(1050,890),(1120,790)]),66*SC,n=7,L=1.1,seed=27,wp=[(0,.4),(.2,.6),(.5,1.),(.78,.6),(1,.04)],curl=.85)
flame(p,F([(800,1165),(730,1060),(660,960),(700,880),(800,800),(920,730),(1060,650),(1200,520)]),96*SC,n=9,L=1.15,seed=25,wp=[(0,.18),(.10,.42),(.22,.50),(.42,.86),(.62,1.),(.82,.60),(1,.03)],t0=.3,curl=.85,hot=.06)
eye(p,F([(690,940),(740,880),(850,815),(960,762),(1060,700)]),60*SC,seed=26,at=.30,fr=1.38,n=8,ribs=8)
eye(p,F([(890,1032),(955,985),(1032,940)]),30*SC,seed=28,at=.4,fr=1.4,n=6)
# ---- nose: flame eye on the flank, swirl at the nostril
flame(p,F([(400,960),(420,860),(440,760),(470,640),(505,500)]),62*SC,n=8,L=1.1,seed=31,wp=[(0,.5),(.3,.9),(.6,1.),(.85,.5),(1,.05)],curl=.85); eye(p,F([(425,835),(455,740),(478,650)]),27*SC,seed=32,fr=1.5,n=6)
c=np.array(F([(505,915)])[0]); sp=[c+np.array([math.cos(a),math.sin(a)])*(.17*K*(1-.10*a/1.0)) for a in np.linspace(-.4,7.2,26)]; flame(p,sp,22*SC,n=13,L=1.1,seed=33,sides=(1,-1),wp=[(0,.3),(.2,1),(.7,.7),(1,.2)],curl=.8); eye(p,[c+[-26*SC,10*SC],c+[0,0],c+[30*SC,-12*SC]],12*SC,seed=34,fr=1.3,n=4,ribs=5)
# ---- flap over the ear
flame(p,F([(1290,500),(1400,478),(1500,455),(1620,425),(1735,418),(1870,438)]),40*SC,n=7,L=1.2,seed=36,curl=.85,wp=[(0,.3),(.2,.75),(.45,1),(.7,.5),(1,.04)]); eye(p,F([(1455,468),(1530,450),(1640,420)]),26*SC,seed=37,fr=1.4,n=6)
# ---- ear: flame ring with eyes in it
ec=np.array([3.85*K,(ZT-2.34)*K]); er=.50*K; R1=(int(ec[0]-er*1.02),int(ec[1]-er*1.02),int(ec[0]+er*1.02),int(ec[1]+er*1.02)); x0,y0,x1,y1=R1; yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); dx,dy=xx-ec[0],yy-ec[1]; q=np.hypot(dx,dy)/er; an=np.arctan2(dy,dx)
ring=ss(1.005,.99,q)*ss(.52,.55,q); fl=noise(y1-y0,x1-x0,9,9,41); cl=ramp(np.clip(.55+.5*fl-.5*np.abs(q-.74)*3,0,1),Y); k_=(an/(2*math.pi)*24+q*3.2)%1; out=ss(.83,.99,q); cut=ss(.0,.22,np.abs(k_-.5)-.5+.62*(1-out)); cl=lerp(cl,np.array([120,66,34],np.float32),(ss(.10,0.,cut)*out*.9)[...,None]); p.over(R1,ring,cl); p.over(R1,ss(.545,.525,q),np.array([40,24,18],np.float32))
for i in range(13):
    a=i*2*math.pi/13; c=ec+np.array([math.cos(a),math.sin(a)])*er*.76; t=np.array([math.cos(a+.9),math.sin(a+.9)])*29*SC; eye(p,[c-t,c,c+t],10*SC,seed=42+i,at=.5,fr=1.25,n=0,ribs=4)
# glyph in the middle: red and amber on milky white
m=ss(.47,.455,q); cl=lerp(np.array([226,222,206],np.float32),np.array([214,210,196],np.float32),ss(.1,.4,q)[...,None]); th=np.abs(((an/(2*math.pi)*4)%1)-.5)
red=np.zeros_like(q)
for r_,w_ in((.20,.022),(.325,.022)): red=np.maximum(red,ss(w_+.012,w_,np.abs(q-r_))*(ss(.06,.10,th)))
red=np.maximum(red,ss(.03,.02,np.abs(q-.43))); red=np.maximum(red,ss(.022,.012,np.minimum(np.abs(dx),np.abs(dy))/er)*ss(.19,.21,q)*ss(.34,.32,q)); red=np.maximum(red,ss(.10,.085,q)*ss(.045,.06,q)); cl=lerp(cl,np.array([206,86,30],np.float32),red[...,None]); p.over(R1,m,cl)
# ---- crescent: engraved frets
G=[(1830,650),(1775,790),(1700,920),(1605,1040),(1500,1140)]
for i,(x,y) in enumerate(G):
    c=F([(x,y)])[0]; rot=[.20,.42,.62,.80,.95][i]; s=.098*K; pts=spiral(c,s,rot=rot-math.pi/2,mir=1); line(p,pts,.022*K,(15,21,36),.95,-1.6); bx=np.array([[-1.32,-1.3],[1.32,-1.3],[1.32,1.3],[-1.32,1.3]])*s; a=math.cos(rot),math.sin(rot); line(p,[(c[0]+x_*a[0]-y_*a[1],c[1]+x_*a[1]+y_*a[0]) for x_,y_ in bx],.010*K,(58,38,26),.8,-1.,closed=True)
# ---------------------------------------------------------------- strips: top row of teeth (112 rows), bottom row of blocks (150 rows), then loose tiles
y1_=1216*SC; h1=112*SC; y2_=y1_+h1+8*SC; h2=150*SC
def maze(x0,y0,w,h,kind):
    L=.0165*K; col=(15,21,36); ln=lambda P:line(p,[(x0+a*w,y0+b*h) for a,b in P],L,col,.9,-1.5)
    if kind==0: ln([(.12,.9),(.12,.1),(.88,.1),(.88,.34),(.34,.34),(.34,.62),(.88,.62),(.88,.9),(.12,.9)]); ln([(.55,.48),(.88,.48)]); ln([(.12,.76),(.62,.76)])
    else:
        ln([(.42,.08),(.06,.08),(.06,.92),(.42,.92)]); ln([(.58,.08),(.94,.08),(.94,.92),(.58,.92)]); ln([(.18,.42),(.18,.24),(.82,.24),(.82,.42)]); ln([(.18,.58),(.18,.76),(.82,.76),(.82,.58)]); bx_=(int(x0+.33*w),int(y0+.41*h),int(x0+.67*w),int(y0+.59*h)); p.over(bx_,np.ones((bx_[3]-bx_[1],bx_[2]-bx_[0]),np.float32),np.array([150,172,196],np.float32)); ln([(.32,.40),(.68,.40),(.68,.60),(.32,.60),(.32,.40)]); ln([(.5,.24),(.5,.40)]); ln([(.5,.60),(.5,.76)])
U1=[('m',.12,.17),('m',.36,.17),('n',.49,.07),('e',.64,.22),('n',.79,.07),('m',1.0,.19),('n',1.18,.07),('e',1.42,.26),('n',1.64,.08),('m',1.85,.2),('n',2.06,.08),('e',2.29,.26),('n',2.52,.08),('m',2.74,.2),('n',2.96,.08),('e',3.2,.28),('n',3.42,.08),('m',3.64,.2),('n',3.84,.08),('e',4.1,.28)]
for i,(k,u,w) in enumerate(U1):
    c=u*K; W_=w*K
    if k=='m': maze(c-W_/2,y1_+.045*K,W_,.19*K,0)
    elif k=='n': flame(p,[(c,y1_+h1*.97),(c-.01*K,y1_+h1*.5),(c+.012*K,y1_+h1*.06)],.030*K,n=3,L=.8,seed=80+i,wp=[(0,.3),(.3,1),(.6,.7),(1,.04)],smooth=.06); eye(p,[(c,y1_+h1*.68),(c,y1_+h1*.5),(c,y1_+h1*.34)],.011*K,seed=81,fr=1.2,n=0,ribs=4)
    else: flame(p,[(c-W_*.48,y1_+h1*.93),(c-W_*.2,y1_+h1*.62),(c+W_*.12,y1_+h1*.46),(c+W_*.55,y1_+h1*.12)],.070*K,n=5,L=.95,seed=90+i,wp=[(0,.12),(.25,.7),(.5,1),(.8,.5),(1,.04)],curl=.85); eye(p,[(c-W_*.26,y1_+h1*.66),(c,y1_+h1*.52),(c+W_*.26,y1_+h1*.36)],.028*K,seed=91+i,fr=1.4,n=5,ribs=5)
U2=[('e',0,.42),('m',.50,.36),('e',.98,.40),('m',1.50,.42),('e',2.05,.42),('m',2.62,.42),('e',3.2,.44),('m',3.75,.40)]
for i,(k,u,w) in enumerate(U2):
    c=u*K; W_=w*K
    if k=='m': line(p,[(c-W_*.55,y2_+.02*K),(c+W_*.55,y2_+.02*K),(c+W_*.48,y2_+h2*.93),(c-W_*.48,y2_+h2*.93)],.012*K,(46,30,22),.8,-1.2,closed=True); maze(c-W_*.40,y2_+h2*.14,W_*.80,h2*.72,1)
    elif u==0: flame(p,[(-.24*K,y2_+h2*.55),(-.05*K,y2_+h2*.55),(.12*K,y2_+h2*.55),(.27*K,y2_+h2*.45)],.13*K,n=7,L=.7,seed=120,curl=.85,wp=[(0,.3),(.3,.9),(.6,.9),(1,.05)]); eye(p,[(-.17*K,y2_+h2*.56),(0,y2_+h2*.50),(.17*K,y2_+h2*.56)],.075*K,seed=121,at=.5,fr=1.3,n=6)
    else: flame(p,[(c-W_*.48,y2_+h2*.92),(c-W_*.22,y2_+h2*.66),(c+W_*.10,y2_+h2*.50),(c+W_*.55,y2_+h2*.10)],.10*K,n=6,L=.9,seed=100+i,wp=[(0,.12),(.25,.7),(.5,1),(.8,.5),(1,.04)],curl=.85); eye(p,[(c-W_*.28,y2_+h2*.70),(c-W_*.02,y2_+h2*.56),(c+W_*.24,y2_+h2*.38)],.042*K,seed=101+i,at=.38,fr=1.4,n=6)
# hexagon tile: dark slate with pale petals
c=(1888*SC,1356*SC); r=132*SC; x0,y0,x1,y1=c[0]-r,c[1]-r,c[0]+r,c[1]+r; yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); X=(xx-c[0])/r; Y2=(yy-c[1])/r; gr=noise(y1-y0,x1-x0,9,9,150,4); m=np.zeros_like(X); V6=[(math.cos(k*math.pi/3+math.pi/6),math.sin(k*math.pi/3+math.pi/6)) for k in range(6)]
def petal(a,b,w):
    dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy); mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; nx,ny=-dy/l,dx/l; h=(l*l/4-w*w)/(2*w); R_=h+w; return np.minimum(R_-np.hypot(X-mx-nx*h,Y2-my-ny*h),R_-np.hypot(X-mx+nx*h,Y2-my+ny*h))
for k in range(6): m=np.maximum(m,ss(.0,.02,petal((V6[k][0]*.06,V6[k][1]*.06),(V6[k][0]*.90,V6[k][1]*.90),.105)))
for k in range(6):
    a,b=V6[k],V6[(k+1)%6]; m=np.maximum(m,ss(.0,.02,petal((a[0]*.84,a[1]*.84),(b[0]*.84,b[1]*.84),.085)))
cl=lerp(np.array([50,58,57],np.float32)*(.75+.5*gr)[...,None],np.array([188,193,188],np.float32)*(.72+.5*gr)[...,None],m[...,None]); p.c[y0:y1,x0:x1]=cl; p.h[y0:y1,x0:x1]=m*.9
# loose tiles start at row 1500: disc 540 wide, plain carved wood 540 (from 560), a third wood patch warmer
T=1500*SC; flower(p,(272*SC,T+272*SC),268*SC,(156,116,95),(214,202,186),130)
carved(p,(560*SC,T,1100*SC,S),(152,110,78),131,an=(.1,3)); carved(p,(1108*SC,T,1648*SC,S),(140,76,48),133,an=(.05,2),warm=.1); carved(p,(1656*SC,T,S,S),(196,168,120),135,an=(.3,9),amt=.5)
# twisted rope in the last patch
x0=1656*SC; yy,xx=np.mgrid[T:S,x0:S].astype(np.float32); ph=((xx-x0)/(S-x0)*6+(yy-T)/(S-T)*12)%1; r_=np.sqrt(np.clip(1-(ph*2-1)**2,0,1)); st=noise(S-T,S-x0,40,40,137,2); p.c[T:S,x0:S]=np.array([206,176,118],np.float32)*(.42+.58*r_*(.8+.4*st))[...,None]; p.h[T:S,x0:S]=r_*.9
p.h-=p.m*p.hw*.72   # paint fills most of the grain
# age: the paint lies in the grain of the wood, is worn through on the high fibres, and playa dust sits in the pores and lines
T=int(1492*SC); g=p.g[:T]; m=p.m[:T]; c=p.c[:T]; n1=noise(T,S,26,20,401,5); n2=noise(T,S,150,110,402,3)
c*=(1+m*(.085*g-.02))[...,None]
gl=lic(n2,ax[:1,:1].repeat(T,0).repeat(S,1)*0+1,ax[:1,:1].repeat(T,0).repeat(S,1)*0,6); wr=m*(1-p.e[:T])*ss(.13,.20,(n1-.60)*.55+(gl-gl.mean())*1.1+.050*g); c[:]=lerp(c,p.w[:T]*1.10,(wr*.80)[...,None])
gm=ss(4,14,c[...,2]-c[...,0]); lo=np.clip(cv2.GaussianBlur(p.h[:T],(0,0),5*SC)-p.h[:T],0,1); du=np.clip(lo*.22+.55*ss(.48,.80,n1[:,::-1])*(.55+.6*n2)+.05,0,.42)*(1-gm); c[:]=lerp(c,np.array([178,156,128],np.float32),(du*.60)[...,None])
if __name__=='__main__':
    c=cv2.resize(np.clip(p.c,0,255),(2048,2048),interpolation=cv2.INTER_AREA).round().astype(np.uint8); n=normal(cv2.resize(p.h,(1024,1024),interpolation=cv2.INTER_AREA),1.,5.)
    cv2.imwrite('tex/maywood_c.png',c[...,::-1]); cv2.imwrite('tex/maywood_n.png',n[...,::-1]); cv2.imwrite('/tmp/mf.jpg',c[...,::-1])
