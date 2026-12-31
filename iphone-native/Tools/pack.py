# Turns what bake/run.js exported into one file the app maps into memory: Assets/scene.pack (4-byte header length, JSON, blobs on 64-byte marks).
import json,base64,struct,sys,os,zlib,gzip
import numpy as np
from PIL import Image
import astc_encoder.pil_codec
HERE=os.path.expanduser('~/bake');OUT=os.path.expanduser('~/app');TEX='/mnt/project-files/showcase/source/tex/'
blobs=[];off=0;H={}
def put(b):
    global off
    b=bytes(b);o=off;blobs.append(b);off+=len(b);p=-off%64;blobs.append(b'\0'*p);off+=p;return [o,len(b)]
def dec(s,t):return np.frombuffer(base64.b64decode(s),t)
V=[];I=[];nv=0;ni=0;MESH=[];MATS=[];matix={}
BASE=[]
def farmesh(of,I_):
    # the same corners, fewer triangles
    global ni
    ix=dec(I_,'u4');q=dict(MESH[of]);q.update(name=q['name']+'_far',start=ni,count=len(ix));MESH.append(q);BASE.append(BASE[of]);I.append((ix+BASE[of]).astype('u4').tobytes());ni+=len(ix);return len(MESH)-1
def snorm(x):return np.clip(np.round(x*127),-127,127).astype(np.int8)
def addmesh(name,mat,m,K=None):
    global nv,ni
    BASE.append(nv)
    P=dec(m['P'],'f4').reshape(-1,3);N=dec(m['N'],'f4').reshape(-1,3);U=dec(m['U'],'f4').reshape(-1,2);C=dec(m['C'],'f4').reshape(-1,4);ix=dec(m['I'],'u4')
    N=N/np.maximum(np.linalg.norm(N,axis=1)[:,None],1e-9)
    t=ix.reshape(-1,3);e1=P[t[:,1]]-P[t[:,0]];e2=P[t[:,2]]-P[t[:,0]];d1=U[t[:,1]]-U[t[:,0]];d2=U[t[:,2]]-U[t[:,0]]
    det=d1[:,0]*d2[:,1]-d2[:,0]*d1[:,1];ok=np.abs(det)>1e-12;r=np.where(ok,1/np.where(ok,det,1),0)[:,None]
    T=(e1*d2[:,1:2]-e2*d1[:,1:2])*r;B=(e2*d1[:,0:1]-e1*d2[:,0:1])*r
    a=np.linalg.norm(np.cross(e1,e2),axis=1)[:,None];nt=lambda x:x/np.maximum(np.linalg.norm(x,axis=1)[:,None],1e-9)
    TA=np.zeros_like(P);BA=np.zeros_like(P)
    for k in range(3):np.add.at(TA,t[:,k],nt(T)*a);np.add.at(BA,t[:,k],nt(B)*a)
    TA=TA-N*(TA*N).sum(1)[:,None];ln=np.linalg.norm(TA,axis=1);bad=ln<1e-6
    alt=np.cross(N,np.where(np.abs(N[:,1:2])<.9,[[0,1,0]],[[1,0,0]]));TA[bad]=alt[bad];TA=nt(TA);w=np.where((np.cross(N,TA)*BA).sum(1)<0,-1,1)
    v=np.zeros(len(P),dtype=[('p','3f4'),('n','4i1'),('t','4i1'),('uv','2f4'),('c','4u1')]);v['p']=P;v['n'][:,:3]=snorm(N);v['t'][:,:3]=snorm(TA);v['t'][:,3]=w*127
    if K is not None:v['t']=np.clip(np.round(dec(K,'f4').reshape(-1,4)*127),0,127)
    v['uv']=U;v['c']=np.clip(np.round(C*255),0,255)
    MESH.append({'name':name,'mat':mat,'start':ni,'count':len(ix),'lo':P.min(0).tolist(),'hi':P.max(0).tolist()});V.append(v.tobytes());I.append((ix+nv).astype('u4').tobytes());nv+=len(P);ni+=len(ix);return len(MESH)-1
