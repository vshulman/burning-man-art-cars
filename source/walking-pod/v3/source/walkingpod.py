# Walking Pod (Scott Parenteau, 2012), as filmed on the playa: rusted steel, dull gold windows. +x forward, +y left, metres.
# Version 2: every sheet is its own folded panel with an open seam beside it, real frames, bolts and weld beads, and its own patch of one painted picture set (wpdtex.py).
# Dome: a rhombicuboctahedron with every square raised to a point. Below it a bowl one panel wide that runs front to back.
# Twelve Jansen legs in four groups of three. Every moving part is its own object, leg<i>_<part>, posed at phase 0; walkingpod.js moves them.
import os,sys
import wpdtex as W_
from vic import *
from jan import leg,SC
random.seed(12); np.random.seed(12)
if not os.path.exists('tex/wpda_c.png'):
    from PIL import Image
    for n in('_c','_n','_orm'): Image.new('RGB',(8,8)).save('tex/wpda'+n+'.png')
for n in('wpdskin','wpdwin','wpdleg'): M[n]=mat(n,tex='wpda_c.png',orm='wpda_orm.png',nor='wpda_n.png')
M['wpdlens']=mat('wpdlens',col=(.62,.64,.50),rough=.12,metal=0,emit=(1,1,1))
S=.90; h=S/2; q2=h*(1+2**.5); RS=h*2.798; ZB=1.72; ZC=ZB+h+.035; HIP=.36; ZA=91.83*SC
LY=[.585,.975,1.365]; PW=.18
DD,DL,DB=430,560,640   # picture points per metre: dome, legs, bars
b=B2(); P0=V((0,0,ZC)); enc=W_.enc; G=.0045   # half a seam
def Rz(v,k): a=k*pi/4; return V((v[0]*math.cos(a)-v[1]*math.sin(a),v[0]*math.sin(a)+v[1]*math.cos(a),v[2]))
def facet(m,a,d,E,out,key,paint,tint=(1,1,1),drop=0,skirt=True,**k):
    # one triangle of folded sheet: a-d lies on a seam (pulled back from it, turned in), E is the raised point. drop: set in behind its frame
    a,d,E=V(a),V(d),V(E); n=(d-a).cross(E-a).normalized()
    if n.dot(out)<0: a,d=d,a; n=-n
    x=(d-a).normalized(); y=n.cross(x); f=lambda v:((v-a).dot(x),(v-a).dot(y)); ax,hh=f(E); L=(d-a).length
    dn=V((0,0,-1)); g=(dn.dot(x),dn.dot(y)); l=math.hypot(*g); g=(g[0]/l,g[1]/l) if l>.15 else (0,-1); pr=lambda p:p[0]*g[0]+p[1]*g[1]; top=min(pr((0,0)),pr((L,0)),pr((ax,hh)))
    i=W_.tri(key,L,ax,hh,DD,paint,down=g,topT=top,lowT=-top,**k); o=P0-n*drop; b.tint=tint
    a2,d2=a+y*G+x*G,d+y*G-x*G; v=[a2,d2,E]; b.add(m,[o+p for p in v],[(0,1,2)],[enc(i,*f(p)) for p in v],False)
    if skirt: # the edge of the sheet: a small round and a lip turned in
        q=[a2,d2,d2-y*.003-n*.003,a2-y*.003-n*.003]; b.add(m,[o+p for p in q],[(0,3,2,1)],[enc(i,*f(a2)),enc(i,*f(d2)),enc(i,L-G,-.001),enc(i,G,-.001)],False)
        q=[q[3],q[2],q[2]-n*.02,q[3]-n*.02]; b.add(m,[o+p for p in q],[(0,3,2,1)],[enc(i,G,-.001),enc(i,L-G,-.001),enc(i,L-G,-.011),enc(i,G,-.011)],False)
    b.tint=(1,1,1)
