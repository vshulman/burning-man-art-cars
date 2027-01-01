# Walking Pod's own picture set: every sheet, bar and plate gets its own patch, painted from its shape (edges, which way is down) and noise. No photo pixels.
# Patches are measured in metres. wpd{a_c,a_n,a_orm}.png in tex/
import numpy as np, math
from PIL import Image
N=2048; R=[]   # regions: dict(w,h,d,paint,...)
def region(**k): k['id']=len(R); R.append(k); return k['id']
def enc(i,x,y): return (i*10+3+x, 1+y)
# ---------- noise
def hsh(i,j,s): 
    h=(i.astype(np.int64)*374761393+j.astype(np.int64)*668265263+s*1274126177)&0xffffffff; h=((h^(h>>13))*1274126177)&0xffffffff; return ((h^(h>>16))&0xffff)/65535.
def vn(x,y,s):
    i=np.floor(x);j=np.floor(y);f=x-i;g=y-j;f=f*f*f*(f*(f*6-15)+10);g=g*g*g*(g*(g*6-15)+10)
    return (hsh(i,j,s)*(1-f)+hsh(i+1,j,s)*f)*(1-g)+(hsh(i,j+1,s)*(1-f)+hsh(i+1,j+1,s)*f)*g
def fb(x,y,s,o=4,g=.5):
    t=0;a=1;n=0
    for k in range(o): t=t+a*vn(x*2**k+k*17.3,y*2**k+k*9.1,s+k*31); n+=a; a*=g
    return t/n
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def C(*c): return np.array(c,float)/255
def mix(a,b,t): return a+(b-a)*np.clip(t,0,1)[...,None]
pi=np.pi
# ---------- the painters: P has X,Y (metres in the patch), D (down direction in the patch), seed s; fills col, hgt (metres), rough, metal
STEEL,WARM,SMOKE,RUST,DRUST,PALE,DUST=C(148,143,136),C(143,134,121),C(96,88,78),C(140,80,42),C(92,58,40),C(206,198,178),C(182,165,133)
def edges(P):  # distance inside each polygon edge
    V=P['poly']; X,Y=P['X'],P['Y']; out=[]
    for k in range(len(V)):
        a,b=np.array(V[k]),np.array(V[(k+1)%len(V)]); d=(b-a)/np.hypot(*(b-a)); out.append((X-a[0])*-d[1]+(Y-a[1])*d[0])
    return out
def flow(P):  # s along the run, t down the run
    dx,dy=P.get('down',(0,-1)); return P['X']*-dy+P['Y']*dx, P['X']*dx+P['Y']*dy
def brushed(P,a=1.): # rolling direction along X
    X,Y,s=P['X'],P['Y'],P['s']; return fb(X*9,Y*300,s+5,3)-.5
def warp(P,amp,sc=3.2): # a thin sheet is never flat
    return amp*(fb(P['X']*sc+P['s'],P['Y']*sc,P['s']+40,2,.35)-.5)
def finish(P,col,h,ro,me): P.update(col=np.clip(col,0,1),hgt=h,ro=np.clip(ro,.05,1),me=np.clip(me,0,1))
def screws(P,col,h,ro,line,every=.085,off=.018,r=.0045):
    a,b=line; a,b=np.array(a),np.array(b); L=np.hypot(*(b-a)); d=(b-a)/L; n=np.array((-d[1],d[0])); u=(P['X']-a[0])*d[0]+(P['Y']-a[1])*d[1]; v=(P['X']-a[0])*n[0]+(P['Y']-a[1])*n[1]-off
    k=np.round(u/every-.5)+.5; q=np.hypot(u-k*every,v); ok=(k>0)&(k*every<L); m=ss(r*1.15,r*.75,q)*ok; h=h+.0022*ss(r,r*.4,q)*ok; halo=ss(r*3.2,r,q)*ok*(1-m); col=mix(col,DRUST,halo*.55); col=mix(col,C(170,160,140),m); return col,h,ro