def lin(h):return [((h>>s&255)/255) for s in(16,8,0)]
TEXS={}
def tex(n):
    if n not in TEXS:TEXS[n]=len(TEXS)
    return TEXS[n]
def mat(name,base=(1,1,1),rough=1,metal=0,emis=(0,0,0),ek=0,kind=0,c=None,n=None,orm=None,dust=1,vcol=1,ns=1,cast=1):
    if name in matix:return matix[name]
    MATS.append(dict(name=name,base=base,rough=rough,metal=metal,emis=emis,ek=ek,kind=kind,c=tex(c) if c else -1,n=tex(n) if n else -1,orm=tex(orm) if orm else -1,dust=dust,vcol=vcol,ns=ns,cast=cast));matix[name]=len(MATS)-1;return matix[name]
E_=.75
GLOWS={'mayan-warrior':{},'robot-heart':dict(heart=9,led=1.35,glow=6),'el-pulpo-mecanico':dict(glow=7,red=3,sign=2.6),'golden-mean':dict(jar=5,bulb=3,cone=2.4,lamp=7,reflect=2.2)}
c_=lambda nm,*a,**k:(lambda g:mat('car_'+nm,*a,**k))
e_=lambda n,b,e,r=.3,kind=0,metal=0:(lambda g:mat(f'car_{n}_{g}',tuple(x*E_ for x in b),r,metal,emis=e,ek=g,kind=kind,vcol=0,dust=.08,cast=0))
MORE=dict(brass=c_('brass',(.78,.52,.2),.26,1),chrome=c_('chrome',(.75,.75,.74),.12,1,dust=.35),copper=c_('copper',c='copper_c',n='copper_n',orm='copper_orm',metal=1,ns=.8),alu=c_('alu',c='alu_c',n='alu_n',orm='alu_orm',metal=1,dust=.5,ns=.8),rust=c_('rust',c='rust_c',n='rust_n',orm='rust_orm',metal=1,dust=.55,ns=.8),
 floor=c_('floor',(.1,.055,.03),.7),leather=c_('leather',(.16,.022,.016),.46,n='leather_n',dust=.5,ns=.8),perf=c_('perf',c='perf_c',orm='copper_orm',metal=1,dust=.7),pipe=c_('pipe',(.72,.33,.18),.3,1),rivet=c_('rivet',(.36,.34,.31),.34,.95),soot=c_('soot',(.008,.008,.008),.8,.2,dust=.4),strap=c_('strap',(.09,.04,.02),.6),tank=c_('tank',(.55,.5,.43),.5,.3),rim=c_('rim',(.1,.095,.09),.5,.6,dust=.6),
 graf=c_('graf',c='graf_c',rough=.6,dust=.4),graf_rear=c_('graf_rear',c='graf_rear',rough=.6,dust=.4),graf_side=c_('graf_side',c='graf_side',rough=.62,dust=.4),woof=c_('woof',rough=.9,dust=.3),copper_=c_('copper_',rough=.66,metal=.15,n='alu_n',ns=.2,dust=.3),
 cone=e_('cone',(.6,.02,.01),(1,.04,.01)),jar=e_('jar',(.9,.86,.78),(1,.55,.12),.25),lamp=e_('lamp',(1,.8,.5),(1,.6,.25)),glow=e_('glow',(1,.8,.5),(1,.62,.25)),red=e_('red',(.5,.02,.01),(1,.06,.02)),sign=e_('sign',(.6,.03,.02),(1,.05,.02),.5),reflect=e_('reflect',(.85/E_,.85/E_,.83/E_),(1,.72,.38),.06,metal=1),
 bulb=e_('bulb',(.86,.82,.76),(1,1,1),.25,kind=7),heart=e_('heart',(.9,.9,.9),(1,1,1),.3,kind=8),led=e_('led',(.012,.012,.013),(1,1,1),.5,kind=9))
