# The Serpent Twins (Jon Sarriugarte and Kyrsten Mate, Empire of Dirt, Oakland, 2011). Black Jormungand leads, white Julunggul follows. +x forward, +z up, metres.
# Sizes: maker's sheet says 48 in wide, 50 ft long; side shape measured from straight side photos (55 gallon barrel = .597 m across).
from lib2 import *
from mathutils.bvhtree import BVHTree
random.seed(5)
M.update(serblk=mat('serblk',(1,1,1),.12,1,nor='serham_n.jpg',ns=.065),serblks=mat('serblks',(1,1,1),.14,1),sersil=mat('sersil',(1,1,1),.20,1,nor='serham_n.jpg',ns=.065),sersils=mat('sersils',(1,1,1),.22,1),
 serpoly=mat('serpoly',(1,1,1),.42,0),serslit=mat('serslit',(1,1,1),.5,0),serlens=mat('serlens',(1,1,1),.35,0),sereye=mat('sereye',(1,1,1),.12,0),serext=mat('serext',(1,1,1),.15,1),sergem=mat('sergem',(1,1,1),.05,0),serrub=mat('serrub',(.03,.028,.026),.78,0))
BLK=dict(h='serblk',s='serblks',th=(.088,.076,.066),ts=(.070,.061,.053),te=(.15,.132,.115),lens=(.80,.80,.82),eye=(.46,.44,.30),frame=(.02,.02,.02),rim=(.03,.03,.03),fin=(.095,.083,.073))
SIL=dict(h='sersil',s='sersils',th=(.70,.69,.67),ts=(.40,.39,.375),te=(.42,.43,.44),lens=(.80,.80,.78),eye=(.50,.47,.30),frame=(.62,.62,.60),rim=(.75,.75,.73),fin=(.46,.465,.47))
def bi(T,nu,nv): # smooth surface through a table of points
    A=[cat(r,nv) for r in T]; A=np.array(A); return [[V(p) for p in r] for r in np.array([cat(A[:,j],nu) for j in range(A.shape[1])]).transpose(1,0,2)]
