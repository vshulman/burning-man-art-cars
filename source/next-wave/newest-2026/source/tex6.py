# surface pictures for the six pieces, all painted by program. python tex6.py name... -> out/tex/<name>_a.webp, _b.webp
import numpy as np,sys,os,cv2
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
N=1024;O='out/tex/';os.makedirs(O,exist_ok=True);Y,X=np.mgrid[0:N,0:N]/N
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
def noise(sc,seed,an=(1,1)):
    r=np.random.default_rng(seed).random((N,N)).astype(np.float32);r=nd.gaussian_filter(r,(sc*an[0],sc*an[1]),mode='wrap');r-=r.mean();return r/r.std()
def nor(h,k):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;gy=(np.roll(h,1,0)-np.roll(h,-1,0))*k;l=np.sqrt(gx*gx+gy*gy+1);return np.dstack([.5-.5*gx/l,.5-.5*gy/l,.5+.5/l])
def save(n,c,h,ro,k=1.,q=84,nm=None):
    b=nor(h,k) if nm is None else nm;b=np.dstack([b[...,0],b[...,1],ro]);c=np.clip(srgb(np.clip(c,0,1)),0,1)
    Image.fromarray((c*255+.5).astype(np.uint8)).save(O+n+'_a.webp',quality=q,method=6);Image.fromarray((np.clip(b,0,1)*255+.5).astype(np.uint8)).save(O+n+'_b.webp',quality=q,method=6)
    print(n,'mean',lin(c).mean((0,1)).round(3).tolist(),'rough',round(float(ro.mean()),2),os.path.getsize(O+n+'_a.webp')//1024,os.path.getsize(O+n+'_b.webp')//1024)
mix=lambda a,b,t:a*(1-t[...,None])+b*t[...,None];C=lambda *a:np.array(a,np.float32)
def wrapdraw(f,k=1):  # f(draw,dx,dy,size): draws on a 3x3 tiled sheet, middle kept
    im=Image.new('L',(N*3*k,N*3*k),0);d=ImageDraw.Draw(im)
    for i in range(3):
        for j in range(3):f(d,i*N*k,j*N*k)
    im=im.crop((N*k,N*k,2*N*k,2*N*k));return np.asarray(im.resize((N,N),3) if k>1 else im,np.float32)/255
def strokes(seed,n,l,w,ang,val=(120,255),soft=1.,ragged=0):  # brush strokes. l,w ranges in px
    R=np.random.default_rng(seed);S=[(R.random()*N,R.random()*N,R.normal(*ang),R.uniform(*l),R.uniform(*w),R.integers(*val)) for _ in range(n)]
    def f(d,dx,dy):
        for x,y,a,L,w_,v in S:
            q=(np.cos(a)*L/2,np.sin(a)*L/2);p=(-np.sin(a)*w_/2,np.cos(a)*w_/2);d.polygon([(x+dx+q[0]*s+p[0]*t,y+dy+q[1]*s+p[1]*t) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))],fill=int(v))
    a=wrapdraw(f)
    if ragged:
        ox,oy=noise(3,seed+1)*ragged+noise(14,seed+2)*ragged,noise(3,seed+3)*ragged*.5+noise(14,seed+4)*ragged;ys,xs=np.mgrid[0:N,0:N];a=nd.map_coordinates(a,[ys+oy,xs+ox],order=1,mode='wrap')
    return nd.gaussian_filter(a,soft,mode='wrap')
