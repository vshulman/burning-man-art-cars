# Neverwas Haul, playa version. +x forward, +y port, metres
from vic import *
random.seed(9); b=B2()
CR=(.95,.86,.68); MV=(.47,.37,.35); BR=(.24,.17,.13); GOLD=(.72,.55,.27); IRON=(.13,.13,.14); GALV=(.50,.51,.53); VERD=(.42,.58,.50); GREY=(.42,.44,.47)
YG=1.15; YU=1.45; Z0,Z1,Z2,Z3=.80,3.18,3.32,5.50; XF,XR=1.12,-3.15
# ---------- ground floor: reddish planks held by black riveted straps
wp=Wall((XR,YG),(XF,YG),True); ws=Wall((XF,-YG),(XR,-YG),True); wr=Wall((XR,-YG),(XR,YG),True); wf=Wall((XF,YG),(XF,-YG),True)
for w,c in((wp,(0,1,0)),(ws,(0,-1,0)),(wr,(-1,0,0)),(wf,(1,0,0))): assert w.n.dot(V(c))>.9,(w.n,c)
P=lambda x:x-XR; S=lambda x:XF-x
door=op(P(.60),.95,.66,1.75,.09); cargo=(P(-1.70),P(-.25),1.92,3.02)
plank(b,wp,Z0,Z1,[door,cargo])
window(b,wp,P(.60),.95,.66,1.75,trim=IRON,rise=.33,glass=False,back=.9,sash=False,win=True,case=.09)
port=[(S(-2.55),2.50,.13)]; swin=(S(.35),S(-.15),2.05,2.60)
plank(b,ws,Z0,Z1,[swin]); rdoor=(.45,1.85,Z0,2.95); plank(b,wr,Z0,Z1,[rdoor]); plank(b,wf,Z0,Z1)
def hole(w,o,back,lit=True):
    a0,a1,z0,z1=o; b.tint=(.30,.17,.10)
    for v in([(a0,z0),(a1,z0)],[(a1,z0),(a1,z1)],[(a1,z1),(a0,z1)],[(a0,z1),(a0,z0)]): b.add('wood',[w.at(*v[0],.02),w.at(*v[1],.02),w.at(*v[1],-back),w.at(*v[0],-back)],[(0,1,2,3),(3,2,1,0)],smooth=False)
    b.tint=(1,1,1); quad(b,'win' if lit else 'dark',w,a0,a1,z0,z1,-back,None,[(.3,.2),(.7,.2),(.7,.75),(.3,.75)])
hole(wp,cargo,1.1); hole(ws,swin,.25); hole(wr,rdoor,1.5)
b.tint=(1,1,1); b.box('dark',(-1,0,2),(3.6,1.0,2.2))
# things inside the openings: brass pipes, crates, shelf
b.tint=(.5,.3,.18)
for i in range(4): b.box('wood',(-1.55+i*.36,.62,2.02+.05*(i%2)),(.30,.4,.25+.1*(i%2)),bev=.01)
for i in range(5): b.tube('brass',[(-2.55,-.45+i*.2,.8),(-2.55,-.45+i*.2,2.0+.15*math.sin(i*2))],.03,8)
# straps
for w in(wp,ws,wr,wf):
    for a in(.05,w.L-.05): strap(b,w,a,Z0,a,Z1,.11,.034,IRON)
for w,vs in((wp,[P(.12),P(-.17),P(-1.78)]),(ws,[S(.45),S(-.55),S(-1.95)]),(wr,[.40,1.90])):
    for a in vs: strap(b,w,a,Z0,a,Z1,.10,.032,IRON)
for w,z,a0,a1 in((wp,1.62,0,P(.12)),(wp,Z0+.05,0,wp.L),(wp,Z1-.05,0,wp.L),(ws,1.62,S(.45),ws.L),(ws,Z0+.05,0,ws.L),(ws,Z1-.05,0,ws.L),(wr,Z1-.06,0,wr.L)): strap(b,w,a0,z,a1,z,.10,.036,IRON)
# starboard: painted oval shield, brass porthole
b.tint=(.10,.07,.05); q=ws.at(S(-1.25),2.42,.03); b.X=None
b.grid('paint',[[q+ws.d*(math.cos(t)*r*.40)+Z_*(math.sin(t)*r*.47) for t in np.linspace(0,2*pi,33)[:-1]] for r in(.001,1)],close_v=True,smooth=False)
b.tint=GOLD
for r in(1.0,.70): b.tube('paint',[q+ws.n*.01+ws.d*(math.cos(t)*r*.40)+Z_*(math.sin(t)*r*.47) for t in np.linspace(0,2*pi,33)[:-1]],.016 if r==1 else .009,6,closed=True)
b.tint=(.30,.55,.68); b.grid('paint',[[q+ws.n*.012+ws.d*(math.cos(t)*r*.27)+Z_*(math.sin(t)*r*.32) for t in np.linspace(0,2*pi,25)[:-1]] for r in(.001,1)],close_v=True,smooth=False)
b.tint=GOLD
for k,(tx,sz,rad,up) in enumerate((('TRAVELING ACADEMY',.062,.33,1),('HOUSEHOLD SCIENCE',.062,.33,-1))):
    v,p=text(tx,sz,.004); b.add('paint',[q+ws.n*(.016+c[2])+ws.d*(math.sin(c[0]/rad*1.05)*(rad+up*c[1])*1.02)+Z_*(up*math.cos(c[0]/rad*1.05)*(rad+up*c[1])*1.20) for c in v],p,smooth=False)