def skin(P): # bronze-brown satin sheet
    X,Y,s=P['X'],P['Y'],P['s']; E=edges(P); S,T=flow(P); base=E[0]; dm=np.minimum.reduce(E); br=brushed(P); cl=fb(X*2.2,Y*2.2,s,4); f=fb(X*9,Y*9,s+3,4)
    c=mix(np.broadcast_to(STEEL,X.shape+(3,)),WARM,ss(.35,.7,cl))*.88; c=c*(P['k']*(1+.10*br+.34*(f-.5)))[...,None] if not np.isscalar(P['k']) else c*(P['k']*(1+.10*br+.20*(f-.5)))[...,None]
    st=fb(S*26,T*2.0,s+8,3); run=ss(.56,.74,st)*ss(.25,.75,fb(S*3,T*1.6,s+9,2)); c=mix(c,SMOKE,run*.30)
    sm=ss(.56,.82,fb(X*2.6+4,Y*2.6,s+11,4)); c=mix(c,C(176,168,154),sm*.40)
    jag=(fb(X*38,Y*38,s+12,4)-.5)
    ru=ss(.016,.001,base+jag*.022); c=mix(c,RUST,ru*.70*ss(.30,.55,fb(X*4,Y*4,s+16,3))); ru2=ss(.10,.0,base+jag*.13)*ss(.40,.62,fb(X*7,Y*7,s+13,3)); c=mix(c,C(142,112,86),ru2*.25)
    fold=np.minimum(E[1],E[2]); fr=ss(.007,.0,fold+jag*.008)*ss(.38,.6,fb(X*5,Y*5,s+14,2)); c=mix(c,C(146,104,70),fr*.5); c=mix(c,C(214,202,182),ss(.006,.001,fold)*(1-fr)*.25)
    sp=ss(.80,.86,fb(X*55,Y*55,s+15,2))*ss(.5,.7,cl); c=mix(c,DRUST,sp*.3)
    h=warp(P,.013,2.6)+br*.00022+jag*.0003*ru; ro=.60+.26*(f-.5)+.12*sm+.30*ru+.15*run-.06*br+P.get('dr',0); me=.74-.70*ru-.3*ru2-.4*sp-.15*run
    if P.get('scr'): 
        V=P['poly']; c,h,ro=screws(P,c,h,ro,(V[1],V[2])); 
    finish(P,c,h,ro,me)
def gold(P): # the dull gold sheets in their frames: smoky where they bulge, scuffed, wet runs, sharp puckers by the corners
    X,Y,s=P['X'],P['Y'],P['s']; E=edges(P); S,T=flow(P); dm=np.minimum.reduce(E); cl=fb(X*2.4,Y*2.4,s,3); f=fb(X*11,Y*11,s+3,4); br=brushed(P); jag=fb(X*40,Y*40,s+12,4)-.5
    c=mix(np.broadcast_to(C(206,188,148),X.shape+(3,)),C(224,208,172),ss(.35,.7,cl)); c=c*(P['k']*(1+.05*br+.24*(f-.5)))[...,None]
    sm=ss(.48,.74,fb(X*3.1+7,Y*3.1,s+20,2)+.10*(f-.5))*P.get('smoke',1)
    if P.get('bulge'): bx,by=P['bulge']; sm=np.maximum(sm*.5,ss(.20,.02,np.hypot((X-bx)*.8,Y-by)+.10*(fb(X*6,Y*6,s+28,3)-.5)))
    c=mix(c,C(86,78,68),sm*.9)
    sc=fb(S*30,T*9,s+21,5,.6); w=ss(.53,.66,sc)*ss(.52,.72,fb(X*4.5,Y*4.5,s+23,3))+ss(.62,.68,fb(S*70,T*6,s+22,3))*ss(.5,.7,fb(X*6,Y*6,s+27,2))*.8; w=np.clip(w,0,1); c=mix(c,C(242,234,210),w*.70)
    top=np.maximum(0,-T-P['lowT']); st=fb(S*55,T*2.6,s+24,3); dr=ss(.60,.70,st)*ss(.42,.60,fb(S*7,T*2.2,s+25,2)); c=mix(c,C(84,72,56),dr*.7)
    ed=ss(.045,.0,dm+jag*.05); c=mix(c,C(136,116,86),ed*.5); ru=ss(.014,.0,dm+jag*.018); c=mix(c,C(124,84,54),ru*.6)
    # puckers
    V=P['poly']; h=warp(P,.022,3.0)+br*.00012
    for k,a in enumerate(V):
        q=np.hypot(X-a[0],Y-a[1]); an=np.arctan2(Y-a[1],X-a[0]); cr=fb(an*5.5+k*9,q*2.5,s+26+k,2)-.5; h=h+.014*cr*ss(.34,.04,q)*q/.12*np.minimum(1,.12/np.maximum(q,.05)); 
    h=h+jag*.0003*ru+w*.00015; ro=.29+.18*(f-.5)+.22*w+.22*dr+.35*ru+.18*ed+.06*sm; me=.72-.35*w-.3*dr-.6*ru-.25*ed
    finish(P,c,h,ro,me)
