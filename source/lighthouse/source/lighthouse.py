# Burnstream Point Lighthouse (Bruce Reuser, 2017). +x forward, +y left, metres. Scale: the beacon drum is 36 in, which puts the red lamp at 9.15 m (30 ft).
# Hexagon with points to front and back. Doors in the front left and back left faces, gates in the middle of both ends, driver at the front right, ladder off the back right.
from vic import *
from scipy.spatial import Voronoi
random.seed(17); np.random.seed(17)
def add(n,**k): M[n]=mat(n,**k)
add('bplstone',tex='stone_c.jpg',rough=.86,nor='stone_n.jpg'); add('bplperf',col=(.86,.86,.85),rough=.55,metal=.35); add('bplskin',col=(.84,.85,.85),rough=.46,metal=.5,nor='steel_n.jpg')
add('bplblack',col=(.03,.03,.033),rough=.45,metal=.3); add('bpllens',col=(.60,.62,.60),rough=.10,metal=0,emit=(1,1,1)); add('bplstrip',col=(.7,.7,.68),rough=.4,emit=(1,1,1)); add('bplwhite',col=(.9,.9,.88),rough=.3,emit=(1,.95,.85)); add('bplgel',col=(1,1,1),rough=.6)
b=B2(); I3=Matrix.Identity(3); ALU=(.86,.87,.87); BL=(1,1,1)
def box(m,x0,x1,y0,y1,z0,z1,col=(1,1,1),bev=.008,R=None): b.tint=col; b.box(m,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(abs(x1-x0),abs(y1-y0),abs(z1-z0)),R,bev); b.tint=(1,1,1)
def ln(p,q,r=.018,m='bplblack',col=BL,n=8): b.tint=col; b.tube(m,[p,q],r,n); b.tint=(1,1,1)
def path(ps,r,m='bplblack',col=BL,n=8): b.tint=col; b.tube(m,ps,r,n); b.tint=(1,1,1)
def hx(R,z,k): a=k*pi/3; return V((R*math.cos(a),R*math.sin(a),z))
def beam(m,p,q,w,h,up,col=(1,1,1),bev=.004): # square bar from p to q, h along up
    p,q,up=V(p),V(q),V(up); d=q-p; L=d.length; d/=L; s=up.cross(d).normalized(); u=d.cross(s); b.tint=col; b.box(m,(p+q)/2,(L,w,h),Matrix((d,s,u)).transposed(),bev); b.tint=(1,1,1)