_br={}
def rail(w_,m,p,q,wd,t,n,kind='steel',tint=(1,1,1),bev=.003,caps=True,var=3,back=True):
    # a straight bar: wd wide, t deep, face towards n. Eight faces round it, unrolled on one patch
    p,q=V(p),V(q); d=(q-p).normalized(); n=V(n); n=(n-d*n.dot(d)).normalized(); s=n.cross(d); L=(q-p).length; W,T_=wd/2,t/2; B_=min(bev,T_*.8)
    sec=[(-W,-T_+B_),(-W,T_-B_),(-W+B_,T_),(W-B_,T_),(W,T_-B_),(W,-T_+B_),(W-B_,-T_),(-W+B_,-T_)]; un=[0]
    for i in range(8): a,c=sec[i],sec[(i+1)%8]; un.append(un[-1]+math.hypot(a[0]-c[0],a[1]-c[1]))
    tot=un[-1]; a_=[un[i] for i in range(8)]; w=.16 if tot>.11 else .11
    lim=.98 if kind in('pale','rust','belt') else 1.25; hw={'belt':.276,'black':.21,'steel':.126,'pale':.126,'rust':.11,'olive':.18}[kind]; ky=('bar',kind,random.randrange({'belt':3,'steel':3}.get(kind,2)))
    if ky not in _br: _br[ky]=W_.patch(ky,lim,hw,{'belt':420,'black':380}.get(kind,DB),W_.bartex,0,0,kind=kind)
    un=[x*min(1,hw/tot) for x in un]; tot=un[-1]; o_=.05-(un[2]+un[3])/2 if kind=='olive' else rr(0,hw-tot); un=[x+o_ for x in un]
    i=_br[ky]; k=min(1,lim/L); u0=rr(0,max(0,lim-L*k)); w_.tint=tint
    for j in range(8):
        if not back and j in(6,): continue
        a,c=sec[j],sec[(j+1)%8]; v=[p+s*a[0]+n*a[1],q+s*a[0]+n*a[1],q+s*c[0]+n*c[1],p+s*c[0]+n*c[1]]; fo=s*(a[0]+c[0])+n*(a[1]+c[1]); f=(0,1,2,3) if (v[1]-v[0]).cross(v[3]-v[0]).dot(fo)>0 else (3,2,1,0)
        w_.tint=tuple(z*(1.35 if j in(1,3) else 1.) for z in tint)   # the round of each edge is rubbed bright
        w_.add(m,v,[f],[enc(i,u0,un[j]),enc(i,u0+L*k,un[j]),enc(i,u0+L*k,un[j+1]),enc(i,u0,un[j+1])],False)
    if caps:
        for e,sg in((p,-1),(q,1)):
            v=[e+s*a+n*c for a,c in sec]; f=tuple(range(8)); f=f if (v[1]-v[0]).cross(v[3]-v[0]).dot(d*sg)>0 else f[::-1]; w_.add(m,v,[f],[enc(i,min(lim-.03,max(.03,u0))+c*.4,min(hw,max(0,hw/2+a*.4))) for a,c in sec],False)
    w_.tint=(1,1,1)
def onpatch(w_,m,i,fn,sx=.3,sy=.3): # run a lib.py shape and lay its own coordinates on patch i, a sx by sy piece of plain metal
    o=len(w_.p[m][2]) if m in w_.p else 0; fn(); uv=w_.p[m][2]; A=np.array(uv[o:],float)
    for k,s in((0,sx),(1,sy)): lo,hi=A[:,k].min(),A[:,k].max(); A[:,k]=(A[:,k]-lo)/max(hi-lo,1e-6)*min(s,max(hi-lo,.01))+.01
    for j,(x,y) in enumerate(A): uv[o+j]=enc(i,x,y)
def metal(nm,rgb,rough=.42,met=.75,ru=.4): return W_.patch(('pl',nm),.24,.24,420,W_.plate,0,0,rgb=rgb,rough=rough,met=met,ru=ru)
ZINC=metal('zinc',(186,180,164),.36,.8,.25); IRON=metal('iron',(96,80,66),.5,.7,.6); PZ=metal('palezinc',(214,206,184),.50,.55,.10); DARK=metal('dark',(52,46,40),.45,.6,.35); WHITE=metal('white',(206,200,182),.4,.25,.08)
def bolt(w_,m,p,n,r=.013,L=.010,wash=True): # washer, hex head
    p,n=V(p),V(n).normalized(); w_.tint=(1,1,1); u=n.orthogonal().normalized(); v=n.cross(u); a0=rr(0,1); C_=lambda R,z,k,c:p+n*z+(u*math.cos(a0+k*2*pi/c)+v*math.sin(a0+k*2*pi/c))*R
    if wash:
        q=[C_(r*1.55,.003,k,8) for k in range(8)]; w_.add(m,q,[tuple(range(8))],[enc(ZINC,.05+.02*math.cos(k*pi/4),.05+.02*math.sin(k*pi/4)) for k in range(8)],False)
        for k in range(8): e=C_(r*1.55,0,k,8),C_(r*1.55,0,k+1,8); w_.add(m,[e[0],e[1],q[(k+1)%8],q[k]],[(0,1,2,3)],[enc(ZINC,.1,.1),enc(ZINC,.11,.1),enc(ZINC,.11,.103),enc(ZINC,.1,.103)],False)
    z0=.003 if wash else 0; q=[C_(r,z0+L,k,6) for k in range(6)]; w_.add(m,q,[tuple(range(6))],[enc(ZINC,.15+.013*math.cos(k*pi/3),.15+.013*math.sin(k*pi/3)) for k in range(6)],False)
    for k in range(6): e=C_(r,z0,k,6),C_(r,z0,k+1,6); w_.add(m,[e[0],e[1],q[(k+1)%6],q[k]],[(0,1,2,3)],[enc(ZINC,.2,.1),enc(ZINC,.213,.1),enc(ZINC,.213,.11),enc(ZINC,.2,.11)],False)