def redply():  # red paint rolled over plywood, after the close photos. One picture is 2.4 m: grain across shows through, dark glossy patches of fresh paint, chalky faded clouds, pale scratches along the grain, screw dents, dusty runs
    gr=noise(1.3,1,(.5,26))*.6+noise(4,2,(.6,24))*.8+noise(15,3,(.7,10))*.7;big=noise(70,4)*.7+noise(150,5);v=1+.028*gr+.07*big
    fade=np.clip(.42+.24*noise(95,6)+.13*noise(28,7)+.045*gr,0,1);c=mix(C(.44,.040,.030),C(.41,.108,.095),fade)*v[...,None]
    pore=np.clip(noise(.9,8,(.42,12))-1.3,0,1.6);c*=(1-.20*np.clip(pore,0,1.3))[...,None]
    pa=strokes(20,15,(24,80),(14,26),(0.0,.10),(200,255),1.1,3)+strokes(30,24,(36,110),(18,36),(1.57,.12),(200,255),1.1,3);pa=np.clip(pa,0,1)*np.clip(.9+.35*noise(3,31,(.5,4)),0,1);c=mix(c,C(.250,.018,.016),np.clip(pa*.80,0,1))
    wear=np.clip(noise(26,40,(.5,2.2))*.6+noise(5,41,(.45,5))*.6+noise(1.3,42,(.5,8))*.4-1.35,0,1);c=mix(c,C(.58,.25,.20),wear*.6)
    sc=strokes(50,90,(12,170),(1.,1.7),(0,.07),(50,190),.5)+strokes(51,9,(20,90),(1.,1.4),(.3,.5),(60,150),.5);sc=np.clip(sc,0,1);c=mix(c,C(.70,.38,.31),sc*.62)
    dot=np.clip(noise(1.1,60)-2.9,0,1);c=mix(c,C(.80,.56,.47),np.clip(dot*2.4,0,.9));dn=np.clip(noise(1.5,64)-3.1,0,1)*2;c*=(1-.6*np.clip(dn,0,1))[...,None]
    drip=strokes(61,26,(60,300),(2,6),(1.57,.02),(60,160),1.2,.8);c*=(1-.26*drip)[...,None];pd=strokes(65,22,(80,380),(3,12),(1.57,.02),(60,170),2.6,1.2)
    du=np.clip(.05+.09*noise(40,62)+.06*noise(8,63)+.38*pd,0,.6);c=mix(c,C(.52,.38,.30),du*.6)
    save('redply',c,gr*.20+pore*-.7+pa*1.5-wear*.9-sc*1.3-dn*2+.3*noise(1.1,66),np.clip(.36+.05*gr+.20*fade-.20*pa+.20*wear+.26*du+.12*sc,.12,1),.55)
def mill():  # rolled steel as it comes from the mill, one picture is 1.1 m, long side of a bar runs down the picture: blue black scale, streaks, bare rubbed steel, small rust, dust
    st=noise(1.1,500,(30,.6))*.5+noise(3.5,501,(26,.7))*.6;cl=noise(42,502,(1.5,.8))*.7+noise(11,503,(2,.7))*.45
    c=mix(C(.070,.075,.084),C(.175,.180,.186),np.clip(.38+.30*cl+.10*st,0,1));bare=np.clip(noise(20,504,(2.6,.6))*.6+noise(4,505,(5,.5))*.6+noise(1.2,506,(8,.5))*.3-1.25,0,1);c=mix(c,C(.42,.42,.41),bare*.75)
    ru=np.clip(noise(16,507,(1.4,.9))*.6+noise(3.2,508)*.65-1.45,0,1);c=mix(c,C(.235,.105,.050),ru*.85);pit=np.clip(noise(1.4,509)*.8+noise(5,510)*.4-1.9,0,1);c=mix(c,C(.05,.035,.03),pit*.8)
    sc=strokes(511,70,(15,160),(1,1.5),(1.57,.12),(40,150),.5);c=mix(c,C(.60,.59,.57),np.clip(sc,0,1)*.6);du=np.clip(.05+.10*noise(30,512,(1.6,.8))+.07*noise(6,513),0,.55);c=mix(c,C(.44,.38,.32),du*.55)
    save('mill',c,cl*.35+st*.16-pit*1.8-ru*.5*noise(1.5,514)-sc*.6+.16*noise(1.1,515),np.clip(.33+.06*cl-.10*bare+.42*ru+.45*du+.03*st,.12,1),.5)
