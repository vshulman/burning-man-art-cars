# The neon of the Man, tube by tube, laid out after a night photo of the 2024 Man and fitted to the game's own figure.
# Yellow outline tubes, pale blue tubes just inside them, small red diamonds at the shoulders and the waist.
# Writes tubes.json (center lines, for anyone who needs them, such as the burn) and neon.bin for pack.mjs. Axes as on the page: x across, y up, z to the front.
import numpy as np,math,json,sys
rng=np.random.default_rng(3);V=lambda *a:np.array(a,float);Z=6.8
Y,B,R=0,1,2;COL=[(255,178,24),(120,196,255),(255,6,30)];RAD=[.017,.015,.013]
T=[];W=[]  # tubes: (colour, points, part, brightness); battens of wood that carry them: (a,b,width)
def tube(c,P,part):T.append((c,[V(*p) for p in P],part,float(rng.uniform(.86,1))))
def smooth(P,n=5):
    P=[V(*p) for p in P];o=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for j in range(n):t=j/n;o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-1]]
# ---- arms and legs: a yellow tube along every corner and a blue one just inside it, in lengths with a dark gap at each joint. Blue ends are bent back
def limb(a,c,w0,w1,dp,part,n):
    a,c=V(*a),V(*c);d=c-a;L=np.linalg.norm(d);d/=L;s=np.cross(V(0,0,1),d);s/=np.linalg.norm(s);F=V(0,0,1)
    for sx in(-1,1):
        for sz in(-1,1):
            e=lambda t,i:a+d*L*t+s*sx*((w0+(w1-w0)*t)*1.05+.045-i)+F*sz*(dp*(1-.2*t)+.085-i*.55)
            off=rng.uniform(-.02,.02)
            for j in range(n):
                t0,t1=j/n,(j+1)/n;g=.035/L
                tube(Y,[e(t0+g,0),e(t1-g,0)],part)
                q=.085/L;p0,p1=e(t0+q+off*.3,.125),e(t1-q+off*.3,.125);h=(-s*sx*.03-F*sz*.02)
                tube(B,[p0+h+d*.045,p0+h*.8,p0+d*.015,p1-d*.015,p1+h*.8,p1+h-d*.045],part)
for sd in(1,-1):
    limb((sd*.62,Z+5.2,0),(sd*1.15,Z,0),.42,.30,.34,'legs',5)
    limb((sd*1.35,Z+9.3,0),(sd*2.15,Z+4.6,0),.26,.18,.24,'aR' if sd>0 else 'aL',4)
# ---- chest and waist. u: -1..1 across, q: height in the photo (170 top of the collar, 1895 belt)
yq=lambda q:Z+9.72-(q-170)/1725*4.55
hw=lambda q:1.36-.40*min(1,max(0,(q-170)/1500))**.9          # half the width, a little less at the waist
def P(u,q,z=0,sg=1):
    y=yq(q);return V(u*hw(q)*sg,y,sg*(.60+.10*(1-min(1,abs(u))**2)+z))
def diamond(c,h,w,ang,sg,part='torso',z=.02):  # four short curved sides that pinch in, as in the photo
    ux,uy=V(math.cos(ang)*sg,math.sin(ang),0),V(-math.sin(ang)*sg,math.cos(ang),0);c=c+V(0,0,sg*z)
    K=[uy*h,ux*w,-uy*h,-ux*w]
    for i in range(4):
        a,b=K[i],K[(i+1)%4];m=(a+b)/2*.82;f=.07;p=[a*(1-t)**2+2*t*(1-t)*(m*1.0)+b*t*t for t in np.linspace(f,1-f,5)];tube(R,[c+x for x in p],part)
