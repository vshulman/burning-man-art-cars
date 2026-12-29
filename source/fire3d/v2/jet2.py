# Continuous propane jet, solved in 3D on a GPU. usage: jet.py seed frames  -> /w/jet<seed>.npz (heat, fuel volumes at 48x48x128) and preview png
import torch,numpy as np,sys,time,math,os
import torch.nn.functional as Fn
seed=int(sys.argv[1]);FR=int(sys.argv[2]);E=lambda k,d:float(os.environ.get(k,d))
torch.manual_seed(seed);dev='cuda';nx=int(E('NX',192));nz=nx*21//8;Q=nx/128;W=E('W',2.6);dx=W/nx;H=nz*dx;S=(nx,nx,nz)
fps=30;sub=int(E('SUB',5));dt=1/fps/sub
Z=lambda:torch.zeros(S,device=dev)
x=(torch.arange(nx,device=dev)-nx/2+.5)*dx;z=(torch.arange(nz,device=dev)+.5)*dx
X,Y,ZZ=torch.meshgrid(x,x,z,indexing='ij');R=torch.hypot(X,Y)
I=torch.stack(torch.meshgrid(*[torch.arange(n,device=dev,dtype=torch.float32) for n in S],indexing='ij'))
kx=2*math.pi*torch.fft.fftfreq(nx,device=dev)[:,None,None];ky=kx.reshape(1,nx,1);kz=2*math.pi*torch.fft.rfftfreq(nz,device=dev)[None,None,:]
sx,sy,sz=torch.sin(kx),torch.sin(ky),torch.sin(kz);k2=sx**2+sy**2+sz**2;k2[k2<1e-9]=1e9
FL=torch.exp(-2.*((kx.abs()/math.pi)**8+(ky.abs()/math.pi)**8+(kz.abs()/math.pi)**8))
nrm=torch.tensor([2/(n-1) for n in S],device=dev).view(3,1,1,1)
def samp(q,p): # q (C,nx,ny,nz) p index coords (3,...)
    g=(p*nrm-1)[[2,1,0]].permute(1,2,3,0)[None];return Fn.grid_sample(q[None],g,mode='bilinear',padding_mode='border',align_corners=True)[0]
def adv(q,V,s):
    pb=I-V*s;a=samp(q,pb);b=samp(a,I+V*s);r=a+.5*(q-b)
    # keep each cell inside the range of the gas it came from
    lo=samp(-Fn.max_pool3d(-q[None],3,1,1)[0],pb);hi=samp(Fn.max_pool3d(q[None],3,1,1)[0],pb);return torch.minimum(torch.maximum(r,lo),hi)
def proj(V,div):
    f=[torch.fft.rfftn(V[i])*FL for i in range(3)];p=(1j*(sx*f[0]+sy*f[1]+sz*f[2])-torch.fft.rfftn(div*dx))/(-k2)
    return torch.stack([torch.fft.irfftn(f[i]-1j*k*p,s=S) for i,k in enumerate((sx,sy,sz))])
gr=lambda q,a:(torch.roll(q,-1,a)-torch.roll(q,1,a))*.5
e1=torch.minimum(torch.arange(nx,device=dev),nx-1-torch.arange(nx,device=dev))/(nx*.05);e1=e1.clamp(0,1)
damp=e1[:,None,None]*e1[None,:,None]*((nz-1-torch.arange(nz,device=dev))/(nz*.05)).clamp(0,1)*(torch.arange(nz,device=dev)/3.).clamp(0,1)
def noise(sc,c=3):
    n=[max(4,int(s/(sc*Q))+2) for s in S];return Fn.interpolate(torch.randn(1,c,*n,device=dev),size=S,mode='trilinear')[0]