L2,W2=2.62,1.22; ZS0,ZS1,ZD=.27,1.20,1.40; GAP=.27
WF,WR,TR,WR_=1.50,-1.70,.93,.45
for n,x,y in(('FL',WF,TR),('FR',WF,-TR),('RL',WR,TR),('RR',WR,-TR)): wheel(n,x,y,WR_,.36,rim=(.55,.50,.42))
empty('steer',(1.95,-.62,2.0))
# ---------- lift chassis, mostly hidden behind the stone
for y in(-.42,.42): box('bplblack',-2.4,2.4,y-.07,y+.07,.55,.85)
for x in(WF,WR): ln((x,-.8,WR_),(x,.8,WR_),.08); box('bplblack',x-.16,x+.16,-.2,.2,WR_-.16,WR_+.18)
box('bplblack',-1.1,1.0,-.75,.75,.62,1.15)
# ---------- stone panels: every pebble is its own dome, laid out like the river stones in the photos
STC=[(.42,.385,.34),(.33,.31,.285),(.25,.24,.235),(.155,.155,.17),(.50,.44,.37),(.34,.205,.14),(.40,.255,.175),(.27,.175,.145),(.55,.49,.42),(.38,.32,.26),(.20,.19,.195)]
def stones(o,d,w,z0,z1):
    o,d=V(o),V(d); nrm=d.cross(Z_); H=z1-z0; ax=1.0; A=w*H/(.178*.198); n=max(8,int(A)); w_=w/ax
    b.tint=(.27,.25,.22); q=[o+Z_*z0,o+d*w+Z_*z0,o+d*w+Z_*z1,o+Z_*z1]; b.add('bplgel',q,[(0,1,2,3)],None,False); b.add('bplblack',[p-nrm*.03 for p in q],[(3,2,1,0)],None,False)
    P=np.random.rand(n,2)*[w_,H]
    def vor(P):
        mir=np.vstack([P,P*[-1,1],P*[-1,1]+[2*w_,0],P*[1,-1],P*[1,-1]+[0,2*H]]); v=Voronoi(mir); return [v.vertices[v.regions[v.point_region[i]]] for i in range(len(P))]
    def cen(c):
        x,y=c[:,0],c[:,1]; x1,y1=np.roll(x,-1),np.roll(y,-1); k=x*y1-x1*y; a=k.sum()/2; return np.array([((x+x1)*k).sum(),((y+y1)*k).sum()])/(6*a)
    for it in range(4):
        C=vor(P); P=np.array([p+(cen(c)-p)*.7 for p,c in zip(P,C)])
    for p,c in zip(P,vor(P)):
        g=cen(c); c=c[np.argsort(np.arctan2(c[:,1]-g[1],c[:,0]-g[0]))]
        for k in range(2): c=np.vstack([[c[i]*.75+c[(i+1)%len(c)]*.25,c[i]*.25+c[(i+1)%len(c)]*.75] for i in range(len(c))])
        N=12; th=np.linspace(0,2*pi,N,endpoint=False); an=np.arctan2(c[:,1]-g[1],c[:,0]-g[0]); r=np.hypot(c[:,0]-g[0],c[:,1]-g[1]); r=np.interp(th,an,r,period=2*pi); r=np.maximum(.03,r*rr(.95,1.0)-.004); r=r*.80+.20*r.mean()*(1+.25*np.cos(2*(th-rr(0,3))))
        r=np.minimum(r,np.interp(th,an,np.hypot(c[:,0]-g[0],c[:,1]-g[1]),period=2*pi)*1.02); hh=rr(.028,.052); uo=(rr(0,1),rr(0,1)); tl=(rr(-.1,.1),rr(-.1,.1))
        vs=[];uv=[]
        for s,h in((1,-.004),(.99,.38),(.86,.74),(.55,.97)):
            for t,q in zip(th,r): u=(g[0]+q*s*math.cos(t)); v=g[1]+q*s*math.sin(t); vs.append(o+d*(u*ax)+Z_*(z0+v)+nrm*(hh*h*(1+tl[0]*math.cos(t)*2+tl[1]*math.sin(t)*2)+.004)); uv.append((uo[0]+u*1.3,uo[1]+v*1.3))
        vs.append(o+d*(g[0]*ax)+Z_*(z0+g[1])+nrm*(hh+.004)); uv.append((uo[0]+g[0]*1.3,uo[1]+g[1]*1.3)); fs=[]
        for k in range(3):
            for i in range(N): j=(i+1)%N; fs.append((k*N+i,k*N+j,(k+1)*N+j,(k+1)*N+i))
        for i in range(N): fs.append((3*N+i,3*N+(i+1)%N,4*N))
        c0=random.choice(STC); k=rr(.82,1.16); b.tint=tuple(x*k*rr(.96,1.04) for x in c0); b.add('bplstone',vs,fs,uv)
    b.tint=(1,1,1)
stones((-L2,-W2,0),(1,0,0),2*L2,ZS0,ZS1); stones((L2,W2,0),(-1,0,0),2*L2,ZS0,ZS1)
for s in(-1,1):
    stones(*(((L2,-W2,0),(0,1,0)) if s<0 else ((L2,GAP,0),(0,1,0))),W2-GAP,ZS0,ZS1); stones(*(((-L2,-GAP,0),(0,-1,0)) if s<0 else ((-L2,W2,0),(0,-1,0))),W2-GAP,ZS0,ZS1)
    for e in(-1,1): # inner cheeks of the gates
        x=e*L2; b.tint=(.27,.25,.22); q=[(x,s*GAP,ZS0),(x-e*.45,s*GAP,ZS0),(x-e*.45,s*GAP,ZS1),(x,s*GAP,ZS1)]; b.add('bplgel',q,[(0,1,2,3),(3,2,1,0)],None,False)
for z,h in((ZS0-.03,.03),(ZS1,.03)): # pale metal edging above and below the stone
    for s in(-1,1):
        box('alu',-L2-.03,L2+.03,s*(W2-.02),s*(W2+.065),z,z+h,ALU,.003)
        for e in(-1,1): box('alu',e*(L2-.02),e*(L2+.065),s*GAP,s*(W2+.065),z,z+h,ALU,.003)
