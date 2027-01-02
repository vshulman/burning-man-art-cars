# Robot Heart's other painted parts, drawn by hand after the photos: graf_c (speaker faces, petals, panels) and graf_rear (left half the back, right half the front)
import re
src=open('up/rh_tex.py').read(); HELP=src[:src.index('N1=fbm')]
def canvas(W_,H_,pxm): # fresh canvas with its own scale
    g=globals(); exec(HELP.replace('W,H=2048,736',f'W,H={W_},{H_}').replace('PX=w/9.18',f'PX={pxm}*S'),g); g.update(N1=fbm(9,5,1),N2=fbm(40,5,2),N3=fbm(6,6,3),N4=fbm(75,5,19),NF=fbm(260,3,5),STR=fbm(150,3,6,.03),S2=fbm(300,2,16,.012))
K=(26,24,28); WH=(226,226,218)
def save(n,sharp=.35):
    o=cv2.resize(np.clip(im,0,255),(W,H),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(o,(0,0),1.); o=np.clip(o+sharp*(o-b),0,255); cv2.imwrite(f'tex/{n}.jpg',o[...,::-1].astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
canvas(1024,1024,240); Y,X=np.mgrid[0:h,0:w].astype(np.float32)/S
def win(x0,y0,x1,y1): return (X>=x0-6)&(X<x1+6)&(Y>=y0-6)&(Y<y1+6)
def put(m,c,a=1.): over((m*a).astype(np.float32),c)
def L(P): return np.array(P,float)*S
# ---- 15 inch drivers: ribbed dark cone, grey dust in the grooves and towards the bottom, dented caps, scuffed metal ring
def driver(cx,cy,R,cap,dust,seed,small=False):
    global im
    x,y=(X-cx)/R,(Y-cy)/R; r=np.hypot(x,y); th=np.arctan2(y,x); on=(r<1.04)*1.; pm=cv2.remap(N4,((th/(2*math.pi)+.5)*w*.9).astype(np.float32),(r*h*.10).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); n=.55*pm+.25*N2+.2*NF
    base=np.full(r.shape,44.,np.float32); base+=16*ss(.35,.80,r)*(.5+.5*np.sin(r*(150 if not small else 70)))*.5     # fine ribs pressed into the paper
    base+=dust*(42*ss(.30,.74,n+.16*y)+22*np.maximum(0,np.sin(th*1.5+seed))*ss(.3,.7,r)+38*ss(.75,.60,r)*ss(.34,.44,r)*n)
    c=np.stack([base*1.0,base*.99,base*.97],-1)
    def rg(a,b,e=.006): return ss(a-e,a+e,r)*(1-ss(b-e,b+e,r))
    def mix(m,v): nonlocal c; c=c*(1-m[...,None])+np.array(v,np.float32)*m[...,None]
    su=rg(.79,.905); mix(su,(30,30,32)); mix(su*(.5+.5*np.cos((r-.848)/.0575*2*math.pi))*.55,(104,102,98)); mix(rg(.785,.797)*.8,(12,12,13))                 # two-roll edge
    me=rg(.905,1.0); mix(me,(104,104,102)); mix(me*ss(.45,.62,n)*.8,(150,142,130)); mix(rg(.905,.918),(20,20,21)); mix(rg(.985,1.03),(164,158,148)); mix(me*ss(.62,.7,N4),(110,74,54))
    for i in range(8):
        a=i*math.pi/4+.39; d=np.hypot(x-.955*math.cos(a),y-.955*math.sin(a)); mix(1-ss(.022,.030,d),(40,40,42)); mix(1-ss(.010,.016,d),(150,148,142))
    cp=1-ss(.325,.335,r); li=np.clip(.55-.55*y/.33-.35*x/.33,0,1); v=(26+70*li**2)*(1-cap)+cap*(96+70*li); cc=np.stack([v,v*.985,v*.955],-1); cc*= (1+.5*(n-.5))[...,None]; c=c*(1-cp[...,None])+cc*cp[...,None]; mix(rg(.325,.347),(14,14,15))
    if cap>.4: d=np.hypot(x-.07,y+.05); mix((1-ss(.10,.15,d))*.55,(60,58,56)); mix(rg(.20,.215,.008)*.0,(0,0,0))
    im+=(c-im)*on[...,None]
im[:]=(40,40,41); driver(440,128,126,.0,1.0,0); driver(700,128,126,.85,1.5,2); driver(928,96,94,.55,1.1,1,True)
# ---- petals of sheet steel gone to an even brown rust, brushed along the petal; the second with a cut pattern of curls
for k,(x0,y0) in enumerate(((312,264),(660,264))):
    m=win(x0,y0,x0+340,y0+250)*1.; u,v=(X-x0)/340,(Y-y0)/250-.5; n=.5*N2+.3*N1+.2*NF
    t=np.clip(.5+1.5*(n-.5)+.25*(u-.5),0,1)[...,None]; c=np.array((156,112,80))*(1-t)+np.array((202,158,122))*t; c=c*(1+.10*(STR[...,None]-.5)); c+=(np.array((206,178,148))-c)*(.42*ss(.45,.75,N2*.6+NF*.4)*ss(.9,.2,u))[...,None]; c*=(1-.35*np.exp(-np.abs(np.abs(v)-.49)/.02)-.30*np.exp(-u/.05))[...,None]; c+=(np.array((124,80,54))-c)*(.45*ss(.66,.74,N4*.7+NF*.3))[...,None]
    im+=(c-im)*m[...,None]
    if k:
        rs=np.random.default_rng(3); G=(232,186,120)
        def curl(x,y,r,a,d): t=np.linspace(0,1,16); rr=r*(1-.86*t); line(L(np.stack([x0+x+rr*np.cos(a+d*t*7.5),y0+y+rr*np.sin(a+d*t*7.5)],1)),.0075,G,.85,taper=False,bl=.6)
        for i,(x,y) in enumerate(((306,70),(318,110),(300,146),(262,170),(286,196),(226,196),(250,218),(186,212),(150,224),(120,214),(278,48),(210,226),(322,160))): curl(x,y,20-.35*i,rs.uniform(0,6),1 if i%2 else -1)
        for i in range(9): line(L([(x0+150+i*9,y0+150-i*2),(x0+156+i*9,y0+168-i*2),(x0+166+i*9,y0+176-i)]),.006,G,.8,bl=.6)
        for i in range(16): x,y=x0+90+i*4.5,y0+190-i*3; over(mask(L(el((x,y),(1.3,1.3),n=8)),.6)*.8,G)
        line(L([(x0+150,y0+206),(x0+170,y0+176),(x0+200,y0+190),(x0+215,y0+160),(x0+250,y0+150),(x0+270,y0+118),(x0+290,y0+110)]),.008,G,.85,bl=.6)
# ---- the speaker side behind the boxes, 1.25 by 2.9 m (x 0..300, top 3.35 m, y 0..696)
def patch(x0,y0,x1,y1,c,f=14.,th=.5,a=1.,e=.02,seed=None):
    d=np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y)); over((win(x0-20,y0-20,min(x1,300)+0,y1+20)*ss(th-e,th+e,(N2 if seed is None else seed)*.45+N4*.3+NF*.15+STR*.1+np.clip(d/f,-1,1)*.42)*a).astype(np.float32),c)
