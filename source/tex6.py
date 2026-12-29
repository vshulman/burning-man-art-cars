exec(open('tex.py').read().split('# copper patina')[0])
from PIL import ImageDraw,ImageFilter
b=noise(1.5,1,60,seed=41); m=noise(1.1,4,200,seed=42); s=noise(1.5,1,160,ax=.5,ay=2.2,seed=43); g=noise(.4,60,512,seed=44)
Y,X=np.mgrid[:N,:N]/N
# carved face: airbrushed flames that hold eyes. u runs back from the nose, v up
w1=noise(2.0,1,30,seed=45); w2=noise(1.8,1,40,seed=46)
u=X*9+w1*.55; v=Y*5+w2*.45
def tongues(u,v,k): # licks that sweep back and taper
    q=v*1.0+.9*np.sin(u*.8+k)+.35*np.sin(u*2.3+k*2); f=q-np.floor(q); L=.5+.5*np.sin(u*1.25+np.floor(q)*2.4+k); h=np.abs(f-.5)*2; return L*1.15-h-.15*np.sin(u*5.5+f*6+k*3)
fl=np.maximum(tongues(u,v,.4),tongues(u*1.3+3,v*1.4+.5,2.1)-.18)-.17
c=np.ones((N,N,3))*lin('3b2416'); c=mix(c,lin('5e3b22'),ss(-.6,1.5,s)*.7); c=mix(c,lin('24150e'),ss(.6,2,-s+.3*m)*.6)
c=mix(c,lin('7a1f0c'),ss(-.02,.10,fl)); c=mix(c,lin('c4460f'),ss(.08,.24,fl)); c=mix(c,lin('ee9a1c'),ss(.22,.42,fl)); c=mix(c,lin('ffd84a'),ss(.42,.72,fl)); c=mix(c,lin('fbeaa0'),ss(.85,1.1,fl)*.6)
im=Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)); d=ImageDraw.Draw(im)
def eye(x,y,r,a):
    co,si=math.cos(a),math.sin(a); P=lambda px,py:(x+(px*co-py*si)*r,y+(px*si+py*co)*r*1.7)
    al=[P(t,-.42*math.sin(math.pi*(t+1)/2)) for t in np.linspace(-1,1,20)]+[P(t,.34*math.sin(math.pi*(t+1)/2)) for t in np.linspace(1,-1,20)]
    d.polygon([((px-x)*1.35+x,(py-y)*1.45+y) for px,py in al],fill=(120,26,10)); d.polygon(al,fill=(250,214,90)); 
    for q,cl in((.40,(150,30,12)),(.28,(236,110,24)),(.15,(20,8,6))): d.ellipse([x-q*r,y-q*r*1.7,x+q*r,y+q*r*1.7],fill=cl)
import math
for x,y,r,a in((300,180,62,.1),(560,150,58,-.12),(820,190,50,.15),(420,560,70,.45),(330,800,66,-.35),(660,700,62,.3),(120,470,48,1.0),(880,560,52,-.4)): eye(x,y,r,a)
im.filter(ImageFilter.GaussianBlur(1.2)).save('tex/face_c.jpg',quality=88)
save('face_n.jpg',nrm(s*.9+noise(1.9,1,30,seed=47)*3+.2*g,.04),86)
# flower of life
S=1024; im=Image.new('RGB',(S,S),(92,48,30)); d=ImageDraw.Draw(im); r=S*.155; h=r*math.sqrt(3)/2
for j in range(-7,8):
    for i in range(-7,8):
        cx=S/2+(i+.5*(j%2))*r; cy=S/2+j*h; d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=(214,176,140),width=6)
im=im.filter(ImageFilter.GaussianBlur(1.3)); a=np.asarray(im)/255.; a=a*(1+.06*s+.05*g)[...,None]; q=np.hypot(X-.5,Y-.5); a=mix(a,np.array([.22,.11,.07]),ss(.468,.485,q)); save('disc_c.jpg',a,88)
# yarn mandala
th=np.arctan2(Y-.5,X-.5); q=np.hypot(X-.5,Y-.5)*2; star=q*(1+.17*np.cos(8*th)*ss(.05,.5,q)*(1-ss(.55,.9,q))); oct_=q*np.cos((th+np.pi/12)%(np.pi/6)-np.pi/12)/np.cos(np.pi/12); k=np.where(q>.72,oct_,star)
cols=['151515','1b4f8c','1c93a8','30b9b0','1f7a5c','f5cf3a','f3a01f','ea6a1a','f7d352','e8481c','d11f3c','f28a1d','c5164e','e63b6a','a8142f','d9481e']; n=len(cols); i=np.clip((k*n/.98).astype(int),0,n-1); c=np.array([lin(x) for x in cols])[i]
c=c*(1+.10*np.sin(k*420)+.05*g)[...,None]; c=mix(c,np.array([.12,.07,.05]),ss(.97,.985,q)); save('mandala_c.jpg',c,90)
