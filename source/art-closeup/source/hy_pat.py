# the four laser-cut plates of HYBYCOZO, traced from straightened photos (1.jpg, 2.jpg, 3.jpg). Corners on the unit circle, first corner up. steel(name) gives the metal that is left
import numpy as np,math
from shapely.geometry import Polygon,LineString,Point,MultiPolygon,box
from shapely.ops import unary_union as UU
from shapely import affinity as AF
pi=math.pi;pol=lambda n,r,a=pi/2,c=(0,0):[(c[0]+r*math.cos(a+2*pi*i/n),c[1]+r*math.sin(a+2*pi*i/n)) for i in range(n)]
ln=lambda a,b,w,cap=2:LineString([a,b]).buffer(w/2,cap_style=cap);ring=lambda c,r,w:Point(c).buffer(r+w/2,24).difference(Point(c).buffer(r-w/2,24))
def star(p,k,w):return [ln(p[i],p[(i+k)%len(p)],w) for i in range(len(p))]
def cubes(g,w,R,rot=0):  # tumbling blocks: hexagons cut in three rhombs, every rhomb cut in half along its long way
    B=[]
    for i in range(-14,15):
        for j in range(-14,15):
            c=(g*3**.5*(i+j/2),g*1.5*j)
            if math.hypot(*c)>R+g:continue
            h=pol(6,g,pi/2,c);k=(i-j)%3
            B+=[ln(h[q],h[(q+1)%6],w) for q in range(3)]+[ln(c,h[q],w) for q in(1,3,5)]
            for q in(1,3,5):  # rhomb c, h[q], h[q+1], h[q+2]
                a,b,d,e=c,h[q],h[(q+1)%6],h[(q+2)%6];m=lambda p,s:((p[0]+s[0])/2,(p[1]+s[1])/2)
                B.append(ln(m(a,b),m(e,d),w*.9) if (q+2*k)%4==1 or k==0 else ln(m(b,d),m(a,e),w*.9))
    return AF.rotate(UU(B),rot,origin=(0,0))
def frame(n,rim,rr):  # the solid border, its opening has rounded corners
    ap=math.cos(pi/n);o=Polygon(pol(n,1));q=Polygon(pol(n,1-rim/ap)).buffer(-rr).buffer(rr,quad_segs=8);return o,q
def hexa():
    o,q=frame(6,.085,.07);R1=.70;I=Polygon(pol(6,R1));B=[cubes(.098,.0135,1).difference(I),I.difference(Polygon(pol(6,R1-.052)))]
    c=pol(6,R1-.03);m=pol(6,(R1-.03)*math.cos(pi/6),pi/2+pi/6);n=pol(6,(R1-.03)/2)
    B+=star(c,2,.028)+star(m,2,.028)+star(n,1,.028)+[ln(c[i],n[i],.026) for i in range(6)]+[Point(p).buffer(.032) for p in n]
    # the same figure again, half as large and finer, and once more
    r=(R1-.03)/2;m2=pol(6,r*math.cos(pi/6),pi/2+pi/6);n2=pol(6,r/2);w=.0125
    B+=star(n,2,w)+star(m2,2,w)+star(n2,1,w)+[ln(n[i],(0,0),w) for i in range(6)]+[ln(m2[i],(0,0),w) for i in range(6)]+[Point(p).buffer(.021) for p in n2]
    d=UU(B).difference(Point(0,0).buffer(.092));r3=.092;p6=pol(6,r3);B=[d,ring((0,0),r3,.013),ring((0,0),.052,.009)]+star(p6,2,.009)+star(pol(6,.052,0),2,.007)+[ln((0,0),p,.007) for p in pol(6,.05)]+[Point(0,0).buffer(.014)]
    return o,q,UU(B)
def squa():
    o,q=frame(4,.105,.09);R1=.56;I=Polygon(pol(4,R1));B=[cubes(.118,.0165,1.05).difference(I),I.difference(Polygon(pol(4,R1-.042)))]
    r=.295;p=pol(12,r);w=.0105;C=pol(4,R1-.02);D=[]
    for k in(1,3,4,5):D+=star(p,k,w if k<5 else w*.9)
    D+=[Point(x).buffer(.018) for x in p]+[ln(p[i],p[(i+6)%12],w) for i in range(6)];d=UU(D).difference(Point(0,0).buffer(.066))
    B+=[d,ring((0,0),.066,.011),ring((0,0),.036,.008)]+star(pol(6,.066),2,.008)+[Point(0,0).buffer(.012)]
    for k in range(4):  # a fan from every corner, and spokes from the wheel to the frame
        for j in(-1,0,1):B.append(ln(C[k],p[(k*3+j)%12],.017))
        a=pi/2+k*pi/2+pi/4;e=(R1-.02)*math.cos(pi/4)
        for j in(1,2):
            x=p[(k*3+j)%12];t=a+(-1 if j==1 else 1)*.36;L=e/math.cos(t-a);B.append(ln(x,(L*math.cos(t),L*math.sin(t)),.015));t=a+(-1 if j==1 else 1)*.02;L=e/math.cos(t-a);B.append(ln(x,(L*math.cos(t),L*math.sin(t)),.013))
    B+=[b.buffer(0) for b in star(p,1,.018)];return o,q,UU(B)