R0=win(0,0,300,696)*1.; put(R0,(206,202,190)); put(R0*ss(.45,.7,N1),(178,180,178),.8)
patch(-20,-20,320,150,(150,154,156),20); patch(150,-30,330,140,(166,34,40),26,.55); patch(190,120,320,190,(166,34,40),20,.62); put(win(0,176,300,182)*1.,(70,48,40))
def brush(s,x,y,k,c,wd,r=0,sl=0): # brush letters
    G={'R':[[(0,1),(.05,0)],[(-.1,.05),(.5,.0),(.55,.35),(.1,.5),(.7,1.05)]],'O':[[(.35,0),(.02,.4),(.2,.98),(.6,.75),(.62,.25),(.3,.0)]],'B':[[(.0,0),(.02,1)],[(0,.02),(.5,.15),(.1,.48),(.62,.72),(.0,1)]],'T':[[(-.1,.08),(.75,-.02)],[(.33,.05),(.30,1)]],'H':[[(0,0),(.02,1)],[(.58,-.05),(.6,1.05)],[(0,.5),(.6,.46)]],'E':[[(.55,.02),(0,.05),(.02,.98),(.6,.95)],[(.0,.5),(.45,.47)]],'A':[[(0,1),(.32,-.05),(.66,1.02)],[(.12,.62),(.56,.6)]],'Y':[[(0,0),(.3,.48)],[(.62,-.02),(.3,.48),(.24,1)]],'S':[[(.55,.08),(.15,.08),(.08,.4),(.5,.58),(.48,.92),(0,.95)]],'M':[[(0,1),(.05,0),(.35,.6),(.66,0),(.7,1)]]}
    for ch in s:
        for q in G.get(ch,[]): line(L([(x+a*k+(1-b)*k*sl,y+b*k+a*k*r) for a,b in q]),wd,c,.95,ten=.8)
        x+=k*.86; y+=k*.86*r
