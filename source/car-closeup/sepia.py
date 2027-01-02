# Sepia Lux, the illuminated cuttlefish. +x forward, +y port, metres
from vic import *
random.seed(4); b=B2()
M['skin']=mat('skin',(1,1,1),.55,0,tex='sepsk2_c.jpg',nor='sepsk2_n.jpg',emit=(1,1,1)); M['sepzeb']=mat('sepzeb',(1,1,1),.95,0,tex='sepzeb2_c.jpg'); M['sepwht']=mat('sepwht',(.80,.80,.78),.42,0); M['seppan']=mat('seppan',(.02,.018,.03),.85,0,emit=(1,1,1)); M['eyed']=mat('eyed',(.78,.78,.78),.06,1,emit=(1,1,1)); M['dots']=mat('dots',(.05,.05,.06),.5,0,emit=(1,1,1)); M['sepsil']=mat('sepsil',(.60,.61,.63),.34,.9,nor='canvas_n.jpg')
DK=(.05,.05,.055)
def balloon(b,P,R,n=22,k=7,flat=1.0,seams=2,ax=None):
    # a sewn balloon: tapered tube with uv.x running root to tip, a little puckering and thin seam lines
    C=[V(c) for c in cat([tuple(p) for p in P],k)]; r=[float(q[0]) for q in cat([(x,0) for x in R],k)]; m=len(C); up=None; G=[];UV=[];S=[[] for _ in range(seams)]
    for i,c in enumerate(C):
        t=(C[min(i+1,m-1)]-C[max(i-1,0)]).normalized()
        if up is None: up=(V(ax) if ax else t.orthogonal()); 
        up=(up-t*up.dot(t)).normalized(); sd=t.cross(up); row=[];uv=[]
        for j in range(n):
            a=2*pi*j/n; q=max(.004,r[i])*(1+.012*math.sin(i*2.1+j*1.7)-.05*max(0,math.cos(a*seams)-.93)/.07*.5); row.append(c+(up*math.cos(a)*flat+sd*math.sin(a))*q); uv.append((i/(m-1),j/n))
        G.append(row);UV.append(uv)
        for s in range(seams): a=2*pi*s/seams; S[s].append(c+(up*math.cos(a)*flat+sd*math.sin(a))*(max(.004,r[i])*.985))
    b.tint=(1,1,1); b.grid('skin',G,UV,close_v=True,flip=True)
    for e,row,uvx,rr_,sg in((C[0],G[0],0,r[0],-1),(C[-1],G[-1],1,r[-1],1)): # sewn ends that bulge out like a pillow
        ax_=(C[0]-C[1] if sg<0 else C[-1]-C[-2]).normalized(); m2=V((0,0,0)); K=[row]
        for f,d in((.86,.26),(.52,.46)):
            if rr_>.06: K.append([e+(p-e)*f*(1+.03*math.cos(j*pi)*(f>.8))+ax_*rr_*d for j,p in enumerate(row)])
        vs=sum(K,[])+[e+ax_*(rr_*.53 if rr_>.06 else 0)]; fs=[]
        for q in range(len(K)-1): fs+=[(q*n+j,(q+1)*n+j,(q+1)*n+(j+1)%n,q*n+(j+1)%n) if sg>0 else (q*n+j,q*n+(j+1)%n,(q+1)*n+(j+1)%n,(q+1)*n+j) for j in range(n)]
        q=len(K)-1; fs+=[(len(vs)-1,q*n+(j+1)%n,q*n+j) if sg<0 else (len(vs)-1,q*n+j,q*n+(j+1)%n) for j in range(n)]; b.add('skin',vs,fs,[(uvx,(i%n)/n) for i in range(len(vs))])
    b.tint=(.10,.10,.11)
    b.tint=(1,1,1); return C
def tip(b,p,r=.02): b.lathe('glow',p,(0,0,1),[(-r,0),(-r*.5,r*.85),(r*.5,r*.85),(r,0)],8)
# ---- ribs, one row down each side, and a fin on its own hinge under every rib
RB=[]; x=2.10
for k in range(20):
    p=.335 if k<10 else .335-.012*(k-10); RB.append((x,k)); x-=p*(1.0 if k!=9 else 1.35)
