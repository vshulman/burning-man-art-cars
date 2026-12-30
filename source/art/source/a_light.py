from artlib import *
random.seed(12);b=A();GY=[(.62,.53,.42),(.70,.60,.48),(.55,.47,.37)];WH=(.46,.42,.35);SW=[]
def tower(x,y,h,r0,r1,lean,az,rz,sty,door=True):
    """six-sided, narrowing: skirt to the gallery, a waist, the lantern, a hat. lean in degrees towards az"""
    T_=Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(lean),4,V((-math.sin(az),math.cos(az),0)))@Matrix.Rotation(rz,4,'Z');b.X=T_;zg=h*.60;hx=lambda r,z,o=0:[V((math.cos(pi/3*i+o)*r,math.sin(pi/3*i+o)*r,z)) for i in range(6)]
    c=random.choice(GY);A0,A1=hx(r0,-.6),hx(r1,zg);k0=1.35
    for i in range(6):
        j=(i+1)%6;p,q,s,t=A0[i],A0[j],A1[j],A1[i];w0,w1=(q-p).length,(s-t).length;ns=6 if not FAR else 1
        for m in range(ns):
            f,g=m/ns,(m+1)/ns;Q=[p.lerp(t,f),q.lerp(s,f),q.lerp(s,g),p.lerp(t,g)];z0,z1=f*zg*k0*.62,g*zg*k0*.62;wf,wg=(Q[1]-Q[0]).length*.42,(Q[2]-Q[3]).length*.42;b.tint=mul(c,rr(.82,1.18));uv=[(-wf+i*.37,z0),(wf+i*.37,z0),(wg+i*.37,z1),(-wg+i*.37,z1)]
            if sty==1:uv=[(v,u) for u,v in uv]
            if sty==2:uv=[(u*.93+v*.34,v*.93-u*.34) for u,v in uv]
            b.add('sid',Q,[(0,1,2,3)],uv,False)
        b.bar('plk',wid(A0[i],1.01),wid(A1[i],1.012),.20,.12,tint=(.24,.19,.14))
        # loose bits of board standing off the wall
        if not FAR:
            n=(q-p).cross(t-p).normalized()
            for _ in range(int(h*2.2)):
                f,u=rr(.06,.95),rr(.1,.9);o=p.lerp(t,f).lerp(q.lerp(s,f),u);d=(q-p).normalized();e=n.cross(d);a=rr(-.25,.25)+(.34 if sty==2 else 0)+(pi/2 if sty==1 or (sty==3 and random.random()<.5) else 0);dx=d*math.cos(a)+e*math.sin(a);b.bx('plk',o+n*rr(.02,.06),(rr(.35,1.0),rr(.10,.17),.03),Matrix((dx,n.cross(dx),n)).transposed(),tint=mul(c,rr(.7,1.35)))
            for f,zz in((.32,1),(.70,2)):  # small paned windows, warm behind
                if (i+zz)%3==0:
                    o=p.lerp(t,f).lerp(q.lerp(s,f),.5)+n*.05;d=(q-p).normalized();e=n.cross(d);M_=Matrix((d,e,n)).transposed();ww,hh=.55*r1,.95*r1;b.bx('amb',o,(ww,hh,.04),M_,tint=(1,.6,.2))
                    for k in range(4):b.bx('plk',o+n*.03+d*ww*(k/3-.5),(.05,hh+.08,.05),M_,tint=WH)
                    for k in range(5):b.bx('plk',o+n*.03+e*hh*(k/4-.5),(ww+.08,.05,.05),M_,tint=WH)
        if FAR:
            n=(q-p).cross(t-p).normalized()
            for f,zz in((.32,1),(.70,2)):
                if (i+zz)%3==0:
                    o=p.lerp(t,f).lerp(q.lerp(s,f),.5)+n*.08;d=(q-p).normalized();e=n.cross(d);ww,hh=.42*r1,.80*r1;b.tint=(1,.6,.2);b.add('amb',[o-d*ww/2-e*hh/2,o+d*ww/2-e*hh/2,o+d*ww/2+e*hh/2,o-d*ww/2+e*hh/2],[(0,1,2,3)],None,False)
    # gallery: deck on brackets, railing with slanting slats
    rg=r1+1.0+.02*h;D0,D1=hx(rg,zg),hx(rg,zg+.14);b.tint=(.22,.17,.125);b.add('plk',D0+D1,[tuple(range(5,-1,-1)),tuple(range(6,12))]+[(i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6)],None,False)
    for i in range(6):
        p,q=D1[i],D1[(i+1)%6];up=V((0,0,1.05));b.bar('plk',wid(A1[i],.97)+V((0,0,-1.1)),wid(D0[i],.95),.12,.12,tint=(.24,.19,.14));b.bar('plk',p,p+up*1.05,.10,.10,tint=WH);b.bar('plk',p+up,q+up,.11,.07,tint=WH);b.bar('plk',p+up*.12,q+up*.12,.09,.06,tint=WH);m=(p+q)/2;b.bar('plk',m,m+up,.08,.08,tint=WH)
        l=(q-p).length;d=(q-p)/l;nn=int(l/2/.20) if not FAR else 3
        for s,o in((1,p),(-1,q)):
            for k in range(-4 if not FAR else 0,nn):
                x0,x1=k*l/2/nn,(k*l/2/nn)+.80;z0,z1=.12,.98
                if x0<0:z0+=(-x0)*(z1-z0)/.80;x0=0
                if x1>l/2:z1-=(x1-l/2)*(z1-z0)/max(.01,x1-x0);x1=l/2
                if z1-z0<.08:continue
                b.bar('plk',o+d*s*x0+V((0,0,z0*1.05)),o+d*s*x1+V((0,0,z1*1.05)),.05,.035,tint=WH)
    # waist and lantern
    rw,zw=r1*.86,zg+.135*h;W0,W1=hx(rw,zg+.1),hx(rw*.93,zw);rl=rw*.92;zl=zw+.13*h
    for i in range(6):
        j=(i+1)%6;Q=[W0[i],W0[j],W1[j],W1[i]];b.tint=mul(c,rr(.8,1.1));wf=(Q[1]-Q[0]).length*.42;b.add('sid',Q,[(0,1,2,3)],[(-wf,0),(wf,0),(wf,(zw-zg)*.84),(-wf,(zw-zg)*.84)],False);b.bar('plk',wid(W0[i],1.01),wid(W1[i],1.01),.12,.10,tint=(.24,.19,.14))
        if i in(1,4) and not FAR:p=(Q[0]+Q[1])/2;n=p.copy();n.z=0;n.normalize();d=(Q[1]-Q[0]).normalized();b.bx('plain',p+n*.0+V((0,0,.95)),(.62*rw,.05,1.75),frame((0,0,0),d,(0,0,1)).to_3x3(),tint=(.03,.022,.016))
    Lp=hx(rw*1.16,zw);b.tint=(.30,.24,.18);b.add('plk',Lp+[p+V((0,0,.12)) for p in Lp],[tuple(range(5,-1,-1)),tuple(range(6,12))]+[(i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6)],None,False)
    L0,L1=hx(rl,zw+.1),hx(rl,zl);zm=zw+(zl-zw)*.45
    for i in range(6):
        p,q,s,t=L0[i],L0[(i+1)%6],L1[(i+1)%6],L1[i];b.bar('plk',p,t,.13,.13,tint=WH);b.bar('plk',t,s,.12,.14,tint=WH);b.bar('plk',p+V((0,0,.05)),q+V((0,0,.05)),.10,.12,tint=WH);u=V((0,0,zm-zw-.1));b.bar('plk',p+u,q+u,.07,.07,tint=WH)
        if not FAR:m0,m1=(p+q)/2,(s+t)/2;b.bar('plk',m0,m1,.05,.05,tint=WH);b.bar('plk',t.lerp(m1,.0)-V((0,0,.35)),m1,.05,.05,tint=WH);b.bar('plk',s-V((0,0,.35)),m1,.05,.05,tint=WH)
    lc=V((0,0,(zw+zl)/2));b.tint=(1,.62,.25);b.lathe('sgl',lc-V((0,0,.32)),(0,0,1),[(0,.05),(.06,.16*rl+.05),(.5,.16*rl+.05),(.62,.04),(.64,0)],10);SW.append([round(v,2) for v in (T_@lc)])
    H0=hx(rl*1.62,zl-.10);ap=V((0,0,zl+rl*1.0))
    for i in range(6):
        p,q=H0[i],H0[(i+1)%6];kb=5 if not FAR else 1
        for k in range(kb):
            f,g=k/kb,(k+1)/kb;Q=[p.lerp(ap,f)+V((0,0,.03*(k%2))),q.lerp(ap,f)+V((0,0,.03*(k%2))),q.lerp(ap,g),p.lerp(ap,g)];b.tint=mul((.30,.245,.18),rr(.75,1.15));b.add('plk',Q if k<kb-1 else Q[:3],[(0,1,2,3) if k<kb-1 else(0,1,2)],[(a.dot((q-p).normalized())*.8,a.z) for a in(Q if k<kb-1 else Q[:3])],False)
        b.tint=(.12,.09,.065);b.add('plk',[q,p,ap-V((0,0,.12))],[(0,1,2)],None,False)
    # little globes out on rods
    for a in(.4,2.5,4.4)[:3 if h>9 else 0]:
        e=V((math.cos(a),math.sin(a),0));p=e*rl+V((0,0,zl-.25));q=e*(rl+1.7)+V((0,0,zl-.35));b.rod('stl',p,q,.022 if not FAR else .034,4,tint=(.12,.1,.09));b.tint=(1,.50,.14);b.lathe('sgl',q-V((0,0,.10)),(0,0,1),[(0,.0),(.03,.09),(.10,.12),(.17,.09),(.2,0)],8)
    # door with a lantern over it
    if door:
        i=4;p,q,t,s=A0[i],A0[i+1],A1[i],A1[i+1];n=(q-p).cross(t-p).normalized();d=(q-p).normalized();e=n.cross(d);f=(.6)/(zg+.6);o=p.lerp(t,f).lerp(q.lerp(s,f),.5);M_=Matrix((d,e,n)).transposed();b.bx('plain',o+e*1.05+n*.03,(1.0,2.2,.08),M_,tint=(.022,.016,.012))
        for k in(-1,1):b.bx('plk',o+e*1.1+d*k*.56+n*.06,(.14,2.4,.14),M_,tint=(.40,.32,.24))
        b.bx('plk',o+e*2.25+n*.06,(1.35,.16,.16),M_,tint=(.40,.32,.24));b.tint=(1,.5,.15);b.lathe('sgl',o+e*2.65+n*.25,(0,0,1),[(-.12,.0),(-.1,.08),(.1,.1),(.14,0)],8);SW.append([round(v,2) for v in (T_@(o+e*2.65+n*.5))])
    b.X=None;return lambda ang,z,r=rg:T_@V((math.cos(ang)*r,math.sin(ang)*r,z)),zg