CR,PA=(1,1,1),(1.0,.97,.90)
seams=[]
def strip(a,c,w,kind,tint=(1,1,1),out=.006,t=.010,n=None,cut=(0,0),var=3): # flat bar along an edge of the dome
    a,c=V(a),V(c); d=(c-a).normalized(); n=((a+c)/2).normalized() if n is None else n; rail(b,'wpdskin',P0+a+d*cut[0]+n*out,P0+c-d*cut[1]+n*out,w,t,n,kind,tint,.0025,caps=True,var=var,back=False)
def panel(k,win): # an upright square panel: bottom, left, top, right triangles round a raised centre
    c=[Rz((q2,s*h,z*h),k) for s,z in((-1,-1),(1,-1),(1,1),(-1,1))]; E=Rz((RS,0,0),k); n=Rz((1,0,0),k); near=k in(0,1,7)
    for i,nm in enumerate('blTr'):
        a,d=c[i],c[(i+1)%4]; g=nm in win
        if g: facet('wpdwin',a,d,E,n,('w',k,nm) if near else ('wb',k%2),W_.gold,drop=.008,k=rr(.94,1.06),bulge=(.32,.14) if (k,nm)==(0,'T') else None,smoke={'0T':1.5,'0l':1.0,'0r':.35,'7l':1.0}.get(f'{k}{nm}',.8))
        else: facet('wpdskin',a,d,E,n,('s',k,nm) if near else ('sb',nm,k%2),W_.skin,k=rr(.86,1.10),dr=rr(-.07,.07),scr=1)
    for i in range(4): # frames lie on the folds next to a window
        pale=(('blTr'[i] in win) or ('blTr'[i-1] in win))
        if pale: strip(c[i],E,.046,'pale' if near else 'steel',(1,1,1) if (k,i)!=(0,1) else (.80,.66,.54),.004+.0012*i,.012,cut=(.030,0 if i%2 else .018))
    for i,nm in enumerate('blTr'): # and along the seams beside one
        if nm in win:
            a,d=c[i],c[(i+1)%4]; m_=(a+d)/2; iv=(E-m_); iv=(iv-(d-a).normalized()*iv.dot((d-a).normalized())).normalized(); nn=iv.cross((d-a).normalized()); nn=nn if nn.dot(n)>0 else -nn
            o=iv*.014; rail(b,'wpdskin',P0+a+o+nn*.002,P0+d+o+nn*.002,.020,.012,nn,'rust' if nm in 'Tbr' else 'pale',(1,1,1),.0025,back=False)
    seams.extend([(c[1],c[2]),(c[2],c[3]),(c[0],c[1]),(c[3],c[0])])
panel(0,'blTr'); panel(1,'br'); panel(7,'bl')
for k in(2,3,4,5,6): panel(k,'b')
top=[]
for k in(0,2,4,6): # sloping squares above and the triangles between them
    c=[Rz(v,k) for v in((q2,-h,h),(q2,h,h),(h,h,q2),(h,-h,q2))]; n=Rz((.7,0,.7),k); E=n.normalized()*RS
    for i in range(4): facet('wpdskin',c[i],c[(i+1)%4],E,n,('t',i,k if k==0 else 1),W_.skin,k=rr(.84,1.12),dr=rr(-.08,.08))
    d=Rz((h,q2,h),k); nt=Rz((.6,.6,.6),k); facet('wpdskin',c[1],d,c[2],nt,('e',k in(0,6) and k),W_.skin,k=rr(.84,1.12),dr=rr(-.08,.08)); seams.extend([(c[1],c[2]),(c[2],d),(c[2],c[3])]); top.append(c[2])
E=V((0,0,q2+.05))
for i in range(4): facet('wpdskin',top[i],top[(i+1)%4],E,V((0,0,1)),('cap',i%2),W_.skin,k=rr(.9,1.1))
done=set()
for a,c in seams: # what shows in the open seam: the rusty flange behind it
    key=tuple(sorted((tuple(round(x,3) for x in a),tuple(round(x,3) for x in c))))
    if key in done: continue
    done.add(key); strip(a,c,.040,'rust',(.80,.66,.54),-.0115,.006)
