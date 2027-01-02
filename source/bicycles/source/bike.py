# two bicycles: python3 bike.py beater | ebike. Metres, x forward, y to the left, z up. Sizes read from side photos
import sys
from kit import *
W=sys.argv[1]
for n in('bkred','bkcream','bkchrome','bkrim','bkrust','bkalu','bkblack','bktyre','bktan','bkcrate'): M[n]=mat(n,tex=n+'_c.jpg',orm=n+'_orm.jpg',nor=n+'_n.jpg')
M.update(bkrub=mat('bkrub',(.030,.028,.027),.82),bkfur=mat('bkfur',(1,1,1),.95),bkplain=mat('bkplain',(1,1,1),.6),bksteel=mat('bksteel',(.60,.59,.57),.34,1),bkled=mat('bkled',(.8,.8,.8),.35,0,emit=(1,1,1)),bkglow=mat('bkglow',(.8,.8,.8),.35,0,emit=(1,1,1)),bklamp=mat('bklamp',(.9,.9,.86),.12,0,emit=(1,.93,.80)),bktail=mat('bktail',(.45,.012,.012),.25,0,emit=(1,.03,.02)),bkrefl=mat('bkrefl',(.85,.28,.03),.18,0))
K=2. # paint pictures: one covers half a metre
c_,s_=math.cos,math.sin
def P3(x,z,y=0): return V((x,y,z))
class Q(H):
    def tb(s,m,pts,r,n=12,sm_=0,closed=False,cap=True): # pipe; sm_: points per stretch for a smooth curve
        if sm_: pts=cat(pts,sm_)
        pts=[V(p) for p in pts]; k=len(pts); rs=r if hasattr(r,'__len__') else None
        if rs and len(rs)!=k: rs=[float(it(i/(k-1),np.linspace(0,1,len(rs)),rs)) for i in range(k)]
        R0=(rs[0] if rs else r); rep=max(1,round(2*pi*R0*K*1.0/.5*1)) ; l=0; up=None; PP=[];UV=[]; o=(rr(0,1),rr(0,1)) if m!='bktyre' else (0,0)
        for i,p in enumerate(pts):
            t=(pts[(i+1)%k]-pts[i-1]) if closed else (pts[min(i+1,k-1)]-pts[max(i-1,0)]); t.normalize()
            if up is None: up=t.orthogonal().normalized()
            up=(up-t*up.dot(t)).normalized(); sd=t.cross(up); q=rs[i] if rs else r
            if i:l+=(p-pts[i-1]).length
            PP.append([p+(up*c_(2*pi*j/n)+sd*s_(2*pi*j/n))*q for j in range(n+1)]); UV.append([(o[0]+l*K,o[1]+2*pi*R0*K*j/n) for j in range(n+1)])
        s.grid(m,PP,UV,close_u=closed,flip=True)
        if cap and not closed:
            for e,f in((PP[0],0),(PP[-1],1)): s.add(m,e[:n],[tuple(range(n)) if f else tuple(reversed(range(n)))],[(o[0]+v.x*K,o[1]+v.z*K) for v in e[:n]],smooth=False)
    def lt(s,m,o,ax,prof,n=28,cl=0): # turned part: prof (along, radius), outwards facing when it runs along +ax
        ax=V(ax).normalized(); u=ax.orthogonal().normalized(); w=ax.cross(u); L=[0]
        for a,b in zip(prof,prof[1:]): L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
        R0=max(r for h,r in prof); G=[[V(o)+ax*h+(u*c_(2*pi*j/n)+w*s_(2*pi*j/n))*r for h,r in prof] for j in range(n+1)]
        s.grid(m,G,[[(2*pi*R0*K*j/n,l*K) for l in L] for j in range(n+1)],smooth=True)
    def sharp(s,m,o,ax,prof,n=28): # the same with crisp edges: every stretch its own strip
        for a,b in zip(prof,prof[1:]): s.lt(m,o,ax,[a,b],n)
