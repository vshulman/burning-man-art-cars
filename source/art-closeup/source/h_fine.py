from herolib import *
import json
random.seed(21);b=H();J=json.load(open('out/tex/signs2.json'));AT,HO=J['at'],J['holes'];SC=.0117;rr=random.uniform
SG='sign' if LOD else 'signq'
W=lambda X,Y,d=0:V(((X-1360)*SC,-d,.20+(676-Y)*SC*1.03))
CR='teal teal2 green blue navy orange rust brown tin tin2 cream crim yell white'.split()
bu=(AT['bare'][0]+AT['bare'][2]/2,AT['bare'][1]+AT['bare'][3]/2)
def pv(r,m,d=1.):return(r,m,d,1)
def sheet(k,X,Y,w,h=None,a=0,o=0,bend=None,corr=0,crump=0,rim=None,tx=0,tz=0,flip=False,sub=None,shape=None,out=.7):
    """one sheet of metal. w,h in picture units, a: turn in degrees, o: how far it stands out. corr: depth of the waves, crump: crumpled by so much"""
    u0,v0,uw,vh=AT[k];ar=(vh/uw) if not sub else (vh*(sub[3]-sub[1]))/(uw*(sub[2]-sub[0]))
    sub=sub or(0,0,1,1);w=w*SC;h=w*ar if h is None else h*SC
    if k in CR and rim is None:rim=0
    if rim is None:rim=.028
    C=W(X,Y,o);R=Matrix.Rotation(math.radians(tx),3,'X')@Matrix.Rotation(math.radians(tz),3,'Z')@Matrix.Rotation(-math.radians(a),3,'Y')
    bend=(.022 if k not in CR else .05) if bend is None else bend
    ws=[(rr(-1,1),rr(-1,1),rr(0,6.28),rr(.3,1)) for _ in range(4)];wv=corr and .076
    HH=[z for z in HO[k] if sub[0]<z[0]<sub[2] and sub[1]<z[1]<sub[3]];big=sorted(HH,key=lambda z:-z[2])[:5]
    cu=random.choice([(-1,-1),(1,-1),(1,1),(-1,1)]) if random.random()<.6 else None;ca=rr(.05,.16)*(1.6 if k in CR else .8)
    CF=[(rr(0,6.28),rr(2.5,6),rr(0,6)) for _ in range(5)]
    def loc(s,t):  # s,t 0..1 of the sheet, t downwards
        return((s-sub[0])/(sub[2]-sub[0]),(t-sub[1])/(sub[3]-sub[1]))
    def D(x,y):
        d=sum(bend*c*math.sin(p*2.2*x/max(w,.6)*3+q*2.2*y/max(h,.6)*3+f) for p,q,f,c in ws)*.5
        if corr:d+=corr*math.sin(2*pi*x/wv)*(1-.55*abs(math.sin(y*2.1+ws[0][2]))*(crump>0))
        if crump:d+=crump*sum(abs(((x*math.cos(t)+y*math.sin(t))*f+p)%2-1)-.5 for t,f,p in CF)/2.6
        for z in big:
            q=loc(z[0],z[1]);r=math.hypot(x-(q[0]-.5)*w,y-(.5-q[1])*h);R0=max(z[2]*w*2.2,.05);d-=min(.05,z[2]*w*.7)*math.exp(-(r/R0)**2)
        if cu:t=max(0,(cu[0]*x/w+cu[1]*y/h)-(1-ca*3.2));v=out*t*t*min(w,h)*2.2;d+=(min(v,.16) if k in CR else v) if ws[0][3]>.6 else -.4*v
        return d
    uvf=lambda s,t:(lambda a:tuple(min(.9999,max(.0001,z)) for z in a))((u0+uw*(sub[0]+(sub[2]-sub[0])*s),v0+vh*(sub[1]+(sub[3]-sub[1])*t)))
    P3=lambda x,y,z=0:C+R@V((x,-(D(x,y)+z),y))
    dx=(.13,.42,9)[LOD] if not crump else (.075,.3,9)[LOD];nx,ny=max(1,round(w/dx)),max(1,round(h/dx))
    if corr and LOD==0:nx=max(4,round(w/wv*6));ny=max(2,round(h/(.10 if crump else .3)))
    vs=[];uv=[];fs=[]
    for j in range(ny+1):
        for i in range(nx+1):s,t=i/nx,j/ny;vs.append(P3((s-.5)*w,(.5-t)*h));uv.append(uvf(s,t))
    for j in range(ny):
        for i in range(nx):q=j*(nx+1)+i;fs.append((q+nx+1,q+nx+2,q+1,q))
    al_=k not in CR;b.tint=(1,1,1) if not corr else (1,1,1);b.pv=pv(.49 if al_ else .66,.08 if al_ else .16,1.);b.raw=True
    if crump and LOD==0 and k in('tin','tin2','cream','white'):b.pv=pv(.36,.62)
    if LOD==0:
        e=.004;N=[]
        for j in range(ny+1):
            for i in range(nx+1):x,y=(i/nx-.5)*w,(.5-j/ny)*h;gx=(D(x+e,y)-D(x-e,y))/2/e;gy=(D(x,y+e)-D(x,y-e))/2/e;N.append(R@V((-gx,-1,-gy)).normalized())
        b.add(SG,vs,fs,uv,not crump or bool(corr),None if (crump and not corr) else N)
    else:b.add(SG,vs,fs,uv,True)
    if LOD:return
    # the folded edge of a real sign
    if rim:
        S=shape or 'r';q=.004
        if S=='r':r=min(.05,.08*h);O=[(sx*(w/2-r)+r*math.cos(a_),sy*(h/2-r)+r*math.sin(a_)) for sx,sy,a0 in((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,1.5*pi)) for a_ in(a0,a0+pi/4,a0+pi/2)]
        elif S=='c':O=[(w/2*math.cos(2*pi*i/36),h/2*math.sin(2*pi*i/36)) for i in range(36)]
        elif S=='t':O=[(0,.47*h),(-.485*w,-.40*h),(.485*w,-.40*h)]
        elif S=='d':O=[(0,-.47*h),(.485*w,.40*h),(-.485*w,.40*h)]
        else:c=.21;O=[(c*w,h/2),(-c*w,h/2),(-w/2,c*h),(-w/2,-c*h),(-c*w,-h/2),(c*w,-h/2),(w/2,-c*h),(w/2,c*h)]
        Q=[]
        for i,p in enumerate(O):
            p,e=V(p),V(O[(i+1)%len(O)]);n=max(1,round((e-p).length/.16))
            Q+=[p.lerp(e,j/n) for j in range(n)]
        n=len(Q);V_=[];U=[]
        for p in Q:V_+=[P3(p[0]*(1-q/w),p[1]*(1-q/h),.001),P3(p[0],p[1],-.004),P3(p[0],p[1],-rim),P3(p[0]*(1-.03/w),p[1]*(1-.03/h),-rim)];U+=[bu]*4
        b.tint=(.8,.8,.8);b.pv=pv(.45,.7);b.add(SG,V_,[(i*4+m,i*4+m+1,((i+1)%n)*4+m+1,((i+1)%n)*4+m) for i in range(n) for m in range(3)],U,False)
        # bolts that hold it, two or three on the middle line
        L=[(-.36,0),(.36,0)] if w>1.3*h else [(0,-.26),(0,.26)]
        for x,y in L:p=P3(x*w,y*h);n_=(R@V((0,-1,0)));b.tint=(.62,.62,.6);b.pv=(1,1,1,1);b.raw=False;b.bolt('bolt',p,n_,.013,.010);b.lathe('bolt',p,n_,[(0,.021),(.003,.021),(.003,.01)],8);b.raw=True
    # torn lips around the holes
    m=(R@V((0,-1,0)))
    for z in HH:
        r=z[2]*uw/ (uw*(sub[2]-sub[0]))*w
        if r<.0145:continue
        q=loc(z[0],z[1]);cx,cy=(q[0]-.5)*w,(.5-q[1])*h;f=[g/(sub[2]-sub[0])*w for g in z[3]];n=12 if r>.03 else 6;f=f if n==12 else f[::2];s=1 if (r<.05 and rr(0,1)<.45) else -1
        V_=[];U=[];F=[];lift=min(.05,r*rr(.35,.8));asp=(h/(vh*(sub[3]-sub[1])))/(w/(uw*(sub[2]-sub[0])))
        for i in range(n):
            t=2*pi*i/n;c_,s_=math.cos(t),math.sin(t)*asp;g=f[i];j=rr(.3,1.35)
            for m_,l in((1.32+rr(0,.25),.0008),(1.05,s*lift*.35),(.86 if j>.6 else 1.0,s*lift*j)):
                x,y=cx+c_*g*m_,cy-s_*g*m_;V_.append(P3(x,y,l));e=max(m_,1.12);U.append(uvf(q[0]+c_*g*e/w,q[1]+s_*g*e/h) if m_>1.3 else bu)
            F+=[(i*3+a_,i*3+a_+1,((i+1)%n)*3+a_+1,((i+1)%n)*3+a_) for a_ in range(2)]
        al2=al_ or k in('tin','white','cream');g=rr(.75,1.1);b.tint=(g,g*.98,g*.94) if al2 else (.52*g,.33*g,.22*g);b.pv=pv(.34 if al2 else .7,.75 if al2 else .25);b.add(SG,V_,F,U,True)