# board with YES YES, cash machine notice, red and white tags, stickers
put(win(12,196,130,330)*1.,(62,46,42)); put(win(12,196,130,330)*ss(.5,.7,STR),(86,62,50),.7); brush('YES',28,214,34,(206,204,196),.012,-.05,.1); brush('YES',34,268,34,(206,204,196),.012,-.03,.1)
patch(140,190,300,330,(196,196,186),12); brush('ATM',176,206,40,(176,52,60),.022,.02)
patch(4,350,160,700,(178,36,38),16,.5); patch(150,350,310,560,(210,204,190),14,.5); patch(150,540,310,700,(196,178,160),14)
for P,wd in(([(20,380),(60,372),(70,420),(30,440),(84,470)],.05),([(96,372),(92,430),(130,470)],.045),([(20,520),(64,500),(100,540),(60,580),(24,566)],.05),([(112,500),(140,560),(108,610)],.045),([(20,640),(80,610),(140,650)],.04)): line(L(P),wd,(214,206,196),.95)
for P in([(18,470),(70,500),(140,480)],[(40,600),(110,590),(150,640)]): line(L(P),.03,(104,20,28),.9)
rs=np.random.default_rng(9)
def sticker(x,y,a,b,c,d,rot=0): P=np.array([(-a,-b),(a,-b),(a,b),(-a,b)],float); q=math.radians(rot); P=P@np.array([[math.cos(q),math.sin(q)],[-math.sin(q),math.cos(q)]])+(x,y); over(mask(L(P),.8),c); over(mask(L((P-(x,y))*.72+(x,y)),.8),d); [line(L([(x-a*.5,y+b*t),(x+a*.5*rs.uniform(.3,1),y+b*t)]),.006,c,.9,sm=False,bl=.6) for t in(-.35,0,.35)]
for q in((70,40,20,15,(210,206,196),(54,52,54),-20),(112,62,26,16,(70,66,64),(196,60,60),14),(206,300,12,16,(224,222,212),(34,32,34),4),(250,262,18,12,(60,90,120),(214,206,190),-8),(230,410,14,14,(224,220,206),(190,60,54),12),(262,470,20,12,(40,38,40),(206,196,90),3),(200,620,16,11,(222,216,200),(50,80,90),-12)): sticker(*q)
def worn(R,k=1.,c=(198,186,168),ru=(120,84,66)): q=N4*.60+NF*.22+.035+.02*k; put(R*ss(.665,.69,q),c,.9); put(R*ss(.70,.72,q),ru,.95); put(R*ss(.55,.85,STR*.55+S2*.5)*N1,(112,76,56),.55*k); put(R*(.10+.24*ss(.4,.7,N3*.5+NF*.5)),(206,190,168))
worn(R0,1.2)
for y in(0,182,344,560): line(L([(0,y+3),(300,y+3)]),.007,(50,38,36),.8,sm=False,taper=False); line(L([(0,y+6),(300,y+6)]),.005,(232,222,208),.5,sm=False,taper=False)
for x in(140,): line(L([(x,182),(x,696)]),.007,(50,38,36),.8,sm=False,taper=False)
# ---- ROBOT HEART in black brush letters beside the screen (0..300, 712..972)
R1=win(0,712,300,972)*1.; put(R1,(208,196,178)); patch(-20,700,90,990,(208,140,122),26,.5); patch(200,820,320,990,(188,176,160),24); brush('ROBOT',14,738,62,(28,24,26),.040,-.02,.06); brush('HEART',24,858,60,(28,24,26),.038,.02,.05)
for x,y,l in((40,800,38),(96,802,24),(150,800,44),(222,792,30),(60,918,30),(180,922,36)): line(L([(x,y),(x+.5,y+l*.6),(x,y+l)]),.008,(28,24,26),.9,taper=False)
worn(R1,1.3)
# ---- over the wheel arch: a burning sky with dripping black towers (312..712, 524..694)
R2=win(312,524,712,694)*1.; f=np.clip((Y-524)/170,0,1); n=.5*N1+.5*N2
t=np.clip(f*1.25-.25+.5*(n-.5),0,1)[...,None]; c=np.array((96,26,26))*(1-t)+np.array((196,92,48))*t; c+=(np.array((226,156,90))-c)*(ss(.5,.75,n)*t[...,0]*.7)[...,None]; im+=(c-im)*R2[...,None]
rs=np.random.default_rng(12); x=308
while x<716:
    k=rs.uniform(7,22); top=rs.uniform(540,620); g=rs.uniform(2,8); P=[(x,700),(x,top+6),(x+k*.3,top),(x+k*.5,top-rs.uniform(0,16)),(x+k*.7,top),(x+k,top+5),(x+k,700)]; over(mask(L(P),1.6)*R2*.93,(44,20,24)); x+=k+g
