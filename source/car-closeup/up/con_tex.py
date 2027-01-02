# La Contessa's timber, drawn by hand after the photos: ten planks, the blue-black plywood band with its painted vine, staves, carved bow panel, dull gold rail. Colour and relief
import cv2, numpy as np, math
W,H=2048,1024; rng=np.random.default_rng(7)
def nz(h,w,fy,fx,o,seed):
    r=np.random.default_rng(seed); s=np.zeros((h,w),np.float32); a=1;t=0
    for i in range(o): g=r.random((max(2,int(fy*2**i))+2,max(2,int(fx*2**i))+2)).astype(np.float32); s+=a*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC); t+=a; a*=.55
    return s/t
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
C=np.zeros((H,W,3),np.float32); Z=np.zeros((H,W),np.float32)
def A(c): return np.array(c,np.float32)
def grain(h,w,seed,knots=2,dens=1.): # long wavy grain that bends round knots; returns (dark line amount, slow tone, knot mask)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); r=np.random.default_rng(seed); wob=(nz(h,w,1.2,5,3,seed+1)-.5)*26; y=yy+wob; km=np.zeros((h,w),np.float32); kr=np.zeros((h,w),np.float32)
    for _ in range(knots):
        kx,ky,s=r.uniform(40,w-40),r.uniform(8,h-8),r.uniform(3,7); dx,dy=(xx-kx)/(s*3.2),(yy-ky)/s; d=np.hypot(dx,dy); y+=np.sign(yy-ky+.01)*s*1.7*np.exp(-d*d*.35); km=np.maximum(km,np.exp(-(np.hypot((xx-kx)/(s*1.25),dy)**2)*1.1)); kr=np.maximum(kr,np.exp(-((np.hypot((xx-kx)/(s*1.3),dy)-1)**2)*9))
    ring=.5+.5*np.sin(y*(.62*dens)+5*nz(h,w,2,7,2,seed+2)); fine=nz(h,w,h*.55,w/46,3,seed+3); return .5*ring**2+.7*(fine-.35),nz(h,w,1,4,3,seed+4),km,kr
PH=64
for i in range(10):
    g,t,km,kr=grain(PH,W,100+i*9,[2,4,1,3,0,5,2,1,3,2][i]); wash=nz(PH,W,1.5,14,5,200+i); wea=nz(PH,W,3,60,4,300+i); yy,xx=np.mgrid[0:PH,0:W].astype(np.float32)
    b0=[(158,124,90),(142,106,76),(164,134,102),(128,94,68),(150,126,104),(160,120,84),(118,88,68),(152,132,110),(146,110,80),(136,112,92)][i]
    c=A(b0)*(1+.34*(t-.5))[...,None]; c*=(1-.34*np.clip(g,0,1))[...,None]; gry=ss(.42,.72,wash)[...,None]; c=c*(1-.55*gry)+A((168,158,142))*(.92-.25*np.clip(g,0,1))[...,None]*.55*gry          # silvered by sun
    stain=ss(.60,.80,nz(PH,W,2,9,4,400+i))[...,None]; c=c*(1-.42*stain)+A((70,48,38))*.42*stain; c=c*(1-.75*km[...,None])+A((70,44,30))*.75*km[...,None]; c=c*(1-.35*kr[...,None])
    crack=np.zeros((PH,W),np.float32)
    for _ in range(7):
        x0=rng.integers(0,W-300) if rng.random()<.6 else rng.choice([0,W-320]); l=rng.integers(60,320); y=rng.uniform(8,PH-8); p=[]
        for k in range(12): y+=rng.normal(0,.55); p.append((x0+l*k/11,y))
        cv2.polylines(crack,[np.round(np.array(p)*16).astype(np.int32)],False,1.,1 if rng.random()<.7 else 2,cv2.LINE_AA,4)
    c=c*(1-.8*crack[...,None])+A((34,24,20))*.8*crack[...,None]; h_=.25*(1-np.clip(g,0,1))-.8*crack-.2*kr+.15*wea
    for x0 in np.arange(18,W,128): # pairs of nails at every rib, with a rust tear
        for yn in(15,PH-16):
            x=x0+rng.uniform(-5,5); yv=yn+rng.uniform(-3,3); d=np.hypot(xx-x,yy-yv); c=c*(1-ss(4.2,2.6,d)[...,None])+A((62,46,40))*ss(4.2,2.6,d)[...,None]; tr=np.exp(-((xx-x)/2.6)**2)*np.exp(-np.maximum(0,yy-yv)/16)*(yy>yv-2)*rng.uniform(.25,.75); c=c*(1-tr[...,None]*.7)+A((78,44,30))*.7*tr[...,None]; h_-=.5*ss(4,2,d)
    e=np.minimum(yy,PH-1-yy); wob=nz(1,W,1,90,3,500+i)[0]*5; edge=ss(3.2+wob*.4,0,yy)*.55+ss(5,0,PH-1-yy)*.75; c*=(1-edge)[...,None]; h_-=edge*.8
    du=(.10+.30*ss(.45,.75,nz(PH,W,2,20,5,600+i)))[...,None]; c=c*(1-du)+A((196,176,150))*du; C[i*PH:(i+1)*PH]=c; Z[i*PH:(i+1)*PH]=h_