def spokes(b,R,hubr,flz,n,m,r=.0011,cross=3,gap=()): # laced wheel around the y axis at the origin
    for i in range(n):
        if i in gap: continue
        sd=1 if i%2 else -1; a=2*pi*i/n; q=a+(1 if (i//2)%2 else -1)*cross*2*pi/n*.95
        b.tb(m,[(c_(q)*hubr,sd*flz,s_(q)*hubr),(c_(a)*R,sd*.004,s_(a)*R)],r,4,cap=False); b.tb('bksteel',[(c_(a)*(R-.016),sd*.0045,s_(a)*(R-.016)),(c_(a)*R,sd*.004,s_(a)*R)],.0021,5,cap=False)
def tyre(b,Rm,r,tw,seg,k=18,blocks=None): # Rm: middle of the casing, r: its section, a little taller than wide
    G=[];UV=[];rep=round(2*pi*(Rm+r)/ (16*.0135*(r/.027)))
    for i in range(seg+1):
        a=2*pi*i/seg; row=[];u=[]
        for j in range(k+1):
            f=-2.62+5.24*j/k; y=s_(f)*r*tw; z=Rm+c_(f)*r; row.append(V((c_(a)*z,y,s_(a)*z))); u.append((i/seg*rep,j/k))
        G.append(row);UV.append(u)
    b.grid('bktyre',G,UV,flip=True)
def orient(b): pass
def stud(b,p,n,r=.005,m='bksteel',h=.004): b.sharp(m,p,n,[(0,r),(h,r),(h,0.0001)],6)
def knob(b,a,e,m,r,n=14): pass
def chainline(x0,z0,r0,x1,z1,r1,n): # closed loop over two sprockets, evenly spaced
    d=math.hypot(x1-x0,z1-z0); th=math.atan2(z1-z0,x1-x0); g=math.acos((r0-r1)/d); pts=[]
    A=[(x0+r0*c_(th+t),z0+r0*s_(th+t)) for t in np.linspace(g,2*pi-g,40)]; B_=[(x1+r1*c_(th+t),z1+r1*s_(th+t)) for t in np.linspace(-g,g,20)]
    L=A+B_; L.append(L[0]); D=np.r_[0,np.cumsum([math.hypot(L[i+1][0]-L[i][0],L[i+1][1]-L[i][1]) for i in range(len(L)-1)])]; X=np.linspace(0,D[-1],n,endpoint=False)
    return [(float(np.interp(x,D,[p[0] for p in L])),float(np.interp(x,D,[p[1] for p in L]))) for x in X],D[-1]
def chain(b,L,y,m='bkrust',sc=1.):
    n=len(L)
    for i in range(n):
        a,c=L[i],L[(i+1)%n]; p=V((a[0],y,a[1])); q=V((c[0],y,c[1])); d=(q-p); l=d.length; d.normalize(); u=V((0,1,0)); w=d.cross(u); R=Matrix((d,u,w)).transposed(); o=.0036 if i%2 else .0022
        for sd in(-1,1): b.box(m,(p+q)/2+u*o*sd,(l*1.45,.0012,.0082*sc),R,.0008)
        b.tb(m,[p-u*.0045,p+u*.0045],.0026,5)
def ring(b,m,c,R0,R1,y0,y1,n=46,teeth=0,holes=None): # flat ring (chainring): front, back, edges. teeth cut into the outside
    a=[2*pi*i/(n*4) for i in range(n*4+1)]; ro=[R1+(.0042*(0.5-.5*c_(4*pi/2*i/2*1.0))*1 if teeth else 0) for i in range(len(a))]
    if teeth: ro=[R1+.0045*max(0,c_(i*pi/2)) for i in range(len(a))]
    C=V(c); p=lambda r,t,y:C+V((c_(t)*r,y,s_(t)*r))
    for y,f in((y0,1),(y1,0)): b.grid(m,[[p(R0,t,y),p(r,t,y)] for t,r in zip(a,ro)],[[(c_(t)*R0*K,s_(t)*R0*K),(c_(t)*r*K,s_(t)*r*K)] for t,r in zip(a,ro)],flip=bool(f),smooth=False)
    b.grid(m,[[p(r,t,y0),p(r,t,y1)] for t,r in zip(a,ro)],smooth=False,flip=True); b.grid(m,[[p(R0,t,y0),p(R0,t,y1)] for t in a],smooth=False)
def pedal(nm,par,loc,sd,black): # block pedal, its own part so that it stays level
    e=empty(nm,loc,par); b=Q(); w=.092; y=lambda t:sd*(.014+t)
    b.tb('bksteel',[(0,y(-.012),0),(0,y(w*1.05),0)],.0052,8)
    for x in(-.030,.030):
        b.box('bkrub' if not black else 'bkblack',(x,y(w/2),0),(.020,w,.024),None,.004)
        for i in range(7): b.box('bkrub' if not black else 'bkblack',(x,y(.010+i*w*.13),0),(.0215,.006,.0275),None,.0015)
    for t in(.0,w): b.box('bkrust' if not black else 'bkalu',(0,y(t),0),(.086,.003,.020),None,.001)
    for x in(-.0425,.0425): b.box('bkrefl',(x,y(w/2),0),(.004,.046,.013),None,.001)
    b.make(nm+'_m',parent=e); return e
def zip_(b,p,ax,r,col=(.05,.05,.05)): # cable tie with its tail
    b.tint=col; b.torus('bkplain',p,ax,r,.0016,14,4); b.tint=(1,1,1)
root=None
# =====================================================================================================  the beater: a 26 inch cruiser like the maroon one in the photos
def beater():
    R=.333; wb=1.12; xr,xf=-wb/2,wb/2; BB=(-.105,.288); ST=(-.292,.690); HL=(.372,.688); HU=(.322,.812)
    F=Q(); red='bkred'; t=.0143
    # ---- frame: arched top tube that runs on as seat stays, the lower bar, the swooping down tube
    ht=(V((HU[0],0,HU[1]))-V((HL[0],0,HL[1]))); hd=ht.normalized()
    F.tb(red,[V((HL[0],0,HL[1]))-hd*.004,V((HU[0],0,HU[1]))+hd*.004],.0185,16)
    for e,sg in((HL,-1),(HU,1)): F.sharp('bkchrome',V((e[0],0,e[1]))+hd*sg*.002,hd*sg,[(0,.0188),(0,.0215),(.010,.0215),(.013,.0170),(.013,.0001)],20)
    F.tb(red,[P3(.334,.785),P3(.20,.822),P3(.02,.828),P3(-.15,.788),P3(ST[0]+.01,ST[1]-.006)],t,12,8)
    F.tb(red,[P3(.360,.722),P3(.20,.738),P3(.02,.732),P3(-.14,.694),P3(-.262,.628)],.0112,12,8)
    F.tb(red,[P3(.374,.690),P3(.300,.640),P3(.215,.545),P3(.155,.430),P3(.075,.335),P3(-.03,.293),P3(BB[0]+.02,BB[1])],.0165,14,9)
    sx=lambda z:BB[0]+(ST[0]-BB[0])*(z-BB[1])/(ST[1]-BB[1])
    F.tb(red,[P3(BB[0]-.004,BB[1]+.01),P3(*ST)],.0143,14)
    F.sharp(red,(BB[0],-.036,BB[1]),(0,1,0),[(0,.0275),(.072,.0275)],24)
    for sd in(-1,1):
        F.sharp('bkchrome',(BB[0],sd*.036,BB[1]),(0,sd,0),[(0,.0275),(.006,.0255),(.008,.014),(.008,.006)],22)
        F.tb(red,[P3(ST[0]-.002,ST[1]-.012,sd*.010),P3(-.37,.642,sd*.044),P3(-.455,.545,sd*.056),P3(-.525,.425,sd*.060),P3(xr+.006,R+.012,sd*.061)],[.0096,.0096,.0086,.0072],10,7)
        F.tb(red,[P3(BB[0]-.020,BB[1]-.002,sd*.022),P3(-.20,.292,sd*.040),P3(-.33,.306,sd*.050),P3(xr+.03,R-.006,sd*.060)],[.0106,.0106,.0090,.0078],10,7)
        F.box(red,(xr-.004,sd*.061,R+.002),(.075,.0042,.028),None,.001)
        F.sharp('bkchrome',(xr,sd*.063,R),(0,sd,0),[(0,.0125),(.0015,.0125),(.0015,.0092),(.0085,.0092),(.0085,.0052),(.016,.0052),(.016,.0001)],6)
    F.tb(red,[P3(-.352,.648,-.040),P3(-.352,.648,.040)],.0065,8); F.tb(red,[P3(-.205,.293,-.038),P3(-.205,.293,.038)],.0075,8)
    F.torus(red,(ST[0],0,ST[1]-.006),(ST[0]-BB[0],0,ST[1]-BB[1]),.0155,.0035,18,6); stud(F,(ST[0]-.022,.010,ST[1]-.008),(0,1,0),.005,'bkrust',.008)
    # seat post, saddle with its springs and the pink fur
    ax=(V(P3(*ST))-V(P3(*BB))).normalized(); SP=P3(*ST)+ax*.145
    F.tb('bkchrome',[P3(*ST)-ax*.01,SP],.0120,12); SZ=SP+V((-.018,0,.028))
    F.box('bkrust',SP+V((0,0,.004)),(.030,.050,.022),None,.005)
    def top(u,w): # u: 0 at the back to 1 at the nose, w: -1..1 across
        h=float(it(u,[0,.10,.28,.5,.72,.92,1],[.085,.122,.126,.082,.042,.028,.012])); x=-.155+.292*u; z=.052+.012*c_(u*5.2+.5)-.006*(u>.9)-abs(w)**2.6*(.020+.018*(1-u))+(.012*(1-u)**2); return SZ+V((x,w*h,z))
    us=np.linspace(0,1,20); ws=np.linspace(-1,1,15)
    F.sh('bktan',[[top(u,w) for w in ws] for u in us],SZ+V((0,0,-.3)),uv=[[(u*.6,w*.25) for w in ws] for u in us])
    F.sh('bkblack',[[top(u,w)+V((0,0,0)),top(u,w)+V((0,-w*.008,-.032-.010*(1-u)))] for u,w in [(u,1) for u in us]+[(1,w) for w in ws[::-1]]+[(u,-1) for u in us[::-1]]+[(0,w) for w in ws]],SZ)
    def patch(m,us_,wf,o,col,rag=0): # a piece that lies on the saddle: along u, from wf(u)[0] to wf(u)[1] across
        F.tint=col; g=[[top(u,a+(b-a)*k/6)+V((0,0,o*(0.35 if k in(0,6) else 1)))+V((0,0,0)) for k in range(7)] for u in us_ for a,b in[wf(u)]]; F.sh(m,g,SZ+V((0,0,-.3)),uv=[[(u*.8,k*.03) for k in range(7)] for u in us_]); F.tint=(1,1,1)
    random.seed(31); jag=[rr(-.05,.05) for _ in range(40)]
    tear=lambda g:(lambda u:(-.16-g-.20*s_(pi*cl_((u-.16)/.34))+jag[int(u*39)%40]*.9,-.16+g+.17*s_(pi*cl_((u-.16)/.34))+jag[int(u*67)%40]*.9)); cl_=lambda x:min(1,max(0,x))
    patch('bkplain',np.linspace(.16,.50,22),tear(.05),.0010,(.10,.055,.035)); patch('bkplain',np.linspace(.17,.49,22),tear(.0),.0026,(.62,.50,.24)); patch('bkplain',np.linspace(.24,.42,14),tear(-.09),.0034,(.74,.64,.36))
    for u0,u1,sl in((.55,.655,.05),(.635,.74,-.06),(.06,.155,.03)):
        for i_ in range(1): patch('bkalu',np.linspace(u0,u1,7),lambda u:(-1.0,1.0),.0036,(1.25,1.25,1.28))
        for sd in(-1,1): F.tint=(1.25,1.25,1.28); F.sh('bkalu',[[top(u+sl*k,sd)+V((0,sd*.0016-sd*.008*k,-.040*k+.001)) for k in(0,.5,1)] for u in np.linspace(u0,u1,5)],SZ); F.tint=(1,1,1)
    for sd in(-1,1):
        n=5; F.tb('bkrust',[SZ+V((-.110+.0165*c_(a),sd*.066+.0165*s_(a),-.040+.066*a/(2*pi*n))) for a in np.linspace(0,2*pi*n,70)],.0026,5)
        F.tb('bkrust',[SZ+V((.125,sd*.010,.018)),SZ+V((.06,sd*.022,-.012)),SZ+V((-.02,sd*.028,-.020)),SZ+V((-.110,sd*.066,-.042))],.0034,6,5)
    random.seed(5)
    for i in range(420): # what is left of a fur cover: tufts around the edge
        u=random.random()**1.5*.7; w=random.choice((-1,1))*rr(.88,1.0); p=top(u,w*.99); e=.01; n=((top(min(1,u+e),w)-top(max(0,u-e),w)).cross(top(u,min(1,w+e))-top(u,max(-1,w-e)))).normalized(); n=n if n.z>0 else -n
        if abs(w)>.86: p+=V((0,0,-rr(0,.026))); n=V((0,w,0))*1.0+V((0,0,-.2))
        if u<.05: n=V((-1,w*.6,-.1))
        d=(n*.62+V((rr(-.55,.35),rr(-.5,.5),rr(-.5,.1)))).normalized(); l=rr(.014,.030); q=d.cross(V((rr(-1,1),rr(-1,1),rr(-1,1)))).normalized()*rr(.0022,.0042); m_=p+d*l*.55+V((0,0,-.001)); t_=p+d*l+V((0,0,-.006*rr(.3,1.4)))
        k=rr(.55,1.1); F.tint=(.62*k,.12*k,.30*k) if random.random()<.85 else (.55*k,.38*k,.36*k); F.add('bkfur',[p-q,p+q,m_+q*.8,m_-q*.8,t_],[(0,1,2,3),(3,2,4)],[(0,0)]*5); F.add('bkfur',[p-q,p+q,m_+q*.8,m_-q*.8,t_],[(3,2,1,0),(4,2,3)],[(0,0)]*5)
    F.tint=(1,1,1)
    # chain guard on the right, hockey stick shape, dented; brake arm, rear rack with the crate
    CR=.094; cx,cz=BB; yR=-.046
    def cg(o,y): # outline from the front of the chainring over the top to the rear hub
        pts=[(cx+c_(a)*(CR+o),cz+s_(a)*(CR+o)) for a in np.linspace(-.75,pi/2+.05,14)]+[(cx-.10,cz+.099+o*.9),(cx-.24,cz+.098+o*.7),(cx-.36,cz+.094+o*.5),(cx-.43,cz+.082+o*.3)]; return [V((x,y+.0025*s_(x*23),z)) for x,z in cat(pts,2)]
    o_=cg(.016,yR-.012); i_=cg(-.022,yR-.012); F.sh(red,[[a,b] for a,b in zip(o_,i_)],(cx,1,cz)); F.sh(red,[[a+V((0,.001,0)),b+V((0,.001,0))] for a,b in zip(o_,i_)],(cx,-1,cz)); lip=cg(.016,yR+.006); F.sh(red,[[a,b] for a,b in zip(o_,lip)],(cx-.1,0,cz)); F.sh(red,[[a-V((0,0,.001)),b-V((0,0,.001))] for a,b in zip(o_,lip)],(cx-.1,0,cz+3))
    F.tint=(1,1,1); F.sh('bkcream',[[a*.5+b*.5+V((0,-.0012,.0045)),a*.5+b*.5+V((0,-.0012,-.0045))] for a,b in list(zip(o_,i_))[10:]],(cx,1,cz))
    F.box('bkrust',(xr+.085,.066,R-.014),(.175,.0035,.017),Matrix.Rotation(.10,3,'Y'),.001); F.torus('bkrust',(xr+.165,.055,R-.024),(1,0,.1),.0125,.0022,12,4)
    rz=.735; rx0,rx1=-.80,-.415
    for sd in(-1,1):
        F.tb('bkblack',[P3(rx1,rz,sd*.050),P3(rx0,rz+.006,sd*.060)],.0050,8); F.tb('bkblack',[P3(-.70,rz,sd*.060),P3(xr-.012,R+.02,sd*.072)],.0045,7); F.tb('bkblack',[P3(-.55,rz,sd*.056),P3(xr-.006,R+.02,sd*.072)],.0045,7); F.tb('bkblack',[P3(rx1,rz,sd*.050),P3(-.362,.655,sd*.040)],.0040,7)
    for x in np.linspace(rx1,rx0,5): F.tb('bkblack',[P3(x,rz+.002,-.056),P3(x,rz+.002,.056)],.0045,7)
    for y in(-.02,.02): F.tb('bkblack',[P3(rx1,rz+.002,y),P3(rx0,rz+.006,y)],.0032,6)
    # milk crate: 33 x 33 x 28 cm, a little askew, walls with real openings
    cw,cd,chh=.325,.325,.265; X=Matrix.Translation((-.612,.004,rz+.008))@Matrix.Rotation(.045,4,'Z')@Matrix.Rotation(.02,4,'Y'); F.X=X; cr='bkcrate'; th=.006
    def bb(c,sz,bev=.002): F.box(cr,c,sz,None,bev)
    for k in range(4):
        rot=Matrix.Rotation(k*pi/2,4,'Z'); F.X=X@rot; h=cd/2
        bb((h,0,.014),(th,cw,.028)); bb((h,0,chh-.030),(th,cw,.060)); bb((h+.006,0,chh-.004),(.016,cw+.022,.008)); bb((h+.005,0,chh-.058),(.012,cw+.012,.005))
        for y in np.linspace(-cw/2+.012,cw/2-.012,8): bb((h,y,chh/2-.02),(th,.011 if abs(y)<cw/2-.02 else .024,chh-.08))
        for z in(.075,.130,.180): bb((h,0,z),(th*.9,cw,.010))
        bb((h+.004,cw/2-.004,chh/2),(.012,.012,chh-.01))
    F.X=X
    for y in np.linspace(-cw/2+.02,cw/2-.02,9): bb((0,y,.006),(cd,.008,.006),.001); bb((y,0,.008),(.008,cw,.006),.001)
    # in it: a water jug, a rolled blanket, a small speaker, a coil of rope
    F.tint=(.62,.75,.80); F.lt('bkplain',(-.075,.075,.012),(0,0,1),[(0,.0001),(0,.066),(.01,.072),(.20,.072),(.235,.052),(.262,.022),(.285,.022)],22); F.tint=(.06,.16,.55); F.sharp('bkplain',(-.075,.075,.295),(0,0,1),[(-.008,.027),(.014,.027),(.014,.0001)],18)
    F.tint=(.09,.085,.08); F.lt('bkplain',(.065,-.14,.20),(0,1,0),[(0,.0001),(0,.046),(.008,.050),(.20,.050),(.208,.046),(.208,.0001)],22); F.tint=(.34,.33,.31); F.lt('bkplain',(.065,-.118,.20),(0,1,0),[(0,.0508),(.155,.0508)],22); F.tint=(.75,.33,.05)
    for y in(-.145,.073): F.torus('bkplain',(.065,y,.20),(0,1,0),.046,.005,22,6)
    random.seed(9)
    for i in range(9): a=i*.7; F.tint=(.46-.02*(i%3),.30,.10+.02*(i%2)); F.sh('bkplain',[[V((-.10+.062*c_(q)*(1+.10*s_(q*3+i)),-.145+i*.017+k*.017,.10+.085*s_(q)*(1+.06*c_(q*2+i*2)))) for q in np.linspace(0,2*pi,15)] for k in(0,1)],V((-.10,-.145+i*.017,.10)))
    F.tint=(1,1,1); F.X=None
    for x,y in((-.46,.05),(-.46,-.05),(-.76,.055),(-.76,-.055)): zip_(F,(x,y,rz+.010),(1,0,0),.013)
    # bungee over the crate, whip flag
    F.tint=(.03,.18,.50); F.tb('bkplain',[P3(-.61,rz,-.068),P3(-.612,rz+.15,-.176),P3(-.615,rz+.279,-.182),P3(-.62,rz+.300,0),P3(-.615,rz+.279,.186),P3(-.612,rz+.15,.180),P3(-.61,rz,.068)],.0040,6,5); F.tint=(1,1,1)
    fl=[P3(xr-.01,R+.02,.078),P3(xr-.05,.70,.084)]  # the whip above this is bent by the page, see velo.js; F.tint=(.85,.84,.80); F.tb('bkplain',fl,.0034,6,6); F.tint=(1,1,1)
    # tail light and lock
    F.box('bkblack',(-.806,0,rz-.012),(.016,.060,.034),None,.004); F.box('bktail',(-.8155,0,rz-.012),(.006,.050,.026),None,.003)
    F.tb('bkblack',[P3(-.205,.585,.020),P3(-.215,.60,.075),P3(-.15,.665,.082),P3(-.085,.60,.075),P3(-.09,.56,.020)],.0070,8,6); F.tb('bkblack',[P3(-.255,.50,.045),P3(-.055,.60,.045)],.013,10)
    # a strip of small lights wound around the frame
    def wrap(pts,r,turn,off): 
        q=cat(pts,10); q=[V(p) for p in q]; L=[0]
        for a,b in zip(q,q[1:]): L.append(L[-1]+(b-a).length)
        out=[]
        for i in range(len(q)):
            t_=(q[min(i+1,len(q)-1)]-q[max(i-1,0)]).normalized(); u=V((0,1,0)); w=t_.cross(u); a=L[i]/turn*2*pi+off; out.append(q[i]+(u*c_(a)+w*s_(a))*r)
        return out
    def ledline(b,pts,r,u0=0,sc=1.):
        pts=[V(p) for p in pts]; up=None; G=[];U=[];l=0;n=6;k=len(pts)
        for i,p in enumerate(pts):
            t_=(pts[min(i+1,k-1)]-pts[max(i-1,0)]).normalized(); up=t_.orthogonal().normalized() if up is None else (up-t_*up.dot(t_)).normalized(); sd=t_.cross(up); l+=(p-pts[i-1]).length if i else 0
            G.append([p+(up*c_(2*pi*j/n)+sd*s_(2*pi*j/n))*r for j in range(n+1)]); U.append([(u0+l*sc,j/n) for j in range(n+1)])
        b.grid('bkled',G,U,flip=True)
    tp=[P3(.325,.790),P3(.20,.822),P3(.02,.828),P3(-.15,.788),P3(ST[0]+.03,ST[1]+.006)]; ledline(F,wrap(tp,.0172,.155,0),.0030)
    dn=[P3(.355,.678),P3(.300,.640),P3(.215,.545),P3(.155,.430),P3(.075,.335),P3(-.03,.293)]; ledline(F,wrap(dn,.0195,.15,1),.0030,2)
    F.make('frame',parent=body)
    # flag, its own part so that the page can wave it
    e=empty('flag',(-.870,.160,1.83),body); G=Q(); G.tint=(.95,.45,.04); ux=np.linspace(0,1,12)
    G.sh('bkplain',[[V((-u*.30,.0,.135*(1-u)*w_+.0*u)) for w_ in(-1,-.33,.33,1)] for u in ux],(0,-3,0)); G.sh('bkplain',[[V((-u*.30,.0008,.135*(1-u)*w_)) for w_ in(-1,-.33,.33,1)] for u in ux],(0,3,0)); G.make('flag_m',parent=e)
    # ---- fork, bars, basket: everything that turns
    ang_=math.atan2(-hd.x,hd.z); st=empty('steer',(HU[0],0,HU[1]),body); S=Q(); O=V((HU[0],0,HU[1])); D=-hd; fx=lambda p:V(p)-O
    cr_=V((HL[0],0,HL[1]))+D*.016
    S.X=Matrix.Translation(-O)
    S.sharp('bkchrome',cr_+D*-.012,D,[(0,.021),(.008,.021),(.008,.016)],20); S.box(red,cr_+D*.012,(.034,.086,.026),Matrix.Rotation(-ang_,3,'Y'),.008)
    for sd in(-1,1):
        S.tb(red,[cr_+D*.006+V((0,sd*.034,0)),cr_+D*.05+V((.001,sd*.046,0)),cr_+D*.18+V((.000,sd*.050,0)),V((.515,sd*.052,.43)),V((xf-.008,sd*.053,R+.012))],[.0135,.0130,.0110,.0085,.0078],12,7); S.box(red,(xf,sd*.053,R),(.026,.005,.034),None,.002)
        S.sharp('bkchrome',(xf,sd*.056,R),(0,sd,0),[(0,.0115),(.0015,.0115),(.0015,.0090),(.0085,.0090),(.0085,.0048),(.015,.0048),(.015,.0001)],6)
    for h,r in((.000,.0200),(.009,.0170)): S.sharp('bkchrome',O+hd*(.014+h),hd,[(0,r),(.008,r),(.008,.012)],8)
    q0=O+hd*.03; S.tb('bkchrome',[q0,O+hd*.085,O+hd*.120+V((.008,0,.004)),O+hd*.128+V((.045,0,.010))],[.0112,.0112,.0125,.0150],12,5); cl=O+hd*.128+V((.050,0,.010)); S.sharp('bkchrome',cl+V((0,-.021,0)),(0,1,0),[(0,.013),(0,.0205),(.042,.0205),(.042,.013)],20); stud(S,cl+V((-.008,0,.020)),(0,0,1),.005,'bkrust',.006)
    gr={}
    for sd in(-1,1):
        bp=[cl,cl+V((.002,sd*.05,.002)),cl+V((.018,sd*.135,.040)),cl+V((.012,sd*.225,.098)),cl+V((-.080,sd*.300,.118)),cl+V((-.215,sd*.335,.112)),cl+V((-.365,sd*.350,.092))]; Bp=[V(p) for p in cat(bp,8)]; S.tb('bkchrome',Bp,.0111,12)
        a,bn=Bp[-9],Bp[-1]; gd=(bn-a).normalized(); ga=bn-gd*.122; gp=[(0,.0135),(.004,.0185),(.010,.0185)]+[(.014+i*.0098+o,.0166+(.0014 if o==.005 else 0)) for i in range(10) for o in(0,.005)]+[(.114,.0178),(.124,.0178),(.128,.0140),(.1285,.0001)]; S.lt('bkrub',ga,gd,gp,16); gr[sd]=ga+gd*.060; gr[sd*2]=gd
        if sd>0: S.tint=(1.25,1.25,1.28); S.lt('bkalu',ga+gd*-.018,gd,[(0,.0112),(.001,.0127),(.016,.0131),(.020,.0190),(.034,.0192),(.035,.0170)],16); S.tint=(1,1,1)
        # tassels
        random.seed(3+sd)
        for i in range(26): a_=rr(0,6.3); q=bn+gd*.006+V((0,c_(a_),s_(a_)))*.006; l=rr(.10,.17); S.tint=[(.85,.10,.38),(.90,.80,.15),(.15,.55,.80)][i%3]; w_=V((0,.0014,0)); m1=q+gd*.03+V((0,c_(a_)*.012,-.014)); m2=q+gd*.05+V((rr(-.02,.02),c_(a_)*.03,-l)); m0=(m1+m2)/2+V((-.008,0,.01)); S.add('bkplain',[q-w_,q+w_,m1+w_,m1-w_,m0+w_,m0-w_,m2],[(0,1,2,3),(3,2,4,5),(5,4,6)]); S.add('bkplain',[q-w_,q+w_,m1+w_,m1-w_,m0+w_,m0-w_,m2],[(3,2,1,0),(5,4,2,3),(6,4,5)])
        S.tint=(1,1,1)
    # bell on the left
    bl=cl+V((-.110,.306,.132)); S.lt('bkchrome',bl,(0,0,1),[(0,.027),(.006,.0272),(.018,.022),(.026,.011),(.029,.0001)],24); S.sharp('bkchrome',bl,(0,0,-1),[(0,.0268),(.001,.0268),(.001,.008),(.014,.008)],16); S.tb('bkrust',[bl+V((.02,-.005,-.004)),bl+V((.045,-.014,.002))],.003,6)
    # wire basket with plastic flowers
    bx=lambda x,y,z:V((.500+x,y,.845+z)); w0,w1,d0,d1,bh=.13,.165,.085,.115,.215
    def cor(k): f=k; w=w0+(w1-w0)*f; d=d0+(d1-d0)*f; c=.03; o=[]; 
    def loop(f): 
        w=w0+(w1-w0)*f; d=d0+(d1-d0)*f; c=.035; o=[]
        for sx_,sy in((1,1),(-1,1),(-1,-1),(1,-1)):
            for a in np.linspace(0,pi/2,5): 
                a_=a+{(1,1):0,(-1,1):pi/2,(-1,-1):pi,(1,-1):1.5*pi}[(sx_,sy)]; o.append(bx(sx_*(d-c)+c*c_(a_),sy*(w-c)+c*s_(a_),f*bh))
        return o
    for f,r in((0,.0026),(.2,.0015),(.4,.0015),(.6,.0015),(.8,.0015),(1,.0036)): S.tb('bkblack',loop(f),r,5,closed=True)
    def along(L,n): 
        L=L+[L[0]]; D_=np.r_[0,np.cumsum([(b-a).length for a,b in zip(L,L[1:])])]; return [V([float(np.interp(x,D_,[p[i] for p in L])) for i in range(3)]) for x in np.linspace(0,D_[-1],n,endpoint=False)]
    for a,b in zip(along(loop(0),44),along(loop(1),44)): S.tb('bkblack',[a,b],.0015,4,cap=False)
    for y in np.linspace(-w0+.01,w0-.01,11): S.tb('bkblack',[bx(-d0,y,0),bx(d0,y,0)],.0015,4,cap=False)
    for x in(-.04,0,.04): S.tb('bkblack',[bx(x,-w0,0),bx(x,w0,0)],.0018,4,cap=False)
    for sd in(-1,1): S.tb('bkblack',[bx(-.02,sd*.06,0),V((xf-.02,sd*.066,.55)),V((xf,sd*.066,R+.006))],.0030,6,4); S.tb('bkblack',[bx(-.10,sd*.05,.17),cl+V((.0,sd*.045,.0))],.0040,6)
    random.seed(21); cols=[(.90,.10,.30),(.95,.62,.05),(.95,.90,.85),(.48,.14,.62),(.95,.30,.08)]
    for i in range(15):
        f=[.97,.9][i%2]; L=along(loop(f),60); q=L[[1,4,8,13,17,20,24,29,33,38,42,46,50,54,57][i]]; n=(q-bx(0,0,f*bh)); n.z=.01; n=(n.normalized()+V((rr(-.3,.3),rr(-.3,.3),rr(.1,.7)))).normalized(); q=q+n*.010; u=n.orthogonal().normalized(); w=n.cross(u); rf=rr(.024,.036); col=cols[random.randrange(5)]; np_=random.choice((5,6,8))
        for k in range(np_):
            a=2*pi*k/np_; d=u*c_(a)+w*s_(a); t_=n.cross(d); k_=rr(.8,1.1); S.tint=tuple(x*k_ for x in col); pv=[q,q+d*rf*.45+t_*rf*.30+n*.006,q+d*rf*.95+t_*rf*.20+n*.002,q+d*rf+n*.0,q+d*rf*.95-t_*rf*.20+n*.002,q+d*rf*.45-t_*rf*.30+n*.006]; S.add('bkplain',pv,[(0,5,4,3,2,1)],smooth=False); S.add('bkplain',[p-n*.0006 for p in pv],[(0,1,2,3,4,5)],smooth=False)
        S.tint=(.95,.72,.10); S.lt('bkplain',q+n*.002,n,[(0,.008),(.005,.006),(.007,.0001)],9)
        for k in range(2): a=rr(0,6.3); d=u*c_(a)+w*s_(a); t_=n.cross(d); S.tint=(.10,.30,.08); pv=[q-n*.004,q-n*.004+d*.025+t_*.010,q-n*.008+d*.050,q-n*.004+d*.025-t_*.010]; S.add('bkplain',pv,[(0,1,2,3)],smooth=False); S.add('bkplain',[p-n*.0005 for p in pv],[(3,2,1,0)],smooth=False)
    S.tint=(1,1,1)
    # a cheap clip-on lamp under the bars
    S.lt('bkblack',cl+V((.020,-.060,-.004)),(1,0,-.06),[(0,.0001),(0,.012),(.030,.015),(.052,.017),(.052,.0145)],14); S.lt('bklamp',cl+V((.068,-.060,-.007)),(1,0,-.06),[(0,.0148),(.004,.0001)],14)
    S.make('steer',parent=st)
    fe=empty('rattle',cr_+D*.030-O,st); G=Q(); G.X=Matrix.Translation(-(cr_+D*.030)); A=np.linspace(.62,2.72,34); Y=np.linspace(-1,1,9); fR=R+.020
    sec=lambda o:[[V((xf+c_(a)*(fR+o-.014*abs(y)**2.4+.0035*s_(a*9)+.007*max(0,a-2.3)*4*(1+y*.5)),y*(.0330+.0015*s_(a*13))+.004*s_(a*3.1),R+s_(a)*(fR+o-.014*abs(y)**2.4+.0035*s_(a*9)+.007*max(0,a-2.3)*4))) for y in Y] for a in A]
    G.sh(red,sec(0),(xf,0,R)); g2=sec(-.0016); G.sh('bkrust',[[2*V((xf,0,R))-p for p in r] for r in g2],(xf,0,R)) if 0 else G.grid('bkrust',g2,flip=True); G.grid('bkrust',g2,flip=False)
    G.box('bkrust',cr_+D*.030+V((-.004,0,-.004)),(.018,.022,.020),None,.002); stud(G,cr_+D*.030+V((-.014,0,.0)),(-1,0,0),.006,'bkrust',.007)
    for sd in(-1,1): G.tb('bkrust',[V((xf+c_(2.25)*(fR-.004),sd*.032,R+s_(2.25)*(fR-.004))),V((xf-.10,sd*.050,R+.14)),V((xf-.004,sd*.062,R+.016))],.0022,5,4)
    G.tint=(.95,.95,.97); G.tb('bkalu',[V((xf+c_(1.50+t*.004)*(fR+.0028),-.034+.068*t/12,R+s_(1.50)*(fR+.0028)-.014*abs(-1+2*t/12)**2.4)) for t in range(13)],.0016,4) if 0 else None; G.tint=(1,1,1); G.make('rattle_m',parent=fe)
    empty('head_L',(cl.x+.07,.060,cl.z-.007),body); empty('head_R',(cl.x+.07,.060,cl.z-.007),body)
    for sd,nm in((1,'grip_L'),(-1,'grip_R')): empty(nm,gr[sd]-O,st); empty(nm+'b',gr[sd]+gr[sd*2]*.05-O,st)
    # ---- wheels
    for nm,x in(('FL',xf),('RL',xr)):
        e=empty('wheel_'+nm,(x,0,R)); w=Q(); rear=nm=='RL'; rc=.279
        tyre(w,R-.0285,.0275,1.0,72)
        w.lt('bkrim',(0,0,0),(0,1,0),[(-.016,rc+.004),(-.0165,rc+.011),(-.0145,rc+.011),(-.013,rc+.002),(-.0125,rc-.006),(-.006,rc-.0100),(.006,rc-.0100),(.0125,rc-.006),(.013,rc+.002),(.0145,rc+.011),(.0165,rc+.011),(.016,rc+.004)][::-1],72)
        w.lt('bkrim',(0,0,0),(0,1,0),[(-.0165,rc+.011),(-.0165,rc-.001),(-.0125,rc-.0075),(-.006,rc-.0115),(.006,rc-.0115),(.0125,rc-.0075),(.0165,rc-.001),(.0165,rc+.011)],72)
        hr=.030 if rear else .019; spokes(w,rc-.010,hr*.92,.031,36,'bkrust' if rear else 'bksteel',.0012,3,gap=(7,) if rear else ())
        w.lt('bkchrome',(0,-.050,0),(0,1,0),[(0,.0001),(0,.011),(.014,.014),(.0175,hr),(.0205,hr),(.024,.021 if rear else .012),(.076,.021 if rear else .012),(.0795,hr),(.0825,hr),(.086,.014),(.100,.011),(.100,.0001)],24)
        if rear: ring(w,'bkrust',(0,0,0),.012,.0365,yR-.0012,yR+.0012,18,1)
        # valve, two round reflectors, spoke lights
        w.tb('bkrub',[(c_(.17)*(rc-.01),0,s_(.17)*(rc-.01)),(c_(.17)*(rc-.045),0,s_(.17)*(rc-.045))],.003,6)
        for a in(1.3,1.3+pi): w.box('bkrefl',(c_(a)*.19,0,s_(a)*.19),(.045,.010,.030),Matrix.Rotation(-a+pi/2,3,'Y'),.003)
        for i in range(6):
            a=2*pi*(i*6+.5)/36; ledline(w,[(c_(a)*.06,.0,s_(a)*.06),(c_(a)*.16,0,s_(a)*.16),(c_(a)*.262,0,s_(a)*.262)],.0030,4+i*.31,1.2)
        w.make('wheel_'+nm,parent=e); empty('wheel_'+nm[0]+'R',(x,0,R))
    # ---- crank: one bent piece of steel, a five-hole chainring, pedals on their own
    ce=empty('crank',(cx,0,cz),body); C=Q(); L_=.165
    C.tb('bkchrome',[(L_,-.084,0),(L_*.55,-.070,0),(.030,-.063,0),(.006,-.050,0),(0,-.032,0),(0,.032,0),(-.006,.050,0),(-.030,.063,0),(-L_*.55,.070,0),(-L_,.084,0)],[.0100,.0088,.0095,.0105,.0110,.0110,.0110,.0105,.0095,.0088,.0100],12,6)
    for sg in(1,-1): C.sharp('bkchrome',(sg*L_,-sg*.076,0),(0,-sg,0),[(0,.0001),(0,.0135),(.018,.0135),(.018,.0001)],16)
    ring(C,'bkchrome',(0,0,0),.072,CR-.004,yR-.0016,yR+.0016,46,1); ring(C,'bkchrome',(0,0,0),.012,.030,yR-.0016,yR+.0016,12)
    for i in range(5):
        a=2*pi*i/5+.3; d=V((c_(a),0,s_(a))); t_=V((-s_(a),0,c_(a))); 
        for y in(yR-.0015,yR+.0015): ps=[d*.027+t_*.010,d*.045+t_*.0065,d*.074+t_*.014,d*.074-t_*.014,d*.045-t_*.0065,d*.027-t_*.010]; C.fan('bkchrome',[p+V((0,y,0)) for p in ps],(0,0,0) if 0 else (0,yR,0))
    C.make('crank_m',parent=ce)
    pedal('ped_R',ce,(L_,-.090,0),-1,0); pedal('ped_L',ce,(-L_,.090,0),1,0)
    CH=Q(); Lc,tot=chainline(cx,cz,CR-.003,xr,R,.0385,112); chain(CH,Lc,yR); CH.make('chain',parent=body)
    # kickstand: hangs at the left behind the bottom bracket, folds back
    ke=empty('stand',(BB[0]-.060,.042,BB[1]-.008),body); k=Q(); k.sharp('bkchrome',(0,-.012,0),(0,1,0),[(0,.013),(.018,.013),(.018,.0001)],16); k.tb('bkchrome',[(0,0,0),(-.010,.030,-.03),(-.045,.145,-.243),(-.040,.150,-.254),(-.010,.150,-.258)],.0072,9,4); k.make('stand_m',parent=ke)
    empty('saddle',tuple(SZ+V((-.05,0,.050))),body)
    return dict(R=R,wb=wb)
# =====================================================================================================  the e-bike: 20 x 4 inch tyres, step-over frame, long tan seat
def ebike():
    R=.255; wb=1.20; xr,xf=-wb/2,wb/2; BB=(-.095,.292); HL=(.405,.640); HU=(.352,.795)
    F=Q(); red='bkcream'; bk='bkblack'; hd=(P3(*HU)-P3(*HL)).normalized()
    F.tb(red,[P3(*HL)-hd*.006,P3(*HU)+hd*.006],.0265,20)
    for e,sg in((HL,-1),(HU,1)): F.sharp(bk,P3(*e)+hd*sg*.005,hd*sg,[(0,.0265),(0,.0295),(.009,.0295),(.013,.0240),(.013,.0001)],24)
    # the big down tube: a rounded box 11 cm tall that holds the battery, and the bends into the seat tube and the rear
    def boxtube(m,pts,hw,hh,n=6,smn=9,r=.35):
        pts=[V(p) for p in cat(pts,smn)]; k=len(pts); hw=[float(it(i/(k-1),np.linspace(0,1,len(hw)),hw)) for i in range(k)]; hh=[float(it(i/(k-1),np.linspace(0,1,len(hh)),hh)) for i in range(k)]; G=[];U=[];l=0
        sec=[]
        for qx,qy in((1,1),(-1,1),(-1,-1),(1,-1)):
            for a in np.linspace(0,pi/2,n): a_=a+{(1,1):0,(-1,1):pi/2,(-1,-1):pi,(1,-1):1.5*pi}[(qx,qy)]; sec.append((qx*(1-r)+r*c_(a_),qy*(1-r)+r*s_(a_)))
        sec.append(sec[0])
        for i,p in enumerate(pts):
            t_=(pts[min(i+1,k-1)]-pts[max(i-1,0)]).normalized(); u=V((0,1,0)); w=t_.cross(u); l+=(p-pts[i-1]).length if i else 0; d=0; ro=[];uo=[]
            for j,(a,b) in enumerate(sec): ro.append(p+u*a*hw[i]+w*b*hh[i]); d+=(ro[j]-ro[j-1]).length if j else 0; uo.append((l*K,d*K))
            G.append(ro);U.append(uo)
        F.grid(m,G,U,flip=True)
        for e,f in((G[0],1),(G[-1],0)): F.add(m,e[:-1],[tuple(range(len(e)-1))[::-1] if f else tuple(range(len(e)-1))],[(v.x*K,v.z*K) for v in e[:-1]],smooth=False)
    boxtube(red,[P3(.385,.705),P3(.315,.610),P3(.165,.425),P3(.055,.312)],[.030,.036,.036,.032],[.052,.054,.054,.046])
    boxtube(red,[P3(.095,.345),P3(.030,.288),P3(-.060,.274),P3(-.150,.300)],[.032,.034,.036,.034],[.050,.042,.036,.034])
    # gusset with a grid of holes drawn as dark dots
    boxtube(red,[P3(-.130,.300),P3(-.165,.390),P3(-.185,.490),P3(-.150,.610),P3(-.110,.680)],[.026,.022,.020,.020,.022],[.030,.026,.024,.022,.020])
    F.tb(red,[P3(-.172,.560),P3(-.235,.640),P3(-.318,.690)],.0140,12,6)
    for sd in(-1,1): F.tb(red,[P3(-.040,.690,sd*.030),P3(-.115,.692,sd*.052),P3(-.30,.692,sd*.058),P3(-.655,.700,sd*.058),P3(-.690,.702,sd*.050)],.0118,12,6)
    for x in(-.10,-.305,-.50,-.685): F.tb(red,[P3(x,.692+(.008 if x<-.6 else 0),-.056),P3(x,.692+(.008 if x<-.6 else 0),.056)],.0100,10)
    F.tb(red,[P3(-.040,.690,-.032),P3(-.028,.692,0),P3(-.040,.690,.032)],.0118,12,4)
    # battery in the down tube, with its handle, lock and charge lights
    a=P3(.290,.600); b=P3(.105,.372); d=(a-b).normalized(); n=V((0,1,0)).cross(d); n=n if n.z>0 else -n; RR=Matrix((d,V((0,1,0)),n)).transposed(); c=(a+b)/2
    F.box(bk,c+n*.050,((a-b).length+.05,.060,.034),RR,.012); F.box(bk,a+n*.066,(.060,.050,.018),RR,.006); F.box('bkrub',c+n*.0675,((a-b).length*.72,.030,.003),RR,.001)
    for i in range(4): F.box('bkglow',b+d*(.045+i*.011)+n*.0675,(.006,.006,.002),RR,.0005) if 0 else None
    F.sharp('bksteel',a-d*.075+V((0,-.0365,0))+n*.02,(0,-1,0),[(0,.0085),(.003,.0085),(.003,.0001)],14)
    # BB shell, motor cable, controller box
    F.sharp(bk,(BB[0],-.042,BB[1]),(0,1,0),[(0,.0001),(0,.024),(.084,.024),(.084,.0001)],22)
    # long seat: tan, piped seam, quilted ridges, kicks up at the back
    sxs=np.linspace(0,1,34); sw=np.linspace(-1,1,17)
    def seat(u,w):
        x=.010-.560*u; h=float(it(u,[0,.05,.2,.5,.9,.97,1],[.060,.078,.092,.112,.118,.112,.090])); base=.712+.004*u; top_=float(it(u,[0,.06,.25,.45,.62,.85,.96,1],[.030,.052,.060,.058,.072,.082,.074,.050])); rid=.0035*abs(s_(u*pi*11))**.5*(1-abs(w)**4); a=abs(w); 
        zz=base+(top_+rid)*(1-a**5)**.5 if a<1 else base; return V((x,np.sign(w)*h*min(1,a*1.12)**.92,zz))
    F.sh('bktan',[[seat(u,w) for w in sw] for u in sxs],(-.27,0,.5),uv=[[(u*1.1,w*.25) for w in sw] for u in sxs])
    for e,uu in((0,0),(1,1)): F.sh('bktan',[[seat(uu,w),V((seat(uu,w).x,seat(uu,w).y,.711))] for w in sw],(-.27,0,.74))
    for sd in(-1,1): F.tb(bk,[seat(u,sd*.999)+V((0,sd*.001,.004)) for u in sxs],.0030,6); 
    F.box(bk,(-.27,0,.706),(.55,.150,.012),None,.003)
    for sd in(-1,1): F.sh(bk,[[V((seat(u,1).x,sd*(seat(u,1).y+.0004),.716)),V((seat(u,1).x,sd*(seat(u,1).y-.006),.700))] for u in sxs],(-.27,0,.708))
    # rear carrier with a folded blanket and bungees, tail lamp
    for sd in(-1,1): F.tb(bk,[P3(-.560,.700,sd*.075),P3(-.580,.745,sd*.092),P3(-.640,.765,sd*.105),P3(-.930,.772,sd*.105)],.0072,9,5); F.tb(bk,[P3(-.66,.700,sd*.060),P3(-.80,.735,sd*.090),P3(-.90,.768,sd*.105)],.0062,8,4)
    F.tb(bk,[P3(-.930,.772,-.105),P3(-.942,.772,0),P3(-.930,.772,.105)],.0072,9,4)
    for x in np.linspace(-.665,-.885,5): F.tb(bk,[P3(x,.768,-.105),P3(x,.768,.105)],.0055,8)
    random.seed(4)
    for lay in range(4): # blanket, striped
        z0=.782+lay*.026; n_=18
        for i in range(n_):
            y0=-.15+.30*i/n_; y1=-.15+.30*(i+1)/n_; cc=[(.55,.10,.07),(.72,.62,.42),(.04,.22,.26),(.78,.42,.07),(.55,.10,.07),(.10,.06,.08)][(i*2+1)//3%6]; F.tint=cc
            prof=[V((x,0,z)) for x,z in [(-.655,-.000),(-.648,.012),(-.655,.0245),(-.72,.0265),(-.79,.0255),(-.865,.0265),(-.874,.012),(-.865,-.000)]]
            zz=lambda y:z0+.004*s_(y*17+lay*2)-.030*max(0,abs(y)-.10)**1.2*6
            F.sh('bkplain',[[V((p.x+.004*s_(y*21+lay),y,p.z+zz(y))) for p in prof] for y in(y0,y1)],V((-.76,(y0+y1)/2,zz(y0)+.012)))
    F.tint=(1,1,1)
    for x in(-.70,-.83): F.tint=(.02,.02,.022); F.tb('bkplain',[P3(x,.772,-.108),P3(x,.80,-.158),P3(x,.872,-.145),P3(x,.896,0),P3(x,.872,.145),P3(x,.80,.158),P3(x,.772,.108)],.0042,6,5)
    F.tint=(1,1,1); F.box(bk,(-.946,0,.748),(.020,.085,.040),None,.006); F.box('bktail',(-.958,0,.748),(.008,.074,.030),None,.003)
    # LED strips under the rails and along the down tube
    def led(b,pts,w=.006,u0=0,sc=1.,nr=(0,0,-1)):
        pts=[V(p) for p in pts]; l=0; G=[];U=[]; N_=V(nr)
        for i,p in enumerate(pts): 
            t_=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized(); s1=t_.cross(N_).normalized()*w/2; l+=(p-pts[i-1]).length if i else 0; G.append([p-s1,p-s1*.6+N_*.0025,p+s1*.6+N_*.0025,p+s1]); U.append([(u0+l*sc,v) for v in(0,.33,.66,1)])
        b.sh('bkglow',G,sum(pts,V())/len(pts)-N_*.3,uv=U)
    for sd in(-1,1): led(F,[P3(x,.6795,sd*.058) for x in np.linspace(-.12,-.65,14)],.007,sd+1.,1.); led(F,[P3(*p,sd*.0355) for p in zip(np.linspace(.330,.110,10),np.linspace(.628,.357,10))],.007,sd+3.5,1.,(0,sd,0))
    # ---- rear mudguard
    def guard(b,c,R0,a0,a1,wd,m=bk):
        A=np.linspace(a0,a1,26); Y=np.linspace(-1,1,9); G=lambda o:[[V((c[0]+c_(a)*(R0+o-.030*abs(y)**2.6),y*wd,c[1]+s_(a)*(R0+o-.030*abs(y)**2.6))) for y in Y] for a in A]; b.sh(m,G(0),(c[0],0,c[1])); b.sh(m,[r for r in G(-.002)],(c[0],0,c[1]+9) if 0 else V((c[0],0,c[1]))+V((0,0,0)),sides=(1,)); 
        g=G(-.002); b.grid(m,g,flip=True) 
    F.make('frame',parent=body)
    # ---- swing arm with hub side parts; the coil shock is two parts that the page stretches
    sw=empty('swing',(-.150,0,.300),body); S=Q(); S.X=Matrix.Translation((.150,0,-.300))
    for sd in(-1,1): S.tb(red,[P3(-.150,.300,sd*.045),P3(-.24,.288,sd*.072),P3(-.42,.270,sd*.088),P3(xr+.02,R+.004,sd*.090)],[.0140,.0145,.0135,.0120],12,6); S.box(red,(xr,sd*.090,R),(.060,.007,.046),None,.004); S.sharp('bksteel',(xr,sd*.094,R),(0,sd,0),[(0,.013),(.009,.013),(.009,.007),(.016,.007),(.016,.0001)],6); S.tb(red,[P3(-.36,.276,sd*.084),P3(-.425,.345,sd*.072),P3(-.445,.395,sd*.060)],.0100,10,4)
    S.tb(red,[P3(-.265,.286,-.078),P3(-.265,.286,.078)],.0105,10); S.sharp(bk,(-.150,-.052,.300),(0,1,0),[(0,.0001),(0,.019),(.104,.019),(.104,.0001)],18)
    guard(S,(xr,R),R+.030,.62,2.60,.062)
    for sd in(-1,1): S.tb(bk,[V((xr+c_(2.2)*(R+.012),sd*.058,R+s_(2.2)*(R+.012))),P3(xr,R+.02,sd*.086)],.0030,6)
    S.box(bk,(xr+.045,.082,R-.052),(.055,.022,.042),Matrix.Rotation(.3,3,'Y'),.006) # brake caliper
    # derailleur
    S.box(bk,(xr-.012,-.076,R-.045),(.030,.024,.050),Matrix.Rotation(-.3,3,'Y'),.006); S.box(bk,(xr-.006,-.062,R-.098),(.016,.010,.085),Matrix.Rotation(-.25,3,'Y'),.004)
    for z,x in((R-.066,xr-.004),(R-.132,xr+.006)): S.sharp(bk,(x,-.066,z),(0,1,0),[(0,.0001),(0,.019),(.005,.019),(.005,.0001)],14)
    S.X=None; S.make('swing_m',parent=sw)
    for nm,pt in(('shk_a',(-.330,0,.680)),): empty(nm,pt,body)
    empty('shk_b',(-.445+.150,0,.400-.300),sw)
    for sd,nm in((-1,'shk_R'),(1,'shk_L')): pass
    # the shock itself, built standing on its lower eye, 1 long along z, scaled by the page
    L0=(V((-.330,0,.680))-V((-.445,0,.400))).length; se=empty('shock',(-.445,0,.400),body); q=Q()
    for sd in(-1,1):
        y=sd*.046; q.sharp(bk,(0,y-.009,0),(0,1,0),[(0,.0001),(0,.014),(.018,.014),(.018,.0001)],14); q.sharp(bk,(0,y-.009,L0),(0,1,0),[(0,.0001),(0,.014),(.018,.014),(.018,.0001)],14); q.tb('bksteel',[(0,y,.01),(0,y,L0-.01)],.0060,9); q.tb(bk,[(0,y,L0*.55),(0,y,L0-.012)],.0125,12)
        q.sharp('bkrefl',(0,y,L0*.13),(0,0,1),[(0,.0001),(0,.024),(.010,.024),(.010,.0001)],20); q.sharp(bk,(0,y,L0*.84),(0,0,1),[(0,.0001),(0,.024),(.008,.024),(.008,.0001)],20)
        nT=7; q.tb(bk,[(.0205*c_(t_),y+.0205*s_(t_),L0*.17+L0*.67*t_/(2*pi*nT)) for t_ in np.linspace(0,2*pi*nT,112)],.0038,6)
    q.make('shock_m',parent=se)
    # ---- fork, bars, lamp: turns
    st=empty('steer',(HU[0],0,HU[1]),body); O=P3(*HU); D=-hd; S=Q(); S.X=Matrix.Translation(-O); off=V((.050,0,.018)).normalized(); off=(off-D*off.dot(D)).normalized(); 
    ta=O+hd*.022; tb_=P3(*HL)+D*.022; FO=.040; side=.066
    for c_0,h in((ta,.022),(tb_,.030)):
        Rm=Matrix((off,V((0,1,0)),-D)).transposed() if off.cross(V((0,1,0))).dot(-D)>0 else Matrix((-off,V((0,1,0)),-D)).transposed(); S.box(bk,c_0+off*FO*.5,(.070,.190,h),Rm,.008)
    axle=P3(xf,R); base=tb_+off*FO; tl=(axle-base).dot(D)
    fo=(axle-(base+D*tl)).dot(off)
    for sd in(-1,1):
        u=V((0,sd*side,0)); S.tb('bkchrome',[ta+off*FO+u+hd*.014,base+D*(tl*.55)+u],.0150,14); S.sharp(bk,ta+off*FO+u+hd*.012,hd,[(0,.0165),(.008,.0165),(.008,.0001)],16)
        S.lt('bkrub',base+u+D*.020,D,[(i*.0105+o,.0175+(.0035 if o else 0)) for i in range(8) for o in(0,.005)],14)
    # bars: tall moto style with a cross bar, brown grips, levers, display, cables
    cl=ta+hd*.030+off*.012; S.tb(bk,[ta+hd*.004,ta+hd*.040],.016,14); S.box(bk,cl+hd*.02,(.044,.056,.034),None,.007); gr={}; c0=cl+hd*.02
    for sd in(-1,1):
        bp=[c0,c0+V((0,sd*.060,.000)),c0+V((-.006,sd*.100,.060)),c0+V((-.022,sd*.140,.175)),c0+V((-.030,sd*.190,.212)),c0+V((-.072,sd*.285,.220)),c0+V((-.118,sd*.370,.214))]; Bp=[V(p) for p in cat(bp,8)]; S.tb(bk,Bp,.0118,12); a_,bn=Bp[-7],Bp[-1]; gd=(bn-a_).normalized(); ga=bn-gd*.125
        S.lt('bktan',ga,gd,[(0,.013),(.002,.0185),(.008,.0185)]+[(.012+i*.0125+o,.0172+(.0012 if o else 0)) for i in range(8) for o in(0,.006)]+[(.116,.0188),(.126,.0188),(.128,.014),(.1285,.0001)],16); gr[sd]=ga+gd*.060; gr[sd*2]=gd
        lv=ga-gd*.022; S.box(bk,lv+V((.016,0,-.004)),(.030,.026,.022),None,.005); S.tb('bkalu',[lv+V((.026,0,-.006)),lv+V((.048,sd*.020,-.010)),lv+V((.044,sd*.090,-.020)),lv+V((.030,sd*.140,-.026))],[.0055,.0060,.0052,.0060],8,5)
        # cable from the lever to the fork and the frame
        S.tb('bkrub',[lv+V((.030,-sd*.006,-.004)),lv+V((.085,-sd*.06,-.03)),c0+V((.090,sd*.050,.050)),ta+off*.085+V((0,sd*.030,-.06)),base+off*.02+V((0,sd*.050,-.01))],.0026,6,7)
    S.tb(bk,[c0+V((-.014,-.122,.120)),c0+V((-.014,.122,.120))],.0078,10); RD=Matrix.Rotation(.85,3,'Y'); nD=RD@V((-1,0,0)); cD=c0+V((-.006,0,.150)); S.box(bk,cD,(.018,.098,.062),RD,.006); S.box('bklcd',cD+nD*.0095,(.002,.082,.046),RD,.0005); S.bar(c0+V((-.014,-.0,.120)),cD,.03,.02,m=bk)
    # round headlamp with a chrome ring on two brackets
    hc=(ta+tb_)/2+off*.108+hd*-.010; fw=V((1,0,-.05)).normalized(); S.lt(bk,hc-fw*.052,fw,[(0,.0001),(.004,.028),(.018,.050),(.040,.064),(.070,.069),(.080,.069)],32); S.lt('bkchrome',hc+fw*.026,fw,[(0,.0695),(.006,.072),(.011,.070),(.011,.0625)],32); S.lt('bklamp',hc+fw*.0345,fw,[(0,.063),(.006,.045),(.009,.020),(.010,.0001)],32)
    for sd in(-1,1): S.bar(hc+V((-.01,sd*.066,0)),(ta+tb_)/2+off*.03+V((0,sd*.066,-.01)),.006,.026,m=bk); 
    S.X=Matrix.Translation(-O); S.make('steer',parent=st); lm=hc+fw*.05; empty('head_L',tuple(lm),body); empty('head_R',tuple(lm),body)
    for sd,nm in((1,'grip_L'),(-1,'grip_R')): empty(nm,gr[sd]-O,st); empty(nm+'b',gr[sd]+gr[sd*2]*.05-O,st)
    # lower legs, slide along the fork
    lo=empty('forklo',tuple(axle-O),st); S=Q(); S.X=Matrix.Translation(-axle)
    for sd in(-1,1):
        u=V((0,sd*side,0)); t0=base+D*.120+u; t1=base+D*(tl-.01)+u; S.lt(bk,t0,D,[(0,.0165),(0,.0195),(.012,.0205),((t1-t0).length-.02,.0190),((t1-t0).length,.0150),((t1-t0).length,.0001)],16); S.box(bk,(axle+t1+V((0,0,0)))/2+V((0,sd*side/2-sd*.0+0,0)),(.045,.012,.045),None,.004) if 0 else S.box(bk,V((axle.x-.004,sd*side,axle.z+.006)),(.046,.013,.052),None,.005); S.sharp('bksteel',(axle.x,sd*(side+.006),axle.z),(0,sd,0),[(0,.013),(.008,.013),(.008,.007),(.014,.007),(.014,.0001)],6)
    guard(S,(xf,R),R+.030,.45,2.35,.062); S.tb(bk,[V((xf,0,R))+V((c_(1.9)*(R+.02),-.058,s_(1.9)*(R+.02))),V((axle.x,-side,axle.z+.14))],.0035,6); S.tb(bk,[V((xf,0,R))+V((c_(1.9)*(R+.02),.058,s_(1.9)*(R+.02))),V((axle.x,side,axle.z+.14))],.0035,6)
    S.box(bk,(xf-.055,.058,R+.055),(.045,.024,.055),Matrix.Rotation(.7,3,'Y'),.006)
    S.make('forklo_m',parent=lo)
    # ---- wheels: 32 black spokes, disc, hub motor at the back
    for nm,x in(('FL',xf),('RL',xr)):
        e=empty('wheel_'+nm,(x,0,R)); w=Q(); rear=nm=='RL'; rc=.172
        tyre(w,R-.0485,.0480,1.02,72,20)
        # knobs on the shoulders, real ones
        for i in range(56):
            for sd in(-1,1): a=2*pi*(i+.25*sd)/56; f=.78*sd; p=V((c_(a)*(R-.0485+c_(f)*.0490),s_(f)*.0490*1.02,s_(a)*(R-.0485+c_(f)*.0490))); d_=V((c_(a)*c_(f),s_(f),s_(a)*c_(f))); t_=V((-s_(a),0,c_(a))); w.box('bktyre',p,(.006,.0135,.016),Matrix((d_,t_,d_.cross(t_))).transposed(),.0015)
        for o,fl in((0,0),(.0015,1)): w.lt(bk,(0,0,0),(0,1,0) if not fl else (0,1,0),[(-.041,rc+.010-o),(-.041,rc-.003-o),(-.030,rc-.009-o),(.030,rc-.009-o),(.041,rc-.003-o),(.041,rc+.010-o)],60) if not fl else w.lt(bk,(0,0,0),(0,1,0),[(.041,rc+.010),(.040,rc-.001),(.030,rc-.007),(-.030,rc-.007),(-.040,rc-.001),(-.041,rc+.010)],60)
        hr=.092 if rear else .024; spokes(w,rc-.009,hr*.95,.030,32,'bksteel' if 0 else bk,.0015,1.2 if rear else 3)
        if rear: # motor: a flat drum with cooling ribs
            w.lt('bkalu',(0,-.056,0),(0,1,0),[(0,.0001),(0,.030),(.010,.060),(.018,.084),(.022,.0935),(.090,.0935),(.094,.084),(.100,.058),(.106,.030),(.112,.028),(.112,.0001)],44)
            for i in range(9): a=2*pi*i/9; stud(w,(c_(a)*.072,.042,s_(a)*.072),(0,1,0),.0035,'bksteel',.005)
            for k,r in enumerate((.044,.038,.033,.028,.024)): ring(w,'bksteel',(0,0,0),.018,r,-.060-k*.0045-.0009,-.060-k*.0045+.0009,max(11,int(r*500)),1)
        else: w.lt(bk,(0,-.058,0),(0,1,0),[(0,.0001),(0,.013),(.018,.016),(.024,hr),(.028,hr),(.034,.017),(.082,.017),(.088,hr),(.092,hr),(.098,.016),(.116,.013),(.116,.0001)],24)
        yd=.060 if rear else .050; ring(w,'bksteel',(0,0,0),.056,.080,yd-.0009,yd+.0009,36)
        for i in range(6): a=2*pi*i/6; w.bar(V((c_(a)*.020,yd,s_(a)*.020)),V((c_(a+.35)*.058,yd,s_(a+.35)*.058)),.007,.002,m='bksteel',up=(0,1,0),bev=.0005)
        w.tb('bkrub',[(c_(.3)*(rc-.01),0,s_(.3)*(rc-.01)),(c_(.3)*(rc-.045),0,s_(.3)*(rc-.045))],.003,6)
        for a in(1.3,1.3+pi): w.box('bkrefl',(c_(a)*.135,0,s_(a)*.135),(.040,.009,.022),Matrix.Rotation(-a+pi/2,3,'Y'),.003)
        w.make('wheel_'+nm,parent=e); empty('wheel_'+nm[0]+'R',(x,0,R))
    # ---- crank
    cx,cz=BB; yR=-.060; CR=.090; ce=empty('crank',(cx,0,cz),body); C=Q(); L_=.165
    for sg in(1,-1): C.tb(bk,[(0,-sg*.062,0),(sg*.05,-sg*.070,0),(sg*L_,-sg*.086,0)],[.0150,.0120,.0110],10,4); C.sharp(bk,(0,-sg*.045,0),(0,-sg,0),[(0,.017),(.028,.017),(.028,.0001)],16)
    ring(C,bk,(0,0,0),.080,CR,yR-.0016,yR+.0016,42,1); ring(C,bk,(0,0,0),CR-.004,CR+.014,yR-.010,yR-.006,46); ring(C,bk,(0,0,0),.012,.026,yR-.006,yR+.002,12)
    for i in range(5): a=2*pi*i/5+.2; C.bar(V((c_(a)*.020,yR-.003,s_(a)*.020)),V((c_(a)*.086,yR-.003,s_(a)*.086)),.017,.006,m=bk,up=(0,1,0),bev=.002)
    C.make('crank_m',parent=ce); pedal('ped_R',ce,(L_,-.094,0),-1,1); pedal('ped_L',ce,(-L_,.094,0),1,1)
    CH=Q(); L2=[]; up_=chainline(cx,cz,CR-.002,xr,R,.035,118)[0]
    # the lower run dips to the derailleur
    for x,z in up_:
        k=max(0,1-abs(x-(xr+.03))/.40) if z<R+.0 else 0; L2.append((x,z-.105*sm(0,1,k)*(1 if z<R-.01 else 0)*sm(xr-.036,xr,x)))
    chain(CH,L2,yR); CH.make('chain',parent=body)
    ke=empty('stand',(BB[0]-.060,.055,BB[1]-.028),body); k=Q(); k.sharp(bk,(0,-.014,0),(0,1,0),[(0,.016),(.022,.016),(.022,.0001)],16); k.tb(bk,[(0,0,0),(-.012,.030,-.03),(-.030,.130,-.228),(-.026,.136,-.239),(.006,.136,-.243)],.0092,10,4); k.make('stand_m',parent=ke)
    empty('saddle',(-.255,0,.782),body)
    return dict(R=R,wb=wb)
M['bklcd']=mat('bklcd',(.02,.03,.04),.15,0,emit=(.10,.55,.75))
body=empty('bikebody'); D=(beater if W=='beater' else ebike)()
tr=0
for o in sc.objects:
    if o.type=='MESH': o.data.calc_loop_triangles(); tr+=len(o.data.loop_triangles)
print('TRIS',W,tr)
import os; os.makedirs('out',exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/{W}_raw.blend'))
