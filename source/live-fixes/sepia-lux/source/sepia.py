# Sepia Lux, the illuminated cuttlefish. +x forward, +y port, metres
from vic import *
random.seed(4); b=B2()
I_=lambda x,a,c:float(np.interp(x,a,c))
M['skin']=mat('skin',(1,1,1),.46,0,tex='sepsk_c.jpg',nor='sepsk_n.jpg',emit=(1,1,1)); M['sepzeb']=mat('sepzeb',(1,1,1),.5,.1,tex='sepzeb_c.jpg'); M['sepwht']=mat('sepwht',(.60,.59,.56),.32,0); M['eyed']=mat('eyed',(.78,.78,.78),.06,1,emit=(1,1,1)); M['dots']=mat('dots',(.05,.05,.06),.5,0,emit=(1,1,1)); M['holo']=mat('holo',(.62,.62,.64),.28,.85,nor='canvas_n.jpg')
DK=(.05,.05,.055)
def balloon(b,P,R,n=22,k=7,flat=1.0,seams=2,ax=None,a0=0):
    # a sewn balloon: tapered tube with uv.x running root to tip, a little puckering and thin seam lines
    C=[V(c) for c in cat([tuple(p) for p in P],k)]; r=[float(q[0]) for q in cat([(x,0) for x in R],k)]; m=len(C); up=None; G=[];UV=[];S=[[] for _ in range(seams)]
    for i,c in enumerate(C):
        t=(C[min(i+1,m-1)]-C[max(i-1,0)]).normalized()
        if up is None: up=(V(ax) if ax else t.orthogonal()); 
        up=(up-t*up.dot(t)).normalized(); sd=t.cross(up); row=[];uv=[]
        for j in range(n+1):
            a=2*pi*j/n+a0; q=max(.004,r[i])*(1-.035*max(0,math.cos((a-a0)*seams)-.90)/.10*(1-abs(2*i/(m-1)-1)**6)); row.append(c+(up*math.cos(a)*flat+sd*math.sin(a))*q); uv.append((i/(m-1),j/n))
        G.append(row);UV.append(uv)
    b.tint=(1,1,1); b.grid('skin',G,UV,flip=True)
    for e,row,uvx in((C[0],G[0],0),(C[-1],G[-1],1)): b.add('skin',[e]+row,[(0,2+j,1+j) if uvx==0 else (0,1+j,2+j) for j in range(n)],[(uvx,0)]*(n+2))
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
        balloon(b,[(x,s*(w_-.18),.80),(x,s*(w_+.16),.98),(x,s*(w_+.24),.98+.55*q),(x,s*(w_+.08),h-.22),(x,s*(w_-.18),h-.14)],[r*.75,r*1.05,r*1.1,r*1.0,r*.55],20,6,1.0,2,(1,0,0),pi/2-s*0+(-.42 if s>0 else pi+.42))
    if k in(0,19): continue
    L=.98*(.62+.38*q)*(1.0 if k%10 else .95)
    for s in(-1,1):
        e=empty(f'fin_{fi:02d}',(x,s*(w_+.20),.92)); fb=B2(); balloon(fb,[(0,-s*.12,0),(0,s*L*.25,.01),(-.03,s*L*.6,-.08),(-.07,s*L,-.27)],[.10,.128,.095,.008],14,5,1.5,2,(1,0,0),.35); tip(fb,V((-.07,s*L*1.0,-.27)),.018)
        fb.tint=(.8,.8,.8); [fb.add('sepzeb',[(0,s*.05,-.01),(-.05,s*L*.84,-.19),(-.335,s*L*.80,-.18),(-.335,s*.05,-.01)],[f_],[(0,0),(L*1.8,0),(L*1.8,.6),(0,.6)],smooth=False) for f_ in((0,1,2,3),(3,2,1,0))]; fb.make(f'fin_{fi:02d}',parent=e); fi+=1
print('fins',fi)
for x,r,h in((2.42,.23,2.38),(2.74,.22,2.30)):
    for s in(-1,1): balloon(b,[(x,s*.70,.62),(x,s*1.16,.78),(x,s*1.40,1.35),(x,s*1.24,2.0),(x-.02,s*.80,h)],[r*.8,r,r*1.05,r,r*.7],22,7,1.0,2,(1,0,0),(pi/2-.5 if s>0 else 3*pi/2+.5))
# ---- nine arms, each hinged at its root
A=[]
for s in(-1,1):
    A+= [([(2.72,s*1.12,1.72),(2.80,s*1.20,2.32),(3.22,s*1.13,2.60),(3.95,s*.90,2.22),(4.75,s*.55,1.52),(5.36,s*.14,.98)],[.20,.29,.32,.31,.24,.012],s),
         ([(2.78,s*1.10,1.18),(3.45,s*1.27,1.16),(4.25,s*1.00,1.02),(4.95,s*.50,.82),(5.40,s*.12,.70)],[.25,.30,.29,.19,.012],s),
         ([(2.78,s*1.00,.70),(3.50,s*1.12,.66),(4.30,s*.86,.56),(5.00,s*.42,.46),(5.46,s*.08,.42)],[.22,.28,.27,.18,.012],s),
         ([(2.95,s*.52,2.42),(3.55,s*.52,2.52),(4.25,s*.40,2.12),(4.90,s*.22,1.52),(5.32,s*.08,1.12)],[.20,.26,.26,.17,.012],s)]
