# pulpots: a patchwork of old aluminium cookware riveted over each other (plates, muffin tins, trays, lids, graters, cake moulds). Drawn here, no photo pixels. One tile is about 0.9 m
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
n=1536; rs=np.random.RandomState(8); yy,xx=np.mgrid[0:n,0:n].astype(np.float32); G=lambda a,s:gf(a,s,mode='wrap')
def noise(s): q=G(rs.normal(size=(n,n)).astype(np.float32),s); return q/q.std()
ham=noise(9); dent=np.maximum(0,-ham)*1.0; fine=noise(1.2); big=noise(60)
H=dent*5.0; C=np.ones((n,n,3),np.float32)*np.array([.70,.69,.665]); HO=np.zeros((n,n),np.float32); 
def put(cx,cy,a,f,base,tint,rivets=()):
    """f(x,y) in px -> (inside 0..1, height)"""
    global H,C,HO
    c,s=np.cos(a),np.sin(a); dx=(xx-cx+n/2)%n-n/2; dy=(yy-cy+n/2)%n-n/2; x=dx*c+dy*s; y=-dx*s+dy*c; m,h,hole=f(x,y); m=m.astype(np.float32)
    sh=np.clip(G(m,7)*1.9,0,1)*(1-m); C*=(1-.62*sh)[...,None]; H=np.where(m>0,base+h+H*.06,H); C=np.where(m[...,None]>0,np.array(tint,np.float32)*(1+.014*fine[...,None]),C); HO=np.where(m>0,hole,HO)
    for rx,ry in rivets:
        r=np.hypot(x-rx,y-ry); H=H+np.where(r<7,np.sqrt(np.maximum(0,49-r*r))*1.1,0); ring=(r>=7)&(r<10.5); C*=np.where(ring,.55,1)[...,None]
Z=lambda x:np.zeros_like(x)
def plate(R,cuts=0):
    def f(x,y):
        r=np.hypot(x,y); m=r<R; h=10*np.clip((r-R*.66)/(R*.10),0,1)+5*np.clip((r-R*.93)/(R*.05),0,1)
        if cuts:
            w=np.minimum(np.abs(y),np.where(x>0,np.abs(x-0)*9+np.abs(y)*0+1e3*(y<0),1e3)); h+=9*np.exp(-(np.abs(y)/9)**2)*(r<R*.66)+9*np.exp(-(np.abs(x)/9)**2)*(r<R*.66)*(y>0)
        else: h+=2.5*(np.sin(r/R*34)>.55)*(r<R*.5)
        return m,h,Z(x)
    return f,[(R*.84*np.cos(t),R*.84*np.sin(t)) for t in (.5,2.6,4.7)]
def lid(R):
    def f(x,y): r=np.hypot(x,y); return r<R,26*np.sqrt(np.maximum(0,1-(r/R)**2))+14*(r<R*.16)+4*(np.abs(r-R*.82)<5),Z(x)
    return f,[]
def mould(R,k):
    def f(x,y): r=np.hypot(x,y); t=np.arctan2(y,x); e=R*(1+.035*np.cos(k*t)); return r<e,10*np.abs(np.cos(k*t/2))*np.clip((r-R*.42)/(R*.2),0,1)+16*np.exp(-((r-R*.40)/(R*.10))**2),(r<R*.16).astype(np.float32)
    return f,[]
def rect(w,h_,rad,kind):
    def f(x,y):
        q=np.hypot(np.maximum(np.abs(x)-w+rad,0),np.maximum(np.abs(y)-h_+rad,0)); m=(q<rad)&(np.abs(x)<w)&(np.abs(y)<h_); ed=np.minimum(rad-q,np.minimum(w-np.abs(x),h_-np.abs(y))); h=6*np.exp(-(ed/6)**2); o=Z(x)
        if kind=='tin':
            k=max(1,round(w/62)); l=max(1,round(h_/62)); px,py=2*w*.92/k/1,2*h_*.92/l; u=(x/px+(.5 if k%2==0 else 0)); v=(y/py+(.5 if l%2==0 else 0)); u=(u-np.round(u))*px; v=(v-np.round(v))*py; r=np.hypot(u,v); R=min(px,py)*.43; ins=(np.abs(x)<w*.92)&(np.abs(y)<h_*.92); h=h+ins*30*np.clip((R-r)/(R*.28),0,1)**.7-ins*3*(r<R*.5)
        if kind=='corr': h=h+7*np.sin(x/9.)
        if kind=='perf': u=(x/26+.5*(np.round(y/22)%2)); u=(u-np.round(u))*26; v=(y/22-np.round(y/22))*22; o=((np.hypot(u,v)<6.5)&(ed>16)).astype(np.float32)
        if kind=='grate': v=(y/24-np.round(y/24))*24; o=((np.abs(v)<5)&(np.abs(x)<w*.74)&(ed>12)).astype(np.float32); h=h+4*np.exp(-((np.abs(v)-8)/3)**2)*(np.abs(x)<w*.78)
        if kind=='ham': h=h+dent*5.5
        if kind=='press': h=h+8*((np.hypot(x/w/.66,y/h_/.60)<1))+5*((np.hypot(x/w/.40,y/h_/.34)<1))
        return m,h,o
    return f,[(sx*(w-15),sy*(h_-15)) for sx in(-1,1) for sy in(-1,1)]+([(0,h_-15),(0,15-h_)] if w>110 else [])
