# Zarvan: half mesh (viewer's left, x<=0) from the solved points; the back is seen in one small photo only and partly assumed
from zvcam import *
u=lambda x,y:(2185+x/.735864,4635+y/.735864);H=lambda x,y:(1787+x/.559811,2234+y/.559811);I=lambda x,y:(331+x/.503445,5462+y/.503445)
V={k:v.copy() for k,v in X.items()}
for k in ('n4','n6','h9','hH','hE','hF','kA','kB','kD','n3','C4'):V.pop(k,None)
V['h9']=onplane('40',*H(610,1470),V['NA'],V['h6'],V['NB']);V['hH']=onplane('40',*H(285,563),V['h1'],V['h3'],V['hG'])
V['n3']=onplane('40',*u(550,600),V['NA'],V['n1'],V['n2'])*1;V['n3'][1]+=.03
V['a7']=onaxis('40',*I(995,560),0,-1.08);V['a6']=onaxis('40',*u(278,1067),0,-.84);V['a5']=onaxis('40',*u(395,1207),0,-.80)
V['a12']=np.array([-2.56,-.3,.22]);V['GC']=np.array([-2.61,.35,0.]);V['GB'][2]=V['GA'][2]=0
V['n5']=np.array([-.765,0,1.947]);V['h8']=np.array([-.69,.02,2.74])
def M(**k):
    for n,v in k.items():V[n]=np.array(v,float)
M(g0=(0,-1.80,0),c15=(0,-1.27,.72),c2=(0,-.99,.977),c3=(0,-.965,1.24),c4=(0,-.95,1.5),c5=(0,-.915,1.95))
M(N1c=(0,V['N1'][1]-.004,V['N1'][2]),N2c=(0,V['N2'][1]-.004,V['N2'][2]))
# nonagon crown base: front panel centre y -1.077, R 1.25
R=1.25;cy=-1.077+R*np.cos(np.pi/9)
zc=lambda y:4.791-.158*(y+1.077)
ring=[(-R*np.sin(np.radians(a)),cy-R*np.cos(np.radians(a))) for a in (20,60,100,140,180)]
for i,(x,y) in enumerate(ring):V[f'C{i+1}']=np.array([x,y,zc(y)]);V[f'k{i+1}']=np.array([x*.95,cy+(y-cy)*.95,zc(y)+.03])
V['k0']=np.array([0,(V['k1'][1]),V['k1'][2]])
# back half
M(b0=(0,1.62,0),bGA=(-1.25,1.55,0),bGB=(-2.2,.85,0),b13=(-1.45,1.12,.27),b10=(-1.8,.70,.46),b8=(-1.35,.40,.84),b11=(-.95,.86,.80),b15=(-.45,1.1,.74),bc15=(0,1.16,.74),
 b7=(-.93,.32,1.24),b1=(-.68,.62,1.24),b3=(-.34,.74,1.24),bc3=(0,.77,1.24),r6=(-.76,.28,1.62),r5=(-.42,.60,1.62),bc4=(0,.68,1.62),
 s5=(-.60,.33,1.95),s4=(-.31,.51,1.95),bc5=(0,.56,1.95),t5=(-.745,-.1,2.45),t4=(-.60,.25,2.45),t3=(-.30,.44,2.45),bt=(0,.49,2.45),
 o1=(-.52,.40,2.80),o2=(-.24,.55,2.80),o3=(0,.58,2.82),p1=(-.98,.20,3.3),p2=(-.68,.62,3.3),p3=(-.32,.80,3.3),p4=(0,.84,3.34),q1=(-1.17,.42,3.92),q2=(-.84,.93,3.9),q3=(-.42,1.19,3.9),q4=(0,1.25,3.9))