ramp=lambda a,b,q:(lambda t:t*t*(3-2*t))(((q-a)/(b-a)).clamp(0,1))
V=torch.zeros(3,*S,device=dev);C=torch.zeros(4,*S,device=dev) # F,T,age,patchiness
C[3]=(noise(12.,1)[0]*.8+noise(5.,1)[0]*.6+.6)
V0,RN,TU,BU,DV,CO,CONF=E('V0',13),E('RN',.10),E('TU',26),E('BU',11),E('DV',2.6),E('CO',1.15),E('CF',.45)
A0,A1=E('A0',.30),E('A1',1.0);out=[];vel=[];t=0.;t0=time.time();ph=np.random.default_rng(seed).uniform(0,6.28,8)
for fr in range(FR):
    for ss in range(sub):
        q=adv(torch.cat([V,C]),V,dt/dx);V,C=q[:3],q[3:]
        F,T,A,CN=C
        # the valve opens fast; the jet then breathes and wanders a little
        am=min(1,t/.06)*(.92+.16*math.sin(t*21+ph[0])+.10*math.sin(t*37+ph[1]));tl=[1.3*math.sin(t*11+ph[2+i])+.9*math.sin(t*23+ph[4+i]) for i in range(2)]
        j=(R<RN)&(ZZ<.22)&(ZZ>.05);r1=torch.randn(2)*1.2
        F=torch.where(j,torch.ones_like(F),F);T=torch.where(j,torch.full_like(T,.4),T);A=torch.where(j,torch.zeros_like(A),A);CN=torch.where(j,.6+noise(3.,1)[0]*.7,CN)
        V=torch.stack([torch.where(j,torch.full_like(F,tl[0]+float(r1[0])),V[0]),torch.where(j,torch.full_like(F,tl[1]+float(r1[1])),V[1]),torch.where(j,torch.full_like(F,V0*am),V[2])])
        b=torch.minimum(F,F*(1.0+8.*(1-F).clamp(0,1)**2)*dt);F=F-b;T=(T+b*2.6).clamp(max=1.9)
        T=(T-dt*CO*(.5+.7*T**3+1.3*(1-3*F).clamp(0,1)*CN.clamp(0,2.4))*T-dt*.14).clamp(min=0);A=A+dt
        V[2]+=dt*T*BU
        w=torch.stack([gr(V[2],1)-gr(V[1],2),gr(V[0],2)-gr(V[2],0),gr(V[1],0)-gr(V[0],1)]);m=w.norm(dim=0);g=torch.stack([gr(m,i) for i in range(3)]);g=g/(g.norm(dim=0)+1e-5)
        V=V+torch.cross(g,w,dim=0)*(dt*CONF/(dx*Q)*(T*2).clamp(0,1))
        if ss%2==0: V=V+noise([2.6,5.,9.][(fr+ss)%3])*((T*1.5).clamp(0,1)*dt*2*TU)
        V=proj(V*damp,b/dt*DV)*damp;C=torch.stack([F,T,A,CN])*torch.stack([damp,damp,torch.ones_like(damp),torch.ones_like(damp)]);t+=dt
    # what the page stores: heat 0..1, box filtered to 48x48x128 over the middle 2.4 m x 6.4 m
    o=Fn.interpolate(torch.stack([(C[1]/1.7).clamp(0,1),C[0]])[None],size=(115,115,316),mode='area')[0][:1,9:105,9:105,:240];out.append(o.half().cpu().numpy())
    hot=(C[1]>.25).float();vel.append(((V[2]*hot).sum((0,1))/(hot.sum((0,1))+1e-3)).cpu().numpy())
    if fr%15==0: print(fr,'%.0fs'%(time.time()-t0),'top %.2f'%float((ZZ*(C[1]>.3)).max()),'vmax %.1f'%float(V[2].max()),flush=True)
    if fr%10==9:
        T=C[1];d=ramp(A0,A0+.18,T);h=ramp(.3,1.35,T);den=d*(1.2+2.2*h);ext=torch.exp(-torch.cumsum(den,1)*dx*1.6);em=den*ext*dx*(.12+2.4*h**1.6)
        im=torch.stack([em.sum(1),(em*(.22+.42*h)).sum(1),(em*(.02+.2*h**2)).sum(1)],-1);im=(1-torch.exp(-im*3.2))**(1/2.2);out_im=(im.permute(1,0,2).flip(0)*255).byte().cpu().numpy()
        try: strip.append(out_im)
        except NameError: strip=[out_im]
from PIL import Image;Image.fromarray(np.concatenate(strip,1)).save(f'/w/hi{seed}.jpg',quality=90)
np.savez_compressed(f'/w/hi{seed}.npz',o=np.array(out),v=np.array(vel),H=H,W=W);print('done %.0fs'%(time.time()-t0),H)