# light ropes: yellow above, blue below (uv y picks the colour)
def rope(z,i):
    for s in(-1,1):
        P=[(-L2-.075,s*GAP,z),(-L2-.075,s*(W2+.075),z),(L2+.075,s*(W2+.075),z),(L2+.075,s*GAP,z)]; k=len(b.p.get('bplstrip',[[],[],[]])[2]); 
        for p,q in zip(P,P[1:]): b.tube('bplstrip',[p,q],.010,6)
        u=b.p['bplstrip'][2]
        for j in range(k,len(u)): u[j]=(u[j][0],i+.5)
rope(ZS1+.038,0); rope(ZS0-.038,1)
# ---------- deck
box('bplgel',-L2+.02,L2-.02,-W2+.02,W2-.02,ZD-.05,ZD-.01,(.34,.33,.31))
for s in(-1,1):
    box('bplblack',-L2,L2,s*(W2-.06),s*W2,ZS1+.03,ZD); 
    for e in(-1,1): box('bplblack',e*(L2-.06),e*L2,s*GAP,s*W2,ZS1+.03,ZD)
def lampdot(p,n,col,r=.035): b.tint=(.6,.6,.6); b.lathe('bplblack',p,n,[(0,r*1.35),(.012,r*1.3),(.014,r)],14); b.tint=(1,1,1); b.lathe('red' if col else 'glow',p,n,[(.010,r),(.024,r*.7),(.028,0)],12)
for s in(-1,1):
    lampdot((L2,s*(W2-.14),ZS1+.11),(1,0,0),0,.045); lampdot((L2,s*(GAP+.36),ZS1+.11),(1,0,0),1); lampdot((-L2,s*(W2-.14),ZS1+.11),(-1,0,0),1,.05); lampdot((-L2,s*(GAP+.2),ZS1+.11),(-1,0,0),1)
    for x,c in((L2-.35,0),(1.05,0),(-.55,1),(-L2+.15,1)): lampdot((x,s*W2,ZS1+.11),(0,s,0),c)
# rails, broken where the tower fills the deck
RT=ZD+1.02
def rail_(ps,mid=True):
    path([V((x,y,RT)) for x,y in ps],.021)
    path([V((x,y,ZD+.50)) for x,y in ps],.017)
    for x,y in ps: ln((x,y,ZD),(x,y,RT),.021)
Q=W2-.04; E=L2-.04
for s in(-1,1):
    rail_([(.86,s*Q),(E,s*Q),(E,s*(GAP+.03))]); rail_([(-.86,s*Q),(-E,s*Q),(-E,s*(GAP+.03))])
    ln((1.75,s*Q,ZD),(1.75,s*Q,RT),.018); ln((-1.75,s*Q,ZD),(-1.75,s*Q,RT),.018)
    # tall gate posts at the front, round loops at the back
    path([(E+.02,s*GAP,.72),(E+.02,s*GAP,ZD+1.16),(E-.40,s*GAP,ZD+1.16),(E-.52,s*GAP,ZD+.02)],.021)
    path([(-E-.03,s*GAP,.45)]+[(-E-.03+.19*(1-math.cos(t)),s*GAP,ZD+1.0+.19*math.sin(t)) for t in np.linspace(0,pi,11)]+[(-E+.45,s*GAP,ZD+.02)],.021)
for z in(.50,.78,1.06): ln((E+.02,-GAP,z),(E+.02,GAP,z),.016); ln((-E-.03,-GAP,z),(-E-.03,GAP,z),.016)
ln((E+.02,-GAP,.45),(E+.02,-GAP,.75),.021); ln((E+.02,GAP,.45),(E+.02,GAP,.75),.021)
# the big round lamp in the front gate
b.tint=(1.6,1.6,1.6); b.lathe('bplblack',(2.32,0,.92),(1,0,0),[(-.20,.10),(-.05,.22),(.02,.245),(.03,.225)],28); b.tint=(1,1,1); b.lathe('bplwhite',(2.33,0,.92),(1,0,0),[(.0,.225),(.03,.15),(.04,0)],28); empty('head_L',(2.44,.02,.92))
for s in(-1,1): # flood lamps on the front edge of the deck, mirrors at the corners
    for y in(.42,.78):
        b.tint=(.8,.8,.8); b.box('bplblack',(E-.02,s*y,ZD+.13),(.07,.19,.15),None,.01); box('bplwhite',E+.016,E+.022,s*y-.08,s*y+.08,ZD+.07,ZD+.19); ln((E-.03,s*y,ZD),(E-.03,s*y,ZD+.07),.012)
    box('bplblack',E+.02,E+.11,s*(W2+.02),s*(W2+.24),ZD+.42,ZD+.98,BL,.04); box('chrome',E+.012,E+.02,s*(W2+.05),s*(W2+.21),ZD+.47,ZD+.93); ln((E,s*Q,ZD+.36),(E+.05,s*(W2+.12),ZD+.44),.018)