random.seed(12)
t1,g1=tower(1.0,2.0,19,2.9,1.55,3,0.2,.15,2);t2,g2=tower(-6.4,1.6,14.6,2.25,1.15,6,pi+.2,.5,3);t3,g3=tower(7.6,1.2,13.2,2.2,1.05,9,.1,.35,1);t4,g4=tower(-2.6,-5.2,10.8,1.85,.98,4,1.9,.1,0);t5,g5=tower(13.6,-5.6,6.6,1.3,.82,7,.6,.25,0)
def bridge(p,q,sag):
    n=16 if not FAR else 5;d=(q-p);s=d.cross(V((0,0,1))).normalized()*.45;f=lambda t:p.lerp(q,t)-V((0,0,sag*4*t*(1-t)));R=lambda t,k:f(t)+s*k+V((0,0,1.0+.25*(2*t-1)**2))
    for k in(-1,1):b.tint=(.40,.34,.25);b.tube('bark',[R(i/n,k) for i in range(n+1)],.025 if not FAR else .035,4,cap=False);b.tube('bark',[f(i/n)+s*k for i in range(n+1)],.025 if not FAR else .035,4,cap=False)
    for i in range(n*2 if not FAR else n):
        t=(i+.5)/(n*2 if not FAR else n);b.bx('plk',f(t),(.9 if not FAR else 1.2,.22 if not FAR else (q-p).length/n,.04),frame((0,0,0),s,(0,0,1)).to_3x3(),tint=(.36,.28,.20))
    if not FAR:
        for i in range(n*2):
            for k in(-1,1):b.rod('bark',f(i/n/2)+s*k,R((i+1)/n/2,k),.009,3,tint=(.40,.34,.25));b.rod('bark',f((i+1)/n/2)+s*k,R(i/n/2,k),.009,3)
bridge(t2(-.1-.5,g2+.15),t1(pi-.15,g2-.6,2.35),.55);bridge(t1(-.35,g3-.9,2.3),t3(pi-.35,g3+.15),.75)
for f,g,z,s in((t1,t2,g1+1,1.6),(t1,t3,g1+1,2.4)):p,q=f(pi if f is t1 and g is t2 else 0,z),g(0 if g is t2 else pi,g2+1.1 if g is t2 else g3+1.1);b.tint=(.36,.30,.22);b.tube('bark',[p.lerp(q,t)-V((0,0,s*4*t*(1-t))) for t in np.linspace(0,1,12)],.022 if not FAR else .032,4,cap=False)
# floodlights at the foot
for x,y in((-3.6,4.2),(3.6,-1.4),(9.4,-1.6),(-8.6,-.6),(-1.6,-1.2)):b.bx('stl',(x,y,.18),(.4,.3,.36),tint=(.1,.1,.1));b.bx('sgl',(x,y,.38),(.3,.2,.04),tint=(1,.7,.35));SW.append([x,y,.5])
import json
if not FAR:json.dump(SW,open('out/light.json','w'));print('length lamps',SW)
done(b,'black-rock-lighthouse')
