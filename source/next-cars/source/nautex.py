# The Nautilus's pictures, all generated: aged steel with patina and streaks, canvas, wood for the dash
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
rg=np.random.default_rng(33)
lin=lambda c:np.where(np.array(c)/255<=.04045,np.array(c)/255/12.92,((np.array(c)/255+.055)/1.055)**2.4); enc=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055)
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def noise(sy,sx=None,h=1024,w=None): m=gaussian_filter(rg.standard_normal((h,w or h)).astype('f4'),(sy,sx or sy),mode='wrap');return m/m.std()
def mix(c,col,k): return c+(np.array(col)-c)*np.clip(k,0,1)[...,None]
def save(c,f,q=88): Image.fromarray((enc(np.clip(c,0,1))*255+.5).clip(0,255).astype('uint8')).save(f'tex/{f}.jpg',quality=q)
def nor(h,g,f,k=1.): gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*g)*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*g)*k; nz=1/np.sqrt(gx**2+gy**2+1); Image.fromarray(((np.stack([-gx*nz,gy*nz,nz],-1)*.5+.5)*255+.5).clip(0,255).astype('uint8')).save(f'tex/{f}.jpg',quality=90)
# ---- steel, one tile is 1.6 m; down the picture is down the hull
N=1024; big=noise(70,60); mid=noise(24,20); sml=noise(7,6); fine=noise(1.1); brush=noise(.7,14); drip=noise(60,3.2); drip2=noise(110,1.6); swirl=noise(3,3)
a2=noise(40,44)*.8+noise(16,18)*.25; stroke=noise(2.2,20); s45=np.roll(noise(1.0,9),0)
runs=np.zeros((N,N)); yy,xx=np.mgrid[0:N,0:N]
for _ in range(34): # stains that start at a point and run down
    X0,Y0,W0,L0=rg.uniform(0,N),rg.uniform(0,N),rg.uniform(5,13),rg.uniform(50,190); dx=(xx-X0+N/2)%N-N/2; dy=(yy-Y0)%N; dx=dx+np.sin(dy*.03+X0)*3; runs=np.maximum(runs,np.exp(-(dx/(W0*(1-.55*dy/L0).clip(.1,1)))**2)*(dy<L0)*(1-dy/L0).clip(0,1)**.6*rg.uniform(.4,1))
runs*=.55+.45*sm(sml+fine*.4,-1,1)
c=np.broadcast_to(lin((170,160,146)),(N,N,3))*np.exp(big*.09+mid*.055+sml*.05+brush*.02+noise(1.6,1.6)*.045)[...,None]
c=mix(c,lin((168,128,80)),sm(big*.7+a2*.7+sml*.15,.1,2.4)*.55)               # golden brown bloom, very soft
c=mix(c,lin((118,82,62)),sm(-big*.6-noise(46,40)*.7+sml*.22,.5,2.4)*.42)      # red-brown, soft
c=mix(c,lin((104,68,72)),np.clip(runs,0,1)*.52)                               # reddish violet runs below the rivets
c=mix(c,lin((140,146,158)),sm(noise(34,30)+sml*.3,1.4,2.8)*.26)               # blue where it was hot
c=mix(c,lin((222,212,196)),sm(noise(1.2,1.2)*.4+noise(5,5)*.5+noise(26,24)*.8,1.5,2.8)*.30) # rubbed bright
ring=np.zeros((N,N))
for _ in range(20): X0,Y0,R0=rg.uniform(0,N),rg.uniform(0,N),rg.uniform(7,11); d=np.hypot((xx-X0+N/2)%N-N/2,(yy-Y0+N/2)%N-N/2); ring+=np.exp(-((d-R0)/1.8)**2)*.8+np.exp(-(d/R0/.7)**2)*.35
c=mix(c,lin((64,72,74)),np.clip(ring,0,1)*.7)                                 # spot weld marks
from PIL import ImageDraw
sc=Image.new('L',(2*N,2*N)); dr=ImageDraw.Draw(sc)
def stroke(x,y,an,L,br,wd=2,bend=0.): # drawn with wrap so the picture tiles
    P=[]; 
    for k in np.linspace(0,1,8): P.append((x+np.cos(an+bend*k)*L*k,y+np.sin(an+bend*k)*L*k))
    for ox in(-2*N,0,2*N):
        for oy in(-2*N,0,2*N): dr.line([(p[0]+ox,p[1]+oy) for p in P],fill=int(br),width=wd)
for _ in range(330): stroke(rg.uniform(0,2*N),rg.uniform(0,2*N),rg.uniform(0,6.28),rg.uniform(20,300)*rg.uniform(.3,1),rg.uniform(50,190),int(rg.integers(1,3)),rg.uniform(-.25,.25))
for _ in range(16): # places where something rubbed along: bundles of parallel scratches
    X0,Y0,an=rg.uniform(0,2*N),rg.uniform(0,2*N),rg.uniform(-.5,.5)
    for _ in range(26): stroke(X0+rg.normal(0,60),Y0+rg.normal(0,24),an+rg.normal(0,.05),rg.uniform(50,200),rg.uniform(40,130),1)
for _ in range(34): stroke(rg.uniform(0,2*N),rg.uniform(0,2*N),1.5708+rg.normal(0,.02),rg.uniform(100,520),rg.uniform(35,110),int(rg.integers(2,6))) # dried runs
c=mix(c,lin((228,220,206)),np.asarray(sc.resize((N,N),Image.LANCZOS)).astype(float)/255*1.25)
pit=sm(noise(1.7)+sml*.35,3.0,3.5); c=mix(c,lin((70,48,34)),pit*.7)
save(c,'nauhull_c'); h=mid*.0007+big*.0022+sml*.0002+brush*.00004-pit*.0004+noise(12,30)*.0004; nor(h[::2,::2],3.2/1024,'nauhull_n',.9)
# ---- canvas, 512, one tile 0.8 m
n=512; y,x=np.mgrid[0:n,0:n]/n; w=.5+.5*np.sin(x*6.2832*128)*np.sin(y*6.2832*128); c=np.broadcast_to(lin((196,178,150)),(n,n,3))*np.exp(noise(40,h=n)*.10+noise(9,h=n)*.06+w*.10+noise(.8,h=n)*.05)[...,None]; c=mix(c,lin((132,104,76)),sm(noise(26,h=n)+noise(6,h=n)*.4,.9,2.4)*.5); save(c,'naucanv_c',84)
# ---- oiled plywood for the dash and benches, 512
g=noise(2,60,h=n)*.6+noise(1,24,h=n)*.4; r=np.sin((y*7+noise(24,120,h=n)*.5)*6.28); c=np.broadcast_to(lin((158,98,56)),(n,n,3))*np.exp(g*.12+r*.12+noise(30,h=n)*.08)[...,None]; c=mix(c,lin((70,40,24)),sm(noise(3,40,h=n),1.4,2.6)*.6); save(c,'nauwood_c',86)