def ribh(x): return 2.34-.95*sm(-1.6,-4.9,-(-x)) if 0 else 2.34-.95*(max(0,(-1.4-x))/3.4)**1.5
def ribw(x): return 1.20-.42*(max(0,(-1.8-x))/3.0)**1.6
fi=0
for x,k in RB:
    h=ribh(x); w_=ribw(x); q=(h-.8)/1.54; r=.205*(.62+.38*q)
    for s in(-1,1):
        balloon(b,[(x,s*(w_-.18),.80),(x,s*(w_+.16),.98),(x,s*(w_+.24),.98+.55*q),(x,s*(w_+.08),h-.22),(x,s*(w_-.18),h-.14)],[r*.75,r*1.05,r*1.1,r*1.0,r*.55],20,6,1.0,2,(1,0,0))
    if k in(0,19): continue
    L=.98*(.62+.38*q)*(1.0 if k%10 else .95)
    for s in(-1,1):
        e=empty(f'fin_{fi:02d}',(x,s*(w_+.20),.92)); fb=B2(); balloon(fb,[(0,-s*.12,0),(0,s*L*.25,.01),(-.03,s*L*.6,-.08),(-.07,s*L,-.27)],[.12,.155,.10,.008],14,5,.8,2,(1,0,0)); tip(fb,V((-.07,s*L*1.0,-.27)),.018)
        if k%9:
            dx=(RB[k+1][0]-x)*.96; L2=L*.97; top=[V((dx*t,s*(.02+.03*t),-.02)) for t in(0,.25,.5,.75,1)]; low=[V((dx*t-.05*(1-abs(2*t-1)),s*(L*(1-t)+L2*t)*(.70-.12*(1-abs(2*t-1)**1.6)),-.02-.16*(1-.45*(1-abs(2*t-1))))) for t in(0,.25,.5,.75,1)]; mid=[p.lerp(q,.5)+V((0,0,.035)) for p,q in zip(top,low)]; fb.tint=(.55,.55,.6); fb.grid('sepzeb',[top,mid,low],[[(p.x*2.6,p.y*2.6) for p in row] for row in(top,mid,low)])
        fb.make(f'fin_{fi:02d}',parent=e); fi+=1
print('fins',fi)
for x,r,h in((2.42,.23,2.38),(2.74,.22,2.30)):
    for s in(-1,1): balloon(b,[(x,s*.70,.62),(x,s*1.16,.78),(x,s*1.40,1.35),(x,s*1.24,2.0),(x-.02,s*.80,h)],[r*.8,r,r*1.05,r,r*.7],22,7,1.0,2,(1,0,0))
# ---- nine arms, each hinged at its root
A=[]
for s in(-1,1):
    A+= [([(2.72,s*1.12,1.72),(2.80,s*1.20,2.32),(3.22,s*1.13,2.60),(3.95,s*.90,2.22),(4.75,s*.55,1.52),(5.36,s*.14,.98)],[.20,.29,.32,.31,.24,.012],s),
         ([(2.78,s*1.10,1.18),(3.45,s*1.27,1.16),(4.25,s*1.00,1.02),(4.95,s*.50,.82),(5.40,s*.12,.70)],[.25,.30,.29,.19,.012],s),
         ([(2.78,s*1.00,.70),(3.50,s*1.12,.66),(4.30,s*.86,.56),(5.00,s*.42,.46),(5.46,s*.08,.42)],[.22,.28,.27,.18,.012],s),
         ([(2.95,s*.52,2.42),(3.55,s*.52,2.52),(4.25,s*.40,2.12),(4.90,s*.22,1.52),(5.32,s*.08,1.12)],[.20,.26,.26,.17,.012],s)]
A.append(([(2.95,0,2.50),(3.60,0,2.62),(4.35,0,2.24),(5.00,0,1.62),(5.42,0,1.18)],[.20,.27,.27,.18,.012],0))
for i,(P,R,s) in enumerate(A):
    o=V(P[0]); e=empty(f'tent_{i}',o); t=B2(); C=balloon(t,[tuple(V(p)-o) for p in P],R,24,9,1.0,2,(0,0,1)); tip(t,C[-1],.026); t.make(f'tent_{i}',parent=e)