def bowlface(P): # lower body. olive, with dark runs under the belt
    skin(P); X,Y,s=P['X'],P['Y'],P['s']; S,T=flow(P); c=P['col']; c=c*np.array([1.0,.965,.87]); t0=P['lowT']; r=-t0-0
    dep=T-P['topT']; st=fb(S*42,T*1.4,s+30,3); L=.03+.20*fb(S*18,S*0,s+31,2); dr=ss(.44,.60,st)*ss(1.15,.55,dep/np.maximum(L,.01)); c=mix(c,C(62,54,45),dr*.85*P.get('drips',0)); 
    if P.get('moss'): # the yellow-green one, scratched downwards
        sc=fb(S*34,T*4.5,s+32,4); c=mix(c,C(208,200,168),ss(.38,.56,sc)*.85); c=mix(c,C(124,118,92),ss(.58,.70,fb(S*50+3,T*3,s+33,3))*.5); P['me']=P['me']*.7; P['ro']=np.clip(P['ro']+.10,0,1); P['hgt']=P['hgt']+(sc-.5)*.0012
    if P.get('bright'):
        b=ss(.02,.05,np.minimum.reduce(edges(P))-.0); c=mix(c,c*1.38,ss(.20,.24,dep))
    P['col']=np.clip(c,0,1); P['ro']=np.clip(P['ro']+.25*dr*P.get('drips',0),0,1)
def ringtex(P): # the long outer faces of a leg, from the close-ups: bare steel gone orange and grey-brown, zinc and salt left as broken rows of white specks, one bigger bare patch, a rough weld bead down both long edges
    X,Y,s=P['X'],P['Y'],P['s']; w=.09; e=w-np.abs(Y); f=fb(X*14,Y*14,s,4); g=fb(X*5,Y*8,s+2,4); hi=fb(X*95,Y*95,s+21,2,.7); mid=fb(X*34,Y*38,s+22,3)
    c=mix(np.broadcast_to(C(98,78,60),X.shape+(3,)),C(122,82,55),ss(.42,.68,g)); c=mix(c,C(92,84,74),ss(.50,.70,fb(X*3.2,Y*7,s+4,4))*.75); c=mix(c,C(70,48,36),ss(.56,.72,mid)*.55); c=c*(1+.34*(f-.5)+.22*(hi-.5))[...,None]
    # rows of specks. Each row wanders a little, comes and goes along the leg, and is made of grains
    wy=Y+.010*(fb(X*3,X*0,s+23,2)-.5); rows=np.zeros(X.shape)
    for k,y0 in enumerate((-.064,-.030,.004,.038,.068)):
        y1=y0+.012*(np.sin(s*1.7+k*2.1)); q=np.exp(-((wy-y1)/.0095)**2); rows=np.maximum(rows,q*ss(.40,.66,fb(X*3.6+k*7.7,X*0+k,s+24+k,3)))
    sp=ss(.50,.60,fb(X*150,Y*150,s+27,2,.75)*.60+hi*.28+mid*.12+.30*rows-.135)*ss(.10,.5,rows+.16*(f>.56)); 
    big=ss(.0,.05,fb(X*3.0,Y*9,s+6,3)*.66+mid*.34-P['peel'](X)-.10); big=big*ss(.36,.54,.5*hi+.5*fb(X*150,Y*150,s+28,2,.75)+.16*big)
    wh=np.clip(np.maximum(sp*.92,big),0,1); c=mix(c,C(196,184,160),wh*(.62+.3*hi))
    du=np.clip(P['dust'](X)+.45*(f-.5)+.3*(mid-.5),0,1); c=mix(c,DUST*.90,du*.68)
    be=ss(.0105,.006,e); wv=ss(.3,.7,fb(X*150,Y*60,s+25,3,.6)); c=mix(c,C(138,118,96)*.95,be*(.35+.45*wv)); c=mix(c,C(60,42,32),ss(.017,.010,e)*(1-be)*.55)
    h=wh*.0005+(f-.5)*.0004+(hi-.5)*.0003+be*(.0012+.0014*wv)+warp(P,.0035,5); ro=.74-.04*wh+.10*du+.22*(f-.5)-.12*be; me=.14-.08*wh+.25*be; me=np.clip(me*(1-du*.9),0,1)
    for l in P['corner']:
        q=np.abs(X-l)+(f-.5)*.004; b=ss(.008,.003,q); h=h+.0030*b*(.6+.4*np.sin(Y*520+3*f)); c=mix(c,C(140,120,98),b*.6); c=mix(c,C(64,44,33),ss(.022,.009,q)*(1-b)*.5)
    finish(P,c,h,ro,me)