# ---- blue-black plywood. Strip with the vine: 5.1 m by .40 m (y 640..799); plain sheets 4 m by .9 m (x 0..1023, y 800..1023)
def navy(h,w,seed,px):
    n=nz(h,w,h/40,w/40,5,seed); g=nz(h,w,h*.4,w/60,3,seed+1); s=nz(h,w,2,w/9,3,seed+2); c=A((40,46,55))*(1+.5*(n-.5)+.22*(g-.5))[...,None]; f=ss(.50,.78,n*.55+s*.45)[...,None]; c=c*(1-.45*f)+A((84,88,92))*.45*f
    w_=nz(h,w,h/9,w/16,4,seed+3)*.62+g*.38; q=ss(.675,.70,w_)[...,None]; c=c*(1-q)+A((142,118,94))*(.8+.4*g[...,None])*q; du=(.07+.20*ss(.4,.7,nz(h,w,2,8,4,seed+4)))[...,None]; return c*(1-du)+A((192,174,150))*du,-.35*q[...,0]+.15*g
c,z=navy(160,W,21,0); C[640:800],Z[640:800]=c,z; c,z=navy(224,1024,22,0); C[800:1024,:1024],Z[800:1024,:1024]=c,z
def curve(P,n=14):
    p=np.array(P,float); p=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); o=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False): a,b,c,d=p[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[p[-2]])
def stroke(m,P,w0,w1=None,pw=1.): # brush stroke that swells and thins
    n=len(P); w1=w0 if w1 is None else w1
    for i in range(n-1): t=i/(n-1); r=w0+(w1-w0)*t**pw; cv2.line(m,tuple(np.round(P[i]*16).astype(int)),tuple(np.round(P[i+1]*16).astype(int)),1.,max(1,int(round(r))),cv2.LINE_AA,4)
def curl(m,c,r,a,d,turns=1.35,w=9): # acanthus curl ending in a round eye
    t=np.linspace(0,1,40); rr=r*(1-t)**.85+r*.12; th=a+d*t*turns*2*math.pi; P=np.stack([c[0]+rr*np.cos(th),c[1]+rr*np.sin(th)],1); stroke(m,P,w,w*.55); cv2.circle(m,tuple(np.round(P[-1]*16).astype(int)),int(w*.62*16),1.,-1,cv2.LINE_AA,4); return P[0]
def leaf(m,c,a,L,w): t=np.linspace(0,1,9); u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); up=[c+u*L*k+v*(w*math.sin(math.pi*k**.7)+L*.18*k*k) for k in t]; dn=[c+u*L*k+v*(-w*.35*math.sin(math.pi*k)+L*.18*k*k) for k in t[::-1]]; cv2.fillPoly(m,[np.round(np.array(up+dn)*16).astype(np.int32)],1.,cv2.LINE_AA,4)
m=np.zeros((160,W),np.float32); x=60; k=0
while x<W-120: # running vine: S-curves with a curl in every bend, leaves between
    s=1 if k%2 else -1; stroke(m,curve([(x-70,80+s*34),(x-26,80+s*46),(x+22,80+s*18),(x+54,80-s*26),(x+84,80-s*40)]),13,13); curl(m,(x+8,80-s*12),38,math.pi*(.5 if s>0 else 1.5)+.5*s,-s,1.35,12); curl(m,(x+62,80+s*34),21,math.pi*(1.5 if s>0 else .5),s,1.2,9)
    for q in range(3): leaf(m,np.array([x-40+q*26,80+s*(40-q*12)]),s*(1.2-.5*q)+(.2*q),34,11)
    x+=138; k+=1
