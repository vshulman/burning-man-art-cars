import sys,numpy as np,OpenEXR
from PIL import Image
from scipy.ndimage import gaussian_filter as G
def agx(x):  # soft film curve with gentle desaturation of highlights
    L=x.max(-1,keepdims=True);a=np.clip((L-.8)/6,0,1)**.7;x=x*(1-.75*a)+x.mean(-1,keepdims=True)*.75*a+ (L*.10*a);x=x*.9
    return np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)
def go(n,night,exp=1.,haze=None,dens=None):
    f=OpenEXR.File(f'out/{n}.exr');ch={}
    for p in f.parts:
        for k,v in p.channels.items():ch[k]=v.pixels
    c=z=None
    for k,v in ch.items():
        if 'Combined' in k or k in('RGB','RGBA'):c=np.asarray(v)[...,:3].astype(np.float32) if v.ndim==3 else c
        if 'Depth' in k or k.endswith('.Z') or k=='Z':z=np.asarray(v).astype(np.float32)
    if c is None:
        g=lambda s:[np.asarray(v) for k,v in ch.items() if 'Combined' in k and k.endswith('.'+s)][0];c=np.stack([g('R'),g('G'),g('B')],-1).astype(np.float32)
    if z.ndim==3:z=z[...,0]
    z=np.where(z>9000,9000,z);H=np.array(haze or ((.020,.021,.034) if night else (.74,.44,.26)),np.float32);d=dens or (5200 if night else 3600);a=(1-np.exp(-z/d))[...,None]*(z<5400)[...,None];c=c*(1-a)+H*a
    c*=exp;c=np.nan_to_num(c);s=c.shape[1]/1600;b=np.clip(c,0,14)
    if night:br=np.maximum(b-.35,0);c=c*.94+.10*G(br,(3*s,3*s,0))+.07*G(br,(12*s,12*s,0))+.055*G(br,(45*s,45*s,0))
    else:br=np.maximum(b-1.,0);c=c+.05*G(br,(8*s,8*s,0))+.04*G(br,(50*s,50*s,0))
    o=agx(c);o=np.where(o<.0031308,o*12.92,1.055*np.maximum(o,1e-6)**(1/2.4)-.055);h,w=o.shape[:2];y,x=np.mgrid[0:h,0:w];v=1-.22*(((x/w-.5)**2+(y/h-.5)**2)*2)
    o=o*v[...,None]+np.random.default_rng(1).normal(0,.004,(h,w,1));Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)).save(f'out/{n}.jpg',quality=93)
if __name__=='__main__':go(sys.argv[1],int(sys.argv[2]),float(sys.argv[3]) if len(sys.argv)>3 else 1.)
