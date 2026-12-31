# the troll's face: corners of its flat boards, read off the measured surface (px on the unrolled picture), and which corners make a board
import numpy as np,math,os
AX=2.62;K=1950/(math.radians(150)*.30)
V2=dict(A1=(1300,118),A2=(1040,112),A3=(905,185),A4=(770,215),A5=(690,275),A6=(600,330),A7=(520,385),B1=(1345,310),B2=(1180,292),B3=(1045,318),B4=(850,330),B5=(735,400),
 C0=(1475,545),C1=(1300,458),C2=(1205,408),C3=(1080,388),C4=(885,405),C5=(765,465),C6=(655,560),C1b=(1215,480),S1=(470,560),Q0=(400,560),Q1=(385,700),Q2=(350,850),Q3=(325,970),
 D0=(515,695),D1=(640,703),D2=(850,742),D3=(1040,752),D4=(1110,735),D5=(1195,640),N1=(1345,560),N2=(1350,740),N3=(1290,880),N4=(1270,915),R1=(1498,720),R2=(1490,860),R3=(1495,940),RT=(1500,1000),
 W1=(1210,955),W2=(1190,1032),W3=(1400,920),W4=(1300,1070),W5=(1435,1080),Ts=(1505,1118),U1=(1360,1160),e1=(755,632),e2=(850,545),e3=(1095,522),e4=(1165,640),e5=(1030,725),e6=(850,722),
 E0=(520,745),E1=(650,772),E2=(800,785),E3=(1060,800),E4=(1150,775),G1=(640,905),G2=(815,925),G3=(960,930),G4=(1095,905),G5=(1205,880),H1=(360,1070),H2=(620,1047),H3=(782,1065),H4=(960,1073),H5=(1065,1068),H6=(1168,1012),
 I1=(390,1095),I2=(480,1160),I3=(540,1178),I4=(685,1190),I5=(840,1190),I6=(950,1168),K1=(430,1250),K2=(650,1236),K3=(800,1212),M=(868,1196),L1=(275,1080),L2=(285,1200),L3=(305,1310),
 P1=(945,1187),P2=(1180,1195),P3=(1410,1215),v2=(1040,1207),v3=(1200,1242),v4=(1390,1290),O1=(985,1270),O2=(1150,1305),O3=(1400,1330),J1=(960,1325),J2=(1065,1378),J3=(1190,1412),
 X1=(700,1240),X2=(725,1325),X3=(780,1345),X4=(905,1402),X5=(1035,1420),Z1=(1205,1455),Z2=(1260,1530),Z3=(1300,1440),a=(500,1330),Y1=(350,1435),Y2=(520,1445),Y3=(660,1452),Y4=(785,1500),Y5=(960,1522),Y6=(1040,1562),Y7=(1205,1560),
 BT1=(390,1525),BT2=(530,1555),BT3=(900,1582),BT4=(1170,1622))