def galv():  # hot dipped zinc, one picture is .5 m: spangles that catch the light each in their own way, white bloom, scratches
    R=np.random.default_rng(530);P=R.random((520,2))*N;Q=np.concatenate([P+[i*N,j*N] for i in(-1,0,1) for j in(-1,0,1)]);from scipy.spatial import cKDTree
    wx,wy=noise(5,531)*3,noise(5,532)*3;d,i=cKDTree(Q).query(np.dstack([Y*N+wy,X*N+wx]).reshape(-1,2),k=2);i=i[:,0].reshape(N,N)%520;ed=np.clip(1-(d[:,1]-d[:,0]).reshape(N,N)/2.2,0,1)
    v=R.normal(0,1,520)[i];g=R.random(520)[i];c=C(.52,.535,.55)*(1+.15*v+.05*noise(30,533))[...,None];fe=np.sin((X*np.cos(g*6.28)+Y*np.sin(g*6.28))*900)*.5;c*=(1+.05*fe)[...,None];c*=(1-.16*ed)[...,None]
    bl=np.clip(noise(26,534)*.6+noise(6,535)*.4-.7,0,1);c=mix(c,C(.62,.62,.60),bl*.5);sc=strokes(536,60,(20,220),(1,1.8),(.8,1.),(70,200),.5);c=mix(c,C(.74,.74,.74),np.clip(sc,0,1)*.45);du=np.clip(.04+.08*noise(34,537),0,.4);c=mix(c,C(.50,.43,.36),du*.5)
    save('galv',c,v*.25-ed*.5+fe*.12-sc*.5+.1*noise(1.2,538),np.clip(.30+.09*(g-.5)+.22*bl+.3*du+.03*v,.12,1),.5)
def gbrd():  # boards painted dark grey, worn by sun and hands. One picture is 1.6 m, long side of a board runs down the picture: raised grain, pale edges, splinters, dust in the grain
    gr=noise(1.1,560,(30,.5))*.6+noise(3.4,561,(26,.6))*.8+noise(11,562,(12,.7))*.6;big=noise(60,563,(1.8,.7))*.7+noise(18,564,(2,.7))*.4
    c=mix(C(.098,.101,.106),C(.225,.226,.228),np.clip(.44+.26*big+.11*gr,0,1));ck=np.clip(noise(.9,565,(26,.45))-1.7,0,1.3);c*=(1-.6*np.clip(ck,0,1))[...,None]
    w=np.clip(noise(15,566,(3,.6))*.6+noise(2.6,567,(9,.5))*.65-1.25,0,1);c=mix(c,C(.36,.34,.31),w*.65);wd=np.clip(noise(8,568,(3,.6))*.7+noise(1.8,569,(7,.5))*.5-1.75,0,1);c=mix(c,C(.40,.28,.17),wd*.8)
    du=np.clip(.13+.12*noise(30,570,(1.4,.9))+.05*gr,0,.6);c=mix(c,C(.47,.42,.36),du*.55);sc=strokes(571,44,(14,90),(1,2.2),(.6,1.),(70,200),.5);c=mix(c,C(.46,.43,.40),np.clip(sc,0,1)*.5)
    save('gbrd',c,gr*.6-ck*2.2-w*.6-wd*.8-sc*.5+.2*noise(1.1,572),np.clip(.46+.10*w+.14*du*2+.04*gr+.1*wd,0,1),.55)
def hazard():  # slanted black and red warning stripes, one picture is .5 m, 4 pairs
    e=.030*noise(6,70)+.012*noise(2,71);s=(X*5+Y*5+e*.55)%1;k=np.clip((np.abs(s-.5)-.25)/.018+.5,0,1)
    w=np.clip(noise(7,72)*.6+noise(1.6,73)*.55-1.15,0,1);c=mix(C(.40,.045,.040),C(.022,.021,.022),k);c=mix(c,C(.36,.29,.24),w*.55)*(1+.05*noise(40,74))[...,None];save('hazard',c,k*1.2+.25*noise(2,75)-w,np.clip(.52-.05*k+.2*w,0,1),.6)
