# ¡AXOLOTL! The Earth Guardian. +x forward, +y port, metres. x=0 is midway between the axles.
# Sizes read off the side-on dusk photo (1 px = 1 cm once the car is 15.5 m long)
from vic import *
from mathutils.geometry import tessellate_polygon
random.seed(16); b=B2()
M['axo']=mat('axo',(.86,.84,.79),.62,0,emit=(1,1,1)); M['axn']=mat('axn',(.84,.83,.79),.8,0,emit=(1,1,1)); M['axn'].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.62
M['axw']=mat('axw',(.86,.85,.81),.55,0,emit=(1,1,1))
M['axn'].surface_render_method='BLENDED'
M['woof']=mat('woof',(.045,.045,.05),.7,0)
M['mosaic']=mat('mosaic',tex='mosaic_c.jpg',rough=.6)
M['axb']=mat('axb',rough=.75); M['axg']=mat('axg',rough=.6)
BLUE=(.03,.085,.38); DK=(.06,.06,.065); W1=(1,1,1); GAL=(.95,.96,.98)
px=lambda x,z:((757-x)/100,(1245-z)/100)
ID=lambda k:(k+.5)/32
def edge_n(G):
    nu,nv=len(G),len(G[0]); N=[]
    for i in range(nu):
        r=[]
        for j in range(nv):
            a=G[min(i+1,nu-1)][j]-G[max(i-1,0)][j]; c=G[i][min(j+1,nv-1)]-G[i][max(j-1,0)]; n=a.cross(c); r.append(n.normalized() if n.length>1e-9 else V((0,0,1)))
        N.append(r)
    return N
def panel(G,th,k,vv=None,m='axo',tint=W1,smooth=False,edge=(.80,.70,.55)):
    """a sheet of plywood with two faces and a visible cut edge. k picks its light, vv how far each point is from that light"""
    G=[[V(p) for p in r] for r in G]; N=edge_n(G); nu,nv=len(G),len(G[0]); uv=[[(ID(k),vv[i][j] if vv else .5) for j in range(nv)] for i in range(nu)]
    A=[[G[i][j]+N[i][j]*th/2 for j in range(nv)] for i in range(nu)]; C=[[G[i][j]-N[i][j]*th/2 for j in range(nv)] for i in range(nu)]
    b.tint=tint; b.grid(m,A,uv,smooth=smooth); b.grid(m,C,uv,flip=True,smooth=smooth)
    if edge:
        b.tint=edge; loop=[(i,0) for i in range(nu)]+[(nu-1,j) for j in range(1,nv)]+[(i,nv-1) for i in range(nu-2,-1,-1)]+[(0,j) for j in range(nv-2,0,-1)]; n=len(loop)
        for q in range(n):
            (i,j),(e,f)=loop[q],loop[(q+1)%n]
            if (A[i][j]-A[e][f]).length>1e-4: b.add(m,[A[i][j],C[i][j],C[e][f],A[e][f]],[(0,1,2,3)],[uv[i][j],uv[i][j],uv[e][f],uv[e][f]],smooth=False)
    b.tint=W1
def bolt(p,n): b.tint=W1; n=V(n).normalized(); u=n.orthogonal().normalized(); w=n.cross(u); b.add('dark',[V(p)+n*.004+(u*math.cos(a)+w*math.sin(a))*.017 for a in np.linspace(0,2*pi,7)[:-1]],[tuple(range(6))],smooth=False)
def bar3(m,p,q,w=.04,tint=GAL): b.tint=tint; b.tube(m,[p,q],w/2*1.2,4); b.tint=W1
# ---------------- planks along the body: top tip, bottom tip, how far the curved edge sweeps back
PK=[((560,775),(438,1138),.80),((640,780),(505,1140),.62),((705,775),(575,1150),.60),((768,790),(640,1168),.58),((800,800),(712,1170),.62),((826,810),(782,1168),.66),((878,838),(845,1167),.60),((925,842),(915,1138),.55),((975,838),(995,1132),.50),((1015,838),(1055,1136),.50),((1058,828),(1110,1138),.51),((1100,825),(1172,1152),.51),((1148,820),(1235,1166),.50),((1190,810),(1300,1170),.52),((1222,782),(1338,1184),.68),((1288,762),(1408,1180),.76),((1352,762),(1480,1115),.82)]
SPK=((1.40,-.52),(-5.20,-6.99)); 
def plank(k,s,t0,t1,n=9,rear=0):
    (tx,tz),(bx,bz),d=PK[k]; T_=px(tx,tz); B_=px(bx,bz); w=.60+.18*(d-.5)/.3; G=[];vv=[]
    for i in range(n+1):
        t=t0+(t1-t0)*i/n; x=T_[0]+(B_[0]-T_[0])*t; z=T_[1]+(B_[1]-T_[1])*t; q=max(0,math.sin(pi*t))**.72; y=1.44-.10*t
        G.append([V((x-q*d*.12*e*0-q*d*(.10+.90*e),s*(y+q*w*(.02+.98*e)),z)) for e in(0,.5,1)]); vv.append([.05+.75*e for e in(0,.5,1)])
    panel(G,.018,k,vv)
    for t in(.28,.5,.72):
        if t0<t<t1:
            i=min(n-1,int((t-t0)/(t1-t0)*n)); p=G[i][1].lerp(G[i+1][1],.5); nn=(G[i+1][1]-G[i][1]).cross(G[i][2]-G[i][0]).normalized(); 
            for q in(-.03,.03):
                for sg in(-1,1): bolt(p+V((0,0,q))+nn*sg*.0095,nn*sg)
def tz(k,z): a,c=px(*PK[k][0])[1],px(*PK[k][1])[1]; return (a-z)/(a-c)
for k in range(17):
    if k in(2,3,14,15): plank(k,1,0,tz(k,3.52),5); plank(k,1,tz(k,1.82),1,5)
    elif k==4: plank(k,1,tz(k,1.82),1,5)
    else: plank(k,1,0,1)