for i in range(30): x=rs.uniform(312,712); l=rs.uniform(12,70); line(L([(x,520),(x+1,524+l*.5),(x,524+l)]),.010,(40,18,22),.9,taper=False); over(mask(L(el((x,524+l),(2.4,4),n=8)),.8)*.9,(40,18,22))
worn(R2,.9)
# ---- slanted lids of the speaker boxes (312..712, 704..824): black paint worn grey, dust lying on it
R3=win(312,704,712,824)*1.; t=ss(.30,.78,.40*N2+.2*N4+.15*NF+.25*STR)[...,None]; c=np.array((92,94,96))*(1-t)+np.array((160,157,149))*t; im+=(c-im)*R3[...,None]; put(R3*ss(.66,.72,N4),(64,64,66),.7)
for i in range(70): x,y=rs.uniform(312,700),rs.uniform(706,820); a=rs.normal(0,.5); l=rs.uniform(6,50); line(L([(x,y),(min(712,x+l*math.cos(a)),y+l*math.sin(a))]),.004,(196,192,184) if i%3 else (48,48,50),.6,sm=False,bl=.6)
# ---- dashboard (312..612, 834..954): four gauges, switches, tape
R4=win(312,834,612,954)*1.; put(R4,(64,66,64)); put(R4*ss(.45,.7,N2),(108,104,96),.8)
for i,(x,r) in enumerate(((352,26),(414,30),(476,26),(528,17))):
    over(mask(L(el((x,876),(r+4,r+4))),.8),(150,146,136)); over(mask(L(el((x,876),(r,r))),.8),(22,22,23))
    for j in range(11): a=math.radians(140+j*26); line(L([(x+(r-6)*math.cos(a),876+(r-6)*math.sin(a)),(x+(r-2)*math.cos(a),876+(r-2)*math.sin(a))]),.005,(226,224,214),.95,sm=False,taper=False,bl=.5)
    a=math.radians(200+i*47); line(L([(x,876),(x+(r-7)*math.cos(a),876+(r-7)*math.sin(a))]),.007,(224,92,48),1,sm=False,taper=False,bl=.5)
