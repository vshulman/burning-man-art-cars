# Don't Panic textures, all drawn here: the painted right side (letters traced as outlines from a photo, then painted fresh) and the camouflage net
import numpy as np, random, math
from PIL import Image,ImageDraw,ImageFilter
random.seed(7); np.random.seed(7)
W,H=2048,984; X0,Y0,X1,Y1=118,190,1440,825; sx,sy=W/(X1-X0),H/(Y1-Y0); S=2
P=lambda l:[((x-X0)*sx*S,(y-Y0)*sy*S) for x,y in l]
def noise(w,h,o,seed):
    r=np.random.RandomState(seed); a=np.zeros((h,w),np.float32); k=1
    for i in range(o):
        n=2**(i+2); a+=np.array(Image.fromarray(r.rand(max(2,n*h//w)+1,n+1).astype(np.float32)).resize((w,h),Image.BICUBIC))*k; k*=.55
    a-=a.min(); return a/a.max()
L=[([(458,268),(560,265),(571,280),(568,440),(540,472),(478,480),(478,312),(461,312)],[(512,308),(528,306),(526,430),(514,440)]),
([(596,268),(680,265),(693,285),(690,455),(670,475),(597,478),(580,460),(582,283)],[(628,305),(646,304),(642,425),(622,432)]),
([(700,256),(738,255),(790,370),(788,268),(838,265),(834,470),(795,475),(745,360),(744,470),(697,472)],None),
([(850,265),(893,263),(885,290),(868,318),(872,290),(858,290)],None),
([(908,285),(918,282),(1076,265),(1072,318),(1012,322),(992,465),(948,468),(966,326),(910,330)],None),
([(420,508),(540,503),(550,520),(542,600),(512,622),(478,626),(466,735),(424,743),(444,545),(420,543)],[(484,543),(502,541),(499,580),(482,588)]),
([(572,498),(622,495),(660,725),(615,740),(600,668),(560,672),(545,722),(508,722)],[(588,570),(597,628),(572,630)]),
([(668,498),(708,492),(758,630),(762,492),(806,488),(798,745),(752,748),(712,610),(708,745),(662,742)],None),
([(818,500),(870,485),(864,535),(813,548)],None),([(818,555),(862,548),(850,742),(810,745)],None),
([(905,498),(1000,488),(1022,512),(1012,580),(966,588),(970,535),(935,540),(922,690),(940,702),(962,690),(966,650),(1010,650),(1002,735),(988,746),(895,746),(868,712),(885,520)],None),
([(1068,455),(1130,447),(1090,665),(1046,668)],None),([(1034,700),(1080,698),(1078,745),(1030,748)],None)]
m=Image.new('L',(W*S,H*S)); d=ImageDraw.Draw(m)
for o,h in L:
    d.polygon(P(o),fill=255)
    if h: d.polygon(P(h),fill=0)
m=np.array(m.resize((W,H),Image.LANCZOS),np.float32)/255
n4=(noise(W,H,8,5)+.6*noise(W//2*2,H,9,6))/1.6
n1,n2,n3=noise(W,H,6,1),noise(W,H,6,2),noise(W,H,8,3)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); px=xx/sx+X0; py=yy/sy+Y0
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
k1=ss(.35,.65,n1)[...,None]; k2=ss(.40,.70,n2)[...,None]
c=np.array([.120,.115,.245])*(1-k1)+np.array([.185,.105,.240])*k1; c=c*(1-.6*k2)+np.array([.270,.165,.175])*.6*k2; c*=(.62+.75*n3)[...,None]
g=np.zeros((H,W),np.float32); bl=np.zeros((H,W),np.float32)
def puff(x,y,r,a,b=.5): # airbrushed star clouds
    global g,bl
    q=np.exp(-(((px-x)**2+(py-y)**2)/(r*r)))*a*2.1*(.25+2.2*np.exp(-((n4-.5)/.045)**2)*n3+1.3*np.clip((n3-.45)*3,0,1)); g+=q; bl+=q*b
for x,y,r,a,b in[(310,370,38,.5,.9),(440,290,45,.40,.3),(600,262,34,.45,.2),(560,500,42,.5,.35),(770,480,60,.62,.25),(930,478,48,.6,.3),(1065,440,60,.62,.3),(905,370,28,.45,.2),(890,265,42,.38,.4),(1400,540,55,.6,.8),(600,770,50,.42,.9),(350,625,30,.35,.7),(965,690,55,.34,.3),(770,610,24,.55,.2),(1290,340,60,.16,.9),(430,505,34,.45,.3),(1110,775,60,.2,.4),(690,225,120,.14,.3),(420,230,60,.16,.3),(1150,600,90,.12,.4),(330,740,70,.22,.9),(1360,700,70,.15,.8)]: puff(x,y,r,a,b)
r=np.hypot(px-1215,(py-728)*1.05); an=np.arctan2(py-728,px-1215); g+=(.5+.5*np.sin(r*.42-an+n3*3))**3*np.exp(-(r/42)**2)*.40
g=.60*np.tanh(g/.60); bl=np.minimum(bl,g)
c+=g[...,None]*np.stack([.80-.50*np.clip(bl/(g+.01),0,1),.80-.18*np.clip(bl/(g+.01),0,1),np.ones_like(g)*1.0],-1)
f=(py-255)/250%1; band=((px*.35+py*1.0)%118)/118; gold=np.stack([.90+.10*n1,.655+.10*n1,.150+.07*n2],-1)*(0.82+.24*np.clip(band*1.6,0,1)-.06*n3)[...,None]
gold+=g[...,None]*.20; c=c*(1-m[...,None])+gold*m[...,None]
sh=np.array(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)),np.float32)/255; c*=(1-.45*np.clip(sh-m,0,1))[...,None]
rs=np.random.RandomState(3) # fine star spray
st=np.zeros((H,W),np.float32)
for i in range(1500):
    x,y=rs.randint(2,W-2),rs.randint(2,H-2)
    if rs.rand()<.25+1.6*min(1,g[y,x]): st[y,x]=rs.uniform(.25,1); 
    if i%40==0: st[y-1:y+2,x-1:x+2]=1
st=np.array(Image.fromarray((st*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)),np.float32)/255*1.8
c+=(st*(1-.7*m))[...,None]*np.array([.75,.8,.9])
def line(mask,k):
    global c; c=np.where(mask[...,None],c*k,c)
for x in(276,392): line(abs(px-x)<1.0,.6)
for y in(212,): line(abs(py-y)<1.3,.55)
for y in(776,792,808): line(abs(py-y)<1.6,.5); line(abs(py-y+3)<1.2,1.35)
for y in range(295,760,83): line((abs(py-y)<1.6)&(px<275),.55); line((abs(py-y-4)<2)&(px<275),1.5)
scr=noise(W,H,8,9); dirt=np.clip((py-560)/265,0,1)**2*.10+.05*(n3>.62); c=c*(1-dirt[...,None])+np.array([.46,.40,.34])*dirt[...,None]; c*=(.93+.14*scr)[...,None]
Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save('tex/dpside2_c.jpg',quality=93)
# ---- net: garland strips scrubbed onto a mesh, holes between, torn edge
N=1024; al=Image.new('L',(N,N)); d=ImageDraw.Draw(al); co=np.zeros((N,N,3),np.float32)+.05; cd=Image.new('RGB',(N,N),(26,22,20)); q=ImageDraw.Draw(cd)
for i in range(8200):
    x,y=random.uniform(18,N-18),random.uniform(18,N-18); e=min(x,N-x,y,N-y); 
    if e<70 and random.random()>e/90: continue
    hole=math.exp(-(((x-520)/250)**2+((y-600)/230)**2)); 
    if random.random()<hole*.45: continue
    a=random.uniform(0,6.28); l=random.uniform(12,30); w=random.uniform(5,12); pts=[]
    for k in range(7): t=k/6; b=a+math.sin(t*3+i)*.6; pts.append((x+math.cos(b)*l*t,y+math.sin(b)*l*t))
    s=[(p[0]-math.sin(a)*w*(1-abs(2*k/6-1)**2+.15),p[1]+math.cos(a)*w*(1-abs(2*k/6-1)**2+.15)) for k,p in enumerate(pts)]+[(p[0]+math.sin(a)*w*.7,p[1]-math.cos(a)*w*.7) for p in pts[::-1]]
    v=random.randint(14,44); d.polygon(s,fill=255); q.polygon(s,fill=(v+6,v+1,v-2))
for i in range(30,N-30,26):
    for j in range(30,N-30,26): d.line([(i,j),(i+26,j+13)],fill=255,width=2); d.line([(i,j),(i+13,j+26)],fill=255,width=2)
im=cd.convert('RGB'); im.putalpha(al.filter(ImageFilter.GaussianBlur(.8))); im.save('tex/dpnet2_c.png')

# ---- crumpled foil: flat facets of two sizes with sharp folds between them, as a normal map that repeats
from scipy.spatial import cKDTree
N=512; rs=np.random.RandomState(11); yy,xx=np.mgrid[0:N,0:N]; q=np.stack([xx,yy],-1).reshape(-1,2)/N; nx=np.zeros(N*N); ny=np.zeros(N*N)
for cnt,amp,an_ in((46,.34,1.9),(260,.26,1.5),(1100,.10,1.)):
    p=rs.rand(cnt,2); T=cKDTree(p,boxsize=1); wp=q.copy(); wp[:,0]=(wp[:,0]+.012*np.sin(q[:,1]*2*np.pi*3+cnt))%1; d,i=T.query(wp%1,k=2); gx,gy=rs.randn(cnt)*amp,rs.randn(cnt)*amp
    nx+=gx[i[:,0]]; ny+=gy[i[:,0]]; f=np.exp(-((d[:,1]-d[:,0])*N/2.2)**2)*amp*.9; v=p[i[:,1]]-p[i[:,0]]; v-=np.round(v); v/=np.linalg.norm(v,axis=1,keepdims=True)+1e-9; nx+=v[:,0]*f*np.sign(gx[i[:,0]]); ny+=v[:,1]*f*np.sign(gy[i[:,0]])
n=np.stack([nx,ny,np.ones(N*N)],-1); n/=np.linalg.norm(n,axis=1,keepdims=True); Image.fromarray(((n*.5+.5)*255).astype(np.uint8).reshape(N,N,3)).save('tex/dpfoil_n.jpg',quality=92)