S_=sheet
def scrap(k,X,Y,w,h,a=0,o=.03,**q):  # a part of a big scrap sheet, cut at the right size
    s=max(.35,min(1,w*SC/1.75));t=max(.35,min(1,h*SC/1.3));u,v=rr(0,1-s),rr(0,1-t);u=0 if s>.8 else random.choice((0,1-s));v=0 if t>.8 else random.choice((0,1-t));sheet(k,X,Y,w,h,a,o,sub=(u,v,u+s,v+t),**q)
def corrs(k,X,Y,w,h,a=0,o=.03,**q):scrap(k,X,Y,w,h,a,o,corr=.018,**q)
def crum(k,X,Y,w,h,a=0,o=.05,c=.10,**q):scrap(k,X,Y,w,h,a,o,crump=c,**q)
def c_(k,X,Y,w,a=0,o=.3,**q):sheet(k,X,Y,w,None,a,o,shape='c',**q)
def t_(k,X,Y,w,a=0,o=.3,d=False,**q):sheet(k,X,Y,w,None,a,o,shape='d' if d else 't',**q)
def gate(k,X,Y,w,h,a=0,o=.12,mid=(.62,),col=(.50,.45,.38)):  # a yard gate: sheet in a welded frame
    scrap(k,X,Y,w,h,a,o,bend=.02);R=Matrix.Rotation(-math.radians(a),3,'Y');C=W(X,Y,o+.02);p=lambda x,y:C+R@V((x*w*SC/2,0,y*h*SC*.5*1.03))
    for q,e in[((-1,-1),(-1,1)),((1,-1),(1,1)),((-1,1),(1,1)),((-1,-1),(1,-1))]+[((-1,1-2*m),(1,1-2*m)) for m in mid]:b.raw=False;b.pv=(1,1,1,1);b.rbar('pipe',p(*q),p(*e),.05,.035,tint=col,up=(0,1,0),bev=.006)
