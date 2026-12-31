from herolib import *
from polys import SH
# HYBYCOZO: the plates are flat, their pattern comes from a distance picture (hy_sdf.py). Real shapes here: the folded edges, the screws, the lamp
b=H();b.raw=True;PL=[('trunc',0,-1.6),('dodeca',-5.0,2.6),('icosa',5.2,2.0)];TL={'hex':(0,0),'sq':(1,0),'tri':(0,1),'pent':(1,1)};ID={'hex':0,'sq':1,'tri':2,'pent':3};out=[];cen=[]
for q,(name,X,Y) in enumerate(PL):
    fs,h=SH(name);o=V((X,Y,h+.03));cen.append((X,h+.03,-Y))
    for c,n,u,v,r,k in fs:
        N={'hex':6,'sq':4,'pent':5,'tri':3}[k];dist=float(np.dot(c,n));out.append((n[0],n[2],-n[1],dist,u[0],u[2],-u[1],ID[k]*2+r))
        c,u,v,n=V(c),V(u),V(v),V(n);an=[pi/2+2*pi*i/N for i in range(N)];p=[c+(u*math.cos(a)+v*math.sin(a))*r for a in an]
        uv=lambda x,y:((TL[k][0]+(x/1.02+1)/2)/2,(TL[k][1]+(1-y/1.02)/2)/2)
        b.pv=(q/2,ID[k]/3,0,1);b.tint=(.62,.47,.27);z=1
        b.add('laser',[o+c]+[o+c+(w-c)*z for w in p],[(0,i+1,(i+1)%N+1) for i in range(N)],[uv(0,0)]+[uv(z*math.cos(a),z*math.sin(a)) for a in an],False,[n]*(N+1));b.pv=(1,1,1,1)
        ap=r*math.cos(pi/N);L=(p[1]-p[0]).length
        for i in range(N):
            p0,p1=p[i],p[(i+1)%N];m=((p0+p1)/2-c).normalized();e=(p1-p0).normalized()
            # the strip each plate is screwed to, along the inside of the edge
            a0,a1=o+p0-n*.004+e*.03-m*.004,o+p1-n*.004-e*.03-m*.004;b.tint=(.42,.33,.21);w=.045
            for x0,x1,s in((a0-n*.001,a1-n*.001,m),):
                f0,f1=x0-s*w,x1-s*w;b.add('strip',[x0,x1,f1+e*-.02,f0+e*.02],[(0,1,2,3)],[(0,0),(L,0),(L,w),(0,w)],False);d=-n*.004;b.add('strip',[x0+d,x1+d,f1-e*.02+d,f0+e*.02+d],[(3,2,1,0)],[(0,0),(L,0),(L,w),(0,w)],False);b.add('strip',[f0+e*.02,f1-e*.02,f1-e*.02+d,f0+e*.02+d],[(0,1,2,3)],[(0,0),(L,0),(L,.01),(0,.01)],False)
            q0,q1=o+p0-(p0*1).normalized()*.0085,o+p1-(p1*1).normalized()*.0085;b.tint=(.20,.155,.10);b.tube('strip',[q0,q1],.0062,5)
            b.tint=(.66,.54,.36)
            for t in(.075,.5,.925):
                g=o+p0.lerp(p1,t)-m*.028;b.lathe('screw',g,n,[(0,.0125),(.0035,.0115),(.0058,.0065),(.0062,0)],14)
                b.lathe('screw',g-n*.009,-n,[(0,.0095),(.007,.0095),(.007,0)],6)
    # the lamp: a bright bulb on a thin stand from the bottom plate to the middle
    b.tint=(.10,.10,.10);b.tube('blk',[o-V((0,0,h-.03)),o-V((0,0,.10))],.011,8);b.lathe('blk',o-V((0,0,h-.02)),(0,0,1),[(0,.11),(.012,.105),(.016,0)],20);b.lathe('blk',o-V((0,0,.11)),(0,0,1),[(0,.022),(.045,.024),(.05,.018)],14)
    b.tint=(1,.86,.62);b.lathe('bulb',o-V((0,0,.06)),(0,0,1),[(0,.016),(.02,.034),(.05,.044),(.08,.036),(.10,.012),(.103,0)],14)
if LOD==0:
    f=lambda x:('%.4f'%x).rstrip('0').rstrip('.').replace('0.','.',1) if abs(x)>5e-5 else '0'
    open('hy/faces.txt','w').write(','.join(f(x) for r_ in out for x in r_));print('faces',len(out),[len(SH(n)[0]) for n,_,_ in PL],cen,len(open('hy/faces.txt').read()))
hdone(b,'hybycozo')
