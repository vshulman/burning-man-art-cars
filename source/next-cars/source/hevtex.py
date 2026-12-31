# Heavy Meta's skin: crooked sheets of old steel, welded edge to edge with rows of dots. One 4 m tile that repeats, 2048 px (2 mm a pixel)
import numpy as np,random,math
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter,distance_transform_edt
rg=np.random.default_rng(11); random.seed(11); N=2048; HM=4.; PX=N/HM
lin=lambda c:np.where(np.array(c)/255<=.04045,np.array(c)/255/12.92,((np.array(c)/255+.055)/1.055)**2.4); enc=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055)
def noise(sy,sx=None,n=N): m=gaussian_filter(rg.standard_normal((n,n)).astype('f4'),(sy,sx or sy),mode='wrap');return m/m.std()
def ff(s0,ax=1,ay=1,p=.72):
    r=0;k=s0;w=1
    while k>.55: r=r+noise(k*ay,k*ax)*w;w*=p;k/=2.1
    return r/r.std()
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def mixc(c,col,k): return c+(np.array(col)-c)*np.clip(k,0,1)[...,None]
# crooked quads; some pairs are one sheet, some are cut corner to corner
nx,ny=8,9; J=lambda i,j:(P[j%ny][i%nx][0]+HM*(i//nx),P[j%ny][i%nx][1]+HM*(j//ny))
P=[[((i+random.uniform(-.27,.27)+(.5 if j%2 else 0)*.7)*HM/nx,(j+random.uniform(-.24,.24))*HM/ny) for i in range(nx)] for j in range(ny)]
polys=[];edges=[]; skipV=set(); 
for j in range(ny):
    for i in range(nx):
        if random.random()<.24 and (i-1,j) not in skipV and i<nx-1: skipV.add((i,j)) # no seam to the right neighbour
ids=Image.new('I',(N,N)); D=ImageDraw.Draw(ids); n=0; root={}
def fill(q,v):
    for dx in(-HM,0,HM):
        for dy in(-HM,0,HM): D.polygon([((a+dx)*PX,(b+dy)*PX) for a,b in q],fill=v)
for j in range(ny):
    for i in range(nx):
        q=[J(i,j),J(i+1,j),J(i+1,j+1),J(i,j+1)]; n+=1; v=root[(i,j)] if (i,j) in root else n
        if (i,j) in skipV: root[(i+1,j)]=v
        else: edges.append((q[1],q[2]))
        edges.append((q[0],q[1])); 
        if random.random()<.22 and (i,j) not in skipV and (i,j) not in root:
            n+=1; k=random.random()<.5; a,b=(q[0],q[2]) if k else (q[1],q[3]); fill(q,v); fill([q[0],q[1],q[2]] if k else [q[1],q[2],q[3]],n); edges.append((a,b))
        else: fill(q,v)
A=np.array(ids); M=A.max()+1
# a few star-shaped patches welded on top, as on the neck
for _ in range(5):
    cx,cy=random.uniform(0,HM),random.uniform(0,HM); k=random.randint(3,5); q=[]; a0=random.uniform(0,6)
    for i in range(k*2): r=random.uniform(.24,.36) if i%2==0 else random.uniform(.09,.15); q.append((cx+math.cos(a0+i*math.pi/k)*r,cy+math.sin(a0+i*math.pi/k)*r))
    fill(q,int(M)); M+=1; edges+= [('s',q[i],q[(i+1)%len(q)]) for i in range(len(q))]
A=np.array(ids); E=np.zeros((N,N),bool)
for ax in(0,1): E|=A!=np.roll(A,1,ax)
pad=64; dist=distance_transform_edt(~np.pad(E,pad,mode='wrap'))[pad:-pad,pad:-pad]/PX # metres to the nearest seam
# weld dots
dots=Image.new('L',(N,N)); Dd=ImageDraw.Draw(dots); S=2
ptsE=[]
for e in edges:
    a,b=e[-2:]; L=math.dist(a,b); m=max(2,int(L/.052))
    for i in range(m+1):
        t=i/m+random.uniform(-.12,.12)/m; x,y=(a[0]+(b[0]-a[0])*t)%HM,(a[1]+(b[1]-a[1])*t)%HM
        if len(e)==2 and E[max(0,int(y*PX)-4):int(y*PX)+5,max(0,int(x*PX)-4):int(x*PX)+5].any()==False: continue # covered by a patch
        ptsE.append((x,y))
hgt=np.zeros((N,N),'f4'); drk=np.zeros((N,N),'f4'); r0=.0088
yy,xx=np.mgrid[-14:15,-14:15]
for x,y in ptsE:
    r=r0*random.uniform(.85,1.25)*PX; X,Y=x*PX,y*PX; ix,iy=int(X),int(Y); d=np.hypot(xx-(X-ix),yy-(Y-iy)); I=(iy+yy)%N,(ix+xx)%N
    hgt[I]=np.maximum(hgt[I],np.sqrt(np.clip(1-(d/r)**2,0,1))); drk[I]=np.maximum(drk[I],np.exp(-((d-r*1.05)/2.0)**2)*.95+np.clip(1.15-d/r,0,1)*.35)
rnd=lambda a,b,s=0:np.random.default_rng(50+s).uniform(a,b,M+1)[A]
f1=ff(70);f2=ff(26);f3=ff(10);fine=noise(.8)*.6+noise(1.7)*.5;run=ff(26,.5,3.);roll=noise(1.0,16)*.6+noise(2.2,40)*.6;blot=ff(40,p=.8);scr=noise(.7,10)
# every sheet: one flat tone, one rolling direction, its own shine. Little mottling; stains sit along the welds
tone=np.where(rnd(0,1,7)<.24,rnd(-.80,-.40),rnd(-.24,.20)); warm=rnd(0,1,1); old=rnd(0,1,2)**2; ori=rnd(0,1,3)>.42
rollv=noise(16,1.0)*.6+noise(40,2.2)*.6; scrv=noise(10,.7); long_=noise(1.6,90); longv=noise(90,1.6); R_=np.where(ori,roll,rollv); S_=np.where(ori,scr,scrv); G_=np.where(ori,long_,longv)
c=np.broadcast_to(lin((172,174,176)),(N,N,3))*np.exp(tone+f2*.022+fine*.035+R_*.050+G_*.045)[...,None]
kind=rnd(0,1,9)
c=c*np.where((kind<.26)[...,None],np.array(lin((178,170,157)))/lin((176,176,176)),1.)            # a few sheets gone tan with dust
c=c*np.where((kind>.955)[...,None],np.array(lin((150,136,122)))/lin((172,172,172)),1.)            # one or two rusted
c=mixc(c,lin((158,166,176)),((kind>.55)&(kind<.72))*.25)
c=mixc(c,lin((176,160,138)),sm(f1*.7+run*.5,.9,2.3)*.20)
c=mixc(c,lin((226,228,230)),sm(ff(20,1.8,.8),1.2,2.2)*.22)
c=mixc(c,lin((232,234,236)),sm(S_+f3*.25,2.2,2.9)*.50); c=mixc(c,lin((70,68,66)),sm(-S_+f2*.2,2.5,3.1)*.40)
seam=np.exp(-dist/.010); burn=np.exp(-(dist/.026)**1.1)
c=mixc(c,lin((104,78,58)),burn*np.clip(.20+.26*f2+.16*f3,0,.75)); c=mixc(c,lin((92,62,42)),sm(run*.6+f3*.4,.3,1.4)*np.exp(-dist/.045)*.50); c=mixc(c,lin((120,122,150)),np.exp(-((dist-.022)/.008)**2)*np.clip(.10+.16*f2,0,.3))
c*=(1-.82*np.exp(-(dist/.0036)**2))[...,None]; c=mixc(c,lin((44,34,28)),drk*.72); c=mixc(c,lin((172,158,140)),(hgt>.78)*.35)
Image.fromarray((enc(np.clip(c,0,1))*255+.5).clip(0,255).astype('uint8')).save('tex/hevhide_c.jpg',quality=91)
# bumps: weld dots stand up, each sheet is dished between its seams, edges step, dents
h=hgt*.0055+np.minimum(dist,.10)/.10*.004*(rnd(-.4,1.,4))+rnd(-.0008,.0008,5)+noise(95)*.0085+noise(38)*.0022+noise(14)*.00035-np.exp(-(dist/.004)**2)*.0012
h=h.reshape(1024,2,1024,2).mean((1,3)); g=HM/1024; k=1.9; gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*g)*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*g)*k; A2=A[::2,::2]; tl=lambda s:np.random.default_rng(90+s).normal(0,.10,M+1).clip(-.2,.2)[A2]; gx=gx+tl(1); gy=gy+tl(2); nz=1/np.sqrt(gx**2+gy**2+1)
Image.fromarray(((np.stack([-gx*nz,gy*nz,nz],-1)*.5+.5)*255+.5).clip(0,255).astype('uint8')).save('tex/hevhide_n.jpg',quality=92)
# plain sheets: burnt steel of the head, chipped white paint of the wings
n=512
def tile(base,nm,L):
    q=np.broadcast_to(lin(base),(n,n,3))*np.exp(noise(40,n=n)*.10+noise(9,n=n)*.07+noise(1.,n=n)*.05)[...,None]
    for col,k in L: q=mixc(q,lin(col),k)
    Image.fromarray((enc(np.clip(q,0,1))*255+.5).clip(0,255).astype('uint8')).save(nm,quality=88)
f=lambda s,ax=1,ay=1:(noise(s*ay,s*ax,n=n)+noise(s*ay/3,s*ax/3,n=n)*.6)/1.17
tile((156,154,152),'tex/hevplate_c.jpg',[((134,116,100),sm(f(34),.4,1.8)*.35),((196,190,182),sm(f(5,8),1.1,2.)*.45),((100,76,58),sm(f(12),1.6,2.4)*.45)])
tile((238,238,235),'tex/hevwhite_c.jpg',[((190,182,168),sm(f(40),.6,2.6)*.22),((150,140,126),sm(f(7,.7,3.),1.6,2.8)*.35),((96,82,70),sm(f(4)+f(30)*.4,2.6,3.2)*.6)])