def carmat(n,glow={}):
    n=n.split('.')[0]
    if n in MORE:return MORE[n](glow.get(n,1))
    if n=='black' and glow is GLOWS['golden-mean']:return mat('car_black2',c='steel_c',n='steel_n',orm='steel_orm',metal=1,ns=.8)
    if n=='paint' and glow is GLOWS['golden-mean']:return mat('car_paint2',(.012,.012,.013),.22,.2,dust=.5)
    g=dict(eo=5,eb=4,em=2.1,ew=2.6,mane=3,hex=2.6,disc=2.4,mandala=2.2,face=.16).get(n,0);k='car_'+n;L=(.85*E_,.83*E_,.8*E_)
    return {'black':lambda:mat(k,(.018,.016,.015),.42,.75),'cloth':lambda:mat(k,rough=.95,n='canvas_n',dust=.45,ns=.8),'dark':lambda:mat(k,(.02,.019,.018),.6,.4,dust=.5),
     'disc':lambda:mat(k,rough=.5,c='disc_c',ek=g,kind=3,dust=.3),'eb':lambda:mat(k,L,.4,emis=(.06,.22,1),ek=g,dust=.08,cast=0),'em':lambda:mat(k,L,.4,emis=(1,.1,.55),ek=g,dust=.08,cast=0),
     'eo':lambda:mat(k,L,.4,emis=(1,.42,.06),ek=g,dust=.08,cast=0),'ew':lambda:mat(k,L,.4,emis=(1,.95,.85),ek=g,dust=.08,cast=0),'face':lambda:mat(k,rough=.55,c='face_c',n='face_n',ek=g,kind=4,dust=.35,ns=.8),
     'hex':lambda:mat(k,(.85,.83,.8),.4,emis=(1,.12,.38),ek=g,kind=2,vcol=0,dust=.08),'mandala':lambda:mat(k,rough=.9,c='mandala_c',ek=g,kind=4,dust=.1),'mane':lambda:mat(k,(.85,.83,.8),.4,emis=(1,1,1),ek=g,kind=1,vcol=0,dust=.08,cast=0),
     'matte':lambda:mat(k,c='matte_c',n='matte_n',orm='matte_orm',metal=1,dust=.7,ns=.8),'paint':lambda:mat(k,c='paint_c',n='paint_n',orm='paint_orm',metal=1,dust=.5,ns=.8),'rubber':lambda:mat(k,(.03,.028,.026),.88,dust=.62),
     'steel':lambda:mat(k,c='steel_c',n='steel_n',orm='steel_orm',metal=1,ns=.8),'wood':lambda:mat(k,c='wood_c',n='wood_n',rough=.75,ns=.8)}[n]()
def wmat(n):
    k='w_'+n
    return {'canvas':lambda:mat(k,rough=.9,c='canvas_c',n='canvas_n',dust=0),'light':lambda:mat(k,(.5,.5,.5),.4,emis=(1,.7/2.1,.4/3),ek=4.2,kind=5,vcol=0,dust=0,cast=0),'neon':lambda:mat(k,(.5,.5,.5),.3,emis=(1,1,1),ek=3.4,kind=5,vcol=0,dust=0,cast=0),
     'steel':lambda:mat(k,(.35,.35,.36),.45,.8,dust=0),'cloth':lambda:mat(k,(.8,.8,.8),.85,kind=6,dust=0),'dark':lambda:mat(k,(.03,.035,.045),.15,dust=0),'wood':lambda:mat(k,rough=.8,c='wood_c',n='wood_n',dust=0),'rubber':lambda:mat(k,(.03,.028,.026),.88,dust=0),'white':lambda:mat(k,(.72,.7,.66),.55,dust=0)}[n]()