def sidetex(P): # a leg's flat cheek: playa mud dried on in a coat, torn off in places, washed down in dark runs, pitted near the gaps
    X,Y,s=P['X'],P['Y'],P['s']; dm=P['dm']; f=fb(X*12,Y*12,s,4); jag=fb(X*45,Y*45,s+2,3)-.5; hi=fb(X*95,Y*95,s+7,2); S,T=flow(P)
    c=mix(np.broadcast_to(C(92,74,58),X.shape+(3,)),C(106,80,58),ss(.42,.64,fb(X*5,Y*5,s+3,4))); c=c*(P['k']*(1+.3*(f-.5)+.2*(hi-.5)))[...,None]
    cov=fb(S*6.5,T*2.6,s+1,5,.55)+.05*jag+.55*(P['dust2']-.3)+.06*ss(.0,.12,dm); mud=ss(.455,.475,cov); pit=ss(.66,.72,fb(X*70,Y*70,s+8,2))*ss(.56,.47,cov); mud=mud*(1-pit)
    m=mix(np.broadcast_to(DUST*.84,X.shape+(3,)),DUST*np.array([.80,.77,.72]),ss(.35,.7,fb(X*4,Y*4,s+9,3))); m=m*(1+.14*(f-.5)+.08*(hi-.5))[...,None]; c=mix(c,m,mud*.80)
    run=ss(.56,.66,fb(S*30,T*1.7,s+4,3))*ss(.42,.6,fb(S*6,T*2,s+5,2)); c=mix(c,C(84,64,48),run*.55)
    hz=ss(.020,.0,dm+jag*.02); c=mix(c,C(74,52,40),hz*.6); edge=ss(.05,.0,np.abs(cov-.47))*.0
    h=warp(P,.008,3.6)+mud*.0009+(hi-.5)*.0002*mud+(f-.5)*.0004; ro=.66+.22*mud+.15*(f-.5)-.08*run; me=.30*(1-mud)*(1-hz); finish(P,c,h,ro,me)