def dish(X,Y,r,o,col,ax=(0,-1,.06),holes=True):
    b.raw=False;b.pv=(1,1,1,1);c=W(X,Y,o);r*=SC;b.tint=col;d=r*.24
    b.lathe('dish',c,ax,[(0,0),(d*.12,r*.35),(d*.42,r*.65),(d,r*.98),(d*1.05,r),(d*.98,r*1.012),(d*.38,r*.66),(d*.08,r*.36),(-.02,0)][::-1],36)
    b.raw=True
# ---- I
scrap('rust',100,322,94,140,2,.03);scrap('brown',95,300,60,60,-6,.08);scrap('orange',170,312,50,140,2,.13);sheet('fuel',122,333,42,None,6,.26)
crum('brown',118,445,150,112,4,.04);crum('rust',150,428,110,60,-10,.10,.08);scrap('brown',80,480,62,66,8,.13);crum('tin',180,492,56,66,14,.16,.07)
c_('noturn',156,443,48,8,.27);sheet('chevr',95,508,102,None,4,.30);crum('navy',88,595,100,130,2,.05,.08);crum('blue',70,625,60,60,10,.12,.06);gate('teal2',172,600,66,124,0,.12);t_('kids',68,562,66,12,.33)
b.raw=False;b.tint=(.42,.05,.05);b.pv=(1,1,1,1);p=W(62,652,.22);b.lathe('pipe',p,(0,0,1),[(0,0),(0,.07),(.02,.08),(.36,.08),(.42,.05),(.44,.03),(.50,.03),(.50,0)],20)
# ---- the apostrophe: the front of a white car, a dish, a road sign
dish(236,187,33,.42,(.50,.48,.44),(-.12,-1,.10));sheet('road',296,152,80,None,14,.22);crum('cream',240,334,86,62,-22,.10,.09);crum('white',222,300,52,90,-20,.06,.07)
def car():
    b.raw=False;b.pv=(1,1,1,1);A_,B_=W(236,318,.30),W(322,182,.34);x=(B_-A_).normalized();L=(B_-A_).length;n=V((0,-1,0));y=n.cross(x)*-1;y=y.normalized();wh=(.62,.61,.57);hw=.27
    P=lambda s,t,d=0:A_+x*(s*L)+y*t+n*d
    dent=lambda s,t:.05*math.sin(s*7+t*5)+.03*math.sin(s*17-t*11)-.13*math.exp(-((s-.62)/.1)**2-((t+.12)/.09)**2)
    b.tint=wh;b.surf('carp',lambda s,t:P(s,t*hw*(1+.12*math.sin(s*5)),.10*(1-abs(t)**2.6)+dent(s,t*hw)),lin(-.10,1.10,34),lin(-1,1,14),two=.006,flip=True)
    for s in(.03,.93):  # empty headlamp sockets
        c=P(s,.03,.12);b.tint=wh;b.lathe('carp',c,n,[(-.02,.185),(.05,.165),(.07,.15),(.06,.135),(-.02,.12)],28);b.tint=(.03,.03,.032);b.lathe('frame',c,n,[(.055,.137),(-.02,.12),(-.07,.06),(-.07,0)],24);b.tint=(.35,.34,.32);b.lathe('frame',c,n,[(-.02,.05),(.0,.045),(.0,.02),(-.03,.018)],12)
    for i in range(5):  # grille
        t=-.17+i*.075;b.rbar('carp',P(.22,t,.15+.01*(i%2)),P(.74,t+.015*math.sin(i*3),.155),.018,.05,tint=wh,up=n,bev=.006);b.rbar('frame',P(.22,t+.037,.108),P(.74,t+.037,.108),.045,.03,tint=(.02,.02,.022),up=n)
    b.tint=(.5,.49,.46)
    b.tube('carp',[P(-.12,-.24,.12),P(.1,-.30,.17),P(.45,-.32,.18),P(.8,-.29,.16),P(1.08,-.2,.10)],.045,12)