RIB=[(450,585,1.0),(655,775,.98),(852,972,.97),(1050,1170,.97),(1277,1388,1.0),(1457,1640,1.06)]
for sg in(1,-1):
    for s in(1,-1):
        tube(B,[P(s*.98,168,-.10,sg),P(s*.03,308,-.03,sg)],'torso')                                            # collar
        tube(Y,smooth([P(s*1.0,214,0,sg),P(s*.72,232,0,sg),P(s*.42,280,0,sg),P(s*.02,366,0,sg)]),'torso')
        for k,(q0,q1,u) in enumerate(RIB):
            b=.35 if k!=5 else .12;c=[P(s*t*u,q0+(q1-q0)*((1-b)*t+b*t**3),0,sg) for t in(.02,.22,.42,.62,.80,.93,1.0)]
            tube(Y,c,'torso');W.append(([x-V(0,.0,sg*.055) for x in c],.045))
            # the blue one behind it, lower, bends round the side
            qb=q1+22;tube(B,[P(s*.50,qb-26,-.15,sg),P(s*.82,qb-4,-.17,sg),P(s*.95,qb+2,-.24,sg),P(s*1.0,qb,-.36,sg),P(s*.97,qb-6,-.44,sg)],'torso')
        # the shape in the middle of the chest
        tube(Y,smooth([P(s*1.0,338,-.03,sg),P(s*.97,385,-.03,sg),P(s*.85,455,-.03,sg),P(s*.69,518,-.03,sg)]),'torso')
        tube(Y,smooth([P(s*.63,545,-.03,sg),P(s*.48,595,-.03,sg),P(s*.39,650,-.03,sg),P(s*.36,695,-.03,sg)]),'torso')
        tube(Y,[P(s*.36,718,-.03,sg),P(s*.36,980,-.03,sg)],'torso');tube(Y,[P(s*.32,998,-.03,sg),P(s*.06,1085,-.03,sg)],'torso')
        # shoulders: a large diamond, a short yellow bar, a small one
        diamond(P(s*.83,305,-.06,sg),.145,.085,0,sg);tube(Y,[P(s*.74,283,-.06,sg),P(s*.66,281,-.06,sg)],'torso');diamond(P(s*.54,292,-.08,sg),.05,.10,0,sg)
    tube(Y,[P(-.36,276,-.10,sg),P(.36,276,-.10,sg)],'torso')
    # ---- the sun at the waist: five rays with a diamond on each, blue ones between, and the belt
    O=V(0,yq(2075),0);zf=sg*.67
    ray=lambda a,r:O+V(math.sin(a)*r*sg,math.cos(a)*r,zf+sg*-.02)
    for a,r0,r1,r2,r3 in((0,.62,1.40,1.62,1.96),(.33,.64,1.34,1.55,1.90),(.76,.62,1.16,1.37,1.62)):
        for s in((1,-1) if a else(1,)):
            tube(Y,[ray(s*a,r0),ray(s*a,r1)],'torso');tube(Y,[ray(s*a,r2+.01),ray(s*a,r3)],'torso');diamond(ray(s*a,(r1+r2)/2),.115,.06,-s*a,sg,z=0)
    for a,r0,r1 in((.165,.70,1.5),(.54,.72,1.42),(.92,.80,1.36)):
        for s in(1,-1):q=V(0,0,-sg*.16);tube(B,[ray(s*a,r0)+q,ray(s*a,r1)+q],'torso')
    yb=yq(1897);bx=(-.92,-.50,-.40,-.05,.05,.40,.50,.92)
    for i in range(0,8,2):
        tube(Y,[V(bx[i]*sg,yb,zf),V(bx[i+1]*sg,yb,zf)],'torso')
    W.append(([V(-.94,yb,zf-sg*.055),V(.94,yb,zf-sg*.055)],.05))
    for x in(-.45,0,.45):diamond(V(x*sg,yb,zf),.125,.06,0,sg,z=0)
# ---- the head: a shield in front whose tubes cross at the top and the bottom, and one more edge that runs up the back
h=lambda x,y,z:V(x,Z+y,z)
for s in(1,-1):
    A=[h(-s*.07,10.17,.30),h(s*.45,10.80,.47),h(s*.79,11.96,.66),h(-s*.11,12.34,.62)]
    tube(Y,[A[0],A[1]-V(0,.02,0)],'torso');tube(Y,[A[1]+V(0,.02,0),h(s*.83,12.12,.68)],'torso');tube(Y,[h(s*.765,11.92,.67),A[3]],'torso')
    W.append(([h(-s*.02,10.23,.26),h(s*.405,10.84,.43),h(s*.745,11.90,.61)],.035));W.append(([h(s*.745,11.87,.62),h(0,12.24,.57)],.035))