# belt: a pale folded channel all round, mitred at the corners, with a thin flange on top
for k in range(8):
    n=Rz((1,0,0),k); a,c=Rz((q2+.005,-h-.012,-h-.035),k),Rz((q2+.005,h+.012,-h-.035),k); d=(c-a).normalized(); rail(b,'wpdskin',P0+a+d*.001,P0+c-d*.001,.078,.055,n,'belt',(1,1,.97) if k%2 else (.95,.94,.90),.005,var=4)
    a,c=Rz((q2+.012,-h-.012,-h+.007),k),Rz((q2+.012,h+.012,-h+.007),k); rail(b,'wpdskin',P0+a,P0+c,.005,.052,n,'belt',(.86,.80,.70),.001,var=1)
f=[P0+Rz((q2,-h,-h-.05),k) for k in range(8)]; b.tint=(.3,.26,.2); b.add('wpdskin',f,[tuple(range(8))[::-1]],[enc(DARK,.12+.06*math.cos(k*pi/4),.12+.06*math.sin(k*pi/4)) for k in range(8)],False)
# lamp on its rust-red triangle at the foot of the front panel
A,B_,C_=V((q2,-h,-h)),V((q2,h,-h)),V((RS,0,0)); nf=(B_-A).cross(C_-A).normalized(); mid=(A+B_)/2; up=(C_-mid).normalized(); Y_=V((0,1,0))
RP=W_.patch('rustplate',.44,.32,DD,W_.rustplate,-.22,-.01); tv=[(-.195,0),(.195,0),(0,.285)]; pt=lambda y,z,o:P0+mid+Y_*y+up*z+nf*o
b.tint=(1,1,1); b.add('wpdskin',[pt(y,z,.006) for y,z in tv],[(0,1,2)],[enc(RP,y,z) for y,z in tv],False)
for j in range(3): (y,z),(y1,z1)=tv[j],tv[(j+1)%3]; b.add('wpdskin',[pt(y,z,-.006),pt(y1,z1,-.006),pt(y1,z1,.006),pt(y,z,.006)],[(0,1,2,3)],[enc(RP,y*.9,.01),enc(RP,y1*.9,.01),enc(RP,y1*.9,.02),enc(RP,y*.9,.02)],False)
Rm=Matrix((nf,Y_,nf.cross(Y_))).transposed(); lp=P0+mid+up*.098
onpatch(b,'wpdskin',metal('lampbox',(188,180,158),.42,.5,.25),lambda:b.box('wpdskin',lp+nf*.020,(.055,.172,.172),Rm,.007),.2,.2)
for y,z in((-.073,-.073),(.073,-.073),(.073,.073),(-.073,.073)): bolt(b,'wpdskin',lp+nf*.0475+Y_*y+nf.cross(Y_)*z,nf,.006,.004,False)
onpatch(b,'wpdskin',WHITE,lambda:b.lathe('wpdskin',lp+nf*.046,nf,[(0,.070),(.020,.069),(.034,.064),(.038,.057),(.034,.050),(.012,.047)],32),.2,.2)
b.tint=(1,1,1); b.lathe('wpdlens',lp+nf*.054,nf,[(0,.049),(.012,.043),(.021,.028),(.025,0)],28)
empty('head_L',lp+nf*.14)
# ---------- bowl, one panel wide: front slope, bottom, back slope, each raised to a point; flat cheeks
for s in(1,-1):
    c=[V((s*q2,-h,-h-.06)),V((s*q2,h,-h-.06)),V((s*h,h,-q2-.03)),V((s*h,-h,-q2-.03))]; n=V((s*.7,0,-.7)); E=n*RS*.985-Z_*.04
    for i in range(4):
        ex=dict(drips=1,bright=1) if s>0 and i==0 else dict(moss=1) if s>0 and i==3 else dict(drips=.5)
        facet('wpdskin',c[i],c[(i+1)%4],E,n,('bw',i) if s>0 else ('bwb',i%2),W_.bowlface,k=.84 if i==1 else .95,dr=-.06 if i==1 else .04,**ex)
        if s>0 and i<2: strip(c[i],E,.072,'olive',(1,1,1),.003+.0012*i,.010,cut=(.03,.0))
        elif s>0: strip(c[i],E,.050,'olive',(.95,.95,.95),.002+.0012*i,.008,cut=(.03,.0))
    strip(c[0],c[1],.030,'rust',(.8,.7,.6),-.0115,.006); strip(c[2],c[3],.034,'rust',(.62,.55,.5),-.0115,.006)