def tria():  # a lattice with a node in the middle, six steps to a side. Bars and hubs get stronger towards the border
    o,q=frame(3,.052,.012);e=3**.5;d=e/6;nod=[(d*(i+j/2),d*j*e/2) for i in range(-9,10) for j in range(-9,10)];O=o.buffer(d*.6);nod=[p for p in nod if O.contains(Point(p))]
    # how far from the border: 0 at the middle, 1 at the border
    def k(x,y):return min(1,max(max(-y,(y+e*x)/2,(y-e*x)/2)/.5,0))
    B=[]
    for x,y in nod:
        f=k(x,y);B.append(Point(x,y).buffer(.026+.034*f**1.5))
        for a in range(12):
            L=d if a%2==0 else d*e;an=a*pi/6;P=[]
            z=(x+L*math.cos(an),y+L*math.sin(an));w0=.0085+.013*f**1.5;w1=.0085+.013*k(*z)**1.5;nx,ny=-math.sin(an)/2,math.cos(an)/2
            if math.hypot(*z)<1.6:B.append(Polygon([(x+nx*w0,y+ny*w0),(z[0]+nx*w1,z[1]+ny*w1),(z[0]-nx*w1,z[1]-ny*w1),(x-nx*w0,y-ny*w0)]))
    return o,q,UU(B)
def pent():  # rosettes on pentagons that shrink towards the middle, 25 on each. Here the holes are drawn: ten petals each
    o,q=frame(5,.05,.03);ap=math.cos(pi/5);H=[];a_=.663;s=.0955
    for row in range(8):
        Q=pol(5,a_/ap);mx=min(1,row/6)
        for i in range(25):
            t=(i+.5*(row%2))/5;e=int(t);f=t-e;p,z=Q[e%5],Q[(e+1)%5];x,y=p[0]+(z[0]-p[0])*f,p[1]+(z[1]-p[1])*f;rr=math.hypot(x,y);k=(1-mx)+mx*a_*1.08/rr;x*=k;y*=k
            np_=10 if s>.05 else 8 if s>.03 else 6;t0=math.atan2(y,x);rs=s*(.985 if row<2 else .95)
            for j in range(np_):
                b=t0+2*pi*j/np_;hw=pi/np_;i0,i1=rs*.27,rs*.93;g=rs*.05+.0018;c=[]
                for rad,sg in((i0,-1),(i1*.92,-1),(i1,-.45),(i1,.45),(i1*.92,1),(i0,1)):
                    da=(hw*abs(sg)-(g/rad if abs(sg)==1 else 0))*(1 if sg>0 else -1);c.append((x+rad*math.cos(b+da),y+rad*math.sin(b+da)))
                H.append(Polygon(c).buffer(0))
        a_*=.776;s*=.776
    h=[ (0,0) ];s=.085
    for j in range(10):
        b=pi/2+2*pi*j/10;H.append(Polygon([(rd*math.cos(b+t),rd*math.sin(b+t)) for rd,t in((.028,-.2),(.074,-.24),(.082,0),(.074,.24),(.028,.2))]))
    return o,q,q.difference(UU(H))
def steel(n):
    o,q,b=dict(hex=hexa,sq=squa,tri=tria,pent=pent)[n]();return UU([o.difference(q),b.intersection(o)]).buffer(0)
def mask(n,S,m=1.0):  # picture, x right, y up, from -m to m
    from PIL import Image,ImageDraw
    g=steel(n);i=Image.new('L',(S,S),0);d=ImageDraw.Draw(i);t=lambda c:[((x/m+1)*S/2,(1-y/m)*S/2) for x,y in c]
    for p in(g.geoms if g.geom_type=='MultiPolygon' else [g]):
        if p.area<2e-5:continue
        d.polygon(t(p.exterior.coords),fill=255)
        for r in p.interiors:d.polygon(t(r.coords),fill=0)
    return i,g
if __name__=='__main__':
    from PIL import Image
    o=Image.new('L',(2000,2000))
    for k,n in enumerate(('hex','sq','tri','pent')):
        i,g=mask(n,2000);print(n,g.geom_type,len(getattr(g,'geoms',[0])));o.paste(i.resize((1000,1000),1),(k%2*1000,k//2*1000))
    o.save('/tmp/m.png')