# ---- head: dark wrinkled sockets and dome eyes, the panel of suckers between the arms
EYF={1:True,-1:True}
for s in(-1,1):
    G=[]
    for u in np.linspace(0,1,30):
        x_=2.60+1.62*u; lo_=1.24+.22*u; hi_=2.42-.10*u-.98*u**1.7; G.append([V((x_,s*(1.235-.10*u-.20*u*u+.05*math.sin(pi*v)*(1-.6*u)),lo_+(max(hi_,lo_+.02)-lo_)*v)) for v in np.linspace(0,1,14)])
    b.tint=(1,1,1); b.grid('sepzeb',G,[[(p.x*1.25+.3*p.z,p.z*1.25) for p in row] for row in G])
    c=V((3.06,s*1.20,1.86)); n=V((.26,s,.02)).normalized(); u=V((n.y*s*-1,n.x*s,0)); u=V((0,0,1)).cross(n).normalized(); b.tint=(.12,.12,.13); b.torus('steel',c+n*.02,n,.36,.03,34,8); b.tint=(1,1,1); G=[];UV=[]
    for i in range(15):
        a=i/14*pi/2; G.append([c+n*(.02+.30*math.sin(a))+(u*math.cos(q)+Z_*math.sin(q))*.345*math.cos(a) for q in np.linspace(0,2*pi,37)]); UV.append([(.5+.5*math.cos(a)*math.cos(q)*(1 if s>0 else -1),.5+.5*math.cos(a)*math.sin(q)) for q in np.linspace(0,2*pi,37)])
    b.grid('eyed',G,UV,flip=EYF[s])
b.add('seppan',[(3.02,-1.0,.62),(3.02,1.0,.62),(2.98,.95,2.2),(2.98,-.95,2.2)],[(0,1,2,3)],[(-1.0,-.70),(1.0,-.70),(.95,.88),(-.95,.88)],smooth=False); b.tint=(1,1,1)
for k in range(11):
    a=2*pi*k/11
    for j in range(12):
        r=.07+j*.072; y,z=math.cos(a+j*.03)*r,1.32+math.sin(a+j*.03)*r*.86
        if .66<z<2.15: 
            for q in(-1,1): t=(-math.sin(a)*q*(.012+.004*j),math.cos(a)*q*(.012+.004*j)); p=V((3.03,y+t[0],z+t[1])); rr_=.012+.0018*j; b.add('dots',[p]+[p+V((-.002,math.cos(g)*rr_,math.sin(g)*rr_)) for g in np.linspace(0,2*pi,9)[:-1]],[(0,1+i,1+(i+1)%8) for i in range(8)],[(j/12,k/11)]*9,smooth=False)
# ---- holographic skirt, two boat-shaped sections
for a,c in((2.15,-1.18),(-1.30,-4.75)):
    for s in(-1,1):
        X=np.linspace(a,c,20); f=lambda x:1.30*(1-.55*(max(0,(-2.0-x))/2.8)**2)*(1-.16*sm(1.4,2.2,x)); G=[[V((x,s*(f(x)-.18*(1-v)**1.6),.10+.12*(max(0,(-3.4-x))/1.4)**2+(.66-.0)*v)) for v in np.linspace(0,1,6)] for x in X]; UV=[[(x*.8,v*.6) for v in np.linspace(0,1,6)] for x in X]; b.tint=(.85,.85,.88); b.grid('sepsil',G,UV); b.tint=(.10,.10,.11)
        b.tube('steel',[g[-1] for g in G],.028,6); b.tube('steel',[g[0] for g in G],.018,5)
        for i in range(0,20,2): p=G[i][-1]; b.tube('steel',[p+Z_*.02,p+V((0,s*.10,.18))],.010,4)