# starboard side carries sixteen uncut planks
A17=np.array([[*a,*c,d] for a,c,d in PK],float); A17[14:16,:2]=[[1236,790],[1290,770]]
PK16=[[float(np.interp(i*16/15,range(17),A17[:,q])) for q in range(5)] for i in range(16)]; PK_=PK
PK=[((q[0],q[1]),(q[2],q[3]),q[4]) for q in PK16]
for k in range(16): plank(k,-1,0,1)
PK=PK_
# ---------------- four PA cabinets on the port side
def cone(c,r):
    b.tint=(.5,.5,.52); b.torus('dark',c,(0,1,0),r,.014,28,6); b.tint=W1; b.lathe('woof',c+V((0,-.09,0)),(0,1,0),[(.085,r*.98),(.05,r*.72),(.0,r*.36),(.02,r*.30),(.045,r*.16),(.05,0)],28)
for a,c in SPK:
    w=(a-c)/2
    for i in(0,1):
        x=a-w*(i+.5); b.tint=(.66,.67,.66); b.box('matte',(x,1.58,2.68),(w-.02,.62,1.62),bev=.02); y=1.895
        b.tint=(.02,.02,.022); b.box('dark',(x,y,3.29),(w-.16,.02,.28)); b.tint=(.30,.31,.33)
        for q in(-1,0,1): b.box('steel',(x+q*(w-.2)/3.2,y+.012,3.29),(.014,.02,.26))
        b.box('steel',(x,y+.012,3.29),(w-.2,.02,.014))
        for z in(2.80,2.24): cone(V((x,y+.005,z)),.215)
        b.tint=(.01,.01,.01)
        for q in(-1,1): b.lathe('dark',(x+q*w*.36,y+.002,2.52),(0,1,0),[(0,.05),(.004,.05),(.004,0)],14)
    b.tint=GAL
    for z in(1.84,3.52): b.box('steel',((a+c)/2,1.60,z),(a-c+.08,.58,.04))
    for x in(a+.03,c-.03): b.box('steel',(x,1.88,2.68),(.04,.04,1.70))
b.tint=W1
# ---------------- the bus: a 1993 Blue Bird, blue
b.tint=BLUE; S_=[(-1.22,.70),(-1.22,2.75),(-1.17,2.98),(-1.0,3.14),(-.6,3.22),(0,3.24),(.6,3.22),(1.0,3.14),(1.17,2.98),(1.22,2.75),(1.22,.70)]
XB=(5.02,-6.92); b.grid('matte',[[V((x,y,z)) for y,z in S_] for x in XB],smooth=False,flip=True); 
for x,f in((XB[0],1),(XB[1],-1)): v=[V((x,y,z)) for y,z in S_]; b.add('matte',v,[tuple(range(11))[::-f]],smooth=False)
b.tint=(.03,.03,.035); b.add('dark',[(XB[0],-1.2,.7),(XB[1],-1.2,.7),(XB[1],1.2,.7),(XB[0],1.2,.7)],[(0,1,2,3)],smooth=False)
for s in(-1,1):
    for i in range(13): b.tint=tuple(q*(1.25 if i%2 else .9) for q in BLUE); b.box('matte',(-.95 if s>0 else -1.95,s*1.232,.86+i*.075),(11.9 if s>0 else 9.9,.022,.03),bev=.008)
    b.tint=(.5,.5,.5); b.box('alu',(-1.2 if s>0 else -1.95,s*1.232,1.92),(11 if s>0 else 9.9,.02,.035)); 
    for i in range(9): x=2.35-i*1.0; b.tint=(.03,.035,.045); b.box('chrome',(x,s*1.226,2.34),(.84,.012,.62)); b.tint=(.45,.45,.47); b.box('alu',(x,s*1.234,2.36),(.84,.014,.025))
    b.tint=(.03,.035,.045); 
b.tint=(.03,.035,.045); b.box('chrome',(4.15,1.226,2.28),(.95,.012,.66)); b.tint=BLUE; b.box('matte',(4.15,1.235,2.28),(.03,.02,.66))
# door between the mouth and the wheel, starboard side
b.tint=(.25,.34,.62); xd=3.95
for q in(-1,1):
    c=xd+q*.27; b.tint=BLUE
    for e in(-1,1): b.box('matte',(c+e*.23,-1.245,1.45),(.07,.05,2.12))
    for z in(.42,1.10,1.78,2.48): b.box('matte',(c,-1.245,z),(.50,.05,.07))
    b.tint=(.10,.13,.17); b.box('chrome',(c,-1.232,1.45),(.44,.012,2.05))
b.tint=BLUE; b.box('matte',(xd,-1.0,.36),(1.1,.5,.05))
# front of the bus: only partly visible in photos, so kept plain
b.tint=(.02,.025,.032)
for s in(-1,1): b.box('chrome',(5.03,s*.56,2.32),(.02,1.02,.80),bev=.008)
b.tint=BLUE; b.box('matte',(5.04,0,2.32),(.03,.07,.84)); b.tint=(.05,.05,.055); b.box('steel',(5.10,0,.78),(.16,2.4,.28),bev=.04); b.tint=W1
for s in(-1,1):
    empty('head_'+('L' if s>0 else 'R'),(6.25,s*.92,.62))
    b.tint=(.5,.5,.5); b.tube('steel',[(4.95,s*1.2,2.6),(5.35,s*1.42,2.45),(5.32,s*1.42,2.0)],.014,6); b.tint=(.3,.3,.32); b.box('chrome',(5.32,s*1.42,2.18),(.05,.20,.36),bev=.02)
b.tint=W1
# ---------------- steel strut frame, deck, rail
b.tint=(.42,.42,.43); b.box('matte',(-2.15,0,3.40),(9.6,2.62,.07)); XS=[2.60-i*.96 for i in range(11)]
for s in(-1,1):
    for x in XS: bar3('steel',(x,s*1.33,.62),(x,s*1.33,4.62),.042)
    for z in(1.42,2.72,3.36,4.10,4.62): bar3('steel',(XS[0],s*1.33,z),(XS[-1],s*1.33,z),.036 if z<4.5 else .044)