world=json.load(open(HERE+'/out/world.json'))
def hx(h):return [(lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)((h>>q&255)/255) for q in(16,8,0)]
# light: colour, strength, where, [aim, half angle, soft edge] or None, reach, haze
CARS=[('mayan-warrior','Mayan Warrior',dict(top=12,acc=2.1,grip=1,wb=7.1,hit=3.7,tall=10,k=2.75,ty=4.1,chase=23,box=[-.1,6.3,1.15],under=[.16,.05,1.0],fk=1.2,lasers=1,wide=17,side=[0xff7a30,.16+.14*2.75],lights=[[0xdfe8ff,34,[7.5,.9,0],[24,-.2,0,.46,.65],80,.55],[0xff7a30,70,[-1.75,8.2,0],[-1.7,0,0,.95,.35],22,.006],[0xff8a28,18,[8.6,2.3,0],0,22,.03],[0xff2f90,14,[-1.5,1.9,-3.4],0,16,.02],[0xff2f90,14,[-1.5,1.9,3.4],0,16,.02],[0x4060ff,10,[6,4.6,0],0,12,.05]])),
 ('robot-heart','Robot Heart',dict(top=13,acc=2.3,grip=1.2,wb=5.15,hit=3.3,tall=9,k=2.35,ty=4.1,chase=19,box=[-.2,4.1,1.05],under=[.42,.03,.32],fk=1,lasers=0,wide=13.5,side=[0xff2a9a,.16+.14*2.35],lights=[[0xffecd0,34,[4.7,1.0,0],[20,-.4,0,.46,.65],70,.5],[0xff2a90,60,[0,8.6,0],0,26,.012],[0x4a7bff,16,[0,2.6,-3.4],0,15,.02],[0x4a7bff,16,[0,2.6,3.4],0,15,.02],[0xffb060,3,[3.8,2.2,0],0,8,0]])),
 ('el-pulpo-mecanico','El Pulpo Mecanico',dict(top=16,acc=3,grip=1.1,wb=3.85,hit=2.6,tall=8,k=1.72,ty=3.95,chase=14.5,box=[.1,3.0,.85],under=[.30,.12,.02],fk=1.35,lasers=0,wide=11,side=[0xffa040,.16+.14*1.72],lights=[[0xffd9a0,30,[3.1,1.05,0],[14,-.3,0,.46,.65],60,.5],[0xffa040,46,[0,3.6,0],0,18,.006],[0xffa64a,8,[-1.6,2.5,-1.5],0,12,.02],[0xffa64a,8,[-1.6,2.5,1.5],0,12,.02],[0xff8a38,16,[2.6,4.6,0],0,14,.02]])),
 ('golden-mean','The Golden Mean',dict(top=28,acc=4.6,grip=1,wb=2.4,hit=1.35,tall=3.7,k=1,ty=1.52,chase=8.6,box=[-.35,1.55,.52],under=[.04,.05,.85],fk=1,lasers=0,wide=6.4,side=[0xff1a08,.16+.14],lights=[[0xffd9a0,26,[1.52,.80,0],[12,-.35,0,.46,.65],50,.18],[0xff1a08,20,[1.63,1.28,0],0,9,.01],[0xff9a30,6.5,[-.10,2.85,0],0,9,.010],[0xff9a30,6.5,[-1.65,2.85,0],0,9,.010],[0xff9c4a,1.5,[-.9,1.55,0],0,6,0]]))]
SKIP={'golden-mean':{'glass'},'robot-heart':{'glass'}}
H['cars']=[]
for id_,name,sp in CARS:
    q=json.load(open(f'{HERE}/out/car_{id_}.json'));gl=GLOWS[id_];parts=[]
    for g in q['parts']:
        ms=[];fs=[]
        for m,f in zip(g['m'],g['far']):
            if m['mat'] in SKIP.get(id_,()):continue
            k=addmesh(id_+'_'+g['name']+'_'+m['mat'],carmat(m['mat'],gl),m);ms.append(k);fs.append(farmesh(k,f['I']))
        parts.append({'name':g['name'],'at':g['at'],'mesh':ms,'far':fs})
    # lowest corners of the body, for scraping: the lowest point in each half-metre square
    low={}
    for m in q['parts'][0]['m']:
        for p in (lambda P:P[P[:,1]<1.4])(dec(m['P'],'f4').reshape(-1,3)):
            k=(round(p[0]*2),round(p[2]*2))
            if k not in low or p[1]<low[k][1]:low[k]=p.tolist()
    ports=[n for n in q['points'] if n.startswith('fire_') or n in('eye_L','eye_R')]
    L=[[*hx(l[0]),*[l[1]],*l[2],*(l[3] or [0]*5),l[4],l[5]] for l in sp['lights']]
    H['cars'].append({**sp,'id':id_,'name':name,'parts':parts,'low':list(low.values()),'ports':[{'on':q['points'][n]['on'],'p':q['points'][n]['p']} for n in ports],'heads':[q['points'][n]['p'] for n in('head_L','head_R')],'lights':L,'side':[*hx(sp['side'][0]),sp['side'][1]]})