# ---------- driver: seat and lever box at the front right
box('bplblack',1.42,1.88,-.92,-.46,ZD+.36,ZD+.48,BL,.05); b.tint=BL; b.box('bplblack',(1.38,-.69,ZD+.78),(.11,.46,.66),Matrix.Rotation(-.16,3,'Y'),.05); box('bplblack',1.52,1.78,-.80,-.58,ZD,ZD+.36)
box('bplgel',1.98,2.18,-.98,-.72,ZD,ZD+.62,(.30,.31,.32),.02)
for y in(-.92,-.85,-.78): ln((2.06,y,ZD+.62),(2.03,y,ZD+.82),.009,'chrome'); b.lathe('bplblack',(2.03,y,ZD+.80),(0,0,1),[(0,0),(.01,.02),(.03,.028),(.05,.02),(.06,0)],10)
# pump at the front left, cool boxes behind it and at the back
b.tint=(.55,.60,.66); b.lathe('bplgel',(1.62,.86,ZD+.24),(1,0,0),[(0,0),(.0,.12),(.36,.12),(.40,.09),(.44,.09),(.44,.17),(.56,.17),(.58,.10),(.66,.08),(.66,0)],20); b.lathe('bplgel',(2.12,.86,ZD+.32),(0,0,1),[(0,.06),(.16,.06),(.16,.09),(.20,.09),(.20,0)],14); b.tint=(1,1,1); box('bplblack',1.6,2.25,.74,.98,ZD,ZD+.07)
def cooler(x,y,w,d,h,c): box('bplgel',x-w/2,x+w/2,y-d/2,y+d/2,ZD,ZD+h*.80,c,.03); box('bplgel',x-w/2-.012,x+w/2+.012,y-d/2-.012,y+d/2+.012,ZD+h*.82,ZD+h,tuple(q*.9 for q in c),.025)
cooler(1.28,.92,.40,.36,.40,(.44,.43,.34)); cooler(-1.55,-.92,.44,.38,.42,(.20,.21,.22)); cooler(-2.05,-.92,.46,.38,.42,(.24,.25,.26)); cooler(-1.15,-.95,.32,.34,.40,(.36,.37,.36))
# ---------- tower
R0,R1,TZ0,TZ1=1.28,.80,ZD,5.62
def tw(k,z): return hx(R0+(R1-R0)*(z-TZ0)/(TZ1-TZ0),z,k)
def on(k,u,z,o=0): # point on face k, u 0..1 between its corners, o outwards
    p=tw(k,z).lerp(tw(k+1,z),u); n=(tw(k+1,z)-tw(k,z)).cross(tw(k,z+1)-tw(k,z)).normalized(); return p+n*o
def facequad(m,k,u0,u1,z0,z1,o=0,back=False):
    w=lambda z:(tw(k+1,z)-tw(k,z)).length; uf=lambda u,z:u(z) if callable(u) else u; v=[on(k,uf(u0,z0),z0,o),on(k,uf(u1,z0),z0,o),on(k,uf(u1,z1),z1,o),on(k,uf(u0,z1),z1,o)]
    uv=[((uf(u,z)-.5)*w(z),z) for u,z in((u0,z0),(u1,z0),(u1,z1),(u0,z1))]; b.add(m,v,[(3,2,1,0) if back else (0,1,2,3)],uv,False)