def pskin():  # dark hide of glass cloth and black paint. One picture is 1 m: cloudy greys, pale dust in the weave, creases, drips, rubbed spots
    w=(np.sin(X*2*np.pi*190)*np.sin(Y*2*np.pi*190));cl=noise(34,80)*.55+noise(12,81)*.45+noise(5,82)*.3;cr=np.exp(-(noise(20,83,(1.8,.6))/.07)**2)*np.clip(noise(60,84)*.8,0,1)+np.exp(-(noise(13,85,(.7,1.9))/.06)**2)*np.clip(noise(55,86)*.8-.2,0,1)
    d=np.clip(.16+.20*cl+.10*noise(2.2,87,(2.5,.8)),0,.9)*np.clip(.75+.25*w,0,1);rub=np.clip(noise(5,88,(1.6,.7))*.6+noise(1.5,89)*.5-1.35,0,1);c=mix(C(.040,.041,.047)*(1+.25*noise(60,90))[...,None],C(.235,.235,.245),d*.75);c=mix(c,C(.018,.018,.021),np.clip(np.clip(-cl-.45,0,1)*.7+cr*.8,0,.85));c=mix(c,C(.36,.355,.35),rub*.45)
    dr=strokes(91,20,(60,260),(2,5),(1.57,.03),(60,150),1.4);c=mix(c,C(.30,.295,.29),dr*.35);c=np.clip(c*3.6+.02,0,.95);c=np.clip(.40+(c-.235)*1.15,.03,.95);save('pskin',c,w*.16+cl*.9-cr*2.2+noise(4,92)*.35+noise(1.2,93)*.18,np.clip(.44+.20*d+.10*rub-.08*noise(30,94)*.3,0,1),.62)
def lacq():  # glossy lacquer over resin, kept pale so that the sculpture brings its own colour. 1 m
    h=noise(26,100)*.9+noise(7,101)*.16+noise(1.3,102)*.05;dst=np.clip(noise(40,103)*.35+noise(9,104)*.25+.05,0,1);pit=np.clip(noise(1.2,105)-3.2,0,1)*2;run=strokes(106,10,(40,160),(3,7),(1.57,.05),(50,120),2.);c=C(.80,.80,.80)*(1+.018*noise(60,107)-.03*run)[...,None];c=mix(c,C(.60,.52,.42),dst*.16);c=mix(c,C(.42,.36,.30),np.clip(pit,0,.8));hl=strokes(108,26,(20,120),(1,1.6),(0,1.5),(60,170),.5);c=mix(c,C(.62,.58,.52),hl*.3)
    save('lacq',c,h*.8+run*.8-pit*2-hl*.4,np.clip(.20+.22*dst+.3*pit+.10*hl,0,1),.36)
def pboard():  # plywood that lay in the dust: grey, grain across, stains, footprints of dust. 1.2 m
    g=noise(1.5,110,(.55,24))*.6+noise(5,111,(.7,22))*.7;kn=np.exp(-(noise(24,112,(.6,1.8))/.05)**2)*.5;c=mix(C(.20,.165,.13),C(.30,.27,.24),np.clip(.5+.4*noise(40,113),0,1))*(1+.16*g)[...,None]*(1-.3*kn)[...,None];du=np.clip(.35+.30*noise(26,114)+.18*noise(5,115),0,1);c=mix(c,C(.42,.375,.32),du*.6);st=np.clip(noise(18,116)*.8+noise(4,117)*.4-.9,0,1);c=mix(c,C(.055,.055,.06),st*.7);save('pboard',c,g*.9-kn,np.clip(.72+.12*du,0,1),.55)