c=[V((h,-h,-q2-.03)),V((h,h,-q2-.03)),V((-h,h,-q2-.03)),V((-h,-h,-q2-.03))]
for i in range(4): facet('wpdskin',c[i],c[(i+1)%4],V((0,0,-RS-.02)),V((0,0,-1)),('bot',i%2),W_.skin,k=.9)
CK=W_.patch('cheek',2.24,.68,300,W_.bowlface,-1.12,-1.15,poly=[(-h,-q2-.03),(h,-q2-.03),(q2,-h-.06),(-q2,-h-.06)],k=.95,down=(0,-1),topT=h+.06,lowT=-(h+.06),drips=.7)
for s in(1,-1):
    v=[(q2,-h-.06),(h,-q2-.03),(-h,-q2-.03),(-q2,-h-.06)]; b.tint=(1,1,1); b.add('wpdskin',[P0+V((x,s*h,z)) for x,z in v],[(0,1,2,3) if s>0 else(3,2,1,0)],[enc(CK,x,z) for x,z in v],False)
    for (x,z),(x1,z1) in zip(v[:3],v[1:]): d=V((x1-x,0,z1-z)).normalized(); rail(b,'wpdskin',P0+V((x,s*(h+.002),z)),P0+V((x1,s*(h+.002),z1)),.026,.008,V((0,s,0)),'steel',(.9,.8,.66),.002,back=False)
# round lamp in the upper triangle of the front slope: a polished ring round a cell of small lights
E=V((.7,0,-.7))*RS*.985-Z_*.04; A,B_=V((q2,h,-h-.06)),V((q2,-h,-h-.06)); nf=(E-A).cross(B_-A).normalized(); nf=nf if nf.x>0 else -nf; mid=(A+B_)/2; dn=(E-mid).normalized(); lp=P0+mid+dn*.225
RING=metal('ring',(196,186,160),.20,.95,.12); onpatch(b,'wpdskin',RING,lambda:b.lathe('wpdskin',lp,nf,[(0,.130),(.030,.128),(.046,.120),(.052,.110),(.048,.098),(.030,.092),(.012,.090)],40),.2,.1)
LE=W_.patch('led',.2,.2,900,W_.led,-.1,-.1); u=Y_; w=nf.cross(u); n_=28; pts=[(0,0)]+[(.091*math.cos(j*2*pi/n_),.091*math.sin(j*2*pi/n_)) for j in range(n_)]
b.add('wpdskin',[lp+nf*(.024 if j==0 else .016)+u*x+w*y for j,(x,y) in enumerate(pts)],[(0,1+j,1+(j+1)%n_) for j in range(n_)],[enc(LE,x,y) for x,y in pts],True)
for i in range(8): a=i*pi/4+.2; bolt(b,'wpdskin',lp+(u*math.cos(a)+w*math.sin(a))*.148+nf*.001,nf,.006,.004,False)
# ---------- frame: posts down from the belt, bent side rails, cross shafts, the two drive wheels per side and the two motors
def bar(p,q,w=.035,d=.035,up=None,kind='black',tint=(1,1,1)):
    p,q=V(p),V(q); d_=(q-p).normalized(); u=V(up) if up else (V((0,1,0)) if abs(d_.y)<.9 else Z_); rail(b,'wpdskin',p,q,w,d,u,kind,tint,.004,var=2)
BX,BZ=HIP+38*SC,ZA-7.8*SC
for s in(1,-1):
    for y in(.476,.78,1.17,1.485):
        y*=s
        for x in(1,-1):
            bar((x*BX,y,BZ),(x*HIP,y,ZA)); bar((x*HIP,y,ZA),(0,y,ZA+.10)); bar((x*BX,y,BZ),(x*HIP*1.1,y,BZ-.09)); bar((x*HIP*1.1,y,BZ-.09),(0,y,BZ-.15))
        bar((0,y,ZA+.10),(0,y,BZ-.15),.03,.03)
    for x in(1,-1): bar((x*.40,s*.78,ZA-.02),(x*.40,s*.78,ZB-.05),.05,.05); bar((x*.40,s*.50,ZA+.02),(x*.40,s*.50,ZB-.05),.04,.04); bar((x*.40,s*.52,ZB-.12),(x*.40,s*.80,ZA+.28),.025,.025)
for x in(1,-1):
    b.tint=(1,1,1)
    for s in(1,-1): onpatch(b,'wpdskin',IRON,lambda:b.tube('wpdskin',[(x*HIP,s*.45,ZA),(x*HIP,s*1.52,ZA)],.018,10),.22,.2); bolt(b,'wpdskin',(x*HIP,s*1.52,ZA),(0,s,0),.022,.016)
    onpatch(b,'wpdskin',IRON,lambda:b.tube('wpdskin',[(x*BX,-1.52,BZ),(x*BX,1.52,BZ)],.019,10),.22,.2); [bolt(b,'wpdskin',(x*BX,s*1.52,BZ),(0,s,0),.022,.016) for s in(1,-1)]