A.append(([(2.95,0,2.50),(3.60,0,2.62),(4.35,0,2.24),(5.00,0,1.62),(5.42,0,1.18)],[.20,.27,.27,.18,.012],0))
for i,(P,R,s) in enumerate(A):
    o=V(P[0]); e=empty(f'tent_{i}',o); t=B2(); C=balloon(t,[tuple(V(p)-o) for p in P],R,24,9,1.0,2,(0,0,1),(-s*2.05 if s else pi)); tip(t,C[-1],.026); t.make(f'tent_{i}',parent=e)
# ---- head: dark wrinkled sockets and dome eyes, the panel of suckers between the arms
EYF={1:True,-1:True}
for s in(-1,1):
    # black and silver striped cloth, from the brow arm down to the first cheek arm, narrowing to the front
    bx=[2.60,2.80,3.22,3.95,4.75]; G=[]; UV=[]
    for u in np.linspace(0,1,26):
        x=2.60+1.70*u; t=V((x,I_(x,bx,[1.10,1.18,1.13,.90,.55]),I_(x,bx,[2.20,2.34,2.58,2.22,1.52]))); q=V((x,I_(x,[2.6,2.78,3.45,4.25],[1.08,1.12,1.24,1.02]),I_(x,[2.6,2.78,3.45,4.25],[1.20,1.18,1.16,1.02]))); row=[]; uv=[]
        for v in np.linspace(0,1,16): p=q.lerp(t,v); p.y-=.05*math.sin(pi*v)+.012*math.sin(u*31+v*8)*math.sin(pi*v); p.y*=s; row.append(p); uv.append((p.x*1.9,p.z*1.9))
        G.append(row); UV.append(uv)
    b.tint=(1,1,1); b.grid('sepzeb',G,UV,flip=s>0); b.grid('sepzeb',[[p+V((0,-s*.01,0)) for p in q] for q in G],UV,flip=s<0)
    c=V((3.06,s*1.20,1.86)); n=V((.26,s,.02)).normalized(); u=V((n.y*s*-1,n.x*s,0)); u=V((0,0,1)).cross(n).normalized(); b.tint=(.12,.12,.13); b.torus('steel',c+n*.02,n,.36,.03,34,8); b.tint=(1,1,1); G=[];UV=[]
    for i in range(15):
        a=i/14*pi/2; G.append([c+n*(.02+.30*math.sin(a))+(u*math.cos(q)+Z_*math.sin(q))*.345*math.cos(a) for q in np.linspace(0,2*pi,37)]); UV.append([(.5+.5*math.cos(a)*math.cos(q)*(1 if s>0 else -1),.5+.5*math.cos(a)*math.sin(q)) for q in np.linspace(0,2*pi,37)])
    b.grid('eyed',G,UV,flip=EYF[s])
b.tint=(.06,.055,.075); b.add('cloth',[(3.02,-1.0,.62),(3.02,1.0,.62),(2.98,.95,2.2),(2.98,-.95,2.2)],[(0,1,2,3)],smooth=False); b.tint=(1,1,1)
for k in range(11):
    a=2*pi*k/11
    for j in range(12):
        r=.07+j*.072; y,z=math.cos(a+j*.03)*r,1.32+math.sin(a+j*.03)*r*.86
        if .66<z<2.15: 
            for q in(-1,1): t=(-math.sin(a)*q*(.012+.004*j),math.cos(a)*q*(.012+.004*j)); p=V((3.03,y+t[0],z+t[1])); rr_=.012+.0018*j; b.add('dots',[p]+[p+V((-.002,math.cos(g)*rr_,math.sin(g)*rr_)) for g in np.linspace(0,2*pi,9)[:-1]],[(0,1+i,1+(i+1)%8) for i in range(8)],[(j/12,k/11)]*9,smooth=False)
# ---- holographic skirt, two boat-shaped sections
for a,c in((2.15,-1.18),(-1.30,-4.75)):
    for s in(-1,1):
        X=np.linspace(a,c,20); f=lambda x:1.30*(1-.55*(max(0,(-2.0-x))/2.8)**2)*(1-.16*sm(1.4,2.2,x)); G=[[V((x,s*(f(x)-.18*(1-v)**1.6),.10+.12*(max(0,(-3.4-x))/1.4)**2+(.66-.0)*v)) for v in np.linspace(0,1,6)] for x in X]; UV=[[(x*.8,v*.6) for v in np.linspace(0,1,6)] for x in X]; b.tint=(.85,.85,.88); b.grid('holo',G,UV); b.tint=(.10,.10,.11)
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
    b.tint=(.08,.08,.085); b.tube('steel',[(x,y,.8),(x,y,3.12)],.028,8); b.tube('steel',[(x,y-.24,3.12),(x,y+.24,3.12)],.022,6); b.tint=(1,1,1)
    for q in(-1,1): c=V((x,y+q*.20,3.26)); b.lathe('sepwht',c-V((.30,0,0)),(1,0,0),[(0,0),(.02,.09),(.10,.145),(.30,.165),(.50,.17),(.54,.15),(.53,.135)],22); b.tint=(.05,.05,.055); b.lathe('dark',c+V((.21,0,0)),(1,0,0),[(0,0),(.02,.135)],20); b.tint=(1,1,1)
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
bpy.context.view_layer.update(); print('TRIS',sum(len(p.vertices)-2 for o in sc.objects if o.type=='MESH' for p in o.data.polygons)); bpy.ops.wm.save_as_mainfile(filepath='out/sepia_raw.blend')