FACE="""A0 R1 BA;R1 R2 BA;R2 R3 BA;BA R3 BB;BB R3 T1;T1 R3 EO;T1 EO T2;A0 EI R1;R1 EI R2;R2 EI L1;R3 R2 L1;R3 L1 L2;R3 L2 EO;EO D2 F2;D2 D1 F2;D1 F1 F2;EI F1 D1;T2 EO J1;EO F2 J1;F2 CK J1;F2 F1 CK;EI P1 F1;F1 P1 CK;EI A0 B1;EI B1 P1;P1 B1 W2;P1 W2 CK;
A0 B0 B1;B1 N1 B0;B0 N1 N1c;B1 W1 N1;B1 W2 W1;N1 W1 N2;N1 N2 N1c;N2 N2c N1c;N2 N3 N2c;N2 W1 N3;W1 PH N3;W1 W2 PH;CK W2 Q2;CK Q2 Q1;CK Q1 J3;CK J3 J2;CK J2 J1;J3 Q1 M;Q1 Q2 M;J3 M J5;J5 M J4;M G1 J4;W2 PS Q2;Q2 PS M;W2 PH PS;PH PB PS;PS U1 M;PS PB U0;PS U0 U1;
M U1 O1;U1 U0 O0;U1 O0 O1;M X1 X2;O1 K1 X1;M O1 X1;O1 O0 K0;O1 K0 K1;M X2 G1;X2 X1 Y1;X1 K1 Y1;K1 K0 Y1;K0 Y0 Y1;X2 Y1 G1;G1 Y1 H1;Y1 Y0 H0;Y1 H0 H1;G1 H1 S1;G1 S1 J4;H1 H0 S0;H1 S0 S1"""
SLIT="EI D1 L1;L1 D1 D2;L1 D2 L2;EO L2 D2"
BODY="""A0 BA k0;BA k1 k0;BA BB k1;BB k2 k1;BB T1 h1;BB h1 k2;h1 hC k2;hC k3 k2;T1 T2 h1;T2 hH h1;hH hC h1;hH hG hC;T2 h3 hH;h3 hG hH;T2 J1 h3;J1 h4 h3;h4 hG h3;J1 J2 h4;J2 J3 h4;J3 h6 h4;J3 J5 h6;J5 J4 h6;h6 J4 NA;J4 V1 NA;J4 S1 V1;S1 V2 V1;S1 S0 V2;S0 V0 V2;V1 V2 NA;
h4 h6 h9;h4 h9 h7;h6 NA h9;h9 NA NB;h9 NB h7;h7 NB t5;h7 t5 h8;h4 h7 h8;h4 h8 p1;h8 o1 p1;h8 t5 t4;h8 t4 o1;t4 t3 o1;t3 o2 o1;t3 bt o2;bt o3 o2;o1 p2 p1;o1 o2 p2;o2 p3 p2;o2 o3 p3;o3 p4 p3;
h4 p1 hG;p1 q1 hG;p1 p2 q1;p2 q2 q1;p2 p3 q2;p3 q3 q2;p3 p4 q3;p4 q4 q3;hG q1 hC;hC q1 k3;q1 q2 k3;q2 k4 k3;q2 q3 k4;q3 k5 k4;q3 q4 k5;
V0 V2 c5;V2 a3 c5;c5 a3 c4;V2 n1 a3;V2 NA n1;NA n3 n1;NA NB n3;NB n2 n3;n3 n2 n1;NB t5 n2;t5 n5 n2;t5 s5 n5;t5 t4 s5;t4 s4 s5;t4 t3 s4;t3 bc5 s4;t3 bt bc5;
n1 a4 a3;n1 n2 a4;n2 a5 a4;n2 a6 a5;n2 n5 a6;n5 r6 a6;n5 s5 r6;s5 r5 r6;s5 s4 r5;s4 bc4 r5;s4 bc5 bc4;
a4 a2 a3;a4 a1 a2;a4 a5 a1;a5 a7 a1;a5 a6 a7;a6 b7 a7;a6 r6 b7;r6 b1 b7;r6 r5 b1;r5 b3 b1;r5 bc4 b3;bc4 bc3 b3;c4 a3 c3;c3 a3 c2;a3 a2 c2;
c2 a2 c15;c15 a2 a15;c15 a15 g0;a15 GA g0;a2 a11 a15;a2 a1 a11;a1 a7 a11;a11 a13 a15;a15 a13 GA;a7 a8 a11;a11 a8 a10;a11 a10 a13;a13 a10 GB;GA a13 GB;a10 a12 GB;a12 GC GB;a10 T9 a12;a10 a8 T9;a12 T9 GC;
a7 b7 a8;b7 b8 a8;a8 b8 T9;T9 b8 b10;T9 b10 GC;GC b10 bGB;b10 b13 bGB;b13 bGA bGB;b8 b11 b10;b10 b11 b13;b7 b11 b8;b7 b1 b11;b1 b3 b11;b3 b15 b11;b3 bc15 b15;b3 bc3 bc15;b11 b15 b13;b15 bGA b13;b15 b0 bGA;b15 bc15 b0"""
T=lambda s:[t.split() for t in s.replace('\n','').split(';') if t.strip()]
FACE,SLIT,BODY=T(FACE),T(SLIT),T(BODY)
def flip(L,a,b):
    i=[' '.join(t) for t in L].index(a);j=[' '.join(t) for t in L].index(b)
    for k in range(i,j+1):L[k]=L[k][::-1]
flip(FACE,'B1 N1 B0','W1 W2 PH');flip(BODY,'V0 V2 c5','b15 bc15 b0')
vol=sum(np.dot(V[a],np.cross(V[b],V[c])) for a,b,c in FACE+BODY+SLIT)/6
if vol<0:FACE,SLIT,BODY=[[t[::-1] for t in L] for L in (FACE,SLIT,BODY)]
def over(c,f,o,box,w=1500):
    import cv2
    im=cv2.imread(f);x0,y0,x1,y1=[int(b*im.shape[1-i%2]) for i,b in enumerate(box)];im=im[y0:y1,x0:x1];s=w/max(im.shape[:2]);im=cv2.resize(im,None,fx=s,fy=s,interpolation=3)
    cp=np.array(D['cam'][c][4:])
    for L,col in ((FACE,(0,0,255)),(BODY,(0,255,255)),(SLIT,(255,0,255))):
        for t in L:
            P=np.array([V[n] for n in t]);n=np.cross(P[1]-P[0],P[2]-P[0])
            for mi in (1,-1):
                p=((proj(c,P*[mi,1,1])-[x0,y0])*s).round().astype(int)
                v=(P.mean(0)*[mi,1,1]-cp)@(n*[mi,1,1])*1
                if v*1<0:cv2.polylines(im,[p],True,col,1,cv2.LINE_AA)
    cv2.imwrite(o,im)
if __name__=='__main__':
    # orientation check: every edge used once in each direction
    from collections import Counter
    E=Counter((t[i],t[(i+1)%3]) for t in FACE+BODY+SLIT for i in range(3));print('half volume',abs(vol),'dup',[e for e,c in E.items() if c>1]);print('open',[e for e in E if (e[1],e[0]) not in E and not(abs(V[e[0]][0])<1e-6 and abs(V[e[1]][0])<1e-6)])