def bartex(P): # a bar or square tube, unrolled; kind picks the metal
    X,Y,s=P['X'],P['Y'],P['s']; K=P['kind']; f=fb(X*16,Y*16,s,4); g=fb(X*3,Y*120,s+1,3); cl=fb(X*3.5,Y*12,s+2,4); pal={'pale':(C(192,182,156),C(154,136,108),C(128,82,54)),'rust':(C(140,88,54),C(108,72,50),C(172,112,66)),'steel':(C(140,126,106),C(110,92,74),C(112,70,48)),'black':(C(92,80,69),C(64,54,47),C(116,80,58)),'belt':(C(214,208,190),C(196,186,164),C(168,138,106)),'olive':(C(122,110,86),C(102,91,72),C(112,90,68))}[K]
    c=mix(np.broadcast_to(pal[0],X.shape+(3,)),pal[1],ss(.42,.70,cl)); c=c*(1+.22*(f-.5)+.16*(g-.5))[...,None]; ru=ss(.57,.68,fb(X*9,Y*30,s+3,4)*.7+fb(X*2,Y*3,s+4,2)*.3); c=mix(c,pal[2],ru*.75)
    we=0
    
    met={'pale':.55,'rust':.15,'steel':.65,'black':.6,'belt':.45,'olive':.60}[K]; h=(f-.5)*.0006+(g-.5)*.0002+warp(P,.0015,7); ro={'pale':.44,'rust':.72,'steel':.46,'black':.44,'belt':.42,'olive':.42}[K]+.28*(f-.5)+.3*ru
    if K=='belt': 
        dr=ss(.60,.70,fb(X*60,Y*6,s+8,3))*ss(.5,.7,fb(X*6,Y*2,s+9,2)); c=mix(c,C(120,88,58),dr*.5)
    if K=='olive': sc=ss(.0044,.0028,np.hypot((X/.105-np.round(X/.105))*.105,Y-.05)); c=mix(c,C(196,186,156),sc); h=h+.0015*sc
    finish(P,c,h,ro,met*(1-.85*ru)+.2*0)
def plate(P): # small cast and turned parts
    X,Y,s=P['X'],P['Y'],P['s']; f=fb(X*18,Y*18,s,4); c=np.broadcast_to(C(*P['rgb']),X.shape+(3,))*(1+.5*(f-.5))[...,None]; ru=ss(.58,.72,fb(X*8,Y*8,s+1,4))*P.get('ru',.5); c=mix(c,C(112,68,40),ru); finish(P,c,(f-.5)*.0005,P.get('rough',.45)+.3*(f-.5)+.3*ru,P.get('met',.7)*(1-.8*ru))
def rustplate(P):
    X,Y,s=P['X'],P['Y'],P['s']; f=fb(X*14,Y*14,s,5); c=mix(np.broadcast_to(C(168,84,30),X.shape+(3,)),C(112,54,26),ss(.35,.65,f)); c=mix(c,C(196,118,52),ss(.6,.75,fb(X*26,Y*9,s+2,3))*.5); finish(P,c,(f-.5)*.001,.78+.2*(f-.5),.1)
def led(P): # the speaker behind its pierced plate
    X,Y,s=P['X'],P['Y'],P['s']; q=.0066; r3=.8660254; j=np.floor(Y/(q*r3)+.5); x=X-(j%2)*q*.5; i=np.floor(x/q+.5); d=np.hypot(x-i*q,Y-j*q*r3); ho=ss(.00245,.00175,d); f=fb(X*20,Y*20,s,3); c=np.broadcast_to(C(206,190,150),X.shape+(3,))*(1+.3*(f-.5))[...,None]; c=mix(c,C(62,54,44),ho*.92); finish(P,c,-ho*.0012,.36+.2*(f-.5)+.3*ho,.70*(1-ho))
def gearface(P): # chain wheel: a dark rim ring bolted over a rust-red disc
    X,Y,s=P['X'],P['Y'],P['s']; r=np.hypot(X,Y); a=np.arctan2(Y,X); f=fb(X*14,Y*14,s,4); hi=fb(X*60,Y*60,s+3,2); inn=ss(.172,.168,r); c=mix(np.broadcast_to(C(92,80,68),X.shape+(3,)),C(112,62,44),inn); c=mix(c,C(74,58,48),ss(.5,.68,fb(X*7,Y*7,s+1,4))*.6); c=c*(1+.4*(f-.5)+.2*(hi-.5))[...,None]; c=mix(c,C(54,40,32),ss(.004,.0015,np.abs(r-.171))*.8)
    k=np.round(a/(pi/4)); b=np.hypot(r*np.cos(a-k*pi/4)-.200,r*np.sin(a-k*pi/4)); bo=ss(.0085,.006,b); c=mix(c,C(188,178,156),bo); c=mix(c,DUST*.85,ss(.5,.72,fb(X*9,Y*9,s+5,3))*.35)
    finish(P,c,(1-inn)*.002+bo*.003+(f-.5)*.0006,.62+.25*(f-.5),.35*(1-inn)+.3*bo)