ART0={'tree-of-tenere':(-82,44),'space-whale':(84,46),'mariposa':(124,26),'big-rig-jig':(-104,-104)}
ART={'tree-of-tenere':(-82,44,.35,[[-2.2,-2.2,2.4],[2.2,-2.2,2.4],[-2.2,2.2,2.4],[2.2,2.2,2.4]],[[0,6.4,0,13,(.7,.5,.65)],[0,4,3,9,(.7,.5,.65)]],[[0,5,0,40,90]]),
 'space-whale':(84,46,.25,[[-.9,-2.5,.8],[-1,2.3,.9],[.4,.4,.9],[2.2,.8,1.2],[4,.8,.9]],[[-.5,3.4,.4,10,(.35,.55,1.6)],[2,1.2,2,6,(.8,.25,1.4)]],[[0,4,1,32,90]]),
 # moved 14 m outwards, out of the way of the two minute test
 'mariposa':(138,29,-.5,[[0,.8,4.2],[-4.3,4.2,.7],[4.3,4.2,.7],[-5,-.6,.7],[5,-.6,.7]],[[2.1,4.6,1.6,13,(1,.5,.5)],[-2.1,4.6,1.6,13,(1,.5,.5)],[0,2.2,1.5,9,(.5,.5,.5)]],[[2.4,4.2,1.8,26,60],[-2.4,4.2,1.8,26,60]]),
 'big-rig-jig':(-104,-104,.7,[[0,0,2.1]],[[1.9,.5,2.7,14,(1.25,.92,.58)],[-1.6,.5,-2.6,14,(.85,.60,.36)],[.7,10.3,0,7,(.6,.035,.012)]],[[1.6,1.4,2.8,20,42],[-1.4,1.4,-2.8,18,30]])}
K=[]
for n,k in world['kinds'].items():
    ms=[addmesh(n+'_'+m['mat'],wmat(m['mat']),m) for m in k['m']];L=k['l']
    if n=='bike':  # the bikes parked near the start, and those that lean on the art this test brings along
        near=lambda e:next((k for k,(x,z,*_) in ART0.items() if (e['p'][0]-x)**2+(e['p'][2]-z)**2<15**2),None);keep=L[-34:]
        for e in L[:-34]:
            k=near(e)
            if k:e['p'][0]+=ART[k][0]-ART0[k][0];e['p'][2]+=ART[k][1]-ART0[k][1];keep.append(e)
        L=keep;print('bikes',len(L))
    hue=[1.0,.87,.63]  # '#fff0d0' in linear light
    a=np.array([[*e['p'],e['r'],e['s'],*(e['c'] or [1,1,1]),*(e['k'] or hue)] for e in L],'f4');K.append({'name':n,'mesh':ms,'far':ms,'n':len(L),'data':put(a.tobytes())})
AK=dict(solid=10,leaf=11,stain=12,led=13)
for n,(x,z,r,hit,lamps,pool) in ART.items():
    q=json.load(open(f'{HERE}/out/art_{n}.json'));am=lambda m:mat('a_'+m,ek=1,emis=(1,1,1),kind=AK[m],c='art_g' if m=='stain' else None,dust=0,cast=1);nm=[addmesh(n+'_'+m['mat'],am(m['mat']),m,m['K']) for m in q['m']];fm=[addmesh(n+'_far_'+m['mat'],am(m['mat']),m,m['K']) for m in q['far']]
    K.append({'name':'art_'+n,'mesh':nm,'far':fm,'n':1,'data':put(np.array([[x,0,z,r,1,1,1,1,1,1,1]],'f4').tobytes())});c,s_=np.cos(r),np.sin(r);w=lambda a,b:(x+c*a+s_*b,z-s_*a+c*b)
    for h in hit:world['solid'].append([*w(h[0],h[1]),h[2]])
    for l in lamps:X,Z=w(l[0],l[2]);world['lights'].append([X,l[1],Z,l[3],*l[4],127])
    for l in pool:X,Z=w(l[0],l[2]);world['lights'].append([X,l[1],Z,l[3],*lamps[0][4],l[4]])