class Ser:
    def __init__(s,c): s.b=B2(); s.c=c
    def g(s,m,P,ref,uvs=.55,uv=None,both=1,smooth=True,mask=None): # adds a sheet on both sides, facing away from ref(point)
        for sd in((1,-1) if both else (1,)):
            Q=[[V((p[0],p[1]*sd,p[2])) for p in r] for r in P]; t=0
            for i in range(0,len(Q)-1,max(1,len(Q)//9)):
                for j in range(0,len(Q[0])-1,max(1,len(Q[0])//9)):
                    a,b,d=Q[i][j],Q[i+1][j],Q[i][j+1]; n=(b-a).cross(d-a); r=V(ref); r=V((r.x if r.x<90 else a.x,r.y*sd,r.z)); t+=n.dot((a+b+d)/3-r)
            U=uv or s.arc(P); s.b.grid(m,Q,U,flip=t<0,smooth=smooth,mask=mask)
    def arc(s,P,k=2.8): # picture laid on by real distances, so the hammer marks keep their size
        n=len(P[0]); m=n//2; A=[0]; U=[]
        for a,b in zip(P,P[1:]): A.append(A[-1]+(V(b[m])-V(a[m])).length)
        for r,a in zip(P,A):
            v=[0]
            for p,q in zip(r,r[1:]): v.append(v[-1]+(V(q)-V(p)).length)
            U.append([(a*k,(x-v[m])*k) for x in v])
        return U
    def rod(s,pts,r,both=1,m=None,n=6):
        for sd in((1,-1) if both else (1,)): s.b.tube(m or s.c['s'],[(p[0],p[1]*sd,p[2]) for p in pts],r,n)
    def poly(s,m,pts,both=1,two=False): # flat fan, given anticlockwise seen from +y
        for sd in((1,-1) if both else (1,)):
            q=[V((p[0],p[1]*sd,p[2])) for p in pts]; f=tuple(range(len(q))); f=f if sd>0 else f[::-1]; s.b.add(m,q,[f]+([f[::-1]] if two else []),smooth=False)
    # ------------------------------------------------------------------ the head
    # sizes traced in seven photos at once (sba.py solves the cameras, scurve.py the edges)
    UP=[ # rows from the neck to the middle of the nose; each from the lip up to the centre line
     [(.20,.500,.47),(.18,.510,.72),(.115,.512,.985),(.255,.420,1.089),(.374,.310,1.154),(.50,.180,1.215),(.54,0,1.150)],
     [(.55,.500,.47),(.55,.502,.70),(.56,.475,.92),(.58,.440,1.060),(.60,.400,1.140),(.62,.240,1.200),(.64,0,1.150)],
     [(.86,.495,.48),(.87,.488,.70),(.90,.445,.90),(.92,.405,1.050),(.93,.370,1.165),(.93,.220,1.200),(.92,0,1.150)],
     [(1.135,.455,.537),(1.13,.445,.72),(1.12,.405,.88),(1.12,.335,1.020),(1.13,.255,1.100),(1.13,.130,1.135),(1.14,0,1.120)],
     [(1.29,.425,.614),(1.285,.400,.76),(1.28,.340,.88),(1.27,.255,.980),(1.26,.170,1.048),(1.25,.080,1.062),(1.25,0,1.050)],
     [(1.44,.390,.667),(1.435,.366,.77),(1.43,.312,.865),(1.42,.236,.943),(1.41,.150,.998),(1.40,.070,1.008),(1.40,0,.996)],
     [(1.60,.312,.709),(1.60,.300,.785),(1.60,.270,.858),(1.595,.222,.918),(1.59,.140,.953),(1.59,.065,.952),(1.59,0,.938)],
     [(1.670,.255,.729),(1.670,.258,.80),(1.665,.240,.880),(1.665,.190,.938),(1.675,.125,.952),(1.69,.050,.930),(1.69,0,.915)],
     [(1.768,.155,.755),(1.760,.166,.81),(1.748,.162,.875),(1.730,.150,.928),(1.728,.100,.938),(1.73,.040,.905),(1.73,0,.885)],
     [(1.810,.085,.766),(1.800,.094,.81),(1.788,.094,.865),(1.766,.086,.914),(1.755,.066,.920),(1.75,.028,.892),(1.745,0,.876)],
     [(1.826,0,.770),(1.806,0,.808),(1.786,0,.842),(1.766,0,.862),(1.756,0,.868),(1.75,0,.872),(1.745,0,.875)]]
    def head(s):
        b,c=s.b,s.c; h,m=c['h'],c['s']; E=V((.920,.402,1.056)); RE=.126; b.tint=c['th']; rd=1 if c is BLK else 0
        ax=V((.10,1,.10)).normalized(); H=bi(s.UP,6,5)
        for r in H: # the wall lies flat round the eye, which sits in a hole
            for i,p in enumerate(r):
                if p.y<.2: continue
                d=math.hypot(p.x-E.x,p.z-E.z); k=1-sm(RE*1.05,RE*1.9,d); r[i]=V((p.x,p.y+k*((E.y+.012-(p.x-E.x)*.10-(p.z-E.z)*.10)-p.y),p.z))
        vs=[p for r in H for p in r]; nv=len(H[0]); fs=[(i*nv+j,i*nv+nv+j,i*nv+nv+j+1,i*nv+j+1) for i in range(len(H)-1) for j in range(nv-1)]; tr=BVHTree.FromPolygons(vs,fs)
        dd=lambda p:math.hypot(p.x-E.x,p.z-E.z) if p.y>.2 else 9
        IN=[[dd(p)<RE*.999 for p in r] for r in H]; ni,nj=len(H),len(H[0]) # cut the eye hole: corners next to its rim move onto the rim, faces inside are left out
        for i in range(ni):
            for j in range(nj):
                p=H[i][j]; d=dd(p)
                if IN[i][j] and any(not IN[a][q] for a in range(max(0,i-1),min(ni,i+2)) for q in range(max(0,j-1),min(nj,j+2))): x,z=E.x+(p.x-E.x)*RE/d,E.z+(p.z-E.z)*RE/d; H[i][j]=V((x,E.y+.012-(x-E.x)*.10-(z-E.z)*.10,z))
        s.g(h,H,(.8,0,.75),mask=lambda i,j:not all(IN[a][q] for a in(i,i+1) for q in(j,j+1)))
        def on(x,z,o=.003): q=tr.ray_cast(V((x,1.5,z)),V((0,-1,0))); return (q[0]+V((0,o,0))) if q[0] else V((x,.4,z))
        def seam(P,r=.0022,n=8,cl=False): P=[on(*p) for p in cat(P,n)]; s.rod(P,r,n=4)
        b.tint=tuple(x*.62 for x in c['th'])
        seam([(.255,1.075),(.37,1.015),(.535,.930),(.737,.876),(.877,.855),(1.02,.862),(1.14,.905),(1.23,.985),(1.26,1.04)]) # panel round the eye
        seam([(.255,1.080),(.476,1.038),(.65,1.030),(.785,1.045)]) # fold behind the eye
        seam([(.755,.558),(.915,.560),(1.03,.612),(1.078,.713),(1.068,.810),(1.0,.852)]) # cheek plate
        seam([(1.245,.99),(1.335,.937),(1.49,.872),(1.655,.848)]) # edge of the snout plate
        P=[(1.673,.257,.730),(1.667,.261,.80),(1.660,.243,.882),(1.660,.192,.943),(1.668,.125,.957),(1.695,.055,.936),(1.742,.022,.893),(1.780,.014,.85),(1.808,.012,.81),(1.826,.010,.775)]; P=[V(p) for p in cat(P,5)]; s.rod(P,.0026,n=4) # seam round each nose plate
        lip=[r[0] for r in H if r[0].x>.86]; b.tint=c['te']; s.rod([p+V((.004,.006*min(1,p.y/.1),-.003)) for p in lip],.0115)
        # brows: two domes with a cleft between them, each a hood that ends in a point over the snout
        B0=[ # rows from front to back; each from the cleft over the dome to the edge above the eye
         [(1.215,.010,1.070),(1.215,.045,1.074),(1.205,.085,1.084),(1.195,.125,1.092),(1.180,.165,1.092)],
         [(1.110,.012,1.140),(1.120,.100,1.200),(1.115,.180,1.222),(1.105,.245,1.200),(1.090,.290,1.166)],
         [(.980,.014,1.165),(1.000,.120,1.275),(1.000,.220,1.298),(1.000,.310,1.255),(.995,.375,1.200)],
         [(.850,.016,1.170),(.870,.120,1.290),(.875,.220,1.315),(.875,.330,1.275),(.872,.422,1.206)],
         [(.700,.018,1.165),(.715,.110,1.272),(.715,.210,1.300),(.722,.330,1.255),(.735,.448,1.165)],
         [(.560,.020,1.158),(.560,.110,1.225),(.560,.205,1.248),(.585,.330,1.196),(.605,.458,1.108)],
         [(.480,.020,1.150),(.470,.100,1.195),(.455,.200,1.208),(.440,.320,1.150),(.440,.445,1.060)]]
        Q=bi(B0,5,5); b.tint=c['th']; s.g(h,Q,(99,.2,.9)); b.tint=tuple(x*.8 for x in c['th']); s.g(h,[[V((p.x,p.y,p.z)),V((p.x-.004,p.y-.035,p.z-.022)),V((p.x-.01,p.y-.085,p.z-.040))] for p in [r[-1] for r in Q]],(99,.42,1.6)); b.tint=c['te']; s.rod([r[-1] for r in Q],.006); s.rod([r[0] for r in Q[:8]]+[],.003)
        b.tint=tuple(x*.62 for x in c['th']); s.rod([r[10]+V((0,0,.001)) for r in Q],.0021,n=4)
        for i in(12,20): s.rod([p+V((0,0,.001)) for p in Q[i]],.0021,n=4) # welds across the dome
        b.tint=tuple(x*.7 for x in c['th']); L=[V((.52,.105,1.150)),V((.50,.095,1.215)),V((.505,.055,1.270)),V((.52,.0,1.312))]; F=[[p,V((p.x+.035*(1-i/3),0,p.z-.012*(1-i/3)))] for i,p in enumerate(L)] # leaf that stands in the cleft
        for fl in(0,1): s.g(m,F,(99,0,1.2) if fl else (-99 if 0 else -5,0,1.2))
        # neck edge
        b.tint=c['te']; s.rod([r+V((-.003,0,.004)) for r in H[0] if r.z>.93],.010)
        # eye: a big glass ball in a plain round hole
        A0=ax; s.b.tint=(.02,.02,.02)
        for sd in(1,-1):
            f=lambda p:V((p[0],p[1]*sd,p[2])); A=f(ax); C=f(E); n=30; u=V((0,0,1)); w=A.cross(u).normalized(); u=w.cross(A).normalized(); u=u if u.z>0 else -u
            b.tint=tuple(x*.7 for x in c['te']); b.torus(m,C+A*.012,A,RE,.0045,36,5); b.tint=(.02,.02,.02); b.lathe('dark',C,A,[(.012,RE),(-.030,RE*.97),(-.045,RE*.80)],30)
            b.tint=c['eye']; G=[];U=[]; R0=RE*.90
            for i in range(10): r=R0*i/9; G.append([C+A*(-.030+.062*(1-(r/R0)**2)**.8)+(u*math.cos(2*pi*j/n)+w*math.sin(2*pi*j/n)*sd)*r for j in range(n)]); U.append([(.5+math.sin(2*pi*j/n)*r/R0*.5,.5+math.cos(2*pi*j/n)*r/R0*.5) for j in range(n)])
            b.grid('sereye',G,U,close_v=True,flip=sd<0)
        # lower jaw: plain sheet, deep at the wheel, thin in front, bottom edge like an S
        JT=[(.20,.500,.47),(.55,.500,.47),(.83,.478,.474),(.96,.455,.428),(1.137,.418,.385),(1.32,.372,.353),(1.49,.310,.337),(1.60,.222,.331),(1.662,.110,.332),(1.680,0,.333)]
        JB=[(.20,.500,.16),(.45,.512,.140),(.70,.507,.103),(.86,.488,.094),(1.0,.468,.118),(1.14,.448,.163),(1.30,.408,.206),(1.45,.350,.232),(1.575,.245,.247),(1.645,.120,.258),(1.665,0,.262)]
        T1=cat(JT,8); B1=cat(JB,8); al=lambda A,k:V([float(np.interp(k,np.linspace(0,1,len(A)),A[:,i])) for i in range(3)]); J=[]
        for k in np.linspace(0,1,46): a,d=al(T1,k),al(B1,k); q=(a+d)/2; w=(a-d).length; o=V((q.x*0,1,0)) if q.x<1.35 else V((q.x-1.30,q.y*1.1,0)).normalized(); J.append([a+(d-a)*g+o*(.10*w*4*g*(1-g)) for g in(0,.17,.36,.55,.75,1)])
        b.tint=c['th'] if c is BLK else c['ts']; s.g(m,J,(.8,0,.25)); b.tint=c['te']; s.rod([r[0] for r in J if r[0].x>.83],.0115); s.rod([r[-1] for r in J if r[0].x>.5],.0115)
        # inside: palate, floor and one bowl of hammered sheet that rises at the back and runs out in front as the tongue
        up=[r[0] for r in H if r[0].x>.86]; k=np.linspace(1,-1,13)
        b.tint=(1,1,1); s.g('dark',[[V((p.x-.012,p.y*.985*q,p.z+.07*(1-q*q)*min(1,p.y/.3))) for q in k] for p in up],(1.3,0,1.6),both=0)
        lo=[r[0] for r in J if r[0].x>.83]; s.g('dark',[[V((p.x-.010,p.y*.985*q,p.z-.05*(1-q*q)*min(1,p.y/.3)-.012)) for q in k] for p in lo],(1.3,0,-.6),both=0)
        ck=[a for a in np.linspace(.0,.36,10)]; UL=[p for p in up]; # plain plate behind each corner of the mouth
        nr=lambda A,x:min(A,key=lambda p:abs(p.x-x)); b.tint=tuple(x*.8 for x in c['ts']); s.g(m,[[V((x,nr(up,x).y-.012-.05*k*(1-k)*4*(x-.86),nr(up,x).z*(1-k)+nr(lo,x).z*k)) for k in(0,.33,.67,1)] for x in np.linspace(.875,1.25,9)],(1.05,.9,.5) if 0 else (99,.9,.5))
        W=[((1.10,.385,.625),(.80,0,.70)),((1.125,.378,.565),(.815,0,.58)),((1.165,.366,.490),(.85,0,.46)),((1.215,.348,.425),(.94,0,.385)),((1.290,.325,.380),(1.08,0,.360)),((1.400,.285,.366),(1.27,0,.360)),((1.510,.222,.372),(1.45,0,.372)),((1.600,.150,.385),(1.58,0,.392)),((1.680,.085,.385),(1.685,0,.394)),((1.740,.036,.355),(1.745,0,.362)),((1.785,.002,.309),(1.786,0,.310))]
        W=[tuple(p)+tuple(q) for p,q in W]; W=[W[0]]+W[1:]; S=np.array([[*w] for w in W]); T=np.stack([cat([tuple(x) for x in S[:,:3]],4),cat([tuple(x) for x in S[:,3:]],4)]) ; L=[]
        for e,o in zip(T[0],T[1]):
            r=[]
            for q in np.linspace(pi/2,-pi/2,15): ca=math.cos(q); r.append(V((e[0]+(o[0]-e[0])*ca,e[1]*math.sin(q),e[2]+(o[2]-e[2])*ca)))
            L.append(r)
        b.tint=tuple(min(1,x*(.75 if c is SIL else 1.1)) for x in c['th']); U=s.arc(L); s.g(h,L,(1.4,0,.9) if 0 else (0,0,-.3),both=0,uv=U); s.g(h,[[p+V((-.004,0,-.006)) for p in r] for r in L],(1.5,0,2.5),both=0,uv=U); b.tint=c['te']; s.rod([r[0] for r in L],.0045,n=5)
        def fang(p,q,r,bend): # from p to q, bent
            p,q=V(p),V(q); K=np.linspace(0,1,8); P=[p.lerp(q,t)+V(bend)*(4*t*(1-t)) for t in K]; b.tint=(.15,.14,.13) if c is SIL else (.07,.062,.055); s.b.tube(m,P,[r*(1-t**1.35)+.0008 for t in K],9)
        for sd in(1,-1): b.tint=(.15,.14,.13) if c is SIL else (.07,.062,.055); fang((1.655,.170*sd,.780),(1.632,.165*sd,.522),.034,(.022,0,0)); fang((1.545,.165*sd,.345),(1.600,.155*sd,.487),.026,(-.022,0,0)) # one big pair above, one small pair below
        # side wheel: drum, lens, ring of bolts, sliding lamp
        C=V((.367,0,.421)); R=.415; y0,y1=.44,.592
        for sd in(1,-1):
            A=V((0,sd,0)); O=lambda y,x=0,z=0:V((C.x+x,y*sd,C.z+z)); b.tint=c['ts']; b.lathe(m,O(0),A,[(y0,R),(y1-.006,R),(y1,R-.006),(y1,.268),(y1-.030,.262),(y1-.030,.215)],56); b.tint=c['te']; b.torus(m,O(y1-.002),A,.268,.006,44,5); b.torus(m,O(y1-.026),A,.214,.007,40,5)
            b.tint=c['lens']; n=36; b.grid('serlens',[[O(y1-.028+.016*(1-(r/.212)**2),r*math.cos(2*pi*j/n),r*math.sin(2*pi*j/n)) for j in range(n)] for r in(0,.05,.12,.175,.212)],[[(.5+r*math.cos(2*pi*j/n)*2.3,.5+r*math.sin(2*pi*j/n)*2.3) for j in range(n)] for r in(0,.05,.12,.175,.212)],close_v=True,flip=sd>0)
            b.tint=tuple(min(1,x*1.8) for x in c['te'])
            for j in range(24): a=2*pi*j/24; b.rivet(m,O(y1,.250*math.cos(a),.250*math.sin(a))-A*.024,A,.0075); 
            for j in range(18): a=pi*.62+j*.115; b.rivet(m,O(y1,.395*math.cos(a),.395*math.sin(a)),A,.0065)
            P=[O(y1+.010,.335*math.cos(a),.335*math.sin(a)) for a in np.linspace(math.radians(212),math.radians(302),18)]; b.tint=c['te']; b.tube(m,P,.017,8); b.tint=c['lens']; b.tube('serlens',[p+A*.011 for p in P[1:-1]],.009,6)
            q=O(y1,-.345,-.185); b.tint=c['ts']; b.lathe(m,q,A,[(0,.056),(.026,.056),(.034,.048),(.034,.036)],20); b.tint=c['lens']; b.lathe('serlens',q,A,[(.031,.037),(.036,.02),(.037,0)],16)
        # the sash: runs down from the horn, over the wheel and round its front
        top=cat([(-1.375,1.325),(-1.0,1.205),(-.55,1.095),(-.15,1.020),(.12,.965),(.37,.895),(.58,.775),(.735,.620),(.795,.440),(.755,.250),(.63,.105),(.45,.026),(.30,.006),(.14,.050)],6); bot=cat([(-1.335,1.045),(-1.0,.952),(-.55,.862),(-.15,.795),(.10,.770),(.30,.762),(.47,.700),(.605,.590),(.672,.440),(.660,.285),(.575,.145),(.44,.050),(.30,.020),(.14,.054)],6); yo,yi=.612,.470
        b.tint=c['ts']; s.g(m,[[V((p[0]+(q[0]-p[0])*k,yo+.004*math.sin(pi*k),p[1]+(q[1]-p[1])*k)) for k in(0,.33,.67,1)] for p,q in zip(top,bot)],(99,0,.6)); s.g(m,[[V((p[0],y,p[1])) for y in(yo,yo-.05,yi)] for p in top],(-.1,.5,.4) if 0 else (.05,.54,.55)); s.g(m,[[V((q[0],y,q[1])) for y in(yo,yi)] for q in bot],(99,.54,2.5))
        b.tint=c['te']; s.rod([(p[0],yo,p[1]) for p in top],.0065); s.rod([(p[0],yo,p[1]) for p in bot],.005)
        zb=lambda x:.28+.79*sm(-.80,-1.30,x) if 0 else .28+.79*min(1,max(0,(-.80-x)/.45))**1.3; ntop=[p for p in top if p[0]<.13]; b.tint=c['ts'] if c is BLK else (.62,.62,.60); s.g(m,[[V((p[0],yi-.002,z)) for z in(p[1]-.004,(p[1]+zb(p[0]))/2,zb(p[0]))] for p in ntop],(99,1.2,.6)); b.tint=c['te']; s.rod([(p[0],yi-.004,p[1]) for p in ntop],.008)
        for p in ntop[3::5]:
            for sd in(1,-1): b.rivet(m,(p[0],(yi-.003)*sd,p[1]-.05),(0,-sd,0),.008); b.rivet(m,(p[0],(yi-.003)*sd,p[1]-.24),(0,-sd,0),.008); b.rivet(m,(p[0],yo*sd,p[1]-.012),(0,sd,0),.0055); 
        # horn at the back end with its scroll
        e=cat([(1.325,1.045,-1.375),(1.330,1.085,-1.47),(1.335,1.170,-1.58),(1.352,1.270,-1.69),(1.385,1.345,-1.785)],4)
        L=[(z1,z0,x) for z1,z0,x in e]; q0=lambda x:.040*max(0,1-(-1.375-x)/.12); b.tint=c['ts']; yy=[(yo-(yo-yi)*.30*(i/len(L))+.06*(i/len(L))**1.5,yi+(yo-yi)*.30*(i/len(L))+.06*(i/len(L))**1.5) for i in range(len(L))]
        for sd_,ref in((0,(99,.54,1.2)),): 
            s.g(m,[[V((x,a,z1)),V((x+q0(x),a,z0))] for (z1,z0,x),(a,d) in zip(L,yy)],(99,.5,1.2)); s.g(m,[[V((x,d,z1)),V((x+q0(x),d,z0))] for (z1,z0,x),(a,d) in zip(L,yy)],(99,.58,1.2)); s.g(m,[[V((x,a,z1)),V((x,d,z1))] for (z1,z0,x),(a,d) in zip(L,yy)],(99,.54,.3)); s.g(m,[[V((x+q0(x),a,z0)),V((x+q0(x),d,z0))] for (z1,z0,x),(a,d) in zip(L,yy)],(99,.54,3))
        b.tint=c['te']; s.rod([(x,(a+d)/2,z1) for (z1,z0,x),(a,d) in zip(L,yy)],.009); sp=[(-1.800+.040*(1-q*.62)*math.cos(1.2+q*9),1.352+.040*(1-q*.62)*math.sin(1.2+q*9)) for q in np.linspace(0,1,26)]
        for sd in(1,-1): y=.60*sd; b.tint=c['ts']; b.lathe(m,(-1.800,y-.034,1.352),(0,1,0),[(0,0),(0,.034),(.068,.034),(.068,0)],18); b.tint=c['te']; b.tube(m,[(x,y+.036,z) for x,z in sp],.006,5); b.tube(m,[(x,y-.036,z) for x,z in sp],.006,5)
        # fan of six flutes, each with a lit tip panel
        tip=[(-1.345,1.045),(-1.325,.805),(-1.305,.580),(-1.285,.365),(-1.285,.145),(-.655,.138),(-.345,.082)]; mid=[(-1.10,.980),(-1.045,.785),(-.965,.610),(-.880,.440),(-.750,.300),(-.655,.138),(-.345,.082)]; root=[(.10,.775),(.02,.735),(-.025,.660),(-.050,.560),(-.055,.440),(-.035,.320),(.02,.215)]
        def flute(A0,A1,B0,B1,ya,yb,bul,m_,tint,sc=0,nu=10,nv=9,uvn=0,pinch=1): # sheet between two creases, bowed outwards; its far edge can be scooped
            P=[];U=[]
            for i in range(nu):
                f=i/(nu-1); r=[];u=[]
                for j in range(nv):
                    g=j/(nv-1); a=V((A0[0]+(B0[0]-A0[0])*f,0,A0[1]+(B0[1]-A0[1])*f)); d=V((A1[0]+(B1[0]-A1[0])*f,0,A1[1]+(B1[1]-A1[1])*f)); p=a+(d-a)*g; w=(d-a).length; k=4*g*(1-g); p.y=ya+(yb-ya)*f+w*bul*k**.8
                    if sc: p+=(V((A0[0]-B0[0],0,A0[1]-B0[1]))).normalized()*sc*k*f**2
                    r.append(p); u.append((f,g))
                P.append(r); U.append(u)
            b.tint=tint; s.g(m_,P,(99,0,A0[1]) if 0 else (99,-3,.5),uv=U if uvn else None); return P
        for k in range(6):
            t=c['ts'] if k%2 else tuple(x*1.15 for x in c['ts']); g=flute(root[k],root[k+1],mid[k],mid[k+1],.545,.572,.21,m,t); q=[[p-V((0,.006,0)) for p in r] for r in g]; b.tint=tuple(x*.6 for x in c['ts']); s.g(m,q,(99,3,.5))
            if k<4: e=flute(mid[k],mid[k+1],tip[k],tip[k+1],.562,.600,.17,'serext',c['ts'],sc=.105 if k<3 else .17,nu=8,uvn=1); q=[[p-V((0,.005,0)) for p in r] for r in e]; b.tint=tuple(x*.6 for x in c['ts']); s.g(m,q,(99,3,.5)); b.tint=c['te']; s.rod([r for r in e[-1]],.0045,n=5); s.rod([p+V((0,.003,0)) for p in g[-1]],.004,n=5)
            else: b.tint=c['te']; s.rod(g[-1],.0045,n=5)
        for k in range(7):
            P=[V((root[k][0],.545,root[k][1])),V((mid[k][0],.574,mid[k][1])),V((tip[k][0],.602,tip[k][1]))]; b.tint=c['te']; s.rod(P[:2] if k>4 else P,.0065,n=5)
        # chassis, tub, seat, wheels
        b.tint=c['frame']; b.box('dark',(-.15,0,.225),(2.3,.93,.05)); b.box('dark',(.35,0,.15),(1.5,.55,.12)); s.g(m,[[V((x,y,z)) for x in(-.95,-.45,.05,.4)] for y,z in((.455,.20),(.50,.11),(.44,.085))],(99,0,.15))
        b.tint=(.05,.045,.04); b.box('dark',(-1.02,0,.42),(.05,.92,.36)); b.tint=(1,1,1); b.tint=(.35,.35,.35) if c is BLK else (1,1,1)
        b.tint=(.030,.026,.024); b.box('dark',(-.52,0,.50),(.46,.90,.12),bev=.03); b.box('dark',(-.74,0,.74),(.11,.90,.42),Matrix.Rotation(-.16,3,'Y'),bev=.03); b.box('dark',(-.52,0,.35),(.44,.88,.20))
        b.tint=tuple(x*.5 for x in c['ts']); s.g(m,[[V((x,y,z)) for x,z in((.62,1.06),(.46,.96),(.44,.62),(.62,.26))] for y in(-.45,-.2,0,.2,.45)],(1.4,0,.7),both=0) # dashboard
        b.tint=c['te']; pass
        for y in(-.24,0,.24): b.tint=(.5,.5,.5); b.lathe('dark',(.445,y,.80),(-1,0,0),[(0,.045),(.012,.045),(.014,.038)],16); b.tint=c['lens']; b.lathe('serlens',(.444,y,.80),(-1,0,0),[(.012,.037),(.0125,0)],14)
        b.tint=c['te']; b.tube(m,[(.40,0,.30),(.30,0,.70),(.20,0,.88)],.014,8); b.tube(m,[(.17,-.17,.90),(.20,-.06,.89),(.20,.06,.89),(.17,.17,.90)],.012,8); b.tint=(.02,.02,.02)
        for sd in(1,-1): b.tube('serrub',[(.175,.12*sd,.899),(.165,.19*sd,.902)],.018,8)
        for sd in(1,-1): b.tint=(.02,.02,.02); b.lathe('dark',(-1.05,(yi-.004)*sd,1.02),(0,-sd,0),[(0,.125),(.022,.122),(.030,.110),(.020,.085),(.012,.03),(.022,0)],24)
        b.tint=c['frame']; b.box(m,(1.23,0,.165),(.035,.46,.085)); 
        for y in(-.17,0,.17): b.tint=c['te']; b.lathe(m,(1.248,y,.165),(1,0,0),[(0,.022),(.012,.022),(.015,.014)],14); b.tint=(.9,.6,.4); b.lathe('serlens',(1.262,y,.165),(1,0,0),[(0,.014),(.004,0)],10)
        b.tint=c['frame']
        for sd in(1,-1): b.tube(m,[(.82,.085*sd,.17),(.82,.095*sd,.30),(.82,.05*sd,.36)],.016,8)
        b.tube(m,[(-.95,0,.24),(-1.13,0,.235)],.022,8); b.tube(m,[(-.54,-.46,.17),(-.54,.46,.17)],.018,8)
        if c is BLK: # the flower the fire comes out of, and two torches
            ax=[V(p) for p in cat([(1.20,0,.425),(1.45,0,.470),(1.70,0,.530),(1.92,0,.565)],8)]; AT=lambda q:ax[min(len(ax)-2,int(q*(len(ax)-1)))].lerp(ax[min(len(ax)-1,int(q*(len(ax)-1))+1)],q*(len(ax)-1)%1); b.tint=(.02,.017,.015); b.tube('dark',ax,.034,10)
            NL=190
            for i in range(NL): # a bunch of steel leaves, thicker and more open towards the front, curling at the tips
                q=((i+.5)/NL)**.8; x=AT(q); a=i*2.39996; o=V((0,math.cos(a),math.sin(a))); fw=(AT(min(1,q+.05))-AT(max(0,q-.05))).normalized(); l=rr(.115,.165)*(.62+.55*q); f=rr(.75,1.25)*(1.15-.25*q); sd=fw.cross(o).normalized(); cu=rr(-.9,.9); p0=x+o*.030; w=rr(.0145,.0205)*(.8+.3*q); F=[]; hook=rr(-.9,.5); wv=rr(-.22,.22)
                for k in range(6):
                    t=k/5; p=p0+(fw*f*t+o*((.62+.25*q)*t+hook*t*t)+sd*(cu*t*t+wv*math.sin(t*5.5)))*l; tw=cu*2.0*t; ww=w*(1.3*(1-t)**.65*(.45+1.5*t)+.02); si=(sd*math.cos(tw)+o*math.sin(tw)); F.append([p-si*ww,p+(o*math.cos(tw)-sd*math.sin(tw)-fw*.5).normalized()*ww*.45,p+si*ww])
                g=rr(.7,1.6); b.tint=(.030*g,.026*g,.024*g); b.grid(m,F,flip=False); b.grid(m,F,flip=True)
            for sd in(1,-1):
                b.tint=c['te']; x,y=-.66,.54*sd; b.tube(m,[(x,y,1.10),(x,y,2.06)],.0135,8); b.lathe(m,(x,y,1.10),(0,0,1),[(0,.03),(.03,.03),(.035,.015)],10); b.lathe(m,(x,y,2.02),(0,0,1),[(0,.014),(.05,.034),(.09,.040),(.12,.036)],12)
                for k in range(7):
                    a=2*pi*k/7; o=V((math.cos(a),math.sin(a),0)); sd2=V((0,0,1)).cross(o); F=[[V((x,y,2.08+.15*t))+o*(.036+.055*t-.02*t*t*t)-sd2*.024*(1-t)**.6*(1+t),V((x,y,2.08+.15*t))+o*(.040+.060*t-.02*t**3),V((x,y,2.08+.15*t))+o*(.036+.055*t-.02*t*t*t)+sd2*.024*(1-t)**.6*(1+t)] for t in np.linspace(0,1,6)]; b.grid(m,F,flip=False); b.grid(m,F,flip=True)
        else: # the stone in the white serpent's mouth
            b.tint=c['te']; b.lathe(m,(1.320,0,.355),(0,0,1),[(0,.075),(.022,.092),(.030,.080)],24); b.tint=(.075,.085,.09); b.lathe('sergem',(1.320,0,.368),(0,0,1),[(0,.040),(.010,.058),(.030,.080),(.062,.098),(.084,.104),(.090,.100),(.086,.093),(.060,.084),(.032,.062),(.018,.034),(.016,0)],36)
# ---------------------------------------------------------------------- shark fins, trailers, barrels, tail. In these the axle is x=0
def fin(b,m,x,z,h,l,tint,ribs): # swept back; x is the middle of its foot
    F=cat([(l*.5,0),(l*.18,h*.33),(-l*.18,h*.66),(-l*.62,h)],5); Bk=cat([(-l*.5,0),(-l*.36,h*.30),(-l*.40,h*.62),(-l*.64,h)],5); n=len(F); b.tint=tint
    for sd in(1,-1):
        G=[]
        for i,(p,q) in enumerate(zip(F,Bk)): k=i/(n-1); G.append([V((x+p[0]+(q[0]-p[0])*g,sd*(.026*(1-k)**1.1+.002)*(4*g*(1-g))**.6,z+p[1]+(q[1]-p[1])*g)) for g in np.linspace(0,1,7)])
        b.grid(m,G,flip=sd>0)
        b.tint=tuple(t*.45 for t in tint)
        for r in range(ribs):
            g=(r+1)/(ribs+1); P=[G[i][0].lerp(G[i][-1],g) for i in range(1,int(n*(.78-.18*abs(g-.5))))]; P=[V((p.x,sd*(.026*(1-(i+1)/(n-1))**1.1+.0035)*(4*g*(1-g))**.6,p.z)) for i,p in enumerate(P)]; b.tube(m,P,.0035,4)
        b.tint=tint
    b.box(m,(x,0,z+.004),(l*1.06,.075,.012),bev=.003)
def trailer(b,c,m,x1=.98):
    b.tint=c['frame']
    for sd in(1,-1): b.box(m,(.10,.10*sd,.222),(1.0,.035,.04),bev=.006); b.tube(m,[(.58,.10*sd,.222),(.80,.02*sd,.222)],.017,6)
    b.box(m,(.80,0,.222),(.32,.045,.045),bev=.008); b.box(m,(x1-.01,0,.232),(.07,.05,.055),bev=.012); b.box(m,(-.20,0,.205),(.10,.05,.03),bev=.006); b.box(m,(-.10,0,.222),(.045,.24,.04)); b.tube(m,[(0,-.30,.165),(0,.30,.165)],.016,8); b.tint=(.02,.02,.02); b.tube('serrub',[(.55,.05,.21),(.70,.06,.12),(.86,.05,.11),(1.0,.05,.18)],.009,5)
def twheel(b,c,m,sd,R=.165,W=.115): # one wheel at the origin of its own axle, sd side
    y=.345*sd; h=W/2; O=(0,y,R); b.tint=(.9,.9,.9); b.lathe('serrub',O,(0,sd,0),[(-h*.8,R*.55),(-h,R*.68),(-h,R*.86),(-h*.80,R*.965),(-h*.3,R),(h*.3,R),(h*.80,R*.965),(h,R*.86),(h,R*.68),(h*.8,R*.55)],26)
    b.tint=(.5,.5,.5)
    for q in(-.45,0,.45): b.torus('serrub',(0,y+q*h,R),(0,1,0),R*1.0,.0035,26,4)
    b.tint=c['rim']; b.lathe(m,O,(0,sd,0),[(h*.78,R*.57),(h*.6,R*.53),(h*.15,R*.50),(h*.15,R*.36),(h*.45,R*.30),(h*.45,R*.17),(h*.95,R*.15),(h*1.0,.0)],22); b.lathe(m,O,(0,-sd,0),[(h*.6,R*.55),(h*.3,R*.45),(h*.3,0)],14)
    b.tint=tuple(x*.6 for x in c['rim'])
    for k in range(4): a=k*pi/2+.4; b.rivet(m,(math.cos(a)*R*.24,y+sd*h*.46,R+math.sin(a)*R*.24),(0,sd,0),.008)
XB,XF,ZC,RB=-.28,.60,.548,.297
def scales(b,m,c): # half-moon flaps cut in the drum and pushed out, tips down, with a slit of light under each
    P_=.146
    for sd in(1,-1):
        for r in range(6):
            a0=.24+r*.225
            for k in range(7):
                x=XB+.07+(k+(r%2)*.5)*P_*.86
                if x>XF-.06 or a0+.25>1.30+1.0*(1-abs(x-.16)/.42): continue
                w=.062; l=.092/RB; at=lambda a,rad,x_:V((x_,sd*math.sin(a)*rad,ZC+math.cos(a)*rad)); P=[];S=[]
                for i in range(6):
                    t=i/5; ww=w*(1-t**2.4)**.5+.0004; P.append([at(a0+l*t,RB+.002+.021*t**1.4*(1-.45*g*g),x+g*ww) for g in(-1,-.5,0,.5,1)])
                b.tint=tuple(q*rr(.9,1.3) for q in c['ts']); b.grid(m,P,flip=sd<0)
                for j in range(9): th=j/8*pi; g=math.cos(th); u=math.sin(th); S.append([at(a0+(l+.010)*u**.85,RB+.0025,x+g*(w+.003)),at(a0+(l+.010)*u**.85-.075*u-.004,RB+.0025,x+g*(w-.006))])
                b.tint=(.03,.03,.03); b.grid('serslit',S,flip=sd>0)
def drum(b,m,tint,x0=XB,x1=XF): # steel drum, open at both ends behind a rolled rim, two hoops
    b.tint=tint; b.lathe(m,(0,0,ZC),(1,0,0),[(x0+.012,RB-.010),(x0,RB+.003),(x0+.010,RB+.010),(x0+.024,RB),(x0+.285,RB),(x0+.295,RB+.009),(x0+.305,RB),(x1-.305,RB),(x1-.295,RB+.009),(x1-.285,RB),(x1-.024,RB),(x1-.010,RB+.010),(x1,RB+.003),(x1-.012,RB-.010)],40,ref=(0,0,1))
    b.tint=tuple(t*.7 for t in tint)
    for x,s in((x0+.03,-1),(x1-.03,1)): b.lathe(m,(x,0,ZC),(s,0,0),[(.022,RB-.008),(0,RB-.012),(0,0)],40)
def barrel_black(i):
    c=BLK; m=c['s']; b=B2(); drum(b,m,(.016,.0135,.012)); b.tint=(.05,.045,.04)
    for sd in(1,-1): # strap in a V round the lower half
        for x0,x1 in((XB+.02,.16),(XF-.02,.16)): b.grid(m,[[V((x0+(x1-x0)*t+d,math.sin(a)*(RB+.006)*sd,ZC+math.cos(a)*(RB+.006))) for d in(-.016,.016)] for t in np.linspace(0,1,9) for a in[1.35+.95*t]],flip=(x0<x1)==(sd>0))
    scales(b,m,c); fin(b,m,-.105,ZC+RB+.004,.265,.27,c['fin'],5); fin(b,m,.375,ZC+RB+.004,.150,.15,c['fin'],3); trailer(b,c,m); return b
def endplate(b,m,x,s,tint): # white lid with cut-out flowers
    b.tint=tint; n=36; b.lathe(m,(x,0,ZC),(s,0,0),[(.0,RB-.004),(.012,RB-.012),(.012,RB-.045),(-.002,RB-.052),(-.002,0)],n)
    b.tint=(.10,.10,.11); X=x+s*.0005
    def blob(P): q=[V((X,y,ZC+z)) for y,z in P]; f=tuple(range(len(q))); nn=(q[1]-q[0]).cross(q[2]-q[0]).x; b.add('dark',q,[f if nn*s>0 else f[::-1]],smooth=False)
    for k in range(8):
        a=2*pi*k/8+.2; T=[]
        for r,d in((.115,0),(.135,-.09),(.150,-.24),(.180,-.27),(.205,-.29),(.232,-.17),(.222,-.02),(.236,.13),(.208,.27),(.178,.25),(.150,.22),(.133,.09)): T.append((math.cos(a+d)*r,math.sin(a+d)*r))
        blob(T)
    for k in range(4): a=2*pi*k/4; blob([(math.cos(a+d)*r,math.sin(a+d)*r) for r,d in((.055,-.55),(.080,-.40),(.092,0),(.080,.40),(.055,.55),(.062,0))])
    b.tint=tuple(t*.6 for t in tint)
    for k in range(6): a=2*pi*k/6; b.rivet(m,(x+s*.012,math.cos(a)*(RB-.028),ZC+math.sin(a)*(RB-.028)),(s,0,0),.011)
def barrel_white(i):
    c=SIL; m=c['s']; b=B2(); b.tint=(.80,.78,.70); pr=[(XB,RB-.018),(XB+.006,RB-.004),(XB+.035,RB+.002),(XB+.20,RB+.004),(XB+.285,RB+.004),(XB+.292,RB),(XB+.299,RB+.004),(.16,RB+.006),(XF-.299,RB+.004),(XF-.292,RB),(XF-.285,RB+.004),(XF-.035,RB+.002),(XF-.006,RB-.004),(XF,RB-.018)]; n=40
    b.grid('serpoly',[[V((x,r*math.sin(2*pi*j/n),ZC+r*math.cos(2*pi*j/n))) for x,r in pr] for j in range(n+1)],[[((i*1.18-x)/12,j/n) for x,r in pr] for j in range(n+1)],flip=False)
    q=B2(); endplate(q,m,XF,1,(.85,.85,.83)); endplate(q,m,XB,-1,(.85,.85,.83)); fin(q,m,-.105,ZC+RB+.006,.265,.27,c['fin'],5); fin(q,m,.375,ZC+RB+.006,.150,.15,c['fin'],3); trailer(q,c,m); return b,q
def tail(c):
    m=c['s']; b=B2(); K=.0046; px=lambda x,z:((x-305)*K,(533-z)*K+.005)
    ce=[(478,413,64),(430,413,64),(360,413,64),(305,412.5,63.5),(255,406,61),(207,381,58),(165,341,53),(135,290,46),(127,245,40),(139,197,32.5),(150,160,24.5),(143,131,17),(122,114,14.5),(103,110,13.5),(88,109,12.5)]
    pts=[V((px(x,z)[0],0,px(x,z)[1])) for x,z,r in ce]; pts=[V(p) for p in cat([(*p,r*K) for p,(_,_,r) in zip(pts,ce)],3)[:,:3]]; rs=cat([(0,0,0,r*K) for _,_,r in ce],3)[:,3]; n=12; R=[];k=len(pts)
    for i,p in enumerate(pts):
        t=(pts[min(i+1,k-1)]-pts[max(i-1,0)]).normalized(); y=V((0,1,0)); u=y.cross(t); w=rs[i]; R.append([p+(y*math.sin(2*pi*(j+.5)/n)+u*math.cos(2*pi*(j+.5)/n))*w for j in range(n)])
    for j in range(n):
        g=.80+.32*random.random(); b.tint=tuple(min(1,x*g*1.15) for x in c['ts']); o=.003*(j%2); L=[]
        for i,p in enumerate(pts): a,d=R[i][j],R[i][(j+1)%n]; nn=((a+d)/2-p).normalized(); L.append([a+nn*o,d+nn*o])
        b.grid(m,L,uv=[[(i*.12,j*.13),(i*.12,j*.13+.12)] for i in range(k)],flip=True); b.tint=tuple(x*1.5 for x in c['te']) if c is SIL else (.09,.08,.07)
        for i in range(1,k-5,3): a,d=L[i]; b.rivet(m,(a+d)/2,((a+d)/2-pts[i]),.0085)
        b.tint=tuple(x*.4 for x in c['ts']); b.tube(m,[r[0]+(r[0]-p).normalized()*.001 for r,p in zip(L,pts)],.0028,4)
    b.tint=tuple(x*.5 for x in c['ts']); 
    for i in(9,): b.tube(m,[q+(q-pts[i]).normalized()*.004 for q in R[i]],.006,5,closed=True)
    b.tint=tuple(x*.55 for x in c['ts']); b.add(m,R[0],[tuple(range(n))],smooth=False); b.tint=(.02,.02,.02) if c is SIL else (.008,.008,.008)
    for a in range(8): T=[V((R[0][0].x+.002,math.cos(2*pi*a/8+d)*r,pts[0].z+math.sin(2*pi*a/8+d)*r)) for r,d in((.115,0),(.150,-.24),(.20,-.28),(.232,-.15),(.222,0),(.236,.13),(.205,.27),(.150,.22))]; f=tuple(range(8)); nn=(T[1]-T[0]).cross(T[2]-T[0]).x; b.add('dark',T,[f if nn>0 else f[::-1]],smooth=False)
    b.tint=c['te']; b.tube(m,[(.10,0,.845),(.10,0,.885),(.02,0,.895),(-.03,0,.855)],.009,6) # handle on the lid
    def horn(P,flat=.8): # oval, pointed
        q=cat([(*px(x,z),r*K) for x,z,r in P],5); b.tint=tuple(min(1,x*1.25) for x in c['ts']); G=[]
        for i,(x,z,r) in enumerate(q): t=V((q[min(i+1,len(q)-1)][0]-q[max(i-1,0)][0],0,q[min(i+1,len(q)-1)][1]-q[max(i-1,0)][1])).normalized(); u=V((0,1,0)).cross(t); G.append([V((x,0,z))+(V((0,1,0))*math.sin(2*pi*j/10)*flat+u*math.cos(2*pi*j/10))*r for j in range(10)])
        b.grid(m,G,close_v=True,flip=True)
    horn([(100,111,13.5),(84,100,13.5),(69,85,12),(57,66,9.5),(52,48,6),(62,27,.3)]); horn([(100,109,13.5),(82,110,13.5),(65,118,12.5),(52,134,10),(50,155,6),(59,183,.3)])
    b.tint=tuple(x*.7 for x in c['te']); b.torus(m,V((px(99,111)[0],0,px(99,111)[1])),V((1,0,-.05)),.066,.008,18,5)
    x,z=px(58,184); z-=.012 # lantern
    b.tint=(.03,.03,.03); b.tube('dark',[(x+math.cos(a)*.048,0,z-.055+math.sin(a)*.055) for a in np.linspace(0,pi,10)],.003,4); b.lathe('dark',(x,0,z-.085),(0,0,1),[(0,.052),(.018,.050),(.032,.030),(.032,0)],12); b.lathe('dark',(x,0,z-.200),(0,0,1),[(0,0),(0,.054),(.022,.052),(.024,0)],12)
    for a in range(4): q=a*pi/2+.4; b.tube('dark',[(x+.050*math.cos(q),.050*math.sin(q),z-.19),(x+.050*math.cos(q),.050*math.sin(q),z-.08)],.0035,4)
    b.tint=(1,.62,.22); b.lathe('serlens',(x,0,z-.180),(0,0,1),[(0,.040),(.095,.040)],12)
    b.tint=c['frame']
    for sd in(1,-1): b.box(m,(.30,.10*sd,.222),(.80,.035,.05),bev=.006); b.tube(m,[(.68,.10*sd,.222),(.85,.02*sd,.222)],.017,6)
    b.box(m,(.87,0,.222),(.24,.045,.045),bev=.008); b.box(m,(.97,0,.232),(.07,.05,.055),bev=.012); b.tube(m,[(0,-.30,.165),(0,.30,.165)],.016,8); b.tube(m,[(0,.12,.17),(0,.12,.25)],.02,6); b.tube(m,[(0,-.12,.17),(0,-.12,.25)],.02,6); return b
O=bpy.data.objects; LAT=2.7
def link(ob,parent): # a second copy of the same shape: nothing extra to download
    q=bpy.data.objects.new(ob.name+'_c',ob.data); sc.collection.objects.link(q); q.parent=parent; return q
for t,c in enumerate((BLK,SIL)):
    r=None if t==0 else empty('twin',(-.6,LAT,0)); s=Ser(c); s.head(); s.b.make('body' if t==0 else 'whead',parent=r); w=B2(); b=w
    for sd in(1,-1): b.X=T((-.54,-.345*sd+.36*sd,0)); twheel(b,c,c['s'],sd,.165,.125)
    b.X=T((.82,-.345,0)); twheel(b,c,c['s'],1,.170,.11); b.X=None; b.make('hw%d'%t,parent=r); shared=None
    for i in range(9):
        e=empty(f's{t}_{i}',(-2.11-1.18*i,0,0),r)
        if t==0:
            if not shared: q=barrel_black(0); 
        else:
            p,q=barrel_white(i); p.make(f'poly{i}',parent=e)
        if not shared:
            for sd in(1,-1): twheel(q,c,c['s'],sd)
            shared=q.make(f'bar{t}',parent=e)
        else: [link(o,e) for o in shared]
    e=empty(f's{t}_9',(-2.11-1.18*9,0,0),r); b=tail(c); [twheel(b,c,c['s'],sd) for sd in(1,-1)]; b.make(f'tail{t}',parent=e)
empty('steer',(.20,0,.89)); empty('head_L',(1.70,.18,.62)); empty('head_R',(1.70,-.18,.62)); empty('fire_M',(2.02,0,.575))
for n,x,y in(('FL',.82,.06),('FR',.82,-.06),('RL',-.54,.36),('RR',-.54,-.36)): empty('wheel_'+n,(x,y,.165))
k={}
for o in sc.objects:
    if o.type=='MESH' and o.name not in k: o.data.calc_loop_triangles(); k[o.name]=len(o.data.loop_triangles)
u={o.data.name:k[o.name] for o in sc.objects if o.type=='MESH'}; print('TRIS',sum(k.values()),'stored',sum(u.values()),{a:v for a,v in u.items() if v>1500}); bpy.ops.wm.save_as_mainfile(filepath='out/serpent_raw.blend')