# ---------- packing and painting
PAD=5
def pack(scale):
    L=[]
    for r in R: L.append((math.ceil(r['h']*r['d']*scale)+2*PAD,math.ceil(r['w']*r['d']*scale)+2*PAD,r))
    L.sort(key=lambda t:-t[0]*t[1]); F=[(0,0,N,N)]   # free rectangles, best fit by the short side
    for h,w,r in L:
        best=min(((min(fw-w,fh-h),y,x) for x,y,fw,fh in F if fw>=w and fh>=h),default=None)
        if best is None: return False
        _,y,x=best; r['x'],r['y'],r['pw'],r['ph'],r['D']=x,y,w,h,r['d']*scale; G=[]
        for fx,fy,fw,fh in F:
            if x>=fx+fw or x+w<=fx or y>=fy+fh or y+h<=fy: G.append((fx,fy,fw,fh)); continue
            if x>fx: G.append((fx,fy,x-fx,fh))
            if x+w<fx+fw: G.append((x+w,fy,fx+fw-x-w,fh))
            if y>fy: G.append((fx,fy,fw,y-fy))
            if y+h<fy+fh: G.append((fx,y+h,fw,fy+fh-y-h))
        G=list(set(G)); F=[g for g in G if not any(g!=o and g[0]>=o[0] and g[1]>=o[1] and g[0]+g[2]<=o[0]+o[2] and g[1]+g[3]<=o[1]+o[3] for o in G)]
    return True
def layout():
    lo,hi=.2,3.
    for _ in range(24):
        m=(lo+hi)/2
        if pack(m): lo=m
        else: hi=m
    pack(lo); print('ATLAS scale %.3f, %d patches'%(lo,len(R)),'px/m',sorted({round(r['D']) for r in R})); return lo
def uv(i,x,y):
    r=R[i]; return (r['x']+PAD+(x-r['x0'])*r['D'])/N, 1-(r['y']+PAD+(r['y0']+r['h']-y)*r['D'])/N
def paint_one(j):
    r=R[j]; xs=(np.arange(r['pw'])+.5-PAD)/r['D']+r['x0']; ys=r['y0']+r['h']-(np.arange(r['ph'])+.5-PAD)/r['D']; X,Y=np.meshgrid(xs,ys); c=np.zeros(X.shape+(3,)); n=c.copy(); n[:]=(.5,.5,1); o=c.copy(); o[:]=(1,.6,.3); c[:]=C(120,100,80)
    for part in r['parts']:
        P=dict(part); P['X'],P['Y']=(P['ox']-X,P['oy']-Y) if P['flip'] else (X-P['ox'],Y-P['oy']); k=np.ones(X.shape,bool)
        if P.get('tri'): k=np.minimum.reduce(edges(P))>-.0165
        if 'sd' in P: P['dm']=P['sd'](P['X'],P['Y'])
        P['paint'](P); H=P['hgt']; dx=np.gradient(H,axis=1)*r['D']; dy=-np.gradient(H,axis=0)*r['D']; q=np.sqrt(dx*dx+dy*dy+1); nn=np.stack([-dx/q,-dy/q,1/q],-1)*.5+.5; k=k[...,None]; c=np.where(k,P['col'],c); n=np.where(k,nn,n); o=np.where(k,np.stack([np.ones_like(X),P['ro']*np.ones_like(X),P['me']*np.ones_like(X)],-1),o)
    return [(np.clip(a,0,1)*255+.5).astype(np.uint8) for a in(c,n,o)]
def paint_all(path='tex/wpda'):
    import multiprocessing as mp
    A=[np.zeros((N,N,3),np.uint8) for _ in range(3)]; A[0][:]=(120,100,80); A[1][:]=(128,128,255); A[2][:]=(255,150,80)
    with mp.get_context('fork').Pool(4) as p:
        for r,q in zip(R,p.map(paint_one,range(len(R)),1)):
            for a,z in zip(A,q): a[r['y']:r['y']+r['ph'],r['x']:r['x']+r['pw']]=z
    for nm,a in zip(('_c','_n','_orm'),A): Image.fromarray(a).save(path+nm+'.png',compress_level=1)
