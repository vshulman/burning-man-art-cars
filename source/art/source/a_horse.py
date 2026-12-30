from artlib import *
# corners read off the side view (1100 px wide picture, 58 px to a metre, ground at 1185), widths off the front and back views
b=A();K=59.5;W=lambda x,y,w:V((w,-(x-500)/K,(1185-y)/K));SK=[.23,.225,.215]  # x is across, the head looks towards -y
C={}
def c(n,x,y,w):C[n]=W(x,y,w)
# top line (on the middle plane) and the sides
c('rumpT',185,350,.45);c('back1',325,330,.55);c('back2',520,383,.7);c('wither',662,338,.55);c('crest1',745,190,.28);c('crest2',795,104,.22);c('poll',845,150,.45)
c('hip',80,440,1.0);c('hip2',232,380,1.75);c('fl1',360,440,2.05);c('mid1',520,390,1.55);c('sh1',580,467,2.1);c('sh2',765,468,1.95);c('nk1',705,390,1.35);c('nk2',848,292,.95)
c('st',165,585,2.35);c('b0',290,602,2.05);c('b1',430,600,2.0);c('b2',595,598,2.15);c('el',693,598,2.3);c('ch1',780,478,1.7);c('ch2',820,605,1.55);c('ch3',878,612,.7);c('ch4',862,515,.9);c('ch5',884,390,.55)
c('bel1',360,655,.75);c('bel2',485,700,.85);c('bel3',640,700,.8);c('bt',80,590,1.3)
P=[]
def f(*n):
    for i in range(1,len(n)-1):P.append((n[0],n[i],n[i+1]))
# rump and barrel
f('rumpT','back1','hip2');f('rumpT','hip2','hip');f('back1','fl1','hip2');f('back1','back2','mid1');f('back1','mid1','fl1');f('hip','hip2','st');f('hip','st','bt');f('hip2','fl1','st');f('fl1','b0','st')
f('mid1','sh1','fl1');f('fl1','b1','b0');f('fl1','sh1','b1');f('sh1','b2','b1');f('back2','wither','mid1');f('wither','nk1','mid1');f('mid1','nk1','sh1');f('sh1','nk1','sh2');f('sh1','sh2','el');f('sh1','el','b2')
# neck
f('wither','crest1','nk1');f('crest1','crest2','nk1');f('crest2','poll','nk1');f('poll','nk2','nk1');f('nk1','nk2','sh2');f('nk2','ch1','sh2');f('nk2','ch5','ch1');f('ch5','ch4','ch1');f('ch1','ch4','ch2');f('ch4','ch3','ch2');f('sh2','ch1','el');f('ch1','ch2','el')
# belly
f('b0','b1','bel1');f('b1','bel2','bel1');f('b1','b2','bel2');f('b2','bel3','bel2')
# head
c('ear',846,56,.62);c('eb',905,160,.88);c('fh',960,132,.52);c('no',985,372,.42);c('nb',900,360,.62);c('jaw',930,392,.40);c('ears',862,150,.30);c('fh2',1003,140,.30);c('no2',1018,380,.30)
f('poll','ear','eb');f('ear','fh','eb');f('poll','eb','nk2');f('eb','nb','nk2');f('eb','fh','no');f('eb','no','nb');f('nk2','nb','jaw');f('nb','no','jaw');f('fh','fh2','no2');f('fh','no2','no');f('ear','ears','fh2');f('ear','fh2','fh');f('poll','ears','ear')
MID=[('back1','back2'),('back2','wither'),('wither','crest1'),('crest1','crest2'),('crest2','poll'),('rumpT','back1'),('hip','rumpT'),('poll','ears'),('ears','fh2'),('fh2','no2'),('no2','no'),('no','jaw'),('jaw','nk2'),('nk2','ch5'),('ch5','ch4'),('ch4','ch3'),('bel1','bel2'),('bel2','bel3'),('bt','hip')]
SEG=set()
def panel(p,ctr,e=True):
    n=(p[1]-p[0]).cross(p[2]-p[0])
    if n.length<1e-5:return
    m=sum(p,V())/len(p)
    if n.dot(m-ctr)<0:p=p[::-1];n=-n
    n.normalize();t=random.choice((.75,.9,1,1.1,1.3));b.tint=tuple(x*t for x in(.30,.29,.27));o=random.random()*3;u=(p[1]-p[0]).normalized();v=n.cross(u)
    q=p
    b.add('pan',q,[tuple(range(len(q)))],[((x-p[0]).dot(u)*.16+o,(x-p[0]).dot(v)*.16+o) for x in q],False);b.tint=mul(b.tint,.5);b.add('pan',[x-n*.02 for x in q],[tuple(range(len(q)))[::-1]],None,False)
    for i in range(len(p)):SEG.add(tuple(sorted((tuple(round(a,3) for a in p[i]),tuple(round(a,3) for a in p[(i+1)%len(p)])))))
mi=lambda v:V((-v.x,v.y,v.z))
for t in P:
    q=[C[k] for k in t];m=sum(q,V())/3;ce=V((0,m.y,W(0,470,0).z if m.y>-3.6 else m.z))
    if m.y<-3.6:ce=V((0,m.y+.4*(m.y<-6),m.z))
    panel(q,ce);panel([mi(a) for a in q],ce)