for x in(XS[0],XS[-1]):
    for z in(4.10,4.62): 
        if x==XS[0]: bar3('steel',(x,-1.33,z),(x,1.33,z),.036)
for x in XS[::2]: bar3('steel',(x,-1.33,3.36),(x,1.33,3.36),.05)
b.tint=(.55,.56,.57)
for y in(.72,-.72): b.lathe('steel',(2.12,y,3.44),(0,0,1),[(0,.14),(.04,.16),(.72,.16),(.84,.10),(.86,.05),(.94,.05),(.95,0)],20)
# subs on their platform, port side
for x in(-2.23,-3.57): b.tint=(.055,.057,.06); b.box('matte',(x,1.52,.71),(1.28,.72,.70),bev=.02); b.tint=(.02,.02,.02); b.box('dark',(x,1.885,.71),(1.16,.012,.58)); b.tint=W1
b.tint=GAL; b.box('steel',(-2.9,1.52,.33),(2.9,.80,.05))
for x in(-1.42,-4.38): b.tube('steel',[(x,1.90,.33),(x,1.90,1.12),(x,1.25,1.25)],.022,6)
b.tint=BLUE; b.box('matte',(-1.6,-1.45,.76),(1.15,.45,.86),bev=.02)
# wheel boxes with the painted axolotl
for s in(-1,1):
    b.tint=(.04,.07,.25); b.box('matte',(2.86,s*1.66,.72),(1.54,.30,1.02),bev=.015); OR=(.95,.42,.06); y=s*1.815; b.tint=OR
    for x,z,r in((3.44,.60,.035),(3.10,.58,.035),(3.28,.44,.025)): b.lathe('paint',(x,y-s*.004,z),(0,s,0),[(0,r),(.006,r),(.007,0)],12)
    for p in([(2.98,.70),(2.86,.88),(2.66,.92)],[(2.95,.62),(2.72,.80),(2.42,.86)],[(2.95,.54),(2.70,.62),(2.36,.60)],[(2.98,.46),(2.74,.44),(2.46,.34)],[(3.50,.72),(3.58,.80)],[(3.40,.74),(3.42,.86)]):
        C=[V((q[0],y,q[1])) for q in cat(p,5)]; n=len(C); b.tube('paint',C,[.004+.026*math.sin(pi*(i+.5)/n) for i in range(n)],6)
b.tint=W1
# ---------------- howdah: eight-sided stand above the deck
hx=-1.72; O8=lambda r,z,k:V((hx+r*math.cos(pi/8+k*pi/4),r*math.sin(pi/8+k*pi/4),z)); P8=lambda r,z:[O8(r,z,k) for k in range(8)]
b.tint=(.16,.19,.28); b.grid('matte',[P8(1.80,5.62),P8(1.80,5.70)],close_v=True,smooth=False,flip=True); b.tint=(.30,.31,.33); b.add('matte',P8(1.80,5.70),[tuple(range(8))],smooth=False)
b.tint=W1; b.add('axo',P8(1.80,5.62),[tuple(range(8))[::-1]],[(ID(29),.6)]*8,smooth=False)
FR=(.20,.48,.90)
for k in range(8):
    bar3('matte',O8(1.42,5.62,k),O8(1.42,7.76,k),.045,FR)
    for z in(6.22,6.72,7.76): bar3('matte',O8(1.42,z,k),O8(1.42,z,k+1),.036,FR)
    p=O8(1.42,5.62,k); d=V((hx+(p.x-hx)*1.18,max(-1.2,min(1.2,p.y*1.05)),3.44)); bar3('matte',p,d,.05,FR)
    e=O8(1.42,5.62,k+1); bar3('matte',d,V((hx,0,5.60)).lerp(p,.75).lerp(e,.4),.03,FR); bar3('matte',O8(1.78,5.60,k),V((hx,0,5.54)),.034,FR)
    panel([[O8(1.56,7.74,k),O8(1.56,7.74,k+1)],[V((hx+(O8(1,0,k).x-hx)*.05,0,8.14)),V((hx+(O8(1,0,k+1).x-hx)*.05,.0,8.14))]],.012,29+k%2,[[.7,.7],[.1,.1]],tint=(.92,.95,1.0) if k%2 else (.80,.84,.92),edge=(.5,.5,.5))
for k in range(8): # patterned cloth lines the underside
    q=[O8(1.53,7.725,k),O8(1.53,7.725,k+1),V((hx,0,8.115))]; b.tint=(1,1,1); b.add('mosaic',q,[(2,1,0)],[(p.x*.55,p.y*.55) for p in q],smooth=False); b.tint=(.30,.20,.13); b.tube('matte',[q[0]-V((0,0,.01)),q[2]-V((0,0,.02))],.018,4); b.tube('matte',[q[0],q[1]],.02,4)
b.tint=(.62,.63,.62); b.box('matte',(hx,0,8.34),(.20,.16,.42)); b.tint=(.05,.17,.46); b.box('matte',(hx,.55,4.42),(2.5,.72,.05)); b.tint=DK
for x in(-1.1,1.1): b.box('dark',(hx+x,.55,3.92),(.05,.6,.96))
for i in range(4): b.box('dark',(hx-.75+i*.5,.55,4.48),(.36,.44,.08),bev=.01); b.lathe('steel',(hx-.75+i*.5,.55,4.52),(0,0,1),[(0,.12),(.012,.12),(.014,0)],18)
for s in(-1,1): b.tint=(.45,.45,.47); b.tube('steel',[(-4.35,.7+s*.2,3.44),(-3.42,.7+s*.2,5.72)],.02,6)
for i in range(8): t=(i+.5)/8; b.tube('steel',[(-4.35+.93*t,.5,3.44+2.28*t),(-4.35+.93*t,.9,3.44+2.28*t)],.014,5)
# speakers on poles, floodlights on the stand
for x,y in((1.42,1.12),(1.42,-1.12),(-5.92,.98),(-5.92,-.98)):
    b.tint=DK; b.tube('steel',[(x,y,3.44),(x,y,5.35)],.022,6); b.box('dark',(x,y,5.66),(.36,.38,.62),bev=.03); sd=1 if y>0 else -1; b.tint=(.16,.16,.17); b.box('matte',(x,y+sd*.193,5.66),(.30,.01,.55))