# ---- deck, seats, booth, speaker poles, rear steps
b.tint=(.10,.10,.11); b.box('matte',(.45,0,.80),(3.4,2.0,.10)); b.box('matte',(-2.95,0,.80),(3.4,1.7,.10)); b.box('dark',(.4,0,.55),(3.6,1.6,.35)); b.box('dark',(-2.8,0,.55),(3.4,1.2,.3)); b.tint=(1,1,1)
def seat(x,y):
    b.box('leather',(x,y,1.12),(.50,.52,.16),bev=.05); b.box('leather',(x-.26,y,1.52),(.13,.50,.72),bev=.05); b.tint=(.1,.1,.1); b.box('dark',(x,y,.95),(.4,.4,.2)); b.tint=(1,1,1)
for x in(1.55,.35): seat(x,.42); seat(x,-.42)
for s in(-1,1): b.box('leather',(-3.1,s*.60,1.12),(1.9,.44,.16),bev=.05); b.box('leather',(-3.1,s*.80,1.45),(1.9,.10,.50),bev=.04)
b.tint=DK; b.box('matte',(-1.15,0,1.45),(.62,1.7,1.2),bev=.03); b.tint=(1,1,1)
for i in range(3): b.box('dark',(-1.15,-.55+i*.55,2.09),(.42,.44,.08),bev=.012); b.lathe('chrome',(-1.15,-.55+i*.55,2.135),(0,0,1),[(0,.14),(.012,.14),(.014,0)],22)
for x,y in((.95,.92),(.95,-.92),(-2.05,.80),(-2.05,-.80)):
    b.tint=(.08,.08,.085); b.tube('steel',[(x,y,.8),(x,y,3.12)],.028,8); b.tube('steel',[(x,y-.24,3.12),(x,y+.24,3.12)],.022,6); b.tint=(1.25,1.25,1.22)
    for q in(-1,1): c=V((x,y+q*.20,3.26)); b.lathe('sepwht',c-V((.30,0,0)),(1,0,0),[(0,0),(.02,.09),(.10,.145),(.30,.165),(.50,.17),(.54,.15),(.53,.135)],22); b.tint=(.05,.05,.055); b.lathe('dark',c+V((.21,0,0)),(1,0,0),[(0,0),(.02,.135)],20); b.tint=(1.25,1.25,1.22)
b.tint=(1,1,1); b.box('win',(-4.62,0,1.0),(.03,1.1,.34)); b.tint=(.35,.35,.36)
for i in range(3): b.box('alu',(-4.72-i*.24,0,.70-i*.22),(.24,.86,.04)); 
for s in(-1,1): b.tube('alu',[(-4.62,s*.45,.74),(-5.32,s*.45,.18)],.022,6)
b.tint=(1,1,1)
for s in(-1,1): b.box('red',(-4.68,s*.78,.72),(.03,.14,.07),bev=.004); b.lathe('glow',(3.12,s*.62,.60),(1,0,0),[(0,.09),(.03,.07),(.04,0)],16); empty('head_'+('L' if s>0 else 'R'),(3.2,s*.62,.60)); b.lathe('steel',(3.0,s*.30,.45),(1,0,-.2),[(0,.08),(.22,.08),(.24,.06),(.1,.05)],14)
b.tint=(.09,.09,.095); b.tube('steel',[(3.0,-.95,.42),(3.0,.95,.42)],.04,8); b.tube('steel',[(2.9,-1.0,2.25),(2.9,1.0,2.25)],.03,8); b.tint=(1,1,1)
st=empty('steer',(2.10,.42,1.72)); w=B2(); ax=V((-.8,0,.6)).normalized(); w.torus('black',(0,0,0),ax,.18,.018,24,7); q=ax.orthogonal().normalized(); z=ax.cross(q)
for i in range(3): a=i*2*pi/3; w.tube('black',[(0,0,0),(q*math.cos(a)+z*math.sin(a))*.18],.012,5)
w.make('steer',parent=st); b.tube('black',[(2.10,.42,1.72),(2.45,.42,1.35)],.03,7); b.box('dark',(2.55,0,1.25),(.3,1.6,.8),bev=.04); empty('seat',(1.6,.42,1.95))
b.make('body')
for n,(x,y,R_) in {'FL':(2.50,.84,.39),'FR':(2.50,-.84,.39),'RL':(-2.9,.82,.33),'RR':(-2.9,-.82,.33)}.items(): wheel(n,x,y,R_,.28,rim=(.30,.24,.16))
finish_('sepia')