HZ=[TZ0+.02,4.52,TZ1]; DOOR=(3.42,.40) # door top, half width
for k in range(6):
    door=k in(0,2) # faces at 30 and 150 degrees
    wd=lambda z,k=k:(tw(k+1,z)-tw(k,z)).length
    ul=lambda z:.5-DOOR[1]*(1-.12*(z-TZ0))/wd(z); ur=lambda z:.5+DOOR[1]*(1-.12*(z-TZ0))/wd(z)
    if door:
        facequad('bplperf',k,0,ul,TZ0,DOOR[0]); facequad('bplperf',k,ur,1,TZ0,DOOR[0]); facequad('bplperf',k,0,1,DOOR[0],4.52)
        for u in(ul,ur): beam('bplskin',on(k,u(TZ0),TZ0,.01),on(k,u(DOOR[0]),DOOR[0],.01),.05,.035,on(k,.5,3,1)-on(k,.5,3),ALU)
        beam('bplskin',on(k,ul(DOOR[0])-.03,DOOR[0],.01),on(k,ur(DOOR[0])+.03,DOOR[0],.01),.05,.035,on(k,.5,3,1)-on(k,.5,3),ALU)
    else: facequad('bplperf',k,0,1,TZ0,4.52)
    facequad('bplperf',k,0,1,4.52,TZ1)
    n=on(k,.5,3,1)-on(k,.5,3)
    for z in(4.52,): 
        beam('bplskin',on(k,0,z,.006),on(k,1,z,.006),.06,.012,n,ALU)
        for i in range(9): b.tint=(.7,.7,.7); b.rivet('bplskin',on(k,.08+i*.105,z,.012),n,.011)
    for z in(4.10,2.95) if not door else(4.10,): beam('bplskin',on(k,.02,z,-.03),on(k,.98,z,-.03),.07,.04,n,(.6,.6,.61))   # frame rails showing through from inside
    beam('bplskin',on(k,.5,DOOR[0] if door else TZ0,-.03),on(k,.5,TZ1,-.03),.06,.04,n,(.6,.6,.61))
    beam('bplskin',on(k,0,TZ0+.03,.006),on(k,1,TZ0+.03,.006),.05,.02,n,ALU)
    # folded corner strips with bolts, one flat leg on each face
    for u0,u1,kk in((0,.085,k),(.915,1,k)):
        facequad('bplskin',kk,u0 if u0 else(lambda z:0),(lambda z,u=u1:min(1,.085/wd(z))) if not u0 else 1,TZ0,TZ1,.010) if not u0 else facequad('bplskin',kk,(lambda z:1-.085/wd(z)),1,TZ0,TZ1,.010)
    for sd in(0,1):
        for z in np.arange(TZ0+.25,TZ1-.1,.50): u=.055/wd(z); b.tint=(.75,.75,.75); b.rivet('bplskin',on(k,1-u if sd else u,z,.011),n,.012)
    ln(on(k,0,TZ0,.004),on(k,0,TZ1,.004),.014,'bplskin',ALU,6)
b.tint=(1,1,1)
# inside: bench seat, a little table and amber lamps low down, the lift mast
ln((0,0,ZD),(0,0,TZ1),.10,'bplblack',n=12)
box('bplblack',-.75,-.35,-.62,.30,ZD+.40,ZD+.47); box('bplblack',-.72,-.68,-.60,.28,ZD,ZD+.42); box('bplblack',-.42,-.38,-.60,.28,ZD,ZD+.42)
box('bplblack',.25,.65,-.70,-.30,ZD+.66,ZD+.70); ln((.45,-.5,ZD),(.45,-.5,ZD+.66),.03)
for p in((.82,-.55),(-.10,-.94)): box('bplgel',p[0]-.05,p[0]+.05,p[1]-.05,p[1]+.05,ZD+.18,ZD+.36,(.2,.15,.1),.01); box('glow',p[0]-.036,p[0]+.036,p[1]-.056,p[1]+.056,ZD+.20,ZD+.33)
# ---------- balcony
BZ,RB=5.72,1.41
def hexring(m,Ra,Rb,z,up,col=ALU):
    b.tint=col
    for k in range(6): v=[hx(Ra,z,k),hx(Ra,z,k+1),hx(Rb,z,k+1),hx(Rb,z,k)]; b.add(m,v,[(3,2,1,0) if up else (0,1,2,3)] if Rb>Ra else [(0,1,2,3)],[(p.x,p.y) for p in v],False)
    b.tint=(1,1,1)