al=m*(1-.75*ss(.60,.68,nz(160,W,9,120,4,31)*.6+nz(160,W,60,W/4,2,32)*.4)); al*=.90; sh=np.roll(m,(2,2),(0,1))-m; c=C[640:800]; c*=(1-.4*np.clip(sh,0,1))[...,None]; tone=A((204,196,168))*(.84+.3*nz(160,W,4,60,4,33))[...,None]; C[640:800]=c*(1-al[...,None])+tone*al[...,None]; Z[640:800]+=.3*cv2.GaussianBlur(m,(0,0),1.5)
# sheets: butt joints and screws
for x in(0,512,1020): C[800:1024,max(0,x-2):x+3]*=.35
# ---- carved bow panel: pale scrolls on blue-black (x 1024..1343, y 800..1023)
c,z=navy(224,320,41,0); m=np.zeros((224,320),np.float32)
for q in(((96,120),64,.4,1),((214,92),52,2.6,-1),((180,178),34,4.2,1),((276,150),26,1.,1),((40,46),26,3.,-1),((276,44),22,2.,1)): curl(m,q[0],q[1],q[2],q[3],1.4,13 if q[1]>40 else 9)
for q in range(9): leaf(m,np.array([40+q*30,200-22*math.sin(q*.8)]),-.9+.25*math.sin(q*2.),38,11)
stroke(m,curve([(10,214),(90,196),(170,206),(250,186),(312,120)]),10,6); sh=cv2.GaussianBlur(m,(0,0),3); z+=sh*1.6; lit=np.clip(np.roll(sh,(3,3),(0,1))-sh,-.5,.5); al=np.clip(m,0,1)[...,None]*.95; tone=A((176,168,138))*(1-1.0*lit-.3*(nz(224,320,8,12,4,42)-.5))[...,None]; c=c*(1-.5*np.clip(lit,0,1))[...,None]; C[800:1024,1024:1344]=c*(1-al)+tone*al; Z[800:1024,1024:1344]=z
# ---- gold rail: dull bronze paint on carved wood, raised edges, worn to wood (x 1344..2047, y 800..879), along x
h,w=80,704; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); v=yy/h; pr=.0+.9*ss(.0,.06,v)*ss(.24,.16,v)+.9*ss(1.,.94,v)*ss(.76,.84,v)+.45*ss(.34,.5,v)*ss(.66,.5,v); g=nz(h,w,20,10,4,51); gy=np.clip(np.gradient(pr,axis=0)*6,-.35,.5); c=A((156,136,84))*(1-gy*1.0+.35*(g-.5))[...,None]; c*=(.72+.28*ss(0,.4,pr))[...,None]; q=ss(.60,.66,nz(h,w,6,40,5,52)*.7+.3*pr*.6+.12)[...,None]; c=c*(1-q)+A((112,84,60))*q; du=(.10+.2*nz(h,w,3,10,4,53))[...,None]; C[800:880,1344:]=c*(1-du)+A((196,178,150))*du; Z[800:880,1344:]=pr*1.6
# ---- upright staves at the bow: tarred boards, dust in the gaps (x 1344..2047, y 880..959), 16 boards across
h=80; xx=np.mgrid[0:h,0:w][1].astype(np.float32); bd=(xx/w*16)%1; idx=(xx/w*16).astype(int); tn=np.random.default_rng(61).uniform(.7,1.35,16)[np.clip(idx,0,15)]; g=nz(h,w,3,200,4,62); c=A((66,60,58))*(tn*(1+.7*(g-.5)))[...,None]; gap=ss(.07,.0,np.minimum(bd,1-bd)); c*=(1-.8*gap)[...,None]; du=(.08+.35*ss(.3,1,np.mgrid[0:h,0:w][0]/h)*nz(h,w,4,60,4,63))[...,None]; C[880:960,1344:]=c*(1-du)+A((190,170,146))*du; Z[880:960,1344:]=-gap*1.2+.3*g
# ---- dark red painted timber (x 1344..2047, y 960..1023)
h=64; g,t,km,kr=grain(h,w,71,2); c=A((98,40,34))*(1+.4*(t-.5)-.35*np.clip(g,0,1))[...,None]; q=ss(.58,.64,nz(h,w,5,50,5,72)*.6+.4*g)[...,None]; c=c*(1-q)+A((128,98,76))*q; du=(.08+.22*nz(h,w,3,14,4,73))[...,None]; C[960:1024,1344:]=c*(1-du)+A((192,174,150))*du; Z[960:1024,1344:]=.3*g
cv2.imwrite('tex/contim_c.png',np.clip(C,0,255)[...,::-1].astype(np.uint8))
z=cv2.resize(Z,(1024,512),interpolation=cv2.INTER_AREA); gx=cv2.Sobel(z,cv2.CV_32F,1,0,ksize=3)*.55; gy=cv2.Sobel(z,cv2.CV_32F,0,1,ksize=3)*.55; n=np.stack([-gx,gy,np.ones_like(z)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); cv2.imwrite('tex/contim_n.png',((n*.5+.5)*255)[...,::-1].astype(np.uint8)); cv2.imwrite('/tmp/ct.jpg',np.clip(C,0,255)[...,::-1].astype(np.uint8))