b.tint=(.85,.8,.7); b.add('paint',[q+ws.n*.02+ws.d*x+Z_*z for x,z in((-.15,-.08),(.13,-.08),(.17,.0),(-.12,.0),(-.02,.0),(-.02,.20),(.12,.03))],[(0,1,2,3),(4,6,5)],smooth=False)
b.tint=(1,1,1)
def porthole(p,n,r,dome=True,col=None):
    n=V(n); b.torus('brass',p,n,r,.026,24,7); 
    for i in range(8): t=i*pi/4; u=n.orthogonal().normalized(); v_=n.cross(u); b.rivet('brass',V(p)+(u*math.cos(t)+v_*math.sin(t))*(r+.045)-n*.004,n,.014)
    b.lathe('brass' if dome else 'win',p,n,[(0,r),(.05*r/.13 if dome else .004,r*.75),(.075*r/.13 if dome else .006,r*.35),(.08*r/.13 if dome else .006,0)],24)
porthole(ws.at(S(-2.55),2.50,.03),ws.n,.13,False)
# chassis, rear platform
b.tint=(.09,.085,.08)
for y in(-.5,.5): b.box('steel',(-.7,y,.66),(6.4,.12,.18),bev=.02); b.tube('steel',[(2.2,y*.7,.62),(2.9,y*.4,1.35),(2.4,y*.8,1.70)],.05,8)
b.box('steel',(2.55,0,.42),(.14,1.5,.12)); b.box('steel',(2.75,0,1.0),(.16,.16,1.3))
for y in(-1,1): b.tube('steel',[(1.2,y*.9,.85),(2.75,y*.35,1.70)],.035,7); b.tube('steel',[(1.12,y*1.0,1.1),(2.0,y*.8,1.72)],.03,6); b.tube('steel',[(2.75,y*.1,.5),(2.35,y*.7,1.7)],.03,6)
for i in range(6): y=-.5+i*.2; b.tube('dark',[V(c) for c in cat([(1.15,y,1.4),(1.6,y+.1,1.05-.08*(i%3)),(2.2,y*.6,1.3),(2.7,y*.3,1.72)],6)],.014,5)
for x in(-3.0,-2.0,-1.0,0,1.0): b.box('steel',(x,0,.74),(.08,2.3,.08))
b.tint=(.34,.24,.17); 
for i in range(6): b.box('wood',(-3.24-i*.135,0,.74),(.125,2.3,.045),bev=.006)
b.tint=(.09,.085,.08); b.box('steel',(-3.6,0,.68),(.85,2.34,.05)); 
b.box('steel',(-.3,1.0,.45),(.5,.2,.25)); b.box('steel',(.6,-1.05,.5),(.6,.25,.3),bev=.03)
# ---------- upper floor
up=Wall((XR,YU),(XF,YU),True); us=Wall((XF,-YU),(XR,-YU),True); ur=Wall((XR,-YU),(XR,YU),True); uf=Wall((XF,YU),(XF,-YU),True)
b.tint=(.35,.25,.18); b.box('wood',((XF+XR)/2,0,(Z1+Z2)/2),(XF-XR,2*YU,Z2-Z1-.004),bev=.01); b.tint=(1,1,1)
def band(w,z,a0=0,a1=None,h=.13): # gilded frieze
    a1=w.L if a1 is None else a1; b.tint=(.40,.31,.19); bar(b,'paint',w,(a0+a1)/2,z,.03,a1-a0,.05,h); b.tint=GOLD; n=max(1,round((a1-a0)/.13))
    for i in range(n): c=w.at(a0+(i+.5)*(a1-a0)/n,z,.06); b.add('paint',[c+w.d*.05,c+Z_*.045,c-w.d*.05,c-Z_*.045,c+w.n*.018],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],smooth=False)
    for q in(-1,1): bar(b,'paint',w,(a0+a1)/2,z+q*h*.45,.06,a1-a0,.025,.018)
    b.tint=(1,1,1)
def eave(w,z,a0=0,a1=None):
    a1=w.L if a1 is None else a1; b.tint=MV; bar(b,'paint',w,(a0+a1)/2,z-.09,.02,a1-a0,.04,.16); n=max(1,round((a1-a0)/.17))
    for i in range(n+1):
        a=a0+(a1-a0)*i/n; b.tint=(.62,.50,.36); bar(b,'paint',w,a,z-.08,.075,.045,.11,.13); bar(b,'paint',w,a,z-.16,.05,.035,.06,.05)
    b.tint=VERD; bar(b,'matte',w,(a0+a1)/2,z+.02,.13,a1-a0+.1,.09,.06); b.tint=(1,1,1)