for sx in(-1,1):
    for s in(-1,1):
        p=V((hx+sx*1.72,s*1.05,5.46)); b.tint=DK; b.tube('steel',[p+V((-sx*.25,-s*.15,.16)),p],.016,5); b.box('dark',p,(.12,.20,.15)); b.tint=W1; q=p+V((sx*.064,0,0)); f=(0,1,2,3) if sx>0 else (3,2,1,0); b.add('axo',[q+V((0,a,c)) for a,c in((-.08,-.055),(.08,-.055),(.08,.055),(-.08,.055))],[f],[(ID(30),1)]*4,smooth=False)
# ---------------- tail: a curved steel truss under pale netting
TL=[((1290,915),(1575,915),.50),((1272,810),(1580,812),.48),((1266,708),(1549,712),.45),((1252,608),(1498,618),.42),((1240,512),(1440,518),.38),((1266,408),(1437,450),.33),((1330,340),(1453,378),.27),((1420,285),(1491,322),.19),((1503,258),(1542,287),.11),((1585,250),(1587,262),.03)]
st=[]
for f,r,h in TL: a,c=px(*f),px(*r); st.append((a[0],a[1],c[0],c[1],h))
K=4; F=cat(st,K); Z=[[V((q[0],s*q[4],q[1])) for q in F] for s in(1,-1)]; R_=[[V((q[2],s*q[4],q[3])) for q in F] for s in(1,-1)]; nF=len(F); N_=8
def cloth(A,C,bow,k):
    G=[];U=[]
    for i in range(nF):
        G.append([A[i].lerp(C[i],j/N_)+bow*math.sin(pi*j/N_)*(A[i]-C[i]).length*.05 for j in range(N_+1)]); U.append([.15+.55*abs(j/N_-.5)+.25*i/nF for j in range(N_+1)])
    b.tint=W1; uv=[[(ID(28),u) for u in r] for r in U]; b.grid('axn',G,uv); 