H['kinds']=K
def rawmesh(m):
    n=len(dec(m['P'],'f4'))//3;c=dec(m['C'],'f4').reshape(-1,3);return dict(P=m['P'],N=m['N'],U=base64.b64encode(np.zeros((n,2),'f4').tobytes()),C=base64.b64encode(np.c_[c,np.ones(n)].astype('f4').tobytes()),I=m['I'])
H['mountains']=addmesh('mountains',mat('mountain',rough=1,dust=0,cast=0),rawmesh(world['mount']))
H['lights']=world['lights'];H['solid']=world['solid']
p=dec(world['pts']['p'],'f4').reshape(-1,3);c=dec(world['pts']['c'],'f4').reshape(-1,3);mv=dec(world['pts']['m'],'f4').reshape(-1,4)
rng=np.random.default_rng(5);ns=2600;y=rng.random(ns)**.9;az=rng.random(ns)*2*np.pi;r=np.sqrt(1-y*y);b=rng.random(ns)**7*1.1+.05;t=rng.random(ns)[:,None];sc=(np.array([1,.82,.66])*(1-t)+np.array([.68,.8,1])*t)*b[:,None]*2.6
pts=np.concatenate([np.c_[p,np.ones(len(p)),c,np.zeros(len(p)),mv],np.c_[np.cos(az)*r,y,np.sin(az)*r,np.full(ns,2),sc,np.zeros(ns),rng.random((ns,4))*90]]).astype('f4');H['points']={'n':len(pts),'data':put(pts.tobytes())}
print('verts',nv,'tris',ni//3)
def rgb9e5(a):
    a=np.clip(a[...,:3],0,65408.).astype('f8');mx=a.max(-1);e=np.maximum(-16,np.floor(np.log2(np.maximum(mx,1e-30))))+1+15;d=2.0**(e-15-9);q=np.floor(mx/d+.5);e=np.where(q==512,e+1,e);d=np.where(q==512,d*2,d)
    m=np.floor(a/d[...,None]+.5).astype('u4');return (m[...,0]|m[...,1]<<9|m[...,2]<<18|e.astype('u4')<<27).astype('u4')
def env(d,night):
    base=dec(d['base'],'f4').reshape(192,512,4)[...,:3];W,Hh=128,64;v=(np.arange(Hh)+.5)/Hh;u=(np.arange(W)+.5)/W;az=(u-.5)*2*np.pi;el=(v-.5)*np.pi
    A=np.zeros((Hh,W,3));g=np.array(d['ground'])
    for j in range(Hh):
        if el[j]>0:A[j]=base[min(191,int(np.sqrt(el[j]/(np.pi/2))*192))][((u*512).astype(int))%512]
        else:A[j]=g
    if night:  # lamps and camps seen from where the drive starts, 1.5 m up
        for l in world['lights']:
            q=np.array([l[0]-0,l[1]-1.5,l[2]-20.]);D=np.linalg.norm(q);q/=D;x=int((np.arctan2(q[2],q[0])/(2*np.pi)+.5)*W)%W;yy=min(Hh-1,int((np.arcsin(q[1])/np.pi+.5)*Hh));A[yy,x]+=np.array(l[4:7])*l[7]/(D*D+30)*.9
    AZ,EL=np.meshgrid(az,el);dirs=np.stack([np.cos(AZ)*np.cos(EL),np.sin(EL),np.sin(AZ)*np.cos(EL)],-1).reshape(-1,3);w0=np.cos(EL).reshape(-1);src=A.reshape(-1,3);out=[]
    for l in range(6):
        w,h=W>>l,Hh>>l;v_=((np.arange(h)+.5)/h-.5)*np.pi;u_=((np.arange(w)+.5)/w-.5)*2*np.pi;a_,e_=np.meshgrid(u_,v_);q=np.stack([np.cos(a_)*np.cos(e_),np.sin(e_),np.sin(a_)*np.cos(e_)],-1).reshape(-1,3)
        if l==0:out.append(A);continue
        c=q@dirs.T
        if l==5:k=np.maximum(c,0)
        else:
            r=(l/4.)**2*.9+.02;h2=np.sqrt(np.clip((1+c)/2,0,1));k=np.where(c>0,(r*r/((h2*h2)*(r*r-1)+1)**2)*np.maximum(c,0),0)
        k=k*w0;out.append(((k@src)/k.sum(1)[:,None]).reshape(h,w,3))
    return b''.join(rgb9e5(o).tobytes() for o in out)
H['looks']=[]
for n in('night','sunset'):
    d=json.load(open(f'{HERE}/out/{n}.json'));pic=dec(d.pop('pic'),'f4').reshape(512,2048,4);d['env']={'k':d['env'],'tex':put(env(d,n=='night'))};d.pop('base');d['sky']=put(rgb9e5(pic).tobytes());d['name']=n;H['looks'].append(d)
# noise: the page's own tiling cloud noise, and three channels of 3D curls
n=256;y,x=np.mgrid[0:n,0:n].astype('f8')
def vn(x,y,p):
    h=lambda i,j:np.modf(np.sin((i%p)*127.1+(j%p)*311.7+p)*43758.5453)[0]%1
    i=np.floor(x);j=np.floor(y);f=x-i;g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);return (h(i,j)*(1-f)+h(i+1,j)*f)*(1-g)+(h(i,j+1)*(1-f)+h(i+1,j+1)*f)*g