for i in range(9): x=330+i*26; over(mask(L([(x,920),(x+14,920),(x+14,940),(x,940)]),.8),(28,28,30) if i%3 else (160,48,40)); line(L([(x+3,926),(x+11,926)]),.008,(206,202,190),.8,sm=False,taper=False)
over(mask(L([(560,850),(604,846),(606,862),(562,866)]),.8),(214,204,176)); brush('HEART',565,851,8,(40,40,60),.006)
put(R4*(.14+.2*NF),(200,184,162))
# ---- horns: cream fibreglass, dust lying in the lower half (724..1014, 524..814). Cabinet fronts below
R5=win(724,524,1014,814)*1.; u,v=(X-869)/145,(Y-669)/145; t=ss(.35,.7,.5*N1+.3*N2+.2*NF)[...,None]; c=np.array((196,190,176))*(1-t)+np.array((222,216,202))*t; im+=(c-im)*R5[...,None]; put(R5*ss(.1,.95,v)*(.3+.7*N2),(206,188,160),.5); put(R5*ss(.60,.72,N4*.7+NF*.3)*.6,(160,148,130)); put(R5*(1-ss(.10,.62,np.hypot(u,v))),(120,114,104),.45)
for i in range(40): x,y=rs.uniform(724,1000),rs.uniform(526,812); l=rs.uniform(4,22); a=rs.uniform(0,3.1); line(L([(x,y),(x+l*math.cos(a),y+l*math.sin(a))]),.004,(150,140,124),.6,sm=False,bl=.6)
save('rhart_c')
# ============ back and front, 2.4 m wide each, 3.0 m high, 213 px to the metre
canvas(1024,640,213); Y,X=np.mgrid[0:h,0:w].astype(np.float32)/S; z_=3.44-Y/213
put(1.*(X>=0),(214,206,184))
def area(x0,z1,x1,z0,c,f=.10,th=.5,a=1.,e=.02,q=None):
    d=np.minimum(np.minimum(X-x0,x1-X),np.minimum(z_-z0,z1-z_)*213)/213; over((ss(th-e,th+e,(N2 if q is None else q)*.5+N4*.26+NF*.14+STR*.1+np.clip(d/f,-1,1)*.42)*a*((X<512)==(x0<500))).astype(np.float32),c)
# back: cream over pink over red, a blue sprayed heart and a small drawn one
put((X<512)*ss(.60,.66,.6*N1+.4*N2+.10*ss(1.9,.9,z_)),(206,150,160),.95); put((X<512)*ss(.63,.67,.5*N3+.5*N2+.05*ss(2,.9,z_)),(180,178,184),.9); area(-30,1.4,120,.3,(206,142,150),.25,.55); area(380,1.3,540,.3,(206,142,150),.25,.6); put((X<512)*ss(.655,.675,.55*N3+.45*N2+.07*ss(1.5,.6,z_)),(150,34,42),.95)
def heart(cx,z,s,c,wd,bl=1.,a=1.): t=np.linspace(0,2*math.pi,40,endpoint=False); P=np.stack([cx+s*213*.0625*16*np.sin(t)**3,(3.44-z)*213-s*213*.0625*(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))],1); line(L(P),wd,c,a,closed=True,taper=False,bl=bl)
heart(448,2.52,.17,(84,124,164),.055,7.,.85); heart(448,2.52,.17,(84,124,164),.03,3.,.7); heart(452,1.22,.09,(34,32,36),.014)
# front: grey-white coat worn through, red under it bleeding at the seams
F=(X>=512)*1.; put(F,(200,196,186)); put(F*ss(.42,.72,.6*N1+.4*N2),(172,170,164),.8); put(F*ss(.60,.68,.5*N3+.5*N2),(218,206,176),.8)
def red(x0,z1,x1,z0,th=.6): area(x0,z1,x1,z0,(156,38,40),.05,th)
red(512,3.5,1030,3.34,.60); red(512,1.3,540,.4,.60); red(990,1.3,1030,.4,.60); red(640,1.36,790,1.2,.56); red(512,2.6,530,1.3,.64); red(1006,3.2,1030,1.5,.64)
for i in range(44): x=rng.uniform(520,1016); z=rng.choice([3.38,1.33,2.64,1.33]); l=rng.uniform(.04,.34); line(L([(x,(3.44-z)*213),(x+.5,(3.44-z+l*.6)*213),(x,(3.44-z+l)*213)]),.010,(150,42,42) if i%2 else (96,68,54),.8,taper=False)
def plate(x,z,a,b,c,d,n): 
    P=np.array([(x-a,-b),(x+a,-b),(x+a,b),(x-a,b)],float)+(0,(3.44-z)*213); over(mask(L(P),.9),(50,46,44)); over(mask(L((P-P.mean(0))*.94+P.mean(0)),.9),c)
    for i in range(n): u=x-a*.72+i*a*1.44/(n-1); line(L([(u-3,(3.44-z)*213-b*.35),(u+2,(3.44-z)*213-b*.1),(u-2,(3.44-z)*213+b*.1),(u+3,(3.44-z)*213+b*.4)]),.012,d,.9,bl=.7)