# port wall
pdoor=op(P(-.92),Z2+.05,.72,1.80); bay=(P(-.12),P(.95),Z2,Z3)
clap(b,up,Z2,Z3-.02,[pdoor,bay],CR,a0=.35); window(b,up,P(-.92),Z2+.05,.72,1.80,trim=MV,rise=.30,back=1.2,sash=False,glass=False)
band(up,Z2-.06,0,P(-.12)); band(up,Z2-.06,P(.95),up.L); eave(up,Z3,.4)
def baybox(xa,xb,y0,y1,z0,z1,sd,wins,cham=0,corbel=True,gable=True):
    # a bay standing out from a side wall; sd +1 port, -1 starboard
    A=[(xa,sd*y0),(xa+cham,sd*y1),(xb-cham,sd*y1),(xb,sd*y0)]; W=[Wall(A[i],A[i+1],sd>0) for i in range(3)]
    for i,w in enumerate(W):
        if w.n.dot(V((0,sd,0)) if i==1 else V(((-1,1)[i==2],0,0)))<0: W[i]=w=Wall(A[i],A[i+1],sd<0)
        o=[]; 
        for (k,a,wd) in wins:
            if k==i: o.append(op(a*w.L,z0+.62,wd,1.28,.07))
        clap(b,w,z0,z1-.02,o,CR)
        for (k,a,wd) in wins:
            if k==i: window(b,w,a*w.L,z0+.62,wd,1.28,trim=MV,rise=.13,back=.16,case=.07)
        b.tint=MV
        for a in(.03,w.L-.03): bar(b,'paint',w,a,(z0+z1)/2,.03,.075,.05,z1-z0)
        bar(b,'paint',w,w.L/2,z0+.50,.035,w.L,.05,.05); bar(b,'paint',w,w.L/2,z0+.03,.035,w.L,.06,.08); eave(w,z1)
    c=[V((*p,0)) for p in A]
    if corbel: 
        G=[]
        for k in range(7): t=k/6; s=1-t; y=y0+(y1-y0)*(1-t)**.6; G.append([V((A[0][0]+.05*t,sd*y0,z0-.55*t)),V((A[1][0]+.12*t,sd*max(y,y0),z0-.55*t)),V((A[2][0]-.12*t,sd*max(y,y0),z0-.55*t)),V((A[3][0]-.05*t,sd*y0,z0-.55*t))])
        b.tint=CR; b.grid('paint',G,smooth=False); b.tint=(1,1,1)
    else: b.tint=(.4,.3,.22); b.add('wood',[p+Z_*(z0) for p in c],[(0,1,2,3),(3,2,1,0)],smooth=False); [band(w,z0-.06) for w in W]
    return W
def gableroof(xa,xb,sd,y0,y1,z,h,over=.16):
    # small gable facing out from the wall, ridge running inwards
    m=(xa+xb)/2; Y=sd*(y1+over); I=sd*(y0-.75); a,c=xa-over,xb+over
    sheet(b,[(a,I,z),(a,Y,z),(m,Y,z+h),(m,I,z+h)],.3,VERD); sheet(b,[(c,Y,z),(c,I,z),(m,I,z+h),(m,Y,z+h)],.3,VERD)
    yf=sd*(y1+.03); b.tint=CR; b.add('paint',[(xa,yf,z),(xb,yf,z),(m,yf,z+h*.86)],[(0,1,2),(2,1,0)],smooth=False)
    b.tint=(.60,.46,.36)
    for p,q in(((a,Y,z),(m,Y,z+h)),((c,Y,z),(m,Y,z+h))):
        p,q=V(p),V(q); d=(q-p).normalized(); b.box('paint',(p+q)/2-Z_*.03,((q-p).length,.035,.10),Matrix((d,V((0,1,0)),d.cross(V((0,1,0))))).transposed(),.006)
        for i in range(7): k=p.lerp(q,(i+.5)/7)-Z_*.10; b.lathe('paint',k+V((0,-.012*sd,0)),(0,sd,0),[(0,.034),(.025,.034),(.026,0)],8)
    b.box('paint',(m,Y,z+h*.55),(.03,.035,h*.8)); b.box('paint',(m,Y,z+h*.30),((c-a)*.62,.035,.04)); b.tint=VERD; b.lathe('matte',(m,Y,z+h),(0,0,1),[(-.1,.03),(.06,.028),(.10,.05),(.15,.02),(.36,.004)],8); crest(b,(m,I+sd*.3,z+h),(m,Y-sd*.15,z+h))
baybox(-.12,.95,YU,1.86,Z2+.58,Z3,1,[(1,.5,.62)]); gableroof(-.12,.95,1,YU,1.86,Z3+.03,.62)
b.tint=CR; quad(b,'paint',up,P(-.12),P(.95),Z2,Z2+.6,.004); band(up,Z2-.06,P(-.12),P(.95))
# port balcony
b.tint=(.36,.26,.19); b.box('wood',(-.95,1.75,Z2-.03),(1.72,.64,.09),bev=.01); b.tint=(1,1,1); w=Wall((-1.81,2.07),(-.09,2.07),True); band(w,Z2-.04)
for p,q in(((-1.80,2.05),(-.10,2.05)),((-1.80,1.47),(-1.80,2.05)),((-.10,1.90),(-.10,2.05))): rail(b,(*p,Z2+.02),(*q,Z2+.02),1.0)
b.tint=IRON
for x in(-1.7,-.2):
    C=[V((x,YG+.04,2.55)),V((x,YG+.10,2.9)),V((x,1.55,3.12)),V((x,2.0,3.22))]; b.tube('steel',[V(c) for c in cat(C,6)],.028,7); b.tube('steel',[(x,YG+.05,2.55),(x,YG+.05,3.2)],.028,6); scroll(b,V((x,YG+.28,3.04)),V((0,1,0)),Z_,.10,'steel',.012)
