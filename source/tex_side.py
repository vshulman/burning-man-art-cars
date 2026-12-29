# paint for Robot Heart's non-speaker side and back end, drawn by hand after reference photos 21, 22 and 23 (no photo pixels used).
# side: drawn in photo-21 pixel coordinates, then mapped to x -4.76..4.42, z .20..3.46
from PIL import Image,ImageDraw,ImageFilter
import numpy as np, math, random
random.seed(8); rng=np.random.default_rng(8); S=2; N,H=2048*S,736*S
def mx(p): return float(np.interp(p,[70,480,1460,1895],[-4.76,-2.6,2.55,4.42]))
def P(p): return ((mx(p[0])+4.76)/9.18*N,(1-((1160-p[1])/196-.20)/3.26)*H)
def noise(w,h,k,seed): r=np.random.default_rng(seed); s=0; a=1; t=0
def fbm(w,h,c,oc,seed):
    r=np.random.default_rng(seed); o=np.zeros((h,w),np.float32); a=1; t=0
    for i in range(oc):
        g=Image.fromarray((r.random((max(2,c*h//w*2**i+2),c*2**i+2))*255).astype('uint8')).resize((w,h),3); o+=a*np.asarray(g,np.float32)/255; t+=a; a*=.55
    return o/t
im=Image.new('RGB',(N,H),(206,146,134)); d=ImageDraw.Draw(im)
K=(26,24,28); W_=(226,220,212)
def sp(pts,n=14): # smooth curve
    p=np.array(pts,float); p=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); o=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False): a,b,c,e=p[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-e)*t*t+(3*b-a-3*c+e)*t**3))
    return [P(q) for q in o+[p[-2]]]
def stroke(pts,w,c):
    w=w*2.15*S; n=0
    for x,y in sp(pts,46): n+=1; r=w/2*(1+.10*math.sin(n*.09+pts[0][0])); d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def letter(pts,w,c,hi=None,out=True):
    if out: stroke(pts,w+15,W_); 
    stroke(pts,w+9,K); stroke(pts,w,c)
    if hi: stroke([(x-w*.16,y-w*.20) for x,y in pts],w*.24,hi)
def poly(pts,c,o=K,w=5,smooth=False):
    q=sp(list(pts)+[pts[0]]) if smooth else [P(p) for p in pts]; d.polygon(q,fill=c)
    if o: d.line(q+[q[0]],fill=o,width=int(w*2*S),joint='curve')
def drips(x0,x1,y,c,n,l):
    for _ in range(n): x=random.uniform(x0,x1); a,b=P((x,y)); k=random.uniform(.2,1)*l*2.1*S; d.line([(a,b-6),(a,b+k)],fill=c,width=random.randint(3,9)*S)
# worn patches and reds on the upper band
poly([(430,545),(622,545),(622,655),(430,655)],(158,154,142),None); poly([(330,560),(430,550),(440,650),(340,655)],(214,170,150),None)
poly([(100,545),(170,545),(160,600),(118,640),(100,640)],(150,24,30),None); poly([(330,555),(362,555),(356,650),(334,640)],(162,40,42),None)
poly([(715,540),(890,540),(905,575),(868,600),(880,640),(800,650),(735,640),(715,600)],(166,26,32),None); poly([(940,540),(1065,540),(1062,600),(1010,585),(1000,650),(955,650)],(166,26,32),None); drips(730,1050,640,(166,26,32),14,60)
for c,r in(((800,590),16),((845,560),10),((985,590),13)): x,y=P(c); r*=2.1*S; d.ellipse((x-r,y-r,x+r,y+r),fill=(214,160,146))
for pts in([(450,640),(470,600),(520,585),(575,610),(590,650)],[(480,650),(500,620),(540,612),(565,650)],[(1080,690),(1110,660),(1150,690),(1190,670)]): stroke(pts,7,(188,112,104))
# robot, top corner by the engine
GB=(122,136,146); GD=(86,98,108)
poly([(143,640),(150,600),(185,585),(228,590),(262,600),(290,650),(288,690),(262,712),(238,690),(222,652),(196,652),(180,690),(160,712),(146,690)],GB,smooth=True); poly([(196,652),(222,652),(236,700),(210,722),(184,700)],GD,smooth=True)
stroke([(172,590),(170,572)],13,K); stroke([(240,598),(246,560)],9,K); stroke([(172,588),(171,576)],7,GB)
for a in(188,226): x,y=P((a,672)); r=13*S; d.ellipse((x-r,y-r,x+r,y+r),fill=(222,120,60),outline=K,width=3*S)
for k in(0,14): stroke([(200+k,712),(190+k,745),(206+k,780),(194+k,812),(204+k,846)],13,K); stroke([(200+k,714),(190+k,745),(206+k,780),(194+k,812),(204+k,842)],6,GB if k else (64,150,120))
poly([(172,850),(205,836),(236,856),(226,884),(178,880)],GD,smooth=True)
# small robot in the middle of the band
poly([(1050,585),(1085,575),(1110,600),(1105,645),(1070,660),(1045,630)],GB,smooth=True); stroke([(1035,600),(1010,575),(1018,548)],8,K); stroke([(1085,660),(1080,690),(1100,712)],9,K)
# lower half: dark base with drips over pink and maroon
poly([(60,1010),(380,1000),(640,1015),(1000,1010),(1400,1005),(1900,1000),(1900,1175),(60,1175)],(44,34,40),None); drips(70,380,1000,(110,24,38),20,80); poly([(180,905),(372,900),(372,1010),(180,1012)],(150,54,62),None); drips(190,370,900,(96,22,36),16,95)
poly([(590,880),(1040,880),(1040,1015),(590,1015)],(196,132,124),None); drips(600,1030,1000,(60,36,44),22,45)
TE=(70,150,136); TG=(112,176,152); PU=(128,112,152); GY=(150,160,164)
def blade(x,y,a,l,w,c,o=K): u=(math.cos(a),math.sin(a)); poly([(x,y),(x+u[0]*l*.55-u[1]*w,y+u[1]*l*.55+u[0]*w),(x+u[0]*l,y+u[1]*l),(x+u[0]*l*.5+u[1]*w*.5,y+u[1]*l*.5-u[0]*w*.5)],c,o,4)
R2=random.Random(12)
for x0,x1,y0,y1,n in((1070,1420,760,1090,34),(1400,1880,870,1060,26),(1420,1885,550,700,24)):
    for _ in range(n): blade(R2.uniform(x0,x1),R2.uniform(y0,y1),R2.choice((-.9,-1.1,2.1,2.3,-.5,.3))+R2.uniform(-.2,.2),R2.uniform(60,150),R2.uniform(8,20),R2.choice((K,K,TE,(44,98,92),PU,GY,W_,(168,92,96))))
# lettering along the skirt towards the front
letter([(1080,985),(1120,950),(1175,960),(1160,1010),(1110,1035),(1150,1070),(1215,1050)],25,TE,TG); letter([(1225,905),(1205,960),(1235,1020),(1300,1010),(1330,950)],23,PU,GY); letter([(900,1090),(980,1065),(1050,1080),(1120,1092)],14,TE); letter([(1290,1085),(1340,1050),(1375,1000)],16,TE,TG)
# shards and letters round the front wheel
for q,c in(([(1240,735),(1330,700),(1310,790)],GY),([(1255,850),(1345,770),(1330,890)],W_),([(1340,700),(1425,715),(1370,800)],TE),([(1335,900),(1420,850),(1395,945)],PU),([(1560,900),(1660,880),(1610,960)],GY),([(1380,860),(1500,880),(1430,950)],K)): poly(q,c)
letter([(1650,890),(1700,935),(1660,985),(1740,1000)],19,TE,TG); letter([(1715,905),(1770,900),(1745,955),(1800,985),(1865,955)],17,W_,None,False); stroke([(1760,1020),(1800,1005),(1850,1018)],5,W_)
# big letters on the upper band towards the front
letter([(1440,690),(1450,600),(1475,550),(1500,620),(1510,690)],27,GY,W_); letter([(1545,560),(1530,620),(1560,680),(1615,670),(1620,600),(1580,570)],25,TE,TG); letter([(1660,690),(1665,600),(1700,555),(1745,590),(1700,640),(1770,690)],27,GY,W_); letter([(1800,560),(1790,630),(1830,690)],21,TE,TG); letter([(1865,560),(1855,640)],14,PU)
for c in((1465,630),(1590,620),(1712,600)): x,y=P(c); r=7*S; d.ellipse((x-r,y-r,x+r,y+r),fill=K)
# door panel seams, white stencil
for x in(232,357,560,642,1052,1240,1425,1665): a=P((x,470)); b=P((x,1130)); d.line([a,b],fill=(120,84,80),width=2*S)
for y in(705,895,1010): d.line([P((180,y)),P((1890,y))],fill=(130,92,88),width=2*S)
def finish(im,w,h,seed,low):
    im=im.resize((w,h),Image.LANCZOS); a=np.asarray(im,np.float32); y=np.linspace(0,1,h)[:,None]
    n=fbm(w,h,5,6,seed); f=fbm(w,h,60,4,seed+1); st=np.asarray(Image.fromarray((np.random.default_rng(seed).random((6,w//3))*255).astype('uint8')).resize((w,h),2),np.float32)/255
    du=np.clip((.07 if low>.2 else .14)+.50*(n-.36)+.20*(st-.5)+low*np.clip((y-.70)/.30,0,1)**1.5,.05,.68)[...,None]; a=a*(1-du)+np.array((204,186,164))*du; a*=(.86+.28*f)[...,None]
    chip=((f*.75+n*.25)>.70)[...,None]; a=np.where(chip,a*.55+np.array((128,92,78))*.42,a); return Image.fromarray(np.clip(a,0,255).astype('uint8'))
finish(im,2048,736,3,.34).save('tex/graf_side.jpg',quality=88)
# back end, photo 23: cream worn through to pink and red. x = across (left of picture = bus's left), z .45..3.42, 2.4 m wide
S=2; w,h=640*S,792*S; im=Image.new('RGB',(w,h),(222,214,186)); d=ImageDraw.Draw(im); q=lambda a,z:(a*w,(1-(z-.45)/2.97)*h)
A=np.asarray(im,np.float32).copy(); zz=np.linspace(3.42,.45,h)[:,None]; aa=np.abs(np.linspace(-1,1,w))[None]
for i,(c,t) in enumerate((((198,134,150),.50),((178,176,184),.60),((206,158,166),.56),((146,26,38),.625))):
    m=fbm(w,h,5,7,40+i)+.13*np.clip((1.75-zz)/.4,-1,1)+.05*(aa-.5); A=np.where((m>t+.06)[...,None],np.array(c),A)
im=Image.fromarray(A.astype('uint8')); d=ImageDraw.Draw(im)
def heart(cx,cz,s,c,wd,fill=None):
    p=[q(cx+s*.0625*16*math.sin(t)**3,cz+s*2.4*.0625*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/1) for t in np.linspace(0,6.283,60)]
    if fill: d.polygon(p,fill=fill)
    d.line(p+[p[0]],fill=c,width=wd,joint='curve')
g=im.copy(); d=ImageDraw.Draw(g); heart(.905,2.42,.085,(92,128,164),26*S); im=Image.composite(g.filter(ImageFilter.GaussianBlur(5*S)),im,Image.fromarray(((np.abs(np.asarray(g,np.int16)-np.asarray(im)).sum(2)>0)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(8*S))); d=ImageDraw.Draw(im); heart(.90,1.20,.045,(34,32,36),4*S)
finish(im,640,792,9,.10).save('tex/graf_rear.jpg',quality=88)
