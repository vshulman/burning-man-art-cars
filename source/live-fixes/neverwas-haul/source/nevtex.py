# pictures for the Neverwas Haul, all drawn here from noise and shapes, nothing taken from photos
import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R=np.random.RandomState(4); G=lambda a,s,m='wrap': __import__('scipy.ndimage',fromlist=['x']).gaussian_filter(a,s,mode=m)
def ns(h,w,s,seed): r=np.random.RandomState(seed); a=G(r.rand(h,w),s); return (a-a.min())/(a.max()-a.min())
def fb(h,w,s,seed,o=4): return sum(ns(h,w,(max(.6,s[0]/2**i),max(.6,s[1]/2**i)),seed+i)*.55**i for i in range(o))/sum(.55**i for i in range(o))
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def mix(a,b,t): return a+(b-a)*t[...,None]
def save(n,a,q=92): Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save('tex/'+n,quality=q)
def nor(n,h,k): dy=np.roll(h,-1,0)-np.roll(h,1,0); dx=np.roll(h,-1,1)-np.roll(h,1,1); v=np.dstack([-dx*k,dy*k,np.ones_like(h)]); v/=np.linalg.norm(v,axis=2)[...,None]; save(n,v*.5+.5,94)
C=lambda *c: np.array(c,float)
# beadboard, painted cream, checked and worn down to grey wood along the grooves. 12 boards high (.84 m), 1.2 m wide
def cream():
    H,W=768,1024; N=12; y=np.arange(H)[:,None]*np.ones((1,W)); x=np.arange(W)[None]*np.ones((H,1)); p=H/N; b=(y//p).astype(int); f=(y%p)/p
    grain=fb(H,W,(1.2,42),10,3); blot=fb(H,W,(34,46),20,5); r=np.random.RandomState(7); tone=r.uniform(-.045,.035,N)[b]
    # butt joints
    j=np.zeros((H,W)); 
    for i in range(N):
        c=r.randint(0,W); d=np.abs((x-c+W/2)%W-W/2); j=np.maximum(j,(b==i)*np.exp(-(d/1.3)**2)*(i%2))
    groove=np.exp(-((f-.985)/.028)**2)+np.exp(-((f+.015)/.028)**2); bead=np.exp(-((f-.88)/.022)**2)
    a=np.ones((H,W,3))*C(.86,.82,.715)+tone[...,None]+(grain-.5)[...,None]*.075
    a=mix(a,C(.70,.64,.53),ss(.46,.78,blot)*.62)                                     # dust and yellowing
    wear=ss(.565,.72,fb(H,W,(7,26),30,5)*.62+blot*.38+.10*groove+ (grain-.5)*.28)      # paint gone
    wood=C(.46,.42,.37)+(grain-.5)[...,None]*.45; a=a*(1-wear[...,None]*.88)+wood*wear[...,None]*.88
    drip=ss(.63,.80,fb(H,W,(60,2.0),40,3))*(.35+.65*ss(.4,.7,blot)); a=mix(a,C(.33,.29,.26),drip*.34)
    spot=ss(.77,.86,fb(H,W,(9,16),55,4)*.8+.2*grain); a=mix(a,C(.20,.17,.15),spot*.75)
    a*=(1-.62*np.clip(groove,0,1)-.26*bead-.5*j)[...,None]; save('nevcream_c.jpg',a)
    h=-(np.clip(groove,0,1)*1.0+bead*.45+j*.8)*2.2-wear*.45+grain*.5; nor('nevcream_n.jpg',G(h,.7),.55)
# weathered planks, grain running along x; neutral, the plank's own tint colours it
def plank():
    H,W=256,1024; g=fb(H,W,(1.1,60),60,3); wv=fb(H,W,(16,90),70,4); y=np.arange(H)[:,None]/H; ring=.5+.5*np.sin((y*22+wv*9)*2*pi); a=.70+(g-.5)*.62+(ring-.5)*.16+(fb(H,W,(30,80),80,4)-.5)*.42
    cr=ss(.76,.84,fb(H,W,(.9,40),90,2)); a=a*(1-.6*cr); c=a[...,None]*C(1,.97,.93)
    kn=np.zeros((H,W)); r=np.random.RandomState(3)
    for i in range(7): cx,cy,s=r.randint(0,W),r.randint(20,H-20),r.uniform(5,10); xx=(np.arange(W)-cx+W/2)%W-W/2; yy=np.arange(H)[:,None]-cy; kn=np.maximum(kn,np.exp(-((xx/(s*1.7))**2+(yy/s)**2)))
    c*=(1-.6*kn)[...,None]; c=mix(c,C(.80,.78,.73),ss(.55,.8,fb(H,W,(26,120),95,4))*.42); save('nevplank_c.jpg',c); nor('nevplank_n.jpg',G(g*1.6+ring*.35-cr*1.5,.6),.75)
# old copper sheet: pale green, chalk white, pink and grey, streaked down the slope (v up)
def roof():
    H,W=512,512; st=fb(H,W,(90,5),100,5); bl=fb(H,W,(40,40),110,5); a=np.ones((H,W,3))*C(.50,.585,.53)
    a=mix(a,C(.735,.76,.70),ss(.45,.68,st)*.85); a=mix(a,C(.62,.545,.50),ss(.52,.72,bl)*.75); a=mix(a,C(.33,.40,.40),ss(.58,.78,fb(H,W,(60,9),120,5))*.7); a=mix(a,C(.42,.30,.24),ss(.74,.86,fb(H,W,(22,8),130,4))*.7)
    a+=(ns(H,W,.8,5)-.5)[...,None]*.09; d=fb(H,W,(26,26),140,4); lap=np.exp(-((np.arange(W)-4)/2.5)**2)[None]*np.ones((H,1)); a*=(1-.55*lap)[...,None]; save('nevroof_c.jpg',a); nor('nevroof_n.jpg',G(d*26+lap*3,1),.5)
# blue-grey painted sheet; u: 4 rivets, v: drum height. rust runs down from the three rows of rivets
def zinc():
    H,W=512,512; st=fb(H,W,(80,3),150,4); bl=fb(H,W,(30,40),160,5); a=np.ones((H,W,3))*C(.255,.295,.325); a=mix(a,C(.40,.435,.46),ss(.5,.75,st)*.55); a=mix(a,C(.16,.18,.195),ss(.52,.74,bl)*.6); a=mix(a,C(.55,.55,.53),ss(.80,.88,fb(H,W,(4,3),170,3))*.6)
    y=np.arange(H)[:,None]; x=np.arange(W)[None]; r=np.random.RandomState(2)
    for row in(.055,.49,.945):
        for i in range(4):
            cx=(i+.5)*W/4+r.randint(-3,4); cy=row*H; L=r.uniform(14,46); dx=np.abs(x-cx); dn=y-cy; w=np.where(dn>0,np.exp(-dn/L),np.exp(-(dn/7.)**2)); m=w*np.exp(-(dx/(8+4*np.sin(dn*.1)))**2); a=mix(a,C(.62,.30,.19),np.clip(m*1.25,0,1)*.9); a=mix(a,C(.55,.40,.33),np.clip(np.exp(-(dx/1.6)**2)*np.exp(-np.maximum(dn,0)/(L*3))*(dn>0),0,1)*.5)
    a+=(ns(H,W,.7,9)-.5)[...,None]*.07; save('nevzinc_c.jpg',a); nor('nevzinc_n.jpg',G(fb(H,W,(9,9),180,4)*7,1),.6)
# gilded braid between two lilac mouldings
def band():
    S=4; W,H=512*S,128*S; im=Image.new('RGB',(W,H),(20,17,14)); d=ImageDraw.Draw(im); A=H*.205; per=W/4; n=400
    def st(ph,seg=None):
        P=[(x,H*.5+A*math.sin(2*pi*(x/per)+ph)) for x in np.linspace(-20,W+20,n)]
        for i in range(n-1):
            if seg is not None and not seg(P[i][0]): continue
            d.line([P[i],P[i+1]],fill=(24,20,15),width=int(H*.215))
        for i in range(n-1):
            if seg is not None and not seg(P[i][0]): continue
            d.line([P[i],P[i+1]],fill=(150,124,66),width=int(H*.165)); 
        for i in range(n-1):
            if seg is not None and not seg(P[i][0]): continue
            d.line([(P[i][0],P[i][1]-H*.035),(P[i+1][0],P[i+1][1]-H*.035)],fill=(196,170,104),width=int(H*.05))
    ph=[0,2*pi/3,4*pi/3]
    for q in ph: st(q)
    k=per/6
    for i in range(int(W/k)+2): st(ph[i%3],lambda x,i=i: abs(x-(i*k+k*.25))<k*.42)
    im=im.resize((512,128),3); a=np.asarray(im,float)/255; y=np.arange(128)[:,None]/128*np.ones((1,512)); a=mix(a,C(.70,.60,.585),((y<.125)|(y>.875))*1.); a*=(1-.55*np.exp(-((y-.14)/.018)**2)-.55*np.exp(-((y-.86)/.018)**2))[...,None]
    w=fb(128,512,(8,14),190,4); a=mix(a,C(.50,.45,.38),ss(.55,.8,w)*.45); save('nevband_c.jpg',a)
# window seen from outside by day: dark room, sash bar, lace tied to the sides. same curtain line as the page's night light
def lace():
    H,W=512,256; v=1-np.arange(H)[:,None]/H*np.ones((1,W)); u=(np.arange(W)+.5)[None]/W*np.ones((H,1)); k=np.abs(u-.5)+(v-.45)*.22; cu=ss(.0,.045,np.abs(u-.5)-.5*np.where(v>.5,np.clip(1-(v-.5)/.5,0,1)**.55*.86,.86+.05*np.sin(v*9))); fo=.62+.38*np.sin(u*70+np.sin(v*5)*1.5)
    a=np.ones((H,W,3))*C(.055,.06,.066)+(1-v)[...,None]*C(.05,.04,.03)*.6; a=mix(a,C(.12,.15,.19),ss(.55,1,v)*.7)
    net=(np.sin(u*W*1.05)*np.sin(v*H*1.05)*.5+.5); fl=ss(.58,.70,fb(H,W,(7,7),200,3)); edge=np.exp(-((cu-.5)/.16)**2); L=C(.93,.90,.82)*(.66+.34*fo)[...,None]*(.80+.12*net+.14*fl)[...,None]; a=a*(1-cu[...,None]*.93)+L*cu[...,None]*.93; a+=edge[...,None]*.07
    save('nevlace_c.jpg',a)
def flag():
    S=768; im=Image.new('RGB',(S,S*3//4),(18,104,62)); d=ImageDraw.Draw(im); H=S*3//4; m=46
    for a,b,L,vert in((m,m,S-2*m,0),(m,H-m,S-2*m,0),(m,m,H-2*m,1),(S-m,m,H-2*m,1)):
        n=int(L/44)
        for i in range(n+1):
            t=i*L/n; c=(a+(0 if vert else t),b+(t if vert else 0)); d.polygon([(c[0]-22,c[1]),(c[0],c[1]-22),(c[0]+22,c[1]),(c[0],c[1]+22)],fill=(196,120,46))
    cx,cy=S/2,H/2
    for q in range(3):
        a0=q*2*pi/3-pi/2; P=[(cx+math.cos(a0+t*4.2)*(14+t*62)+math.cos(a0)*62,cy+math.sin(a0+t*4.2)*(14+t*62)+math.sin(a0)*62) for t in np.linspace(0,1.35,60)]; d.line(P,fill=(214,196,70),width=22,joint='curve')
    im=im.resize((256,192),3); a=np.asarray(im,float)/255; w=fb(192,256,(20,20),210,4); save('nevflag_c.jpg',a*(.82+.36*w)[...,None])
# the painted board: a simplified repaint of the crew's crest
def crest():
    S=1024; im=Image.new('RGB',(S,S),(14,13,14)); d=ImageDraw.Draw(im); F=lambda z: ImageFont.truetype('/tmp/fonts/unifrakturcook.ttf',z); cream=(214,196,178); ink=(34,22,20); ox,oy=512,1010
    def arc(cx,cy,r0,r1,a0,a1,col): P=[(cx+math.sin(a)*r,cy-math.cos(a)*r) for r,A in((r0,np.linspace(a0,a1,40)),(r1,np.linspace(a1,a0,40))) for a in A]; d.polygon(P,fill=col)
    def txt(s,cx,cy,r,z,up=1,sp=1.0):
        f=F(z); L=f.getlength(s)*sp; a=-L/2/r
        for ch in s:
            w=f.getlength(ch)*sp; t=a+w/2/r; g=Image.new('L',(z*2,z*2)); ImageDraw.Draw(g).text((z,z),ch,font=f,fill=255,anchor='ms'); g=g.rotate(-math.degrees(t)*up,resample=3,center=(z,z)); im.paste(ink,(int(cx+math.sin(t)*r-z),int(cy-up*math.cos(t)*r-z)),g); a+=w/r
    # shield
    Sx=[(290,360),(735,360),(772,470),(752,600),(690,740),(600,850),(512,905),(424,850),(334,740),(272,600),(252,470)]; d.polygon(Sx,fill=(226,218,204)); 
    msk=Image.new('L',(S,S)); ImageDraw.Draw(msk).polygon(Sx,fill=255); pic=Image.new('RGB',(S,S),(226,218,204)); q=ImageDraw.Draw(pic)
    q.polygon([(240,690),(330,650),(430,625),(520,650),(620,632),(780,600),(780,920),(240,920)],fill=(92,150,166)); q.polygon([(240,790),(360,740),(470,790),(470,920),(240,920)],fill=(66,112,134))
    q.line([(250,640),(300,610),(340,625),(390,590),(440,615),(500,600),(560,610),(620,570),(680,590),(780,530)],fill=(90,84,80),width=5)
    q.polygon([(400,690),(440,668),(560,690),(650,680),(690,620),(740,610),(735,720),(640,820),(540,900),(500,860),(520,770),(430,740)],fill=(124,74,54),outline=(40,24,20),width=6)
    for i in range(9): q.arc((440+i*24,690+i%3*22,520+i*24,740+i%3*22),0,180,fill=(70,40,32),width=4)
    for i in range(9): a=math.radians(100+i*20); q.line([(690+math.cos(a)*46,392+math.sin(a)*46),(690+math.cos(a)*96,392+math.sin(a)*96)],fill=(50,44,40),width=5)
    q.ellipse((652,354,728,430),fill=(236,226,190),outline=(50,44,40),width=5)
    # the fool with stick and bundle
    q.line([(385,560),(640,455)],fill=(120,78,40),width=9); q.ellipse((600,455,642,510),fill=(150,30,34)); q.polygon([(470,520),(570,515),(590,610),(455,615)],fill=(70,40,60)); q.polygon([(465,605),(585,600),(560,650),(480,655)],fill=(180,64,52))
    q.line([(495,645),(470,690)],fill=(66,110,92),width=20); q.line([(545,640),(610,672)],fill=(66,110,92),width=20); q.line([(480,535),(405,560)],fill=(196,150,50),width=18); q.line([(565,535),(655,515)],fill=(196,150,50),width=18); q.ellipse((478,440,548,516),fill=(232,214,196),outline=(60,30,30),width=4); q.polygon([(480,470),(505,425),(560,436),(556,500)],fill=(170,44,44)); q.polygon([(545,440),(600,400),(585,455)],fill=(236,232,222),outline=(70,50,50)); q.ellipse((640,490,676,526),fill=(52,110,64))
    im.paste(pic,(0,0),msk); d.line(Sx+[Sx[0]],fill=(16,14,14),width=8)
    # two gilded figures holding the board, and the globe under it
    for s in(-1,1):
        X=lambda x,y:(512+s*x,y); g=(176,148,96); d.ellipse((*[min(X(330,0)[0],X(386,0)[0]),400],max(X(330,0)[0],X(386,0)[0]),462),fill=g); d.polygon([X(322,470),X(400,466),X(392,600),X(330,606)],fill=g); d.line([X(335,490),X(262,420),X(250,372)],fill=g,width=26); d.line([X(392,490),X(410,570),X(376,600)],fill=g,width=22); d.line([X(342,600),X(330,700),X(350,800)],fill=g,width=30); d.line([X(382,600),X(410,700),X(402,808)],fill=g,width=30); d.line([X(345,520),X(385,560)],fill=(112,88,52),width=6)
    for i in range(-5,6): d.line([(512+i*18,800),(512+i*66,905)],fill=(200,196,184),width=5)
    for r in(810,840,872): d.arc((150,r,874,r+240),200,340,fill=(200,196,184),width=5)
    im.paste(pic,(0,0),msk) 
    arc(ox,oy,640,930,-.56,.56,(16,14,14)); arc(ox,oy,652,918,-.545,.545,cream); txt('Traveling Academy',ox,oy,812,112); txt('of',ox,oy,776,46); txt('UnNatural Science',ox,oy,690,90)
    arc(512,-330,1170,1318,pi-.375,pi+.375,(16,14,14)); arc(512,-330,1180,1308,pi-.367,pi+.367,cream); txt('Oris sine voluntas ut fossor imbellis',512,-330,1262,62,-1)
    im=im.resize((512,512),3); a=np.asarray(im,float)/255; w=fb(512,512,(12,12),220,4); a=mix(a,C(.55,.50,.44),ss(.55,.85,w)*.30); save('nevcrest_c.jpg',a)
pi=math.pi
if __name__=='__main__':
    for f in(cream,plank,roof,zinc,band,lace,flag,crest): f()
    ims=[Image.open('tex/nev'+n+'_c.jpg').resize((480,int(480*h))) for n,h in(('cream',.75),('plank',.25),('roof',1),('zinc',1),('band',.25),('lace',2),('flag',.75),('crest',1))]
    o=Image.new('RGB',(1920,1000)); x=0
    pos=[(0,0),(0,365),(480,0),(960,0),(0,490),(1440,0),(0,620),(480,490)]
    for i,p in zip(ims,pos): o.paste(i,p)
    o.save('/tmp/w/tex.jpg')