b.tint=(1,1,1)
# starboard wall: window, door at the head of the stairs, big double bay, corner bay
sd=op(S(.13),Z2+.05,.46,1.72); sw=op(S(.76),Z2+.62,.40,1.28); bayB=(S(-.14),S(-1.95),Z2,Z3); 
clap(b,us,Z2,Z3-.02,[sd,sw,bayB],CR); window(b,us,S(.13),Z2+.05,.46,1.72,trim=MV,rise=.18,back=1.0,sash=False,glass=False); window(b,us,S(.76),Z2+.62,.40,1.28,trim=MV,rise=.12,back=.16)
baybox(-.14,-1.95,YU,1.86,Z2,Z3,-1,[(1,.29,.54),(1,.71,.54)],cham=0,corbel=False); band(us,Z2-.06,0,S(-.14)); band(us,Z2-.06,S(-1.95),us.L); eave(us,Z3)
baybox(-2.55,-3.50,YU-.25,1.80,Z2,Z3,-1,[(1,.5,.50)],cham=-0,corbel=False)
rw=Wall((-3.5,-(YU-.25)),(-3.10,-(YU-.25)),True); rw=rw if rw.n.y>0 else Wall((-3.5,-(YU-.25)),(-3.10,-(YU-.25))); clap(b,rw,Z2,Z3+.1,[],CR); b.tint=(.4,.3,.22); b.box('wood',(-3.3,-1.45,Z2-.03),(.45,.6,.06)); b.tint=(1,1,1)
def hip(xa,xb,sd,y0,y1,z,h):
    o=.17; a,c=sorted((xa,xb)); a-=o; c+=o; Y=sd*(y1+o); I=sd*(y0-.7); r=.42; m0,m1=a+r*1.35,c-r*1.35
    if m0>m1: m0=m1=(a+c)/2
    yt=sd*(y1-.40); sheet(b,[(a,Y,z),(c,Y,z),(m1,yt,z+h),(m0,yt,z+h)],.3,VERD); sheet(b,[(a,I,z),(a,Y,z),(m0,yt,z+h),(m0,I,z+h)],.3,VERD); sheet(b,[(c,Y,z),(c,I,z),(m1,I,z+h),(m1,yt,z+h)],.3,VERD); b.tint=(.34,.55,.45)
    for p,q in(((a,Y,z),(m0,yt,z+h)),((c,Y,z),(m1,yt,z+h))): b.tube('matte',[p,q],.026,6)
    b.add('matte',[(m0,I,z+h),(m0,yt,z+h),(m1,yt,z+h),(m1,I,z+h)],[(0,1,2,3),(3,2,1,0)],smooth=False)
hip(-.14,-1.95,-1,YU,1.86,Z3+.03,.62); gableroof(-3.50,-2.55,-1,YU-.25,1.80,Z3+.03,.58)
# front wall above the nose, zinc with a glowing porthole
b.tint=GREY; quad(b,'alu',uf,0,uf.L,Z2,6.28,.01); quad(b,'alu',uf,0,uf.L,Z2,6.28,-.03)
for a in(.05,1.0,1.9,uf.L-.05): strap(b,uf,a,4.35,a,6.2,.07,.02,(.26,.28,.30))
porthole(uf.at(.42,5.0,.03),uf.n,.20,False)
# rear wall
clap(b,ur,Z2,4.15,[],CR); b.tint=GREY; quad(b,'alu',ur,0,ur.L,4.15,6.1,.01); strap(b,ur,0,4.18,ur.L,4.18,.08,.02,(.4,.32,.32)); strap(b,ur,0,5.55,ur.L,5.55,.08,.02,(.26,.28,.30)); porthole(ur.at(1.38,4.88,.03),ur.n,.26); band(ur,Z2-.06)
# ---------- roof: steep skirts up to a flat deck
RT=6.26
for s in(-1,1): sheet(b,[(XF+.12,s*(YU+.17),Z3+.03),(XR-.05,s*(YU+.17),Z3+.03),(XR-.05,s*.80,RT),(XF+.12,s*.80,RT)],.42,(.47,.55,.53))
b.tint=(.30,.24,.20); b.box('wood',((XF+XR)/2,0,RT),(XF-XR+.12,1.66,.06),bev=.01); b.tint=GREY
for s in(-1,1): crest(b,(XF+.05,s*.82,RT+.03),(-2.1,s*.82,RT+.03),(.32,.50,.42),.16,.08)
b.tint=(.20,.22,.24); b.box('steel',(-2.55,-.25,6.55),(.95,1.15,.62),bev=.02); b.tint=(1,1,1)
b.tube('black',[(-1.9,-.72,RT),(-1.9,-.72,7.05)],.025,7); b.lathe('glow',(-1.9,-.72,7.05),(0,0,1),[(0,.05),(.02,.075),(.17,.09),(.18,.0)],8); b.lathe('black',(-1.9,-.72,7.22),(0,0,1),[(0,.12),(.08,.05),(.16,.012),(.2,0)],8)
for i in range(4): t=i*pi/2; b.tube('black',[(-1.9+.08*math.cos(t),-.72+.08*math.sin(t),7.05),(-1.9+.10*math.cos(t),-.72+.10*math.sin(t),7.23)],.008,4)
# ---------- turret
tc=V((-3.0,1.22,0)); r=.58; N=36
def ring(z,r_): return [tc+V((math.cos(2*pi*i/N)*r_,math.sin(2*pi*i/N)*r_,z)) for i in range(N)]
for i in range(N): # white boards standing upright
    a0,a1=2*pi*i/N+.012,2*pi*(i+1)/N-.012; k=rr(.72,1.06); g=rr(0,.16); b.tint=(.80*k-g*.6,.78*k-g*.55,.73*k-g*.5); q=[tc+V((math.cos(a)*r,math.sin(a)*r,z)) for a,z in((a0,3.12),(a1,3.12),(a1,5.62),(a0,5.62))]; b.add('paint',q,[(0,1,2,3)],[(i*.13,.0),(i*.13+.12,0),(i*.13+.12,2.0),(i*.13,2.0)],smooth=False)