def bamb():  # split bamboo slats weathered by sun and dust. One picture is .8 m, fibres run along x: fine straight fibres, a knot line across every 20 to 30 cm, grey and tan bands, cracks
    g=noise(.8,400,(.5,40))*.55+noise(2.4,401,(.6,60))*.55+noise(8,402,(.7,24))*.5;band=noise(9,403,(1,14));c=mix(C(.36,.255,.150),C(.245,.185,.125),np.clip(.5+.5*band,0,1));c=mix(c,C(.47,.36,.22),np.clip(noise(22,404,(.5,2))*.6-.25,0,.8));c=c*(1+.15*g)[...,None]
    cr=np.clip(noise(1.0,405,(.5,34))-1.55,0,1.2);c*=(1-.45*np.clip(cr,0,1))[...,None];R=np.random.default_rng(406);kn=np.zeros((N,N));kd=np.zeros((N,N));rows=np.linspace(0,N,15).astype(int)
    for a,b_ in zip(rows,rows[1:]):
        x=R.uniform(0,90)
        while x<N-60:
            e=x+2.5*np.sin(np.arange(a,b_)/7.+x);d=(np.arange(N)[None]-e[:,None]);kn[a:b_]+=np.exp(-(d/3.2)**2);kd[a:b_]+=np.exp(-((d-7)/5.)**2)*.7+np.exp(-((d+6)/3.)**2)*.4;x+=R.uniform(250,380)
    c=mix(c,C(.50,.41,.28),np.clip(kn*.65,0,1));c*=(1-.42*np.clip(kd,0,1))[...,None];st=np.clip(noise(14,407,(.7,1.6))*.7+noise(3,408)*.4-1.0,0,1);c=mix(c,C(.10,.075,.055),st*.55);du=np.clip(.14+.10*noise(30,409)+.06*noise(4,410),0,.5);c=mix(c,C(.46,.385,.29),du)
    save('bamb',c*1.08,g*.34-cr*1.6+kn*2.6-kd*.9,np.clip(.70+.05*g+.1*du,0,1),.60)
def pet():  # blue plastic of water bottles, scratched and dusty. u once around a bottle, v .85 m: shallow ribs, milky streaks, light bands where the light gathers, dust
    v=Y*17;rib=np.exp(-(((v+.12*noise(60,420))%1-.5)/.10)**2);st=noise(3,421,(9,.9));st2=noise(1.1,422,(16,.7));cl=noise(44,423,(1.5,1));lit=np.clip(.5+.34*np.sin(X*2*np.pi*2+1.1*noise(90,424))+.30*np.sin(X*2*np.pi*5+1.5*noise(70,425)),0,1)
    c=mix(C(.235,.310,.470),C(.560,.640,.760),np.clip(.18+.55*lit+.10*st+.07*st2+.10*cl,0,1));c=mix(c,C(.66,.73,.83),rib*.38*np.clip(.6+.4*lit,0,1));dk=np.exp(-(((v+.20+.12*noise(60,420))%1-.5)/.09)**2);c*=(1-.20*dk)[...,None]
    hl=strokes(426,90,(12,120),(1,2.2),(.3,1.2),(70,220),.5);c=mix(c,C(.78,.82,.86),hl*.40);du=np.clip(.10+.14*noise(18,427)+.10*noise(5,428)+.05*noise(1.4,429),0,.6);c=mix(c,C(.55,.50,.43),du*.75);sp=np.clip(noise(1.3,430)-2.6,0,1)*1.5;c=mix(c,C(.62,.58,.52),np.clip(sp,0,.7))
    dent=noise(20,431)*.9+noise(8,432,(2,.8))*.35;save('pet',c,rib*2.4+dent*1.1+st*.10-hl*.4,np.clip(.20+.34*du+.12*hl+.05*st2,0,1),.50)