for a,c_ in MID:q=[C[a],C[c_],mi(C[c_]),mi(C[a])];m=sum(q,V())/4;panel(q,V((0,W(500,0,0).y if -4<m.y<4.5 else m.y+(.5 if m.y<-6 else .2),W(0,500,0).z if m.y>-3.6 else W(0,300,0).z)))
q=[C['ch3'],C['ch2'],mi(C['ch2']),mi(C['ch3'])];panel(q,V((0,0,12)));q=[C['ch2'],C['bel3'],mi(C['bel3']),mi(C['ch2'])];panel(q,V((0,0,12)));q=[C['bt'],C['bel1'],mi(C['bel1']),mi(C['bt'])];panel(q,V((0,W(200,0,0).y,12)))
for a in(('el','bel3','ch2'),('b2','bel3','el'),('st','b0','bel1'),('st','bel1','bt')):
    q=[C[k] for k in a];panel(q,V((0,q[0].y,11)));panel([mi(x) for x in q],V((0,q[0].y,11)))
# legs: six-sided, knee in the middle, standing on the deck
DK=1050
def leg(top,knee,foot):
    R=[top,knee,foot]
    for s in(1,-1):
        for i in(0,1):
            a,c2=[W(*p) for p in R[i]],[W(*p) for p in R[i+1]];ce=sum(a+c2,V())/(2*len(a))
            for j in range(len(a)):
                k=(j+1)%len(a);q=[a[j],a[k],c2[k],c2[j]];
                if (i+j)%2:T_=[(q[0],q[1],q[2]),(q[0],q[2],q[3])]
                else:T_=[(q[0],q[1],q[3]),(q[1],q[2],q[3])]
                for t in T_:t=list(t);panel([mi(x) for x in t] if s<0 else t,mi(ce) if s<0 else ce)
leg([(92,592,2.1),(170,588,2.38),(300,602,1.85),(300,625,.95),(110,592,.95)],[(75,762,2.05),(178,812,2.3),(262,790,1.85),(262,790,.95),(90,770,.95)],[(48,DK,2.0),(175,DK,2.25),(245,DK,1.85),(245,DK,.95),(60,DK,.95)])
leg([(595,600,2.15),(690,600,2.32),(818,612,1.65),(865,630,.85),(610,640,.85)],[(592,808,2.05),(682,820,2.25),(765,815,1.75),(800,815,.95),(605,812,.95)],[(590,DK-20,2.0),(680,DK,2.2),(740,DK,1.85),(775,DK,.95),(600,DK,.95)])
# tail
T0=[W(78,445,.35),W(80,560,.42),W(66,735,.12),W(38,738,.12)];q=[T0[0],T0[1],T0[2],T0[3]];panel(q,V((-9,0,9)));panel([mi(x) for x in q],V((9,0,9)));panel([T0[0],T0[3],mi(T0[3]),mi(T0[0])],V((0,0,9)));panel([T0[1],T0[2],mi(T0[2]),mi(T0[1])],V((0,20,9)))
# the light strips along every seam, pale by day and red at night
for a,c2 in SEG:
    a,c2=V(a),V(c2)
    if (a-c2).length<.15:continue
    b.tint=(.55,.50,.45);b.rod('neo',a,c2,.022 if not FAR else .035,4 if not FAR else 3)
# cart: box beams, triangle trusses, stairs at both ends, solid wooden wheels
PW=(.62,.43,.25);z1=(1185-DK)/K+.02;z0=.42
b.bx('plk',(0,0,z1-.06),(4.9,15.2,.12),tint=PW)
for s in(1,-1):
    x=s*2.45;b.bx('plk',(x,0,z1-.2),(.12,15.2,.42),tint=PW);b.bx('plk',(x,0,z0),(.12,15.2,.42),tint=PW);b.bx('plain',(x-s*.05,0,(z0+z1)/2),(.03,15.2,z1-z0),tint=(.17,.165,.15))
    for k in range(-7,7):b.bar('plk',(x,k*1.05+.5,z0),(x,k*1.05+(1.02 if k%2 else -.02)+.5,z1-.2),.08,.1,tint=(.5,.36,.22))
    for e in(1,-1):
        y=e*7.6;yy=e*10.4;b.bar('plk',(x,y,z1-.12),(x,yy,.18),.12,.34,tint=PW);b.bar('plk',(x,y,.36),(x,yy,.16),.12,.3,tint=PW);b.add('plain',[(x-s*.03,y,z1-.2),(x-s*.03,yy,.2),(x-s*.03,y,.3)],[(0,1,2),(2,1,0)],None,False)
        for i in range(8):
            t=(i+.5)/8
            if s>0:b.bx('plk',(0,y+(yy-y)*t,z1-(z1-.1)*t-.05),(4.8,.36,.07),tint=(.66,.52,.36));b.bx('plk',(0,y+(yy-y)*t-e*.17,z1-(z1-.1)*t+.05),(4.8,.05,.22),tint=(.5,.38,.25))
    for y in(W(92,0,0).y,W(603,0,0).y):
        R=1.62;w=.26;b.tint=(.70,.50,.29);b.lathe('plk',(x+s*.42,y,R),(s,0,0),[(-w,0),(-w,R-.03),(-w+.03,R),(w-.03,R),(w,R-.03),(w,0)],44)
        b.tint=(.10,.10,.10);b.lathe('stl',(x+s*.42,y,R),(s,0,0),[(w,.32),(w+.03,.31),(w+.03,0)],20)
        for i in range(8):b.rivet('stl',V((x+s*(.42+w+.03),y+math.cos(i*pi/4)*.24,R+math.sin(i*pi/4)*.24)),(s,0,0),.03)
done(b,'trojan-horse')