b.tint=(.10,.09,.08); b.lathe('dark',tc,(0,0,1),[(3.12,r-.006),(5.62,r-.006)],N)
b.tint=(.28,.20,.16); b.lathe('wood',tc,(0,0,1),[(2.99,0),(2.99,r+.06),(3.20,r+.06),(3.20,r-.02)],N)
b.tint=GREY; b.lathe('alu',tc,(0,0,1),[(5.55,r+.02),(5.62,r+.04),(6.62,r+.03),(6.66,r+.07),(6.74,r+.07),(6.76,r)],N)
b.tint=(.42,.22,.16)
for z in(5.66,6.10,6.58):
    for i in range(24): t=2*pi*i/24; n=V((math.cos(t),math.sin(t),0)); b.rivet('steel',tc+n*(r+.032)+Z_*z,n,.018)
for i in range(6): t=2*pi*i/6+.3; n=V((math.cos(t),math.sin(t),0)); [b.rivet('steel',tc+n*(r+.032)+Z_*(5.7+k*.1),n,.015) for k in range(9)]
b.tint=(.52,.60,.55); b.lathe('matte',tc,(0,0,1),[(6.74,r+.01),(6.90,r*.97),(7.05,r*.84),(7.18,r*.60),(7.26,r*.32),(7.29,0)],24); b.tint=(1,1,1)
for i in range(8): t=2*pi*i/8; b.tint=(.40,.50,.45); b.tube('matte',[tc+V((math.cos(t)*q,math.sin(t)*q,z)) for z,q in((6.76,r+.02),(6.9,r*.985),(7.05,r*.855),(7.18,r*.615),(7.27,r*.3))],.012,5)
b.tint=(1,1,1); porthole(tc+V((math.cos(1.75)*(r+.03),math.sin(1.75)*(r+.03),6.12)),(math.cos(1.75),math.sin(1.75),0),.19,False)
for t in(2.55,): # tall narrow window
    n=V((math.cos(t),math.sin(t),0)); u=V((math.sin(t),-math.cos(t),0)); c=tc+n*(r*.985); w=Wall((c-u*.5)[:2],(c+u*.5)[:2]); w=w if w.n.dot(n)>0 else Wall((c-u*.5)[:2],(c+u*.5)[:2],True); window(b,w,.5,4.15,.30,1.05,trim=MV,rise=.10,back=.02,case=.06,o=.03)
b.tint=GALV # hooked cowl
C=[V(c) for c in cat([(0,0,6.95),(-.05,.05,7.25),(-.28,.18,7.42),(-.52,.32,7.40)],6)]; b.tube('steel',[tc+V((c.x,c.y,c.z)) for c in C],list(np.linspace(.15,.19,len(C))),16,cap=False); e=(C[-1]-C[-2]).normalized(); b.lathe('steel',tc+C[-1],e,[(0,.19),(.10,.27),(.12,.27),(.11,.25),(.0,.16),(-.1,.0)],18); b.tint=(1,1,1)
b.tube('black',[tc+V((0,0,7.2)),tc+V((0,0,8.35))],.018,7); b.lathe('brass',tc+V((0,0,8.35)),(0,0,1),[(0,.0),(.0,.035),(.06,.03),(.09,0)],8)
G=[[tc+V((-.03-u*.95,.10*math.sin(u*5+v)*u+.12*u,8.25-v*.62-.10*u+.05*math.sin(u*4))) for v in np.linspace(0,1,6)] for u in np.linspace(0,1,14)]; b.tint=(.06,.36,.20); b.grid('cloth' if 'cloth' in M else 'paint',G); b.tint=(1,1,1)
# ---------- stairs up the starboard side
a,c=V((1.42,-1.80,1.72)),V((.02,-1.80,Z2-.02)); d=c-a; n=9; b.tint=(.62,.36,.16)
for y in(-1.50,-2.08):
    o=V((0,y+1.80,0)); D=d.normalized(); b.box('wood',(a+c)/2+o-Z_*.05,(d.length+.1,.05,.24),Matrix((D,V((0,1,0)),D.cross(V((0,1,0))))).transposed(),.006)
for i in range(n): p=a+d*(i+.5)/n; b.box('wood',p+Z_*.02,(.25,.60,.035),bev=.006)
o=V((0,-.28,0)); b.box('wood',(a+c)/2+o+Z_*.80,(d.length+.1,.07,.07),Matrix((D,V((0,1,0)),D.cross(V((0,1,0))))).transposed(),.01)
for i in range(17):
    p=a+d*(i+.5)/17+o; b.lathe('wood',p,(0,0,1),[(0,.022),(.16,.022),(.24,.040),(.38,.018),(.52,.040),(.60,.022),(.78,.022)],7)