def copp():  # steel left to oxidise: violet brown skin, warm copper where it is rubbed, dark drips, pale dust in clouds and runs, scratches. One picture is 1.5 m
    cl=noise(60,440)*.6+noise(20,441)*.45+noise(6,442)*.25;c=mix(C(.175,.098,.078),C(.330,.190,.118),np.clip(.48+.36*cl,0,1));bl=np.clip(noise(40,443,(1.5,.8))*.7+noise(9,444)*.35-.55,0,1);c=mix(c,C(.44,.255,.13),bl*.6);vi=np.clip(noise(50,445)*.7-.3,0,1);c=mix(c,C(.165,.105,.112),vi*.55)
    dr=strokes(446,46,(80,420),(2,7),(1.57,.02),(60,200),1.8,1.0)*np.clip(.6+.5*noise(18,447),0,1);c*=(1-.36*np.clip(dr,0,1))[...,None];pd=strokes(448,34,(60,380),(2,9),(1.57,.03),(60,170),2.4,1.2);du=np.clip(.06+.15*noise(34,449)+.10*noise(8,450)+.05*noise(2,451)+.45*pd,0,.75);c=mix(c,C(.50,.40,.315),du*.62)
    sp=np.clip(noise(1.2,452)-2.5,0,1)*1.6;c=mix(c,C(.56,.46,.36),np.clip(sp,0,.8));pit=np.clip(noise(1.7,453)*.7+noise(6,454)*.5-1.5,0,1);c=mix(c,C(.075,.045,.038),pit*.75);sc=strokes(455,44,(20,260),(1,1.8),(.4,1.0),(60,190),.5);c=mix(c,C(.58,.43,.33),sc*.45)
    save('copp',c,cl*.55+noise(3,456)*.22+noise(1.1,457)*.16-pit*1.6-sc*.5,np.clip(.42+.28*du+.10*pit-.14*bl+.04*noise(5,458),0,1),.55)
def barn():  # boards of old barns: silver grey and brown, deep grain, knots, nail stains, flakes of old paint. 1.3 m, grain along x
    g=noise(.9,460,(.5,46))*.6+noise(2.6,461,(.6,60))*.6+noise(9,462,(.6,26))*.5;b1=noise(13,463,(.9,16));c=mix(C(.150,.105,.075),C(.335,.280,.225),np.clip(.48+.46*b1,0,1));c=mix(c,C(.33,.19,.095),np.clip(noise(34,464,(.5,2.5))*.7-.35,0,.85));c=c*(1+.20*g)[...,None]
    cr=np.clip(noise(1.1,465,(.5,40))-1.35,0,1.3);c*=(1-.62*np.clip(cr,0,1))[...,None];R=np.random.default_rng(466);kn=np.zeros((N,N))
    for _ in range(26):
        x,y=R.random()*N,R.random()*N;dx=(np.arange(N)[None]-x+N/2)%N-N/2;dy=(np.arange(N)[:,None]-y+N/2)%N-N/2;q=np.sqrt((dx/R.uniform(9,17))**2+(dy/R.uniform(5,9))**2);kn=np.maximum(kn,np.exp(-q**2)*.9+np.exp(-((q-1.7)/.35)**2)*.45)
    c=mix(c,C(.075,.045,.030),np.clip(kn,0,1)*.8);st=strokes(467,18,(30,120),(5,12),(1.57,.05),(80,200),3.,1.5);c=mix(c,C(.085,.062,.055),st*.5);pa=np.clip(noise(26,468,(.7,2.2))*.7+noise(3,469,(.6,3))*.5-1.35,0,1);c=mix(c,C(.44,.42,.36),pa*.7);du=np.clip(.12+.10*noise(24,470)+.06*noise(3,471),0,.5);c=mix(c,C(.46,.385,.30),du*.7)
    save('barn',c.transpose(1,0,2),(g*.55-cr*2.2-kn*.8+pa*.6).T,np.clip(.74+.05*g+.1*du,0,1).T,.70)