E_=[h(0,10.17,-.26),h(0,10.72,-.64),h(0,12.13,-.86)]
tube(Y,[E_[0],E_[1]-V(0,.02,0)],'torso');tube(Y,[E_[1]+V(0,.02,0),E_[2]],'torso');tube(B,[h(.05,10.30,-.30),h(.05,10.70,-.56)],'torso');W.append(([e+V(0,0,.05) for e in E_],.05))
# ---- surfaces. Each point of a surface stands one radius away from its center line, so that the page can move it out to the width of a dot on the screen
pos=[];nor=[];col=[];idx=[]
def skin(c,P,br,r,n=5):
    P=[np.array(p) for p in P];g=[];N=len(P);a=None
    for j,p in enumerate(P):
        t=P[min(j+1,N-1)]-P[max(0,j-1)];t/=np.linalg.norm(t)
        a=np.cross(t,V(.31,.2,.93)) if a is None else a-t*(a@t);a/=np.linalg.norm(a);b=np.cross(t,a);ring=[]
        for m in range(n):
            q=a*math.cos(2*math.pi*m/n)+b*math.sin(2*math.pi*m/n);ring.append(len(pos));pos.append(p+r*q);nor.append(q);col.append((*COL[c],int(255*br)))
        g.append(ring)
    for j in range(N-1):
        for m in range(n):k=(m+1)%n;idx.extend([(g[j][m],g[j][k],g[j+1][k]),(g[j][m],g[j+1][k],g[j+1][m])])
    for ring,fl in((g[0],1),(g[-1],0)):
        for m in range(1,n-1):idx.append((ring[0],ring[m+1],ring[m]) if fl else(ring[0],ring[m],ring[m+1]))
for c,p,part,br in T:skin(c,p,br,RAD[c])
wp=[];wn=[];wu=[];wi=[]
def batten(a,b,w):
    d=b-a;L=np.linalg.norm(d);d/=L;u=V(0,0,1)-d*d[2];u/=np.linalg.norm(u);s=np.cross(u,d);a=a-d*.01;b=b+d*.01;o=rng.random()*3
    for n,t in((u,s),(-u,-s),(s,-u),(-s,u)):
        k=len(wp);hh=w/2
        for e,x in((a,-1),(a,1),(b,1),(b,-1)):wp.append(e+n*hh+t*x*hh);wn.append(n);wu.append((o+(0 if e is a else L)*.35,(o*3+x*hh)*.6))
        q=np.cross(wp[k+1]-wp[k],wp[k+2]-wp[k])@n>0;wi.extend([(k,k+1,k+2),(k,k+2,k+3)] if q else[(k,k+2,k+1),(k,k+3,k+2)])
for p,w in W:
    for i in range(len(p)-1):batten(np.array(p[i]),np.array(p[i+1]),w)
# samples of the light, for the glow on the boards
S=[]
for c,p,part,br in T:
    for a,b in zip(p[:-1],p[1:]):
        L=np.linalg.norm(b-a);n=max(1,int(L/.3))
        for i in range(n):S.append((*(a+(b-a)*(i+.5)/n),c,L/n*br))
o=sys.argv[1]
json.dump([dict(c='ybr'[c],part=part,p=[[round(float(v),3) for v in q] for q in p]) for c,p,part,br in T],open(o+'/tubes.json','w'))
json.dump(dict(pos=np.array(pos).round(5).ravel().tolist(),nor=np.array(nor).round(3).ravel().tolist(),col=np.array(col).ravel().tolist(),idx=np.array(idx).ravel().tolist(),wp=np.array(wp).round(4).ravel().tolist(),wn=np.array(wn).round(3).ravel().tolist(),wu=np.array(wu).round(3).ravel().tolist(),wi=np.array(wi).ravel().tolist(),S=np.array(S).round(3).tolist()),open(o+'/neon.json','w'))
print('tubes',len(T),'triangles',len(idx),'battens tris',len(wi),'light samples',len(S))