for p in(a+o,c+o): b.box('wood',p+Z_*.45,(.10,.10,1.0),bev=.01); b.lathe('wood',p+Z_*.95,(0,0,1),[(0,.03),(.05,.065),(.11,.05),(.14,0)],10)
b.box('wood',(-.02,-1.79,Z2-.04),(.36,.62,.07)); b.tint=(1,1,1)
# ---------- the trolley nose
NP=[(1.95,1.17),(2.62,1.04),(3.02,.45),(3.02,-.45),(2.62,-1.04),(1.95,-1.17)]; F0,F1,F2,F3=1.80,2.72,4.05,4.28
b.tint=(.16,.13,.11); fl=[(1.05,1.2)]+[(p[0]+.05,p[1]*1.04) for p in NP]+[(1.05,-1.2)]
def slab(m,pts,z0,z1):
    k=len(pts); v=[V((*p,z0)) for p in pts]+[V((*p,z1)) for p in pts]; b.add(m,v,[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)],smooth=False); b.add(m,v,[tuple(range(k))[::-1],tuple(range(k,2*k))]+[((i+1)%k,(i+1)%k+k,i+k,i) for i in range(k)],smooth=False)
slab('steel',fl,F0-.12,F0)
rf=[V((*p,0)) for p in [(1.05,1.30),(1.95,1.36),(2.45,1.28),(2.85,1.0),(3.10,.62),(3.22,.2),(3.22,-.2),(3.10,-.62),(2.85,-1.0),(2.45,-1.28),(1.95,-1.36),(1.05,-1.30)]]
b.tint=(.30,.22,.18); slab('wood',[p[:2] for p in rf],F2+.06,F3-.03); b.tint=(.20,.20,.20); slab('steel',[(p.x*.985+.02,p.y*.97) for p in rf],F3-.03,F3+.02); b.tint=(.36,.27,.21)
for i in range(len(rf)-1): b.tube('wood',[rf[i]+Z_*(F2+.09),rf[i+1]+Z_*(F2+.09)],.035,6)
b.tint=(1,1,1)
for i in range(5):
    w=Wall(NP[i],NP[i+1],False); mid=(V((*NP[i],0))+V((*NP[i+1],0)))/2-V((2.0,0,0)); w=w if w.n.dot(mid)>0 else Wall(NP[i],NP[i+1],True); L=w.L
    b.tint=(.78,.73,.62); quad(b,'paint',w,0,L,F0,F1,0); quad(b,'paint',w,0,L,F0,F1,-.03); b.tint=(.62,.55,.44)
    for a in(.045,L-.045): bar(b,'paint',w,a,(F0+F1)/2,.02,.09,.04,F1-F0); 
    for z in(F0+.05,F1-.05): bar(b,'paint',w,L/2,z,.022,L,.045,.10)
    k=.17; 
    for z in(2.03,2.50): bar(b,'paint',w,L/2,z,.03,2*k+.05,.025,.04)
    for s in(-1,1): bar(b,'paint',w,L/2+s*k,2.265,.03,.04,.025,.47)
    b.tint=GOLD; c=w.at(L/2,2.265,.02)
    for sx in(-1,1):
        for sz in(-1,1): scroll(b,c+Z_*sz*.075+w.d*sx*.035,w.d*sx,Z_*sz,.055,'brass',.010,1.2)
    b.lathe('brass',c,w.n,[(0,.03),(.02,.022),(.03,0)],10); b.tint=(.35,.33,.31)
    for j in range(max(2,int(L/.16))): b.rivet('steel',w.at((j+.5)*L/max(2,int(L/.16)),F0+.05,.046),w.n,.013); b.rivet('steel',w.at((j+.5)*L/max(2,int(L/.16)),F1-.05,.046),w.n,.013)
    # window: posts, sash bar, arched head
    b.tint=BR
    for a in(.05,L-.05): bar(b,'wood',w,a,(F1+F2)/2,0,.10,.10,F2-F1+.05)
    window(b,w,L/2,F1+.06,L-.19,F2-F1-.12,trim=BR,rise=.12,win=False,case=.05)
    bar(b,'wood',w,L/2,F2+.02,.0,L,.10,.10); b.tint=(1,1,1)
# side doors of the nose with riveted iron half drums
for s in(-1,1):
    G=[[V((1.10+.88*t,s*(1.14+.32*math.sin(pi*(.12+.88*t*.92))),z)) for z in(F0-.05,F0+.02,F1-.02,F1+.03)] for t in np.linspace(0,1,15)]; b.tint=(.42,.44,.47); b.grid('alu',G); b.tint=(.30,.22,.19)
    for t in range(15):
        for z in(F0+.04,F1-.05): p=G[t][0]; q=G[min(t+1,14)][0]-G[max(t-1,0)][0]; nn=V((-q.y,q.x,0)).normalized(); nn=nn if nn.y*s>0 else -nn; b.rivet('steel',(p.x,p.y,z)+nn*.0 if False else V((p.x,p.y,z)),nn,.017)
    b.tint=IRON; b.tube('black',[g[-1] for g in G],.024,7); b.tint=(.3,.24,.2); b.add('steel',[V((1.1,s*1.1,F0-.02))]+[g[1] for g in G]+[V((1.98,s*1.1,F0-.02))],[tuple(range(17)),tuple(range(17))[::-1]],smooth=False)
    b.tint=BR
    for x in(1.16,1.90): b.box('wood',(x,s*1.17,3.0),(.10,.10,2.45),bev=.01)
    b.box('wood',(1.53,s*1.17,4.0),(.8,.09,.16)); 
    for q in(-1,1): b.add('wood',[(1.53+q*.32,s*1.17,3.92),(1.53+q*.05,s*1.17,3.92),(1.53+q*.32,s*1.17,3.62)],[(0,1,2),(2,1,0)],smooth=False)
    b.tint=(1,1,1); b.lathe('glow',(1.98,s*1.30,3.45),(0,0,1),[(0,.03),(.02,.055),(.15,.055),(.17,.02)],10); b.lathe('brass',(1.98,s*1.30,3.62),(0,0,1),[(0,.08),(.05,.03),(.09,.0)],10); b.tube('brass',[(1.98,s*1.18,3.75),(1.98,s*1.30,3.75),(1.98,s*1.30,3.66)],.009,5); b.lathe('brass',(1.98,s*1.30,3.40),(0,0,1),[(0,.05),(.03,.06),(.04,.03)],10)
    # port side iron steps
    if s>0:
        b.tint=(.35,.07,.05)
        for i in range(4): b.box('wood',(1.16,1.52+i*.02,1.55-i*.26),(.55,.24,.045)); 
        b.tint=IRON
        for x in(.90,1.42): b.tube('steel',[(x,1.40,1.75),(x,1.62,.66)],.022,6)