plate(768,1.02,34,11,(196,180,140),(70,54,44),6); plate(806,.60,30,14,(222,222,214),(40,46,70),7)
for x,z,a,b,r,c in((690,1.28,13,6,-8,(40,40,44)),(806,1.20,20,8,35,(44,44,48)),(624,1.12,9,9,10,(150,60,50))):
    P=np.array([(-a,-b),(a,-b),(a,b),(-a,b)],float); q=math.radians(r); P=P@np.array([[math.cos(q),math.sin(q)],[-math.sin(q),math.cos(q)]])+(x,(3.44-z)*213); over(mask(L(P),.8),c); line(L([P.mean(0)-(a*.6*math.cos(q),a*.6*math.sin(q)),P.mean(0)+(a*.6*math.cos(q),a*.6*math.sin(q))]),.014,(206,200,186),.9,sm=False)
area(600,.66,930,.44,(150,104,98),.06,.5)
ed=np.zeros((h,w),np.float32)
def sm_(x0,z0,x1,z1):
    a,b=(x0,(3.44-z0)*213),(x1,(3.44-z1)*213); line(L([a,b]),.007,(54,40,36),.85,sm=False,taper=False); o=(1.6,0) if x0==x1 else (0,1.6); line(L([(a[0]+o[0],a[1]+o[1]),(b[0]+o[0],b[1]+o[1])]),.005,(236,228,214),.5,sm=False,taper=False)
    global ed; ed=np.maximum(ed,np.exp(-np.abs(X-x0)/6)*((z_<z0)&(z_>z1)) if x0==x1 else np.exp(-np.abs(z_-z0)*35)*((X>x0)&(X<x1)))
for q in((512,2.66,1024,2.66),(512,1.36,1024,1.36),(560,1.36,560,.45),(976,1.36,976,.45),(768,1.36,768,1.10),(0,1.58,512,1.58),(0,2.62,512,2.62),(140,3.4,140,2.62),(372,3.4,372,2.62)): sm_(*q)
for x in np.arange(524,1020,26):
    for z in(2.69,1.39): c=L([(x,(3.44-z)*213)])[0].astype(int); cv2.circle(im,tuple(int(q) for q in c),4,(92,78,70),-1,cv2.LINE_AA); cv2.circle(im,tuple(int(q)-1 for q in c),2,(226,216,202),-1,cv2.LINE_AA)
q=N4*.60+NF*.22+.045+.13*ed; put(ss(.665,.69,q),(190,178,160),.9); put(ss(.695,.72,q),(116,80,62),.95); put(ss(.5,.85,STR*.55+S2*.5)*(.3+N1)*(.35+.65*ss(3.0,1.0,z_)),(104,76,58),.55); put(.08+.22*ss(.4,.7,N3*.5+NF*.5)+.28*ss(1.1,.4,z_)*(.6+.8*N2),(206,190,168)); im*=(.94+.12*NF)[...,None]
save('rhrear_c')
