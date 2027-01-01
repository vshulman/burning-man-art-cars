# worn yellow lorry paint (drawn white, tinted per part): dust in the hollows, runs, small chips with a rusty rim
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
r=np.random.default_rng(3); N=1024; f=lambda a,b=None:(lambda n:n/n.std())(G(r.normal(size=(N,N)),(a,b or a),mode='wrap'))
c=np.ones((N,N,3))*228.; c*=(1+.022*f(50)+.014*f(9)+.010*f(40,2)+.008*f(1))[...,None]
d=np.clip(.16+.10*f(60)+.05*f(14)+.03*f(3),0,.45)[...,None]; c=c*(1-d)+np.array([205,196,180.])*d
run=np.clip(f(70,2.2)-1.9,0,1.5)[...,None]*.16*np.clip(f(90)*.5+.5,0,1)[...,None]; c=c*(1-run)+np.array([120,78,48.])*run
n=f(2.3)+.65*f(38); ch=np.clip((n-3.15)*4,0,1)[...,None]; rim=np.clip((G(np.clip((n-3.0)*4,0,1),2.5))*1.6,0,1)[...,None]*.5
c=c*(1-rim)+np.array([150,104,70.])*rim; c=c*(1-ch)+np.array([78,50,38.])*ch
s=np.zeros((N,N)) # fine scratches
for _ in range(120):
    x,y=r.uniform(0,N,2); a=r.normal(0,.35); L=int(r.uniform(15,110)); t=np.arange(L); s[((y+t*np.sin(a))%N).astype(int),((x+t*np.cos(a))%N).astype(int)]=r.uniform(.3,1)
s=G(s,.6)[...,None]*.45; c=c*(1-s)+np.array([246,240,226.])*s
Image.fromarray(np.clip(c,0,255).astype('uint8')).save('tex/rbwpaint_c.jpg',quality=90)
h=-ch[...,0]*1.2+.25*f(1.2)+1.1*f(16); gy,gx=np.gradient(G(h,.7)); q=np.dstack([-gx*.35,gy*.35,np.ones((N,N))]); q/=np.linalg.norm(q,axis=2,keepdims=True); Image.fromarray(((q*.5+.5)*255).astype('uint8')).resize((512,512),1).save('tex/rbwpaint_n.jpg',quality=90)