cloth(Z[0],R_[0],V((0,1,0)),0); cloth(R_[1],Z[1],V((0,-1,0)),0); cloth(Z[1],Z[0],V((.6,0,.3)),0); cloth(R_[0],R_[1],V((-.6,0,-.3)),0)
TB=(.86,.85,.80); tb0=len(b.p['axn'][0])
for L in Z+R_: b.tint=TB; b.tube('axn',L,.024,6)
for s in(0,1):
    c=[Z[s][i].lerp(R_[s][i],.47) for i in range(nF)]; b.tube('axn',c,.018,5)
    for i in range(0,nF,K):
        b.tube('axn',[Z[s][i],R_[s][i]],.018,5)
        if i+K<nF: b.tube('axn',[c[i],R_[s][i+K]],.010,4); b.tube('axn',[c[i],Z[s][i+K]],.010,4); b.tube('axn',[Z[s][i+K//2],c[i+K]],.008,4)
for i in range(0,nF,K): b.tube('axn',[Z[0][i],Z[1][i]],.018,5); b.tube('axn',[R_[0][i],R_[1][i]],.018,5)
b.p['axn'][2][tb0:]=[(ID(28),.30)]*(len(b.p['axn'][0])-tb0)
for i in(10,18): p=Z[0][i].lerp(R_[0][i],.45); b.tint=DK; b.box('dark',p+V((0,.05,0)),(.16,.10,.20))
b.tint=(.35,.35,.36)
for s in(-1,1): b.tube('matte',[(-3.0,s*1.0,5.66),tuple(Z[0 if s>0 else 1][15])],.007,4)
# rear platform that carries the tail
b.tint=(.30,.31,.33); b.box('steel',(-7.62,0,.80),(1.35,2.3,.06))
for s in(-1,1):
    bar3('steel',(-8.18,s*.52,.80),(-8.18,s*.50,3.36),.06,(.45,.46,.48)); bar3('steel',(-8.2,s*1.1,.80),(-8.2,s*1.1,1.85),.04,(.45,.46,.48)); bar3('steel',(-6.95,s*1.1,1.85),(-8.2,s*1.1,1.85),.04,(.45,.46,.48)); bar3('steel',(-8.18,s*.50,1.6),(-6.95,s*.9,3.3),.05,(.45,.46,.48)); bar3('steel',(-5.6,s*.48,3.45),(-5.6,s*.48,4.7),.05,TB)
bar3('steel',(-8.18,-.52,3.34),(-8.18,.52,3.34),.05,(.45,.46,.48))
for y in(-.62,-.08): b.tint=(.07,.07,.08); b.box('leather',(-7.30,y,1.22),(.46,.46,.12),bev=.04); b.box('leather',(-7.08,y,1.55),(.11,.46,.60),bev=.04); b.box('dark',(-7.30,y,.98),(.3,.3,.36))
for s in(-1,1): b.tint=GAL; b.tube('alu',[(-7.45+s*.24,-1.16,.80),(-7.45+s*.24,-1.62,.10)],.02,6)
for i in range(3): t=(i+.7)/3.4; b.box('alu',(-7.45,-1.16-.46*t,.80-.7*t),(.5,.12,.025))
# ---------------- head: tall drilled plywood arcs set side by side, triangular shelves between them
def itp(t,x): return float(np.interp(x,[q[0] for q in t],[q[1] for q in t]))
rad=math.radians
PL=[(1.72,6.52,4.06,2.70),(1.10,6.95,4.32,2.78),(.42,7.12,4.47,2.84)] # distance from the middle, front, top, base
def ztop(p,x): 
    y,xf,pk,zb=p
    if x<4.6: return pk-.10*((4.6-x)/1.2)**2
    u=min(1,(x-4.6)/(xf-4.6)); return zb+(pk-zb)*max(0,1-u**2.2)**.56
def xedge(p,z): # where the curved front edge of a plate is at height z
    y,xf,pk,zb=p; q=max(0,min(1,(z-zb)/(pk-zb)))**(1/.56); return 4.6+(xf-4.6)*max(0,1-q)**(1/2.2)
def flat(out,holes,f,n,k,v,th=.018,tint=W1):
    """plywood sheet cut to an outline with real holes. f maps (a,b) to space, n is the way its face looks"""
    L=[[V((p[0],p[1],0)) for p in out]]+[[V((u+r*math.cos(-t),w+r*math.sin(-t),0)) for t in np.linspace(0,2*pi,15)[:-1]] for u,w,r in holes]
    T3=tessellate_polygon(L); P=[p for l in L for p in l]; n=V(n).normalized(); A=[f(p.x,p.y)+n*th/2 for p in P]; C=[f(p.x,p.y)-n*th/2 for p in P]; uv=[(ID(k),v(p.x,p.y)) for p in P]; F1=[];F2=[]
    for t in T3:
        ok=(A[t[1]]-A[t[0]]).cross(A[t[2]]-A[t[0]]).dot(n)>0; F1.append(tuple(t) if ok else tuple(t)[::-1]); F2.append(tuple(t)[::-1] if ok else tuple(t))
    b.tint=tint; b.add('axo',A,F1,uv,smooth=False); b.add('axo',C,F2,uv,smooth=False); b.tint=(.80,.70,.55); o=0
    for l in L:
        m=len(l)
        for i in range(m): p,q=o+i,o+(i+1)%m; b.add('axo',[A[p],C[p],C[q],A[q]],[(0,1,2,3)],[uv[p],uv[p],uv[q],uv[q]],smooth=False)
        o+=m
    b.tint=W1
def drill(n,edge,inside,r0=.035,r1=.095):
    H=[]
    for _ in range(4000):
        if len(H)>=n: break
        u,w,d=edge(); r=rr(r0,r1) if len(H)>n*.35 else rr(.065,r1)
        if inside(u,w,r+.035) and all(math.hypot(u-p,w-q)>r+e+.05 for p,q,e in H): H.append((u,w,r))
    return H
for s in(-1,1):
    for i,p in enumerate(PL):
        y,xf,pk,zb=p; XP=[3.40,3.9,4.4]+[xedge(p,zb+(pk-zb)*q) for q in(.97,.92,.85,.76,.66,.55,.43,.30,.16,.0)]
        out=[(3.40,zb)]+[(x,ztop(p,x) if j<3 else zb+(pk-zb)*(.97,.92,.85,.76,.66,.55,.43,.30,.16,.0)[j-3]) for j,x in enumerate(XP)]
        def edge(p=p): x=rr(4.2,p[1]); d=rr(.12,.62); q=ztop(p,x)-d*.7; return x-d*.55,q,d
        ins=lambda u,w,m,p=p: w-m>p[3] and u-m>3.45 and all(w+m*math.sin(t)<ztop(p,min(p[1],u+m*math.cos(t))) and u+m*math.cos(t)<p[1] for t in np.linspace(0,2*pi,9))
        flat(out,drill((15,19,17)[i],edge,ins),lambda u,w,y=y:V((u,s*(y+.05*(4.47-w)),w)),(0,s,0),20+i*2,lambda u,w:max(.08,min(.9,.75-.35*(w-2.8)/1.6)))
    # shelves: each one runs from the edge of the outer plate to the edge of the inner one at the same height
    for i in(0,1):
        o,q=PL[i],PL[i+1]
        for h in(.30,.62,.88):
            z=o[3]+(o[2]-o[3])*h; xo,xi=xedge(o,z),xedge(q,z); Y=lambda e:s*(e[0]+.05*(4.47-z)); k=20+(i*2+int(h*9))%6
            panel([[(xo-.30,Y(o),z),(xo-.01,Y(o),z)],[(xo-.30,Y(q),z),(xi-.01,Y(q),z)]],.014,k,[[.55,.35],[.3,.15]])
        z=q[2]-.10; panel([[(3.45,s*o[0],o[2]-.15),(4.7,s*o[0],o[2]-.12)],[(3.45,s*q[0],q[2]-.16),(5.0,s*q[0],q[2]-.16)]],.012,21+i,[[.6,.6],[.5,.5]],edge=None)
q=PL[2]
for h in(.30,.55,.78,.94): z=q[3]+(q[2]-q[3])*h; xi=xedge(q,z)-.01; y=q[0]+.05*(4.47-z); panel([[(xi-.55,-y,z),(xi,-y,z)],[(xi-.55,y,z),(xi,y,z)]],.014,20+int(h*7),[[.5,.2]]*2)
panel([[(3.45,-.42,4.30),(5.1,-.42,4.30)],[(3.45,.42,4.30),(5.1,.42,4.30)]],.012,23,[[.6,.6]]*2,edge=None)
for z0,x0,sg in((2.86,7.10,1),(3.14,7.02,1)): panel([[(x0,-.42,z0),(x0-.10,-.16,z0+.26),(x0,0,z0+.03),(x0-.10,.16,z0+.26),(x0,.42,z0)],[(x0-.4,-.42,z0),(x0-.5,-.16,z0+.26),(x0-.4,0,z0+.03),(x0-.5,.16,z0+.26),(x0-.4,.42,z0)]],.012,22,[[.3]*5,[.6]*5]) if z0<3 else None
# the lip under the head: a slanted grey band, then the underside back to the bus
RIM=[(3.40,1.97,2.74),(4.6,2.02,2.62),(5.7,1.96,2.60),(6.52,1.80,2.70),(6.95,1.18,2.78),(7.12,.50,2.84),(7.12,0,2.84)]
for s in(-1,1):
    G=[]
    for i,(x,y,z) in enumerate(RIM):
        d=.05 if i==0 else .32*min(1,max(.15,(x-4.4)/1.9)); inn=1.24 if x<5.05 else 0; f=min(1,max(0,(x-5.05)/1.5)); G.append([V((x,s*y,z)),V((x-.10*f,s*max(inn,y-.05),z-d)),V((max(x-.35*f,3.4) if x<5.05 else x-.5*f,s*(inn if x<5.05 else y*.55),z-d+.03)),V((x if x<5.05 else max(5.05,x-1.0*f),s*inn,z-d+.05))])
    BR=(.030,.015,.011)
    for i in range(len(G)-1):
        for j in range(3):
            v=[G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]]; g=rr(.85,1.15); b.tint=tuple(q*g for q in BR); b.add('axb',v,[(0,1,2,3),(3,2,1,0)],smooth=False)
    b.tint=W1
    panel([[(3.40,s*1.97,2.74),(3.40,s*1.98,3.3),(3.42,s*1.80,3.95),(3.42,s*1.10,4.25),(3.42,s*.0,4.36)],[(3.38,s*1.26,2.70),(3.38,s*1.30,3.3),(3.38,s*1.25,3.46),(3.38,s*.9,3.46),(3.38,0,3.46)]],.014,24,None,edge=None)
# cheeks: one drilled sheet a side with a wavy outline, fins opening from the corner of the mouth
CK=[(3.36,2.78),(3.40,3.12),(3.55,3.50),(3.82,3.76),(4.22,3.90),(4.62,3.87),(4.95,3.70),(5.16,3.46),(5.34,3.28),(5.58,3.22),(5.80,3.10),(5.95,2.88),(5.94,2.66),(5.78,2.52),(5.2,2.47),(4.4,2.52)]
def cky(x,z): return 2.02+.13*math.sin(pi*min(1,max(0,(x-3.36)/2.6)))-.05*(z-2.8)
def reach(a): # distance from the corner to the outline along a direction
    dx,dz=math.cos(a),math.sin(a); best=.5
    for i in range(len(CK)):
        (x1,z1),(x2,z2)=CK[i],CK[(i+1)%len(CK)]; ex,ez=x2-x1,z2-z1; den=dx*ez-dz*ex
        if abs(den)<1e-9: continue
        t=((x1-3.37)*ez-(z1-2.79)*ex)/den; u=((x1-3.37)*dz-(z1-2.79)*dx)/den
        if t>.3 and -1e-6<=u<=1+1e-6: best=max(best,t)
    return best
FN=[4,14,25,37,50,64]
for s in(-1,1):
    HC=[(5.66,2.98,.075),(5.80,2.70,.045),(5.30,2.99,.085),(5.02,3.36,.07),(4.72,3.66,.055),(4.90,3.55,.03),(4.55,3.70,.035),(5.45,2.62,.03),(4.30,3.75,.03)]
    flat(CK,HC,lambda u,w:V((u,s*cky(u,w),w)),(0,s,0),20,lambda u,w:min(.85,.08+.32*math.hypot(u-3.36,w-2.78)))
    for i,a in enumerate(FN):
        R0=reach(rad(a)); T_=[.03,.3,.6,.85,1.0]; P0=[V((3.37+math.cos(rad(a))*R0*t,0,2.79+math.sin(rad(a))*R0*t)) for t in T_]; A=[V((p.x,s*cky(p.x,p.z),p.z)) for p in P0]; O=[p+V((0,s*(.30*t*(1.0 if t<.99 else .55)),-.03*t)) for p,t in zip(A,T_)]
        panel([A,O],.014,20+i%6,[[.08,.2,.4,.6,.75]]*2)
        if i in(0,3): b.tint=W1; b0=len(b.p['axo'][0]); b.tube('axo',[A[j]+V((0,s*.05,-.05)) for j in(1,2,3)],.013,5); b.p['axo'][2][b0:]=[(ID(20+i),1.)]*(len(b.p['axo'][0])-b0)
    # eye: a cage of bent black strips around a cluster of purple lights
    c=V((5.62,s*2.02,3.53)); b.tint=(.30,.30,.31)
    for i in range(12):
        t=2*pi*i/12; b.tube('dark',[c+V((.42*math.cos(q),.31*math.sin(q)*math.cos(t),.31*math.sin(q)*math.sin(t))) for q in np.linspace(.08,pi-.08,11)],.019,4)
    for q in(-1,1): b.lathe('dark',c+V((q*.42,0,0)),(q,0,0),[(-.02,.07),(.02,.07),(.03,0)],10)
    b.tube('steel',[c+V((-.42,0,0)),c+V((-.55,-s*.25,-.12))],.02,5); b.lathe('dark',c-V((0,s*.13,0)),(0,s,0),[(0,.004)]+[(.13-.13*math.cos(q),.13*math.sin(q)) for q in np.linspace(.2,pi-.2,8)]+[(.26,.004)],14); b.tint=W1
    b.tint=(.42,.10,.85); n0=V((.62,s*.78,.02)).normalized(); u=V((0,0,1)); w=n0.cross(u).normalized(); u=w.cross(n0)
    for q,rg in((1,0),(6,.42),(12,.84)):
        for i in range(q):
            t=2*pi*i/q; n=(n0*math.cos(rg)+(u*math.cos(t)+w*math.sin(t))*math.sin(rg)).normalized(); b0=len(b.p['axo'][0]); b.lathe('axo',c+n*.128,n,[(0,.027),(.012,.020),(.016,.001)],7); b.p['axo'][2][b0:]=[(ID(26),1.)]*(len(b.p['axo'][0])-b0)
# ---------------- lower jaw: open plywood wings along the bus, a lip of small cells, and a grey faceted mouth
YJ=[(3.3,1.97),(4.9,2.03),(5.4,2.02),(5.7,1.90),(5.95,1.68)]
def yj(x): return itp(YJ,x)
FC=[0]
def facet(t): # one flat grey sheet, both sides
    if (t[1]-t[0]).cross(t[2]-t[0]).length<1e-5: return
    FC[0]+=1; g=(.105,.20,.135,.175)[FC[0]%4]*rr(.9,1.1); b.tint=(g*.96,g,g*1.02); f=(0,1,2) if (t[1]-t[0]).cross(t[2]-t[0]).dot(V((1,0,.6)))>0 else (2,1,0); n=(t[f[1]]-t[f[0]]).cross(t[f[2]]-t[f[0]]).normalized()*.006; b.add('axg',[p+n for p in t],[f],smooth=False); b.add('axg',[p-n for p in t],[f[::-1]],smooth=False)
for s in(-1,1):
    E=[(5.70,1.62),(6.00,.84),(5.60,.28),(4.60,.28),(3.74,.88)]; nE=len(E); PX,PZ=3.42,2.58
    def J(k,r,o):
        i=int(k); f=k-i; e=E[min(i,nE-1)]; g=E[min(nE-1,i+1)]; sc=1+.07*math.sin(pi*f)*r; x=PX+(e[0]+(g[0]-e[0])*f-PX)*r*sc; z=PZ+(e[1]+(g[1]-e[1])*f-PZ)*r*sc
        y=(yj(x-.06)+2*yj(x)+yj(x+.06))/4-.14*max(0,(1.0-z))*r+.10*math.sin(pi*r); dy=(yj(x+.12)-yj(x-.12))/.24; n=V((-dy,1,-.25)).normalized(); p=V((x,y,z))-n*o; return V((p.x,s*p.y,p.z))
    ks=[i/3 for i in range(3*(nE-1)+1)]; rs=[.04,.2,.4,.6,.7,.8,.9,1.0]; D=.40
    DD=lambda k,r:D*min(1,r*3)*(1-.88*max(0,min(1,(r-.6)/.4))*max(0,min(1,1-(k-1)*1.5)))
    panel([[J(k,r,DD(k,r)) for r in rs] for k in ks],.014,20+(1 if s>0 else 4),[[.1,.15,.3,.45,.55,.65,.75,.85]]*len(ks))
    for k in range(nE): panel([[J(k,r,DD(k,r)) for r in rs],[J(k,r,-.13*abs(math.sin(pi*r/.6 if r<.6 else pi*(r-.6)/.4))) for r in rs]],.018,20+k%6,[[.1,.2,.3,.4,.5,.6,.65,.7]]*2)
    for r in(.60,1.0): panel([[J(k,r,DD(k,r)) for k in ks],[J(k,r,0) for k in ks]],.016,21+int(r*4)%5,None)
    for k in(.5,2.5): b.tint=W1; b0=len(b.p['axo'][0]); b.tube('axo',[J(k,r,D-.05) for r in(.50,.7,.95)],.014,5); b.p['axo'][2][b0:]=[(ID(21),1.)]*(len(b.p['axo'][0])-b0)
    # grey sheet from the top of the wing across to the side of the bus
    top=[J(0,r,-.02*r) for r in(.04,.3,.6,.85,1.0)]; inn=[V((3.42,s*1.24,2.45)),V((4.15,s*1.24,2.10)),V((4.80,s*1.25,1.78)),V((5.34,s*1.27,1.40)),V((5.34,s*1.27,1.40))]
    for i in range(4):
        for t in((top[i],top[i+1],inn[i+1]),(top[i],inn[i+1],inn[i])): facet(t)
    # rounded corner of the mouth
    cr=V((5.34,s*1.27,1.40)); edge=[top[4]]+[J(k,1,-.02)+V((.03,0,.01)) for k in(.25,.5,.75,1.0)]+[V((6.05,s*1.42,.74)),V((6.06,s*1.18,.66))]
    for i in range(6): facet((cr,edge[i],edge[i+1]))
    b.tint=(.3,.3,.32); b.tube('steel',[(3.42,s*1.90,2.58),(3.42,s*1.22,2.4)],.04,6)
XL=lambda y:6.22-.34*(y/1.5)**2
YS=np.linspace(-1.46,1.46,9); fr=lambda o,z:[V((XL(y)-o,y,z+.10*(y/1.46)**2)) for y in YS]
panel([fr(.30,.30),fr(.10,.62)],.014,21,[[.35]*9,[.7]*9]); panel([fr(.32,.29),fr(.16,.27)],.014,22,[[.4]*9]*2)
for y in YS: x=XL(y); c=.10*(y/1.46)**2; panel([[(x-.30,y,.30+c),(x-.16,y,.27+c)],[(x-.10,y,.62+c),(x-.03,y,.62+c)]],.014,21+int(abs(y)*3)%4,[[.3,.3],[.7,.7]])
for i in range(8): p=[V((XL(y)-.15,y,z_+.10*(y/1.46)**2)) for y,z_ in((YS[i]+.05,.45),((YS[i]+YS[i+1])/2,.39),(YS[i+1]-.05,.42))]; b.tint=W1; b0=len(b.p['axo'][0]); b.tube('axo',p,.013,5); b.p['axo'][2][b0:]=[(ID(21),1.)]*(len(b.p['axo'][0])-b0)
RG=[V((5.34,-1.27,1.40)),V((5.56,-.76,1.56)),V((5.38,-.26,1.46)),V((5.38,.26,1.46)),V((5.56,.76,1.56)),V((5.34,1.27,1.40))]
LP=[V((6.06,-1.18,.66)),V((XL(.55)-.04,-.55,.63)),V((XL(0)-.03,0,.62)),V((XL(.55)-.04,.55,.63)),V((6.06,1.18,.66))]
for i in range(5):
    facet((RG[i],LP[i],RG[i+1]))
    if i<4: facet((LP[i],LP[i+1],RG[i+1]))
# dark brown boards under and over the windscreen, with a zigzag cut along the glass
BR=(.032,.014,.011); b.tint=BR; b.box('axb',(5.19,0,1.55),(.22,2.60,.56)); b.box('axb',(5.12,0,2.80),(.14,2.56,.22))
ZB=[(-1.28,1.98),(-.96,1.86),(-.42,2.00),(0,1.88),(.42,2.00),(.96,1.86),(1.28,1.98)]; ZT=[(-1.28,2.60),(-.96,2.70),(-.42,2.56),(0,2.68),(.42,2.56),(.96,2.70),(1.28,2.60)]
for L,z in((ZB,1.80),(ZT,2.78)):
    for (y0,a0),(y1,a1) in zip(L,L[1:]):
        v=[V((5.20,y0,z)),V((5.20,y1,z)),V((5.20,y1,a1)),V((5.20,y0,a0))]; f=(0,1,2,3) if (v[1]-v[0]).cross(v[2]-v[0]).x>0 else (3,2,1,0); b.add('axb',v,[f],smooth=False)
for s in(-1,1): b.tint=(.5,.5,.5); b.lathe('chrome',(5.34,s*1.40,2.02),(1,0,0),[(-.05,0),(-.04,.08),(0,.11),(.03,.09),(.05,0)],18); b.tube('steel',[(5.34,s*1.40,2.02),(5.10,s*1.24,2.05)],.012,5)
b.tint=W1
# ---------------- gills: four wire-frame stalks a side, three of them plumbed for fire
def stalk(P,R,k,n=9,rings=8,pole=None,fire=None):
    C=[V(q) for q in cat([tuple(p) for p in P],6)]; rd=[float(q[0]) for q in cat([(x,0) for x in R],6)]; m=len(C); up=None; Q=[]
    for i,c in enumerate(C):
        t=(C[min(i+1,m-1)]-C[max(i-1,0)]).normalized(); up=t.orthogonal() if up is None else up; up=(up-t*up.dot(t)).normalized(); sd=t.cross(up); Q.append([c+(up*math.cos(2*pi*j/n)+sd*math.sin(2*pi*j/n))*rd[i] for j in range(n)])
    def wire(L,r,closed=False,nn=4):
        b.p.setdefault('axw',[[],[],[],[]]); b0=len(b.p['axw'][0]); b.tint=(.96,.96,.95); b.tube('axw',L,r,nn,closed=closed,cap=False); e=len(b.p['axw'][0])-b0; b.p['axw'][2][b0:]=[(ID(k),.35)]*e
    for j in range(n): wire([q[j] for q in Q[::2]]+[Q[-1][j]],.0095)
    for i in np.linspace(0,m-1,rings).astype(int): wire(Q[i],.013,True)
    for i in range(0,m-3,3):
        for j in range(0,n,2): wire([Q[i][j],Q[i+3][(j+1)%n]],.0065)
    tip=C[-1]; d=(C[-1]-C[-3]).normalized()
    if pole:
        e=tip+(V(pole)-tip); b.tint=(.20,.20,.21); b.tube('steel',[C[-6],tip,e],.020,6); b.lathe('steel',e-d*.16,d,[(0,.03),(.02,.05),(.12,.05),(.16,.035)],10); b.box('dark',tip.lerp(e,.62)+V((.05,0,0)),(.08,.07,.12)); empty(f'fire_{fire}',e+(e-tip).normalized()*.04)
        b.tint=(.07,.07,.075); b.tube('rubber',[C[0],C[m//3]+V((.0,0,-.04)),C[-4],tip],.011,5)
i=0; b.p.setdefault('axw',[[],[],[],[]])
for s in(-1,1):
    stalk([(2.98,s*1.30,3.42),(2.62,s*1.52,4.60),(2.18,s*1.78,5.95),(1.92,s*1.95,7.00)],[.40,.31,.18,.095],24,pole=(1.74,s*2.06,7.98),fire=i)
    stalk([(2.92,s*1.62,3.30),(2.52,s*2.10,4.15),(1.98,s*2.62,5.05),(1.52,s*2.98,5.85)],[.38,.29,.18,.09],25,pole=(1.28,s*3.14,6.28),fire=i+1)
    stalk([(2.90,s*1.85,3.02),(2.46,s*2.50,3.32),(1.86,s*3.10,3.82),(1.42,s*3.45,4.35)],[.36,.27,.16,.085],27,pole=(1.20,s*3.60,4.66),fire=i+2)
    stalk([(2.95,s*.75,3.60),(2.76,s*.80,4.40),(2.62,s*.84,5.35)],[.30,.23,.13],22); i+=3
    for a in((1,0,.2),(.3,1,0),(0,.4,1)): b0=len(b.p['axw'][0]); b.tint=W1; b.torus('axw',(2.92,s*1.62,3.05),a,.36,.009,22,4); b.p['axw'][2][b0:]=[(ID(24),.3)]*(len(b.p['axw'][0])-b0)
    b.tint=GAL; b.tube('steel',[(2.60,s*1.33,3.36),(2.95,s*1.62,3.05),(2.60,s*1.33,2.72)],.03,6)
b.tint=W1
for s in(-1,1): b.box('red',(-6.94,s*1.02,1.35),(.03,.16,.10),bev=.006)
# ---------------- controls and wheels
ste=empty('steer',(4.52,.60,1.86)); w=B2(); ax=V((-.55,0,.84)).normalized(); w.torus('black',(0,0,0),ax,.23,.016,26,6); q=ax.orthogonal().normalized(); z=ax.cross(q)
for i in range(3): a=i*2*pi/3; w.tube('black',[(0,0,0),(q*math.cos(a)+z*math.sin(a))*.23],.012,5)
w.make('steer',parent=ste); empty('seat',(3.95,.60,2.35))
b.make('body')
for n,(x,y,W_) in {'FL':(2.79,1.02,.28),'FR':(2.79,-1.02,.28),'RL':(-2.80,.93,.56),'RR':(-2.80,-.93,.56)}.items(): wheel(n,x,y,.50,W_,rim=(.35,.35,.36))
finish_('axolotl')