car()
# ---- M
corrs('blue',352,290,112,98,-3,.03);corrs('navy',330,372,72,96,2,.09);scrap('teal',345,466,106,132,0,.03);scrap('green',340,600,116,132,0,.05);corrs('blue',392,610,26,120,-2,.10);scrap('teal2',300,640,40,60,3,.11)
t_('yield2',347,460,62,10,.26,True,bend=.05);c_('noent',372,541,42,0,.27);crum('orange',389,560,34,64,10,.18,.04);sheet('main',323,580,56,None,53,.28);sheet('uturn',371,385,80,None,9,.36)
corrs('navy',462,372,250,58,-52,.05);corrs('blue',430,338,170,36,-50,.11)
sheet('kherson',474,455,268,None,-58,.24,bend=.03);sheet('perem',474,382,134,None,-57,.33);c_('adown',441,464,48,55,.36);sheet('fork',513,556,56,None,6,.40)
corrs('navy',612,302,62,124,-26,.04);sheet('lanel',580,430,148,None,38,.20);sheet('blago',566,522,212,None,63,.31);t_('plain',573,382,54,4,.30)
scrap('tin',690,400,92,120,1,.02);corrs('blue',710,280,60,62,0,.05);sheet('kharkx',690,318,120,None,-5,.20);sheet('khark',677,382,120,None,4,.26);t_('sidel',700,285,66,175,.33,rim=.02);scrap('green',692,484,92,132,0,.05);scrap('teal',700,470,70,90,2,.09)
corrs('tin',628,480,44,128,-3,.16,crump=.10);sheet('hoop',715,420,68,None,0,.30);c_('noent2',673,541,58,-14,.34);gate('teal',672,604,104,120,0,.12);sheet('bus',676,622,50,None,8,.26);t_('plain',710,630,68,-3,.34);t_('curve',740,488,64,-12,.34,bend=.05)
b.raw=False;b.tint=(.55,.10,.05);q=W(727,432,.34);B=[(q+V((.225*math.cos(t),-.27-.225*math.sin(t),0))) for t in lin(0,2*pi,30)[:-1]];b.tube('pipe',B,.011,10,True);b.rbox('pipe',q+V((0,-.03,0)),(.13,.05,.09),None,(.5,.09,.05),.008)
# ---- F
crum('tin',966,310,72,98,2,.05,.05);crum('blue',1050,302,96,82,-6,.06,.09);scrap('crim',1135,298,98,74,-3,.04);corrs('tin',985,452,106,168,0,.03);t_('slip',961,322,58,4,.28);sheet('km5',1143,264,56,None,0,.27);c_('noent2',1165,330,58,8,.30)
scrap('crim',1028,336,40,58,5,.13);sheet('chevl',1118,364,182,None,-4,.24);scrap('brown',954,396,56,56,5,.12);scrap('yell',1045,405,96,72,-3,.10);crum('orange',1130,436,140,30,6,.12,.04);c_('noped',951,449,58,0,.28)
sheet('kostrx',1112,465,164,None,4,.22);sheet('kostr',1120,496,162,None,3,.29);sheet('walk',1000,507,46,None,0,.27);sheet('walk2',1057,558,62,None,-12,.30)
scrap('tin2',1004,628,136,118,0,.03);crum('blue',970,585,82,92,0,.07,.08);crum('brown',1072,610,32,116,3,.05,.06);scrap('green',1028,633,80,88,-7,.15);t_('ytri',977,625,66,0,.30,True)
# ---- I
crum('blue',1300,318,126,100,-6,.07,.07);scrap('teal2',1270,374,74,54,8,.12);scrap('brown',1318,405,92,84,0,.04);c_('adown',1288,278,56,6,.31);t_('yield',1282,430,66,14,.30,True);c_('five',1252,473,46,8,.27);sheet('main',1345,440,46,None,47,.30);sheet('chevr',1307,475,72,None,2,.26)
scrap('navy',1330,520,70,110,0,.03);scrap('teal',1315,600,96,158,0,.05);sheet('chern',1280,592,176,None,104,.24);sheet('walk',1335,522,64,None,20,.31);scrap('crim',1345,640,62,70,-3,.13);scrap('blue',1360,566,50,58,-12,.22);scrap('green',1240,480,50,130,0,.02)
# ---- N
sheet('lanes',1527,312,150,None,14,.24);scrap('blue',1515,372,122,60,3,.09);scrap('green',1535,470,84,136,0,.05);sheet('posad',1470,492,236,None,96,.26);sheet('walk',1522,418,64,None,42,.33);t_('work',1558,512,66,3,.30)
crum('brown',1542,582,92,92,0,.05,.06);crum('tin2',1560,585,60,86,5,.12,.07);gate('green',1522,654,140,68,0,.12,mid=());sheet('stop',1512,642,62,None,8,.30,shape='o')
scrap('brown',1622,392,190,40,-62,.03);scrap('brown',1700,560,150,34,-62,.05);sheet('dir1',1647,515,316,None,-61,.16,bend=.03);sheet('brus',1682,500,192,None,-61,.27);sheet('walk',1643,506,52,None,9,.34);sheet('walk2',1665,557,56,None,-2,.36);sheet('walk',1674,612,52,None,24,.38)
scrap('tin2',1788,352,146,152,2,.03);corrs('brown',1740,356,46,152,0,.08);corrs('tin',1770,362,40,124,10,.13);sheet('bus',1822,297,48,None,-94,.28);t_('moto',1833,360,64,98,.30);scrap('tin2',1830,300,120,60,4,.05)
sheet('dir2',1793,565,250,None,-91,.18,bend=.03);c_('noped',1760,443,58,4,.31);scrap('white',1793,485,50,32,-4,.25);t_('kids',1815,517,64,-16,.33);scrap('brown',1840,633,62,58,28,.29)
# ---- E
scrap('green',1962,325,72,98,0,.03);scrap('teal',2000,345,80,54,-6,.08);corrs('tin',2060,302,110,36,-2,.14);corrs('tin2',2145,303,84,36,2,.10);scrap('rust',2140,342,100,46,0,.03);sheet('snow',1955,335,58,None,-13,.27);sheet('squa',2033,373,64,None,9,.28);crum('white',1992,396,86,46,-20,.16,.05)
sheet('bus',1976,435,50,None,9,.30);scrap('navy',2130,376,104,50,-4,.06);c_('noped',2117,370,64,0,.24,rim=.02);scrap('brown',2117,370,54,54,0,.27)
corrs('tin',1990,482,126,124,0,.04);crum('cream',2048,452,62,136,0,.08,.08);scrap('white',1953,525,48,56,-5,.18);t_('yield',2010,548,62,2,.31,True);sheet('bila',2118,503,126,None,2,.18);sheet('snow',2092,485,52,None,0,.27);scrap('orange',2142,477,42,18,0,.24)
crum('tin',2010,590,124,92,0,.06,.09);scrap('brown',2052,586,58,54,14,.20);scrap('brown',1960,645,94,90,0,.08);crum('tin2',2045,650,100,80,0,.04,.07);scrap('green',2140,650,78,82,0,.08);c_('noent',2020,652,58,0,.33);sheet('cheve',2108,618,190,None,13,.27);t_('moto',1957,665,54,-8,.30)
b.raw=False;b.tint=(.16,.13,.11);hub=W(2110,592,.30)
for i in range(9):
    e=lambda q:W(2110+34*math.cos(q),590-46*max(0,math.sin(q)),.30);t0,t1=pi*i/8,pi*(i+1)/8;b.tube('pipe',[hub,e(t0)],.007,6)
    if i<8:b.tube('pipe',[e(t0),e(t1)],.007,6)