def blok():  # stacked old hardwood blocks, one picture is 1.4 m: 19 uneven courses, every block another wood, dark joints with pale dust, saw marks, bolt holes, weather
    R=np.random.default_rng(300);hs=R.uniform(.75,1.3,19);hs=np.round(np.cumsum(hs)/hs.sum()*N).astype(int);c=np.zeros((N,N,3));h=np.zeros((N,N));jd=np.full((N,N),99.);y0=0;wob=noise(50,301)*1.2
    PAL=[(.185,.118,.095),(.155,.100,.085),(.215,.135,.080),(.235,.150,.095),(.130,.098,.092),(.240,.142,.080),(.085,.080,.085),(.25,.185,.130),(.19,.155,.135),(.115,.083,.072),(.17,.120,.100)];W=[3,3,3,2,2.,1.,1.3,1.5,2,2,3];W=np.array(W)/sum(W)
    for y1 in hs:
        e=[R.integers(0,90)]
        while e[-1]<N+e[0]-70:e.append(e[-1]+int(R.uniform(62,190)))
        e[-1]=N+e[0]
        for a,b_ in zip(e,e[1:]):
            xs=np.arange(a,b_)%N;p=C(*PAL[R.choice(len(PAL),p=W)])*R.uniform(.82,1.2);c[y0:y1,xs]=p;yy=np.arange(y0,y1)[:,None];xx=np.arange(a,b_)[None];h[y0:y1,xs]=R.normal(0,1.5)+(xx-(a+b_)/2)*R.normal(0,.012)+(yy-(y0+y1)/2)*R.normal(0,.03);jd[y0:y1,xs]=np.minimum(np.minimum(yy-y0,y1-1-yy)*np.ones((1,b_-a)),np.minimum(xx-a,b_-1-xx)*np.ones((y1-y0,1)))
        y0=y1
    jd=nd.gaussian_filter(jd,.6,mode='wrap')+noise(3,302)*.5;j=np.clip(1-jd/2.2,0,1);gr=noise(1.1,303,(.7,16))*.6+noise(3.2,304,(.7,14))*.7;saw=np.clip(np.sin(X*2*np.pi*150+noise(20,305)*1.5)*.5*np.clip(noise(34,306),0,1),-1,1);c*=(1+.13*gr+.05*saw+.10*noise(60,307))[...,None]
    pale=np.clip(noise(16,308,(.7,1.6))*.5+noise(3,309,(.6,3))*.45-.75,0,1);c=mix(c,C(.33,.285,.235),pale*.45);dust=np.clip(noise(26,310)*.6+noise(5,311)*.3-.2,0,1);c=mix(c,C(.030,.024,.021),j*(1-.75*dust)*.85);c=mix(c,C(.36,.31,.25),j*dust*.75)
    ho=np.zeros((N,N))
    for _ in range(16):x_,y_=R.random(2)*N;q=np.hypot((np.arange(N)-x_+N/2)%N-N/2,((np.arange(N)[:,None]-y_+N/2)%N-N/2));ho=np.maximum(ho,np.clip(1.2-q/R.uniform(4,8.5),0,1))
    ho=np.clip(ho*4,0,1);c=mix(c,C(.012,.010,.009),ho);ck=np.clip(noise(.9,312,(.5,26))-2.3,0,1);c*=(1-.5*ck)[...,None];save('blok',c,h*1.5+gr*.5-j*5-ho*5+noise(1.4,313)*.35-ck*1.5+saw*.5,np.clip(.80+.06*pale-.05*gr*.3,0,1),.55)
def ring():  # turned ring of cast metal, grey with rust and green, half a metre
    r=noise(3,320,(.5,8))*.5+noise(9,321,(.6,4))*.6;c=C(.27,.235,.215)*(1+.10*r+.10*noise(30,322))[...,None];ru=np.clip(noise(20,323)*.7+noise(5,324)*.4-.7,0,1);c=mix(c,C(.25,.115,.060),ru*.6);gn=np.clip(noise(24,325)*.7+noise(4,326)*.3-1.0,0,1);c=mix(c,C(.20,.30,.28),gn*.6);sc=strokes(327,60,(20,200),(1,1.5),(0,.2),(60,180),.5);c=mix(c,C(.42,.39,.36),sc*.35);save('ring',c,r*.5+noise(1.2,328)*.4-sc*.5,np.clip(.52+.15*ru+.05*noise(12,329),0,1),.5)
if __name__=='__main__':
    for n in sys.argv[1:]:globals()[n]()