s=np.zeros((n,n));a=.5;p_=4
while p_<=128:s+=a*vn(x/n*p_,y/n*p_,p_);a*=.55;p_*=2
s=np.clip((s/1.05-.5)*1.7+.5,0,1);ms=[];q=s
while True:
    ms.append(np.round(q*255).astype('u1').tobytes())
    if q.shape[0]==1:break
    q=(q[::2,::2]+q[1::2,::2]+q[::2,1::2]+q[1::2,1::2])/4
H['noise']={'size':256,'mips':len(ms),'data':put(b''.join(ms))}
N=48;rng=np.random.default_rng(2);G=rng.normal(size=(256,3));G/=np.linalg.norm(G,axis=1)[:,None];Pm=rng.permutation(256);f_=lambda t:t*t*t*(t*(t*6-15)+10)
Z,Y,X=np.mgrid[0:N,0:N,0:N].astype('f8')
def gn(x,y,z,m,o):
    X_,Y_,Z_=np.floor(x).astype(int),np.floor(y).astype(int),np.floor(z).astype(int);x=x-X_;y=y-Y_;z=z-Z_;u,v,w=f_(x),f_(y),f_(z);s=0
    for k in range(8):
        a,b,c=k&1,k>>1&1,k>>2;h=G[Pm[(Pm[(Pm[((X_+a)%m+o)&255]+(Y_+b)%m)&255]+(Z_+c)%m)&255]];s=s+(u if a else 1-u)*(v if b else 1-v)*(w if c else 1-w)*(h[...,0]*(x-a)+h[...,1]*(y-b)+h[...,2]*(z-c))
    return s