# ---- ;
def solar(X,Y,w,h,a,dx,dy,dr):
    b.raw=False;b.pv=(1,1,1,1);c=W(X,Y,.10);R=Matrix.Rotation(-math.radians(a),3,'Y');w*=SC;h*=SC;b.rbox('cell',c,(w,.03,h),R,(.012,.018,.045),.004)
    for s in(-1,1):b.rbox('alu',c+R@V((s*w/2,0,0)),(.03,.05,h+.03),R,(.5,.5,.5),.004);b.rbox('alu',c+R@V((0,0,s*h/2)),(w+.03,.05,.03),R,(.5,.5,.5),.004)
    if not LOD:
        for i in range(1,10):b.rbox('alu',c+R@V(((i/10-.5)*w,-.0165,0)),(.007,.002,h),R,(.42,.44,.48),0)
        for i in range(1,6):b.rbox('alu',c+R@V((0,-.0165,(i/6-.5)*h)),(w,.002,.007),R,(.42,.44,.48),0)
    dish(dx,dy,dr,.42,(.56,.50,.42),(.10,-1,.12));q=W(dx,dy,.42);b.raw=False;b.tint=(.10,.10,.10);b.tube('pipe',[q+V((0,.05,0)),q+V((0,.34,-.05))],.02,8)