b.tint=(1,1,1)
# inside the command deck
b.tint=(.40,.27,.17); slab('wood',[(1.12,1.1),(1.95,1.1),(2.58,.98),(2.95,.4),(2.95,-.4),(2.58,-.98),(1.95,-1.1),(1.12,-1.1)],F0,F0+.03); b.tint=(.30,.42,.34); b.box('paint',(1.16,.35,2.85),(.03,.66,1.95)); b.tint=(1,1,1)
b.box('leather',(1.62,0,2.32),(.44,.6,.12),bev=.05); b.box('leather',(1.42,0,2.68),(.10,.6,.62),bev=.05); b.box('dark',(1.62,0,2.05),(.3,.4,.42)); empty('seat',(1.72,0,3.12))
b.tint=(.45,.28,.16); b.box('wood',(2.62,0,2.3),(.3,1.3,.9),bev=.02); b.tint=(1,1,1)
for i in range(5): b.lathe('brass',(2.46,-.48+i*.24,2.60),(-1,0,0),[(0,.085),(.03,.085),(.032,.07),(.02,0)],18); b.lathe('knob' if 0 else 'chrome',(2.445,-.48+i*.24,2.60),(-1,0,0),[(0,.06),(.004,0)],14)
b.lathe('glow',(1.75,.0,3.80),(0,0,1),[(0,.0),(.0,.06),(.06,.085),(.12,.06),(.14,.02)],14); b.tube('brass',[(1.75,0,3.94),(1.75,0,4.08)],.01,5); b.lathe('brass',(1.75,0,3.92),(0,0,1),[(0,.14),(.07,.03)],14)
st=empty('steer',(2.30,0,2.95)); w=B2(); ax=V((-.97,0,.22)).normalized(); w.torus('leather' if 0 else 'brass',(0,0,0),ax,.30,.018,32,7); w.torus('brass',(0,0,0),ax,.10,.02,18,7); q=ax.orthogonal().normalized(); z=ax.cross(q)
w.tint=(.55,.32,.16)
for i in range(8): t=i*pi/4; k=q*math.cos(t)+z*math.sin(t); w.tube('wood',[k*.05,k*.22,k*.33,k*.40,k*.45],[.014,.018,.012,.022,.012],7)
w.make('steer',parent=st); b.tube('brass',[(2.30,0,2.95),(2.55,0,2.88)],.03,8)
# curved name board
b.tint=(.07,.06,.055); cx=1.98; R=1.17; A=.98
G=[[V((cx+math.cos(t)*R,math.sin(t)*R*.97,z)) for z in(4.31,4.66)] for t in np.linspace(-A,A,25)]; b.grid('paint',G,smooth=True); b.grid('paint',G,flip=True); b.tint=GOLD
for z in(4.31,4.66): b.tube('paint',[V((cx+math.cos(t)*(R+.01),math.sin(t)*(R+.01)*.97,z)) for t in np.linspace(-A,A,25)],.016,6)
v,p=text('NEVERWAS HAUL',.25,.012); k=max(abs(c[0]) for c in v); f=.60*A*R/k
b.add('paint',[V((cx+math.cos(c[0]*f/R)*(R+.014+c[2]),math.sin(c[0]*f/R)*(R+.014+c[2])*.97,4.485+c[1])) for c in v],p,smooth=False); b.tint=(1,1,1)
# searchlight, telescope and bell on the nose roof
b.tube('black',[(2.2,.45,4.3),(2.2,.45,4.75)],.02,6); b.lathe('steel',(2.10,.45,4.92),(1,0,.1),[(0,0),(.02,.12),(.16,.19),(.22,.20)],20); b.lathe('chrome',(2.10,.45,4.92),(1,0,.1),[(.05,0),(.10,.12),(.21,.19)],20); 
b.tube('brass',[(2.15,-.42,4.62),(2.75,-.42,4.80)],[.045,.07],10); b.tube('brass',[(1.95,-.42,4.56),(2.15,-.42,4.62)],.03,8)
for t in(0,2.1,4.2): b.tube('brass',[(2.35,-.42,4.66),(2.35+.2*math.cos(t),-.42+.2*math.sin(t),4.3)],.012,5)
# floodlights on brackets
for s in(-1,1):
    q=V((3.36,s*.86,2.10)); b.tint=IRON; b.tube('steel',[(2.8,s*.7,1.76),(3.36,s*.86,1.78),(3.36,s*.86,1.92)],.028,7); b.tint=(1,1,1); b.lathe('dark',q-V((.16,0,0)),(1,0,0),[(0,0),(.0,.10),(.06,.15),(.30,.165),(.38,.18),(.38,.155),(.30,.14)],22); b.lathe('glow',q+V((.12,0,0)),(1,0,0),[(0,.145),(.025,.11),(.035,0)],20); empty('head_'+('L' if s>0 else 'R'),q+V((.22,0,0)))
    for a in range(5): b.tube('dark',[q+V((-.02+a*.05,-.17,0)),q+V((-.02+a*.05,.0,.172)),q+V((-.02+a*.05,.17,0))],.008,4)