def hexwall(m,Ra,z0,Rb,z1,out=True,col=ALU):
    b.tint=col
    for k in range(6): v=[hx(Ra,z0,k),hx(Ra,z0,k+1),hx(Rb,z1,k+1),hx(Rb,z1,k)]; b.add(m,v,[(0,1,2,3) if out else (3,2,1,0)],[(0,z0),(Ra,z0),(Ra,z1),(0,z1)],False)
    b.tint=(1,1,1)
hexring('bplperf',.80,RB-.03,BZ,True); hexwall('bplskin',RB,BZ-.10,RB,BZ+.03); hexring('bplskin',RB-.05,RB,BZ+.03,True); hexwall('bplskin',RB-.05,BZ-.10,RB-.05,BZ+.03,False)
for k in range(6): beam('bplskin',hx(.78,BZ-.05,k),hx(RB-.03,BZ-.05,k),.05,.07,(0,0,1),ALU); p,q=hx(.78,BZ-.04,k+.5),hx(RB*.866-.03,BZ-.04,k+.5); beam('bplskin',p,q,.04,.05,(0,0,1),ALU)
RZ=BZ+1.17
def gate(k,p,q,z): # the back right side of the rail opens onto the ladder
    if k!=3: ln(p,q,.020,'bplskin',ALU,8); return
    d=q-p; ln(p,p+d*.33,.020,'bplskin',ALU,8); ln(p+d*.67,q,.020,'bplskin',ALU,8)
for k in range(6):
    c=hx(RB-.02,BZ,k); ln(c,c+Z_*(RZ+.02-BZ),.026,'bplskin',ALU,8); b.tint=ALU; b.lathe('bplskin',c+Z_*(RZ+.02-BZ),(0,0,1),[(0,.03),(.012,.034),(.03,.018),(.05,.028),(.075,.02),(.085,0)],10); b.tint=(1,1,1)
    for z in(RZ,RZ-.37,RZ-.74): gate(k,hx(RB-.02,z,k),hx(RB-.02,z,k+1),z)
g=[hx(RB-.02,BZ,3).lerp(hx(RB-.02,BZ,4),u) for u in(.33,.67)]
for c in g: ln(c,c+Z_*(RZ+.05-BZ),.024,'bplskin',ALU,8)
# the ladder: one pole with stub rungs, held off the balcony by an arm
o=(g[0]+g[1])/2; od=V((o.x,o.y,0)).normalized(); lp=od*1.44; tz=RZ+.10
for c in(g[1],): path([c+Z_*(RZ+.03-BZ),V((lp.x,lp.y,0))+Z_*tz],.02,'bplskin',ALU)
beam('bplskin',(lp.x,lp.y,ZD),(lp.x,lp.y,tz+.01),.045,.045,od,ALU); sd=od.cross(Z_)
for i,z in enumerate(np.arange(ZD+.35,BZ-.05,.305)): beam('bplskin',V((lp.x,lp.y,z))-sd*.15,V((lp.x,lp.y,z))+sd*.15,.045,.03,(0,0,1),ALU); [beam('bplskin',V((lp.x,lp.y,z))+sd*s*.15-Z_*.02,V((lp.x,lp.y,z))+sd*s*.15+Z_*.045,.045,.012,sd,ALU) for s in(-1,1)]
# ---------- lantern room
RL=.86; PZ=BZ+.93
hexwall('bplskin',RL,BZ+.02,RL,PZ,col=(.62,.63,.64)); hexwall('bplskin',RL-.03,BZ+.02,RL-.03,PZ,False,(.5,.5,.5)); hexring('bplskin',RL-.10,RL+.01,PZ+.005,True); hexring('bplblack',.02,RL-.02,PZ-.02,True)
EZ,AZ=7.92,8.68; RE=.96
for k in range(6):
    ln(hx(RL-.02,BZ,k),hx(RL-.02,EZ+.06,k),.026,'bplskin',ALU,8); ln(hx(RE-.03,EZ+.01,k),V((0,0,AZ-.05)),.018,'bplskin',(.6,.6,.6),6)
    for z in(BZ+.1,PZ-.06):
        for u in np.linspace(.1,.9,6): b.tint=(.7,.7,.7); b.rivet('bplskin',hx(RL,z,k).lerp(hx(RL,z,k+1),u),(hx(1,0,k)+hx(1,0,k+1)),.010)