bar((0,-1.485,BZ-.15),(0,-.476,BZ-.15)); bar((0,1.485,BZ-.15),(0,.476,BZ-.15)); bar((0,-1.485,ZA+.1),(0,-.47,ZA+.1)); bar((0,1.485,ZA+.1),(0,.47,ZA+.1))
for s in(1,-1): # a dishwasher motor each side, chained to both cranks
    a=V((.75,0,-.55)).normalized(); o=V((-.10,s*.68,ZA+.09)); b.tint=(1,1,1); MO=metal('motor',(78,104,104),.55,.15,.30); HO=metal('hose',(176,162,126),.7,.0,.05)
    onpatch(b,'wpdskin',MO,lambda:b.lathe('wpdskin',o,a,[(0,0),(0,.045),(.012,.050),(.055,.050),(.058,.062),(.066,.064),(.074,.060),(.19,.060),(.198,.064),(.206,.062),(.208,.050),(.24,.045),(.24,0)],20),.2,.2)
    onpatch(b,'wpdskin',MO,lambda:b.box('wpdskin',o+a*.27,(.09,.10,.10),None,.012),.1,.1); onpatch(b,'wpdskin',IRON,lambda:b.box('wpdskin',(.02,s*.68,ZA+.01),(.12,.10,.10),None,.01),.12,.1)
    hp=[V((.20,s*(h+.004),-.60))+P0,V((.185,s*(h+.07),-.605))+P0]; q0,q3=hp[1],V((.10,s*.78,ZA+.24)); q1,q2_=q0+V((0,s*.09,-.02)),q3+V((.03,-s*.14,-.05))
    onpatch(b,'wpdskin',HO,lambda:b.tube('wpdskin',[tuple(hp[0])]+[tuple(q0*(1-t)**3+q1*3*t*(1-t)**2+q2_*3*t*t*(1-t)+q3*t**3) for t in [k/8 for k in range(9)]],.0135,7),.22,.08)
    b.tint=(.55,.44,.32)
    for x in(1,-1):
        for z in(1,-1): onpatch(b,'wpdskin',DARK,lambda:b.tube('wpdskin',[(x*HIP,s*.735,ZA+z*.232),(x*.02,s*.735,ZA+.03+z*.03)],.007,5),.2,.02)
    b.tint=(1,1,1)
    for x,z in((BX,BZ),(-BX,BZ),(HIP,ZA),(-HIP,ZA)): # welded gussets and bolt heads where the frame meets
        bolt(b,'wpdskin',(x,s*1.5035,z+.0),(0,s,0),.016,.012)
empty('steer',(1.0,0,2.1)); b.make('body')
# ---------- moving parts
def arc(p,q,sag,n=7): # from p to q bending to the right by sag
    d=q-p; s=V((d.z,0,-d.x)).normalized(); return [p+d*(i/n)+s*sag*4*(i/n)*(1-i/n) for i in range(n)]
def grow(P,k):
    c=sum(P,V((0,0,0)))/len(P); return [p+(p-c).normalized()*k for p in P]
