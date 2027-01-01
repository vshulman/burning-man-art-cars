# the two pictures only the Moth uses: hammered, polished sheet steel (moth) and the same sheet with rolled wire scrolls welded on (scroll). Drawn from scratch, no photo pixels
import numpy as np,scipy.ndimage as nd,math,random,sys
from PIL import Image,ImageDraw
N=1024
src=open('source/art-closeup/source/texlib.py').read();i=src.index('def nor(');exec(src[i:src.index('def tank(')])
srgb=lambda c:np.where(c<.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
def save(n,c,h,k,ro):
    nn=nor(h,k);nn[...,1]=1-nn[...,1];Image.fromarray((np.clip(srgb(c),0,1)*255+.5).astype(np.uint8)).save(f'tex/{n}_a.png');b=np.dstack([nn[...,0],nn[...,1],ro]);Image.fromarray((np.clip(b,0,1)*255+.5).astype(np.uint8)).save(f'tex/{n}_b.png');print(n,c.mean((0,1)).round(3),'rough',ro.mean().round(2))
def base(seed,dent=1.):
    a=noise(46,seed);b=noise(21,seed+1);c=noise(9,seed+2);h=(a*9+b*3.4*np.clip(.6+.5*a,0,1.4)+c*.55)*dent      # hammer blows, broad and small
    fine=noise(1.0,seed+3,(.6,7))*.05+noise(.8,seed+4,(8,.6))*.04                                               # grinder lines both ways
    stain=noise(30,seed+5)*.5+noise(8,seed+6)*.5;pit=np.clip(noise(1.5,seed+7)-2.1,0,1.2)
    return h,fine,stain,pit
def moth():
    h,f,s,p=base(3);v=.60*(1-.07*np.clip(s,-1,2))*(1-.35*p);warm=np.clip(.25+.4*noise(34,15),0,1)[...,None];c=v[...,None]*(np.array([1.0,.985,.955])*(1-warm)+np.array([1.0,.95,.87])*warm)
    save('moth',c,h+f*3-p*1.2,.46,np.clip(.20+.035*s+.25*p+.03*np.abs(f)*10,.12,.7))
def scroll():
    S=2;M=N*S;R=random.Random(4);im=Image.new('L',(M,M));d=ImageDraw.Draw(im);im2=Image.new('L',(M,M));d2=ImageDraw.Draw(im2);C=[]
    def line(D,P,w):
        for ox in(-M,0,M):
            for oy in(-M,0,M):
                Q=[(x+ox,y+oy) for x,y in P]
                if max(q[0] for q in Q)<-40 or min(q[0] for q in Q)>M+40 or max(q[1] for q in Q)<-40 or min(q[1] for q in Q)>M+40:continue
                D.line(Q,fill=255,width=int(w),joint='curve')
                for x,y in(Q[0],Q[-1]):D.ellipse([x-w/2,y-w/2,x+w/2,y+w/2],fill=255)
    def dot(D,x,y,r):
        for ox in(-M,0,M):
            for oy in(-M,0,M):D.ellipse([x+ox-r,y+oy-r,x+ox+r,y+oy+r],fill=255)
    wd=lambda a,b:min(abs(a-b),M-abs(a-b))
    for q0,tries in((.118,500),(.088,900),(.062,1600),(.040,2600),(.024,3600)):
        for _ in range(tries):
            x,y,q=R.uniform(0,M),R.uniform(0,M),M*q0*R.uniform(.88,1.1)
            if all(math.hypot(wd(x,X),wd(y,Y))>(q+Q)*.96 for X,Y,Q in C):C.append((x,y,q))
    for x,y,q in C:
        w=max(13,min(25,q*.115));tu=R.choice((-1,1));a0=R.uniform(0,2*math.pi);tr=1.75 if q>M*.05 else 1.2;P=[]
        for i in range(90):t=i/89;r=q*(.16+.80*t**.9);g=a0+tu*(1-t)*2*math.pi*tr;P.append((x+r*math.cos(g),y+r*math.sin(g)))
        gx,gy=math.cos(a0-tu*math.pi/2),math.sin(a0-tu*math.pi/2);L=q*R.uniform(.5,.95);ex,ey=P[-1]   # the tail runs on and bends back
        P+=[(ex+gx*L*t+math.cos(a0)*L*.55*t*t,ey+gy*L*t+math.sin(a0)*L*.55*t*t) for t in np.linspace(.1,1,10)]
        line(d,P,w);dot(d2,P[0][0],P[0][1],w*1.05)
        if q>M*.055:  # a short twig inside the larger ones
            g=a0+tu*-2.2;r=q*.80;line(d,[(x+r*(1-t*.45)*math.cos(g+t*.9*tu),y+r*(1-t*.45)*math.sin(g+t*.9*tu)) for t in np.linspace(0,1,9)],w*.8)
    a=np.asarray(im,np.float32)/255;b=np.asarray(im2,np.float32)/255;pad=40
    def round_(m):  # height of a round wire from the distance to its edge
        q=np.pad(m>.5,pad,mode='wrap');e=nd.distance_transform_edt(q)[pad:-pad,pad:-pad];mx=nd.maximum_filter(e,25,mode='wrap');mx=np.maximum(mx,1);t=np.clip(e/mx,0,1);return np.sqrt(np.clip(1-(1-t)**2,0,1))*mx
    z=np.maximum(round_(a),round_(b)*1.25);z=z.reshape(N,S,N,S).mean((1,3))/S;m=np.clip(z/2.0,0,1)
    h,f,s,p=base(23,.55);near=np.clip(nd.gaussian_filter(m,5,mode='wrap')*1.9-.15,0,1)*(1-m);v=.58*(1-.07*s)*(1-.86*near)*(1-.3*p);v=v*(1-m)+.47*(1-.06*s)*m
    bead=noise(3,40)*.35*m;c=v[...,None]*np.array([1.0,.975,.93]);save('scroll',c,h*.8+z*1.35+bead+f*2,.42,np.clip(.25+.30*near+.03*s,.14,.75))
moth();scroll()