# ---------- patches: what the model script asks for. enc() marks a corner as "patch i, x, y"; resolve() turns that into picture coordinates once all is packed
PT=[]; KEY={}; TR=[]; _s=[100]
def seed(): _s[0]+=97; return _s[0]
def patch(key,w,h,d,paint,x0=0,y0=0,**k):
    if key in KEY: return KEY[key]
    p=dict(paint=paint,ox=0,oy=0,flip=False,s=seed(),**k); region(w=w,h=h,d=d,x0=x0,y0=y0,parts=[p]); PT.append((R[-1],p)); KEY[key]=len(PT)-1; return KEY[key]
def tri(key,b,ax,h,d,paint,**k):
    if key in KEY: return KEY[key]
    p=dict(paint=paint,s=seed(),poly=[(0,0),(b,0),(ax,h)],tri=1,b=b,ax=ax,h=h,d=d,**k); TR.append(p); PT.append([None,p]); KEY[key]=len(PT)-1; return KEY[key]
def strips(maxw=3.9,g=.034):
    T=sorted(TR,key=lambda p:-p['h']); row=[]; 
    def side(p,y,H,left): # x of its left or right side at height y in the row
        b,ax,h=p['b'],p['ax'],p['h']
        if not p['flip']: t=min(1,y/h); return p['ox']+(ax*t if left else b+(ax-b)*t)
        t=min(1,(p['oy']-y)/h) if y<p['oy'] else 0; t=max(0,t); return p['ox']-((b+(ax-b)*t) if left else ax*t)
    def close(row):
        H=row[0]['h']; W=max(max(side(p,y,H,False) for y in(0,H)) for p in row); w=min(min(side(p,y,H,True) for y in(0,H)) for p in row); r=region(w=W-w+.03,h=H+.03,d=row[0]['d'],x0=w-.015,y0=-.015,parts=row)
        for q in PT:
            if any(q[1] is p for p in row): q[0]=R[r]
    for p in T:
        p['flip']=len(row)%2==1; H=row[0]['h'] if row else p['h']; p['ox']=0; p['oy']=H if p['flip'] else 0
        if row: q=row[-1]; p['ox']=max(side(q,y,H,False)-side(p,y,H,True) for y in np.linspace(0,H,9))+g
        if row and (max(side(p,y,H,False) for y in(0,H))>maxw or p['h']<H*.86 or p['d']!=row[0]['d']): close(row); row=[]; p['flip']=False; p['ox']=p['oy']=0
        row.append(p)
    close(row)
def resolve(u,v):
    i=np.floor(u/10).astype(int); x=u-i*10-3; y=v-1; U=np.empty(len(u)); W=np.empty(len(u))
    for k in np.unique(i):
        r,p=PT[k]; m=i==k; X,Y=(p['ox']-x[m],p['oy']-y[m]) if p['flip'] else (x[m]+p['ox'],y[m]+p['oy']); U[m]=(r['x']+PAD+(X-r['x0'])*r['D'])/N; W[m]=1-(r['y']+PAD+(r['y0']+r['h']-Y)*r['D'])/N
        q=max(r['x0']-X.min(),X.max()-r['x0']-r['w'],r['y0']-Y.min(),Y.max()-r['y0']-r['h'])
        if q>.012: print('OUT',[a for a,b in KEY.items() if b==k],round(q,3))
    return U,W
def polydist(V):
    V=[np.array(v) for v in V]
    def f(X,Y):
        d=9.
        for a,b in zip(V,V[1:]+V[:1]):
            e=b-a; L=e@e
            if L<1e-9: continue
            t=np.clip(((X-a[0])*e[0]+(Y-a[1])*e[1])/L,0,1); d=np.minimum(d,np.hypot(X-a[0]-t*e[0],Y-a[1]-t*e[1]))
        return d
    return f
def report():
    for r,p in PT: pass
    inv={v:k for k,v in KEY.items()}; seen={}
    for i,(r,p) in enumerate(PT): seen.setdefault(r['id'],[]).append(inv[i])
    for r in sorted(R,key=lambda r:-r['pw']*r['ph'])[:30]: print('%4dk %4dx%4d'%(r['pw']*r['ph']/1e3,r['pw'],r['ph']),str(seen[r['id']])[:130])
    print('sum',sum(r['pw']*r['ph'] for r in R)/N/N)