IN,LIP=.007,.0045   # how far a cheek sits back, and the thickness of the sheet round it
def boxpart(w,nm,runs,y,o,ax,var,peel,dust,dust2,down):
    """a hollow welded leg piece. runs: the outline in stretches, each bent sheet one stretch. The long faces run round it, the cheeks sit in behind their weld"""
    pts=[p for r in runs for p in r[:-1]]; n=len(pts); area=sum(pts[i].x*pts[(i+1)%n].z-pts[(i+1)%n].x*pts[i].z for i in range(n)); m='wpdleg'; ctr=sum(pts,V((0,0,0)))/n
    ls=[]; l=0
    for r in runs:
        q=[l]
        for a,c in zip(r,r[1:]): l+=(c-a).length; q.append(l)
        ls.append(q)
    RG=W_.patch(('ring',nm,var),l+.02,PW+.012,DL,W_.ringtex,-.01,-PW/2-.006,corner=[q[0] for q in ls]+[l],peel=peel(l),dust=dust(l)); H=PW/2
    for r,q in zip(runs,ls):
        v=[p+V((0,y+t*H,0)) for p in r for t in(-1,1)]; uv=[enc(RG,a,t*H) for a in q for t in(-1,1)]; fs=[]
        for i in range(len(r)-1):
            f=(2*i,2*i+1,2*i+3,2*i+2); nn=(v[f[1]]-v[f[0]]).cross(v[f[2]]-v[f[0]]); e=r[i+1]-r[i]; outn=V((e.z,0,-e.x))*(1 if area>0 else -1); fs.append(f if nn.dot(outn)>0 else f[::-1])
        w.add(m,v,fs,uv,True)
    # cheeks. local frame: x along the piece, y across, the same for all twelve legs
    yy=V((-ax.z,0,ax.x)); yy=yy if area>0 else -yy; loc=lambda p:((p-o).dot(ax),(p-o).dot(yy)); L2=[loc(p) for p in pts]; x0=min(a for a,_ in L2); y0=min(c for _,c in L2); x1=max(a for a,_ in L2); y1=max(c for _,c in L2)
    CH=W_.patch(('cheek',nm,var%3),x1-x0+.02,y1-y0+.02,DL*.86,W_.sidetex,x0-.01,y0-.01,sd=W_.polydist(L2),k=rr(.92,1.06),down=down,dust2=dust2)
    def inset(d):
        out=[]
        for i in range(n):
            e0=(pts[i]-pts[i-1]).normalized(); e1=(pts[(i+1)%n]-pts[i]).normalized(); g=1 if area>0 else -1; n0=V((-e0.z,0,e0.x))*g; n1=V((-e1.z,0,e1.x))*g; bb=(n0+n1); bb=bb/max(.35,bb.dot(n0)) if bb.length>.1 else n0; out.append(pts[i]+bb*d)
        return out
    I=inset(LIP); J=inset(LIP+.006); flat=[q for qq in ls for q in qq[:-1]]+[l]
    for t in(-1,1):
        yo=V((0,y+t*H,0)); yi=V((0,y+t*(H-IN),0)); N_=V((0,t,0))
        def q4(a,c,d,e,uv): f=(0,1,2,3) if (c-a).cross(e-a).dot(N_)>0 else (3,2,1,0); w.add(m,[a,c,d,e],[f],uv,False)
        for i in range(n):
            j=(i+1)%n; lo,hi=flat[i],flat[i+1]; w.tint=(1.25,1.2,1.12); q4(pts[i]+yo,pts[j]+yo,I[j]+yo,I[i]+yo,[enc(RG,lo,t*H),enc(RG,hi,t*H),enc(RG,hi,t*(H-LIP)),enc(RG,lo,t*(H-LIP))]); w.tint=(.95,.84,.74)
            q4(I[i]+yo,I[j]+yo,J[j]+yi,J[i]+yi,[enc(RG,lo,t*(H-LIP)),enc(RG,hi,t*(H-LIP)),enc(RG,hi,t*(H-.011)),enc(RG,lo,t*(H-.011))])
        w.tint=(1,1,1); v=[p+yi for p in J]; f=tuple(range(n)); nz=sum(((v[i]-v[0]).cross(v[(i+1)%n]-v[0]) for i in range(1,n-1)),V((0,0,0))); w.add(m,v,[f if nz.dot(N_)>0 else f[::-1]],[enc(CH,*loc(p)) for p in J],False)
def pin(w,p,y,hw,r=.016): # a tube through the joint with a bolt head at each end
    onpatch(w,'wpdleg',IRON,lambda:w.tube('wpdleg',[p+V((0,y-hw,0)),p+V((0,y+hw,0))],r,7,cap=False),.2,.1)
    for t in(-1,1): bolt(w,'wpdleg',p+V((0,y+t*hw,0)),(0,t,0),r*1.22,.018)