c3=np.stack([np.clip(127.5+255*(.95*gn(X/N*5,Y/N*5,Z/N*5,5,c*50)+.6*gn(X/N*11,Y/N*11,Z/N*11,11,c*50+20)),0,255) for c in range(3)]+[np.full((N,N,N),255.)],-1).astype('u1');H['curls']={'size':N,'data':put(c3.tobytes())}
# the simulated propane flame, 80 blocks of heat laid side by side, plus the rough map of where there is any
fj=json.load(open('/mnt/project-files/showcase/site/models/flame.json')) if False else None
raw=open('/mnt/project-files/showcase/site/models/flame.json','rb').read()
if raw[:2]==b'\x1f\x8b':raw=gzip.decompress(raw)
fj=json.loads(raw) if raw[:1]==b'{' else None
z=fj.pop('z');z=gzip.decompress(base64.b64decode(z)) if isinstance(z,str) else None
X_=fj['x'];Y_=fj['y'];d=np.frombuffer(z,'u1').reshape(80,Y_,X_,X_)
vol=np.zeros((Y_,X_*8,X_*10),'u1');occ=np.zeros((20,64,80),'u1');o8=d.reshape(80,20,8,8,8,8,8).max((2,4,6))>8;o8=o8.reshape(80,20,8,8)
for f in range(80):
    cx,cy=f%10,f//10;vol[:,cy*X_:(cy+1)*X_,cx*X_:(cx+1)*X_]=d[f];g=f+1 if f<79 else 40;o=o8[f]|o8[g];p=np.pad(o,1);r=np.zeros_like(o)
    for a in range(3):
        for b in range(3):
            for c in range(3):r|=p[a:a+20,b:b+8,c:c+8]
    r[:4,3:5,3:5]=True;occ[:,cy*8:cy*8+8,cx*8:cx*8+8]=r*255
co=zlib.compressobj(9,zlib.DEFLATED,-15);zz=co.compress(vol.tobytes())+co.flush();H['flame']={'w':X_*10,'h':X_*8,'d':Y_,'vol':put(zz),'occ':put(occ.tobytes()),'lum':fj['lum'],'top':fj['top']}
print('flame',len(zz)>>20,'MB')
co=json.load(open(HERE+'/out/music.json')) if os.path.exists(HERE+'/out/music.json') else {};H['music']=co
H['mats']=MATS;H['mesh']=MESH;H['vtx']=put(b''.join(V));H['idx']=put(b''.join(I))
for t in('playa_c','playa_n'):tex(t)
import hashlib
T=[];os.makedirs('/tmp/astc',exist_ok=True)
for n in TEXS:
    f=TEX+n+('.png' if n=='perf_c' else '.jpg') if n!='art_g' else '/mnt/project-files/showcase/site/tex/art_g.webp';srgb=n.endswith('_c') or n.startswith('graf');blk=(5,5) if n.endswith('_n') else (6,6);cf='/tmp/astc/'+hashlib.md5(open(f,'rb').read()+n.encode()).hexdigest()
    im=Image.open(f).convert('RGBA')
    if n=='perf_c':q=np.asarray(im).astype('f4');q=q.copy();q[...,:3]*=q[...,3:]/255;q[...,3]=255;im=Image.fromarray(q.astype('u1'),'RGBA')  # its holes are painted dark, not cut
    s=2**int(np.log2(im.size[0]))
    if im.size!=(s,s):im=im.resize((s,s),Image.LANCZOS)
    open(f'{OUT}/dev/{n}.rgba','wb').write(im.tobytes());w=s
    if os.path.exists(cf+'.json'):lv=[base64.b64decode(x) for x in json.load(open(cf+'.json'))]
    else:
        lv=[];a=np.asarray(im).astype('f4')/255
        if srgb:a[...,:3]=a[...,:3]**2.2
        while w>=4:
            q=a.copy()
            if srgb:q[...,:3]=q[...,:3]**(1/2.2)
            lv.append(Image.fromarray(np.round(q*255).astype('u1'),'RGBA').tobytes('astc',(1,80,*blk)));a=(a[::2,::2]+a[1::2,::2]+a[::2,1::2]+a[1::2,1::2])/4;w//=2
        json.dump([base64.b64encode(x).decode() for x in lv],open(cf+'.json','w'))
    T.append({'name':n,'size':s,'srgb':srgb,'block':blk[0],'mips':len(lv),'data':put(b''.join(lv)),'sizes':[len(x) for x in lv]})
H['tex']=T
j=json.dumps(H,separators=(',',':')).encode();j+=b' '*(-(len(j)+4)%64);open(OUT+'/Assets/scene.pack','wb').write(struct.pack('<I',len(j))+j+b''.join(blobs));print('pack',(len(j)+off)/1e6,'MB')