# smokestack and the two ventilators
b.tint=(.15,.16,.18); b.lathe('steel',(.80,0,0),(0,0,1),[(6.1,.24),(6.12,.18),(6.95,.17),(7.0,.20),(7.04,.17),(7.28,.36),(7.42,.37),(7.68,.24)],24)
b.tint=(.40,.27,.20); b.lathe('steel',(.80,0,0),(0,0,1),[(7.28,.365),(7.30,.385),(7.40,.385),(7.42,.37)],24)
for i in range(10): t=2*pi*i/10; n=V((math.cos(t),math.sin(t),0)); u=V((-n.y,n.x,0)); c=V((.80,0,7.66))+n*.245; b.add('steel',[c-u*.07,c+u*.07,c+n*.05+Z_*.15],[(0,1,2),(2,1,0)],smooth=False)
b.tint=(.02,.02,.02); b.lathe('dark',(.80,0,0),(0,0,1),[(7.5,0),(7.52,.28)],20); empty('stack',(.80,0,7.8))
b.tint=(.15,.16,.18); b.lathe('steel',(1.42,0,0),(0,0,1),[(4.3,.20),(4.34,.17),(6.35,.16)],20); b.tube('steel',[(1.42,0,6.25),(1.25,0,6.5),(.80,0,6.55)],.15,16)
for s in(-1,1):
    b.tint=(.62,.62,.60); C=[V(c) for c in cat([(1.55,s*.50,4.3),(1.55,s*.50,5.45),(1.60,s*.51,5.72),(1.80,s*.53,5.88),(1.98,s*.55,5.92)],7)]; k=len(C); b.tube('alu',C,[.13]*(k-9)+list(np.linspace(.135,.24,9)),20,cap=False); e=(C[-1]-C[-2]).normalized(); b.lathe('alu',C[-1],e,[(0,.24),(.10,.33),(.16,.40),(.17,.40)],26); b.tint=(.20,.13,.10); b.lathe('rust',C[-1],e,[(.165,.395),(.08,.30),(-.05,.20),(-.2,.0)],26); b.tint=(.25,.2,.18); b.torus('alu',C[-1]+e*.17,e,.40,.014,28,6)
    b.tint=(.3,.3,.32); b.torus('steel',(1.55,s*.50,4.9),(0,0,1),.135,.014,18,5)
# ---------- cowcatcher
b.tint=(.62,.035,.03)
T0=lambda y:V((2.92-abs(y)*.10,y,.98)); T1=lambda y:V((3.98-abs(y)*.28,y*1.18,.14))
for s in(-1,1):
    for i in range(6): y=s*(.09+i*.17); p,q=T0(y),T1(y); d=(q-p).normalized(); b.box('paint',(p+q)/2,((q-p).length,.105,.03),Matrix((d,V((0,1,0)),d.cross(V((0,1,0))))).transposed(),.006)
    for f,h in((T0,.08),(T1,.08)): b.tube('paint',[f(0)-Z_*.04,f(s*1.0)-Z_*.04],.035,6)
    b.tint=IRON; b.tube('steel',[T0(s*.6),(2.6,s*.5,.62)],.03,6); b.tube('steel',[T1(s*.6)+V((-.3,0,.18)),(2.7,s*.4,.42)],.025,6); b.tint=(.62,.035,.03)
b.tint=(1,1,1)
b.lathe('red',(-3.18,1.02,1.5),(-1,0,0),[(0,.05),(.04,.05),(.05,0)],10); b.lathe('red',(-3.18,-1.02,1.5),(-1,0,0),[(0,.05),(.04,.05),(.05,0)],10)
for s in(-1,1): b.lathe('glow',(-3.25,s*.86,2.65),(0,0,1),[(0,.03),(.02,.06),(.16,.06),(.18,.02)],10); b.lathe('brass',(-3.25,s*.86,2.83),(0,0,1),[(0,.09),(.06,.03),(.1,0)],10)
b.lathe('glow',(.12,1.30,2.62),(0,0,1),[(0,.03),(.02,.055),(.15,.055),(.17,.02)],10); b.lathe('brass',(.12,1.30,2.79),(0,0,1),[(0,.08),(.05,.03),(.09,0)],10); b.tube('brass',[(.12,1.18,2.92),(.12,1.30,2.94),(.12,1.30,2.86)],.009,5)
b.make('body')
for n,(x,y,R_) in {'FL':(2.45,.80,.32),'FR':(2.45,-.80,.32),'RL':(-.12,.98,.34),'RR':(-.12,-.98,.34),'RL2':(-.90,.98,.34),'RR2':(-.90,-.98,.34)}.items(): wheel(n,x,y,R_,.22,rim=(.75,.55,.22) if n[0]=='F' else (.5,.5,.5))
spoked('RL3',-1.62,1.36,.97); spoked('RR3',-1.62,-1.36,.97)
finish_('haul')