# the middle line: height, distance from the axis measured in the photographs' profile
MID=dict(A0=(1.537,2.411),B0=(1.445,2.355),N0=(1.36,2.354),R1c=(1.29,2.338),R2c=(1.233,2.322),R3c=(1.20,2.297),T0=(1.176,2.274),Tb=(1.135,2.286),U0=(1.112,2.384),P0=(1.092,2.379),v0=(1.062,2.374),O0=(1.042,2.392),J0=(1.004,2.412),Zt=(.992,2.437),Zb=(.957,2.442),BT0=(.925,2.506))
F='''A0 A1 B1 B0|A1 A2 B2 B1|A2 A3 B3 B2|A3 A4 B4 B3|A4 A5 B5 B4|B5 A5 A6 A7|B5 A7 S1 C6 C5|C6 S1 D0|S1 Q0 Q1 D0|B0 B1 C1 C0 N0|B1 B2 C2 C1|B2 B3 C3 C2|B3 B4 C4 C3|B4 B5 C5 C4
C4 C5 e2|C5 C6 e1 e2|C6 D0 D1 e1|e1 D1 D2 e6|e6 D2 D3 e5|D3 D4 D5 e4 e5|C4 e2 e3 C3|C3 e3 C2|C2 C1b C0 C1|C1b N1 C0|C2 e3 C1b|C1b e3 e4 D5 N1
C0 N1 N2 R1|R1 N2 N3 R2|R2 N3 N4 W3 R3|D5 N2 N1|D5 D4 E4 G5 N3 N2|D0 E0 E1 D1|D1 E1 E2 D2|D2 E2 E3 D3|D3 E3 E4 D4|E1 G1 G2 E2|E2 G2 G3 G4 E3|E3 G4 G5 E4|G1 H2 H3 G2|G2 H3 H4 G3|G3 H4 H5 G4|G4 H5 H6 G5|D0 Q1 Q2 E0|E0 Q2 Q3 H1 H2 G1 E1
H1 I1 I2 I3 H2|H2 I3 I4 H3|H3 I4 I5 H4|H4 I5 I6 H5|H5 I6 H6|I1 K1 K2 I4 I3 I2|I4 K2 K3 I5|I5 K3 M P1 I6|H1 Q3 L1 L2 K1 I1|L2 L3 Y1 Y2 a K1|K1 a Y2 Y3 X2 X1 K2|X2 Y3 Y4 X3|K2 X1 K3|K3 X1 X2 X3 J1 M|J1 X3 X4 X5 J2|X5 Z1 J3 J2|J3 Z1 Z3 Zt J0|Z1 Z2 Zb Zt Z3|X3 Y4 Y5 X4|X4 Y5 Y6 Y7 Z2 Z1 X5
Y1 BT1 BT2 Y2|Y2 BT2 BT3 Y5 Y4 Y3|Y5 BT3 BT4 Y7 Y6|Y7 BT4 BT0 Zb Z2|H6 I6 P1 P2 U1 W4 W2|U1 P2 P3 P0 U0|G5 H6 W2 W1 N4 N3|N4 W1 W2 W4 W5 W3|W3 W5 RT R3|C0 R1 R1c N0|R1 R2 R2c R1c|R2 R3 R3c R2c|R3 RT T0 R3c|RT Ts Tb T0|W5 Ts RT|W4 U1 U0 Tb Ts W5
P1 M v2 v3 P2|P2 v3 v4 P3|P3 v4 v0 P0|M J1 O1|O1 J1 J2 O2|O2 J2 J3 O3|O3 J3 J0 O0'''
FACES=[f.split() for l in F.split('\n') for f in l.split('|')]
FLIP=set()
def points():
    z=np.load(os.path.dirname(os.path.abspath(__file__))+'/sf/R.npz');R=z['F'];o={}
    for k,(x,y) in V2.items():
        ph=x/13-120;zz=.9+(1687-y)/K;i=int((zz-.9)/float(z['kz']));j=int((ph+120)/float(z['G']))
        for w in(1,2,4,8):
            q=R[max(0,i-w):i+w+1,max(0,j-w):j+w+1]
            if np.isfinite(q).sum()>=5:break
        r=float(np.nanmedian(q));a=math.radians(ph);o[k]=(r*math.sin(a),AX-r*math.cos(a),zz)
    for k,(zz,y) in MID.items():o[k]=(0,y,zz)
    return o
if __name__=='__main__':
    from PIL import Image,ImageDraw
    im=Image.open('/tmp/o.png').convert('RGB');d=ImageDraw.Draw(im);v=dict(V2);v.update({k:(1560,1687-(z-.9)*K) for k,(z,y) in MID.items()});E={}
    for f in FACES:
        for a,b in zip(f,f[1:]+f[:1]):E[(a,b)]=E.get((a,b),0)+1;d.line([v[a],v[b]],fill=(255,255,255),width=3)
    for (a,b),n in E.items():
        if n>1:print('twice',a,b)
        if (b,a) not in E and not(a in MID and b in MID):print('open',a,b,end='; ')
    for k,p in v.items():d.text((p[0]+4,p[1]-12),k,fill=(0,0,0))
    im.save('/tmp/o2.png');P=points()
    for f in FACES:
        q=np.array([P[k] for k in f]);c=q-q.mean(0);s=np.linalg.svd(c)[1]
        if len(f)>3 and s[2]>.012:print('\nbent',' '.join(f),s[2].round(3),end='')