for i in range(12):
    front=(i//3)%2==0; side=1 if i<6 else -1; g=i%3; ph=2*pi*g/3+(pi/3 if side<0 else 0)+(0 if front else pi/6); y=side*LY[g]; sx=1 if front else -1
    L=leg(ph); W={k:V((sx*(HIP-v[0]*SC),0,ZA+v[1]*SC)) for k,v in L.items()}; k=rr(.88,1.10); kt=(k*rr(.97,1.03),k,k*rr(.97,1.03)); va=(i*5+i//4)%4
    def mk(w,nm): w.make(f'leg{i}_{nm}')
    B,C,E,D,F,H=[W[c] for c in 'BCEDFH']; Bg,Cg,Eg=grow([B,C,E],.030); sg=1 if front else -1
    w=B2(); pl=rr(-.03,.05); boxpart(w,'U',[arc(Bg,Cg,sg*.085)+[Cg],[Cg,Eg],arc(Eg,Bg,sg*.045)+[Bg]],y,B,(C-B).normalized(),va,lambda l:(lambda X:[.60,.535,.64,.565][va]+.0*X),lambda l:(lambda X:.10+0*X),.22,(-.55,-.83))
    for p in(B,C,E): pin(w,p,y,PW/2+.016)
    mk(w,'U')
    Dg,Fg,Hg=grow([D,F,H],.024); H1,H2=Hg+V((sg*.02,0,0)),Hg-V((sg*.03,0,0)); r0=arc(Dg,Fg,sg*.03)+[Fg]; rl=lambda q:sum((c-a).length for a,c in zip(q,q[1:])); lf=rl(r0)+(H1-Fg).length+.025
    w=B2(); boxpart(w,'L',[r0,[Fg,H1],[H1,H2],arc(H2,Dg,sg*.085)+[Dg]],y,D,(F-D).normalized(),va,lambda l:(lambda X:[.66,.58,.70,.61][va]+0*X),lambda l:(lambda X:.10+.95*W_.ss(.34,.06,np.abs(X-lf))+.15*W_.ss(.6,.3,np.abs(X-lf))),.42,(.35,-.93))
    for p in(D,F): pin(w,p,y,PW/2+.016)
    mk(w,'L')
    def bars(nm,p,q,off):
        w=B2(); d=(q-p).normalized(); up=d.cross(V((0,1,0)))
        for s in(1,-1): o=V((0,y+s*off,0)); rail(w,'wpdleg',p+o-d*.018,q+o+d*.018,.024,.034,up,'steel',kt,.0035,var=3)
        mk(w,nm)
    P=W['P']; bars('J',P,C,.030); bars('K',P,D,.056); bars('F',E,F,PW/2-.016); bars('D',B,D,PW/2-.042)
    w=B2(); O=V((sx*HIP,0,ZA)); d=(P-O).normalized(); up=d.cross(V((0,1,0)))
    for s in(1,-1): o=V((0,y+s*.080,0)); rail(w,'wpdleg',O+o-d*.025,P+o+d*.025,.016,.05,up,'black',(1.1,1,.9),.003,var=2)
    onpatch(w,'wpdleg',IRON,lambda:w.tube('wpdleg',[P+V((0,y-.095,0)),P+V((0,y+.095,0))],.016,8),.2,.1)
    for t in(-1,1): bolt(w,'wpdleg',P+V((0,y+t*.094,0)),(0,t,0),.015,.009)
    if g==0: # the big chain wheel sits beside the innermost leg
        o=O+V((0,side*.735,0)); GR=W_.patch('gear',.5,.5,330,W_.gearface,-.25,-.25); m='wpdleg'; cs=[(math.cos(j*pi/18),math.sin(j*pi/18)) for j in range(36)]; w.tint=(1,1,1)
        for t in(-1,1):
            f=tuple(range(36))
            for yo,R,ff in((t*.020,.242,f if t<0 else f[::-1]),(t*.009,.242,f if t>0 else f[::-1])): w.add(m,[o+V((c_*R,yo,s_*R)) for c_,s_ in cs],[ff],[enc(GR,c_*R,s_*R) for c_,s_ in cs],False)
            for j in range(36):
                (c0,s0),(c1,s1)=cs[j],cs[(j+1)%36]; q=[o+V((c0*.242,t*.009,s0*.242)),o+V((c1*.242,t*.009,s1*.242)),o+V((c1*.242,t*.020,s1*.242)),o+V((c0*.242,t*.020,s0*.242))]; w.add(m,q,[(0,1,2,3) if t<0 else(3,2,1,0)],[enc(GR,c0*.236,s0*.236),enc(GR,c1*.236,s1*.236),enc(GR,c1*.230,s1*.230),enc(GR,c0*.230,s0*.230)],False)
        w.tint=(1.5,1.15,.62); onpatch(w,m,IRON,lambda:w.torus(m,o,(0,1,0),.238,.0085,72,5),.2,.05); w.tint=(1,1,1)
        onpatch(w,m,IRON,lambda:w.lathe(m,o,(0,side,0),[(-.045,.03),(.045,.03),(.047,.026),(.047,0)],14),.1,.06)
    w.tint=(1,1,1); mk(w,'Q')
for n,x,yy in(('FL',.95,.975),('FR',.95,-.975),('RL',-.95,.975),('RR',-.95,-.975)): empty('wheel_'+n,(x,yy,.30))
# ---------- pack the picture, give every corner its real place in it, paint
W_.strips(); W_.layout(); W_.report()
for o in sc.objects:
    if o.type!='MESH' or 'lens' in o.name: continue
    l=o.data.uv_layers[0]; n=len(l.data); a=np.empty(n*2); l.data.foreach_get('uv',a); u,v=W_.resolve(a[::2],a[1::2]); a[::2]=u; a[1::2]=v; bad=(a.min()<-.001 or a.max()>1.001) and print('BAD',o.name,a.min(),a.max()); l.data.foreach_set('uv',a)
if os.environ.get('TEX','1')!='0': W_.paint_all()
finish_('walkingpod')