T=lambda:np.array([.72,.71,.685])*rs.uniform(.84,1.18)*np.array([1,1-rs.uniform(0,.015),1-rs.uniform(0,.06)])
kinds=['ham','corr','press','perf','ham','grate','tin','ham','corr','press']
P0=[((a+rs.uniform(.1,.9))*n/6,(b+rs.uniform(.1,.9))*n/6) for a in range(6) for b in range(6)]; rs.shuffle(P0)
for i in range(46):
    f,r=rect(rs.uniform(110,215),rs.uniform(80,150),rs.uniform(8,34),kinds[i%10]); put(*(P0[i] if i<36 else rs.rand(2)*n),rs.choice([0,np.pi/2])+rs.normal(0,.22),f,rs.uniform(6,22),T(),r)
for i in range(30):
    k=i%5; R=rs.uniform(70,150); f,r=plate(R) if k in(0,3) else plate(R,1) if k==1 else lid(R*.62) if k==2 else mould(R*.72,rs.choice([12,16,20])); put(*(rs.rand(2)*n),rs.uniform(0,6.3),f,rs.uniform(14,30),T(),r)
for i in range(7): f,r=rect(rs.choice([68,128]),128,20,'tin'); put(*(rs.rand(2)*n),rs.normal(0,.5),f,24,T(),r)
H=H+.35*fine; C*=(1-.10*np.clip(big,0,2))[...,None]; cav=np.clip((G(H,10)-H)/12,0,1); C*=(1-.45*cav)[...,None]; C+=(cav*.10)[...,None]*np.array([.60,.50,.38]); C*=(1-.93*HO)[...,None]
st=np.clip(noise(5)*.5+noise(22)*.7-1.1,0,1); C=C*(1-.35*st[...,None])+.35*st[...,None]*np.array([.42,.33,.22])
H-=HO*10; H=G(H,1.1); gx=(np.roll(H,-1,1)-np.roll(H,1,1))/2; gy=(np.roll(H,-1,0)-np.roll(H,1,0))/2; k=.42; N=np.stack([-gx*k,gy*k,np.ones_like(H)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)
s=1024; Image.fromarray((np.clip(C,0,1)**(1/1.15)*255).astype('uint8')).resize((s,s),3).save('tex/pulpots_c.jpg',quality=92); Image.fromarray(((N*.5+.5)*255).astype('uint8')).resize((s,s),3).save('tex/pulpots_n.jpg',quality=93)
a=Image.new('RGB',(1600,800)); a.paste(Image.open('tex/pulpots_c.jpg').resize((800,800)),(0,0)); a.paste(Image.open('tex/pulpots_n.jpg').resize((800,800)),(800,0)); a.save('/tmp/g.jpg')

# the poster on the side: a dark octopus in a fan of flames, our own drawing
from PIL import ImageDraw,ImageFont
W,Hh=320,416; im=Image.new('RGB',(W*3,Hh*3),(18,14,13)); d=ImageDraw.Draw(im); S=3; d.rectangle((14*S,14*S,(W-14)*S,330*S),fill=(226,104,24)); cx,cy=W/2*S,236*S
for k,(R,c) in enumerate(((250,(240,140,34)),(205,(250,190,70)),(150,(60,140,160)),(112,(30,74,100)))):
    for i in range(17):
        a=np.pi*(i/16); w=.085; p=[(cx,cy)]+[(cx+np.cos(a+u)*r*S,cy-np.sin(a+u)*r*S) for u,r in((-w,R*.55),(-w*.9,R*.72),(0.02,R),(w*.9,R*.72),(w,R*.55))]; p=[(min(max(x,16*S),(W-16)*S),min(max(y,16*S),328*S)) for x,y in p]; d.polygon(p,fill=c)
d.ellipse((cx-44*S,cy-150*S,cx+44*S,cy-40*S),fill=(24,16,16)); d.polygon([(cx-30*S,cy-60*S),(cx+30*S,cy-60*S),(cx+52*S,cy+6*S),(cx-52*S,cy+6*S)],fill=(24,16,16))
for s_ in(-1,1):
    d.ellipse((cx+s_*18*S-11*S,cy-114*S,cx+s_*18*S+11*S,cy-92*S),fill=(250,210,120)); d.ellipse((cx+s_*18*S-4*S,cy-107*S,cx+s_*18*S+4*S,cy-99*S),fill=(20,10,10))
    for j,(dx,up) in enumerate(((52,40),(82,72),(112,104))):
        P=[(cx+s_*(20+(dx-20)*t)*S,cy+(0+52*np.sin(t*np.pi*.62)-up*max(0,t-.62)/.38)*S) for t in np.linspace(0,1,200)]
        for q,(x,y) in enumerate(P): r=(11-7*q/200)*S; d.ellipse((x-r,y-r,x+r,y+r),fill=(24,16,16))
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',29*S); d.text((cx,360*S),'EL PULPO',font=F,fill=(232,140,50),anchor='mm'); d.text((cx,390*S),'MECANICO',font=F,fill=(232,140,50),anchor='mm')
im=im.resize((W,Hh),3); q=np.asarray(im).astype(np.float32); q*=(1-.10*np.clip(gf(rs.normal(size=(Hh,W)),9)*30,0,1.5))[...,None]; q+=10; Image.fromarray(np.clip(q,0,255).astype('uint8')).save('tex/pulpost_c.jpg',quality=90); im.save('/tmp/p.jpg')