solar(2340,340,122,86,-16,2330,365,32);solar(2350,515,130,90,-20,2332,537,34)
# ---- )
scrap('tin2',2500,215,120,190,-6,.02);scrap('crim',2412,140,110,112,33,.06);scrap('crim',2362,172,92,82,32,.10);scrap('crim',2388,232,84,90,30,.04);crum('tin',2482,200,112,150,-4,.10,.13);crum('cream',2525,262,112,90,-4,.09,.10);corrs('tin2',2562,190,46,88,10,.12);scrap('rust',2470,180,46,34,8,.24)
c_('adown',2500,125,58,134,.32);sheet('walk2',2348,197,60,None,27,.30);t_('yield',2410,243,60,8,.30,True);sheet('walk',2565,256,58,None,11,.33);scrap('tin2',2425,295,60,60,8,.15)
scrap('brown',2520,372,220,150,-3,.02);crum('rust',2440,345,82,70,0,.10,.08);crum('tin',2495,335,72,46,6,.16,.08);crum('navy',2465,392,120,100,0,.10,.10);crum('brown',2562,365,94,86,-8,.18,.12);crum('orange',2622,374,48,68,4,.14,.07);sheet('kostr',2480,346,70,None,-8,.27)
scrap('navy',2520,520,230,200,0,.02);crum('teal',2452,440,120,96,4,.10,.10);crum('cream',2566,448,120,108,-4,.12,.12);c_('adown',2630,437,58,110,.33);crum('tin',2638,520,84,118,-5,.12,.14);sheet('walk',2499,480,54,None,40,.32);sheet('walk2',2446,530,56,None,0,.31);t_('moto',2560,518,58,10,.32)
corrs('navy',2462,626,160,146,0,.05);scrap('blue',2560,600,120,170,2,.03);sheet('fork2',2535,572,72,None,-9,.31);t_('plain',2467,587,60,-14,.33);sheet('walk',2592,610,54,None,-22,.33);sheet('walk2',2540,640,58,None,10,.35);sheet('walk',2486,658,60,None,-12,.31);crum('brown',2612,612,56,120,-4,.09,.09);scrap('rust',2600,656,60,46,12,.27);crum('navy',2412,672,66,44,0,.14,.05)
# ---- steel frames behind every stroke, standing on long beams
st=(.075,.072,.07);b.raw=False;b.pv=(1,1,1,1);BR=lambda p,q,w,h=None,up=(0,0,1):b.rbar('steelf',p,q,w,h or w,tint=st,up=up,bev=.006)
def fr(X0,X1,Y0,D=1.55,flo=True):
    xa,xb=W(X0,0).x,W(X1,0).x;zt=W(0,Y0).z;n=max(3,round(zt/1.22));zs=lin(.27,zt,n)
    for x in(xa,xb):
        BR(V((x,.10,.2)),V((x,.10,zt)),.07);BR(V((x,D,.2)),V((x,D,zt*.985)),.07)
        for i,z in enumerate(zs):
            BR(V((x,.10,z)),V((x,D,z)),.055)
            if i<n:
                z2=zs[i+1];p,q=((x,.12,z),(x,D-.02,z2)) if i%2 else((x,D-.02,z),(x,.12,z2));BR(V(p),V(q),.045)
                if not LOD:
                    for e,s in((p,1),(q,-1)):b.rbox('steelf',V(e)+V((.0,(.06 if e[1]<.5 else -.06),s*.06)),(.012,.18,.18),None,st,.003)
    for i,z in enumerate(zs):
        BR(V((xa,.10,z)),V((xb,.10,z)),.055);BR(V((xa,D,z)),V((xb,D,z)),.055)
        if i<n and i%2==0:BR(V((xa,D,z)),V((xb,D,zs[i+1])),.04)
    # floor beams: H section, holes in the web, bolted plates
    if flo:
        for x in(xa,xb):
            y0,y1=-1.55,4.1
            for z in(.012,.188):b.rbar('steelf',V((x,y0,z)),V((x,y1,z)),.18,.014,tint=st,bev=.003)
            b.rbar('steelf',V((x,y0,.10)),V((x,y1,.10)),.012,.17,tint=st,bev=.002)
            if not LOD:
                for y in(-1.35,-.75,2.2,3.0,3.9):b.rbox('steelf',V((x,y,.10)),(.16,.012,.16),None,st,.002)
                for y in(.10,D):
                    b.rbox('steelf',V((x,y,.202)),(.17,.22,.014),None,st,.003)
                    for u in(-.06,.06):
                        for v in(-.085,.085):b.tint=(.3,.29,.27);b.bolt('bolt',V((x+u,y+v,.209)),(0,0,1),.014,.013)
        for y in(-.45,2.6):b.rbar('steelf',V((xa,y,.10)),V((xb,y,.10)),.10,.10,tint=st,bev=.004)