hexwall('bplskin',RE,EZ,.02,AZ,col=(.80,.81,.82)); hexwall('bplskin',RE-.01,EZ-.012,.02,AZ-.03,False,(.70,.70,.70)); hexwall('bplskin',RE,EZ-.05,RE,EZ); hexwall('bplskin',RE-.015,EZ-.05,RE-.015,EZ,False)
for k in range(6): ln(hx(RE,EZ,k),V((0,0,AZ)),.012,'bplskin',ALU,6)
ln((0,0,AZ-.05),(0,0,AZ+.34),.017,'bplskin',ALU); b.tint=ALU; b.lathe('bplskin',(0,0,AZ+.30),(0,0,1),[(0,.02),(.02,.055),(.05,.055),(.06,.05)],14); b.tint=(1,1,1); b.lathe('red',(0,0,AZ+.36),(0,0,1),[(0,.048),(.05,.048),(.085,.035),(.10,0)],16)
# twin air horns on the front left of the balcony
for i,(dy,L_,rb_) in enumerate(((0,.62,.085),(.17,.52,.075))):
    p=hx(RB,BZ+.10,0).lerp(hx(RB,BZ+.10,1),.34+dy*1.1); d=V((1,.12,0)).normalized(); b.tint=(1,1,1); b.lathe('chrome',p-d*.18,d,[(0,0),(0,.05),(.05,.055),(.07,.022),(L_*.55,.028),(L_*.85,.045),(L_*.97,rb_*.8),(L_,rb_),(L_-.01,rb_*.86),(L_*.8,.03),(L_*.8,0)],18); b.box('bplblack',p-d*.1-Z_*.05,(.12,.05,.06),None,.008)
empty('horn',(1.75,.55,BZ+.1))
b.make('body')
# ---------- the beacon: a 36 in DCB drum, a lens at both ends, turning on its post
BC=V((0,0,7.22)); e=empty('beacon',BC); w=B2(); r=.455; a=(1,0,0); G_=(.62,.60,.56)
w.tint=G_; prof=[(-.47,r*.93),(-.45,r*1.0),(-.41,r*1.02),(-.40,r*.985),(-.16,r*.985),(-.15,r*1.03),(-.11,r*1.03),(-.10,r*.985),(.10,r*.985),(.11,r*1.03),(.15,r*1.03),(.16,r*.985),(.40,r*.985),(.41,r*1.02),(.45,r*1.0),(.47,r*.93)]
w.lathe('bplskin',(0,0,0),a,prof,40)
for s in(-1,1):
    w.tint=(.75,.75,.73); w.torus('bplskin',(s*.475,0,0),a,r*.93,.016,40,6); w.torus('bplskin',(s*.515,0,0),a,r*.52,.012,32,6)
    k=len(w.p.get('bpllens',[[],[],[]])[2]); w.tint=(1,1,1); w.lathe('bpllens',(s*.47,0,0),(s,0,0),[(0,r*.93),(.022,r*.74),(.042,r*.52),(.055,r*.30),(.062,r*.12),(.064,0)],48)
    v,u=w.p['bpllens'][0],w.p['bpllens'][2]
    for j in range(k,len(u)): u[j]=(v[j][1]/r,v[j][2]/r)
    for i in range(10):
        t=i*pi/5+.2
        for x in(.40,): w.tint=(.4,.39,.37); w.box('bplblack',(s*x,math.cos(t)*r*1.03,math.sin(t)*r*1.03),(.09,.05,.03),Matrix.Rotation(t-pi/2,3,'X'),.006)
w.tint=(.5,.49,.47); w.lathe('bplskin',(0,0,r*.97),(0,0,1),[(0,.07),(.05,.07),(.07,.04),(.075,0)],14); w.lathe('bplskin',(0,0,-r-.14),(0,0,1),[(0,.05),(.10,.06),(.16,.16)],16)
w.make('beacon',parent=e)
b=B2(); b.tint=(.72,.72,.70); b.lathe('bplskin',(0,0,PZ-.02),(0,0,1),[(0,.30),(.05,.30),(.06,.26),(.0+BC.z-r-.14-PZ+.02,.24),(BC.z-r-.13-PZ+.02,.0)],24); b.make('post')
finish_('lighthouse')
