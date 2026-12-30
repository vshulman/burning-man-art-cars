from artlib import *
random.seed(11);b=A();EX=[];FT=.3048
# twenty lotuses, eight to eighteen feet, scattered so that people can lie between them
PO=[(0,0)];r2=random.Random(5)
while len(PO)<20:
    a,q=r2.uniform(0,2*pi),8.2*math.sqrt(r2.random());p=(math.cos(a)*q,math.sin(a)*q*.8)
    if min(math.dist(p,o) for o in PO)>2.35:PO.append(p)
HT=[18,17,15,14.5,13.5,13,12.5,12,12,11.5,11,11,10.5,10,10,9.5,9,9,8.5,8]
DAY=[(.50,.46,.42),(.46,.44,.44),(.54,.48,.40)]
info=[]
for k,((x,y),h) in enumerate(zip(PO,HT)):
    h*=FT;id_=k/255;s=.62+.36*(h/5.5);lean=rr(.15,.55)*h/4;a=rr(0,2*pi);wob=rr(-.12,.12);top=V((x+math.cos(a)*lean,y+math.sin(a)*lean,h-.55*s));mid=V((x+math.cos(a+2.6)*lean*.35,y+math.sin(a+2.6)*lean*.35,h*.42))
    st=[V(p) for p in cat([(x,y,.25),(x+wob*.3,y,.8),tuple(mid),tuple(top.lerp(mid,.35)+V((wob,wob,.05))),tuple(top)],5)]
    b.tint=(.26,.20,.14);b.tube('bark',st,[.055-.02*i/len(st) for i in range(len(st))],8,cap=False)
    if not FAR:
        # rope wound round the stem, and the knot where it meets the foot
        Q=[]
        L=len(st)-1;n=int(h*9)
        for i in range(n+1):
            u=i/n*L;j=min(int(u),L-1);p=st[j].lerp(st[j+1],u-j);w=u/L*h*13;r_=.062-.02*u/L;Q.append(p+V((math.cos(w),math.sin(w),0))*r_)
        b.tint=(.40,.33,.24);b.tube('bark',Q,.012,3,cap=False)
        b.tint=(.42,.36,.28);b.lathe('plain',st[3]+V((0,0,.05)),(0,0,1),[(-.16,.05),(-.08,.11),(.02,.09),(.10,.12),(.18,.05)],10)
    # hamsa sensor plate on the taller ones stands on its own little post
    # round cushion: a fat sandbag ring with patterned cloth in it
    R=.72+.16*s;b.tint=(.50,.44,.36);n=22;ring=[]
    for i in range(n):t=2*pi*i/n;ring.append(V((x+math.cos(t)*R*(1+.04*math.sin(3*t+k)),y+math.sin(t)*R*(1+.04*math.cos(2*t+k)),.13+.015*math.sin(9*t))))
    b.tube('plain',ring,[.135*(1+.10*math.sin(i*2.4)) for i in range(n)],8,closed=True,cap=False)
    b.tint=random.choice([(.45,.30,.08),(.40,.26,.12),(.36,.30,.14)]);b.lathe('plain',(x,y,0),(0,0,1),[(.17,R),(.24,R*.6),(.27,R*.25),(.28,0)],20)
    # petals: an upright cup, a middle ring and a drooping ring; each a pointed, hollowed leaf
    d=(st[-1]-st[-3]).normalized();U=d.cross(V((0,0,1)));U=(U if U.length>.05 else V((1,0,0))).normalized();Vv=d.cross(U).normalized();b.tint=(.24,.19,.13);b.lathe('bark',top,d,[(-.12,.04),(-.02,.11*s),(.05,.09*s),(.08,0)],10)
    RINGS=[(4,.98,.30,.36,rr(0,1)),(5,1.05,.62,.42,rr(0,1)),(5,.98,1.22,.36,rr(0,1))]
    for q,(np_,L,op,wd,ph0) in enumerate(RINGS):
        for i in range(np_):
            t=2*pi*(i+ph0)/np_+rr(-.08,.08);e=U*math.cos(t)+Vv*math.sin(t);sd=d.cross(e);L_=L*s*rr(.92,1.08);op_=op+rr(-.10,.10);wd_=wd*s*rr(.9,1.1);NU,NV=(3,5) if not FAR else(1,2);ve=[];uv=[]
            for iv in range(NV+1):
                w=iv/NV;ang=op_*(.45+.75*w)*(1 if q<2 else .5+.7*w);
                # walk along the petal's bend
                c0=V((0,0,0))
                for j in range(8):
                    z=w*(j+.5)/8;an=op_*(1.55-.95*z) if q<2 else op_*(.95+.25*z);c0+=(e*math.sin(an)+d*math.cos(an))*(L_*w/8)
                an=op_*(1.55-.95*w) if q<2 else op_*(.95+.25*w);nn=(e*math.cos(an)-d*math.sin(an));hw=wd_*math.sin(pi*min(1,w*.93+.07)**.80)**.75*(1 if w<1 else 0)
                for iu in range(NU+1):
                    g=iu/NU*2-1;ve.append(top+d*.04+e*.05*s+c0+sd*g*hw-nn*abs(g)**1.6*hw*.38+nn*(.03*math.sin(g*7+i)*w*s));uv.append((iu/NU,w))
            F=[]
            for iv in range(NV):
                for iu in range(NU):a0=iv*(NU+1)+iu;F.append((a0,a0+1,a0+NU+2,a0+NU+1))
            b.tint=random.choice(DAY);b.add('glow',ve,F,uv);EX+=[(id_,0,rr(0,1))]*len(ve)
    info.append([round(top.x,2),round(h,2),round(-top.y,2),round(x,2),round(-y,2)])
# the sensor post with an open hand
if not FAR:
    for x,y in((2.0,-1.3),(-2.4,1.2),(-3.2,-3.4),(4.6,1.6)):
        b.rod('stl',(x,y,0),(x,y,.95),.03,8,tint=(.3,.22,.12));b.tint=(.55,.36,.14)
        b.bx('tth',(x,y-.01,1.05),(.17,.03,.2),tint=(.55,.36,.14))
        for i,l in enumerate((.11,.16,.18,.16,.11)):b.bx('tth',(x+(i-2)*.042,y-.01,1.15+l/2),(.034,.03,l),tint=(.55,.36,.14))
import json;json.dump(info,open('out/bloom.json','w'))
np.save(f'out/pulse-and-bloom{FAR}_ex.npy',np.array(EX));done(b,'pulse-and-bloom')