for a in((70,182,262),(308,392,262),(642,720,258),(950,1062,275),(1238,1340,285),(1484,1568,275),(1738,1832,282),(1945,2045,292),(2430,2570,150)):fr(*a)
Bk=lambda p,q,w=.07:BR(W(*p,-.10),W(*q,-.10),w,w,(0,1,0))
for p,q in(((310,285),(560,612)),((392,290),(600,600)),((642,300),(520,560)),((720,300),(560,610)),((1568,300),(1738,620)),((1484,300),(1700,650)),((1062,365),(1200,365)),((1062,470),(1195,470)),((2045,305),(2190,305)),((2045,500),(2170,500)),((2045,625),(2190,600)),((2430,345),(2290,345)),((2430,520),(2300,520)),((182,330),(300,170)),((308,290),(250,170)),((2430,240),(2370,200)),((2570,300),(2630,420)),((2570,560),(2640,480))):Bk(p,q)
# ---- the sign with the story, in front on the left (its small text cannot be read in the photos, so only grey lines)
p=V((-17.2,-2.6,0));b.rbar('steelf',p,p+V((0,0,1.05)),.10,.10,tint=(.03,.03,.03));R=Matrix.Rotation(math.radians(-52),3,'X');q=p+V((0,-.04,1.08));b.rbox('steelf',q,(.86,.025,.60),R,(.03,.03,.03),.004);b.rbox('plaq',q+R@V((0,-.016,0)),(.82,.008,.56),R,(.80,.80,.78),.002)
if not LOD:
    b.rbox('steelf',q+R@V((-.24,-.021,.21)),(.24,.002,.035),R,(.05,.05,.05),0)
    for i in range(12):b.rbox('steelf',q+R@V((-.02*(i%3==2)-(.10 if i%4==3 else 0),-.021,.13-i*.03)),(.70-(.2 if i%4==3 else 0),.002,.009),R,(.16,.16,.16),0)
hdone(b,'im-fine')
