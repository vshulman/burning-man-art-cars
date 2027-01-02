import bpy,math,sys,os
from mathutils import Vector as V
W=sys.argv[sys.argv.index('--')+1:];WHAT=W[0].split(',');RES=int(W[1]);SPP=int(W[2]);FR=[int(x) for x in W[3].split(',')];N=6
D=bpy.data;C=bpy.context
LENS=118
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=C.scene;s.render.engine='CYCLES';s.cycles.samples=SPP;s.cycles.use_denoising=True;s.cycles.device='CPU';s.render.film_transparent=True;s.render.resolution_x=s.render.resolution_y=RES;s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Khronos PBR Neutral';s.cycles.max_bounces=6
    w=D.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;bg=n['Background']
    tc=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');l.new(tc.outputs['Generated'],sp.inputs[0]);m=n.new('ShaderNodeMath');m.operation='MULTIPLY_ADD';m.inputs[1].default_value=.5;m.inputs[2].default_value=.5;l.new(sp.outputs['Y'],m.inputs[0]);l.new(m.outputs[0],r.inputs[0]);l.new(r.outputs[0],bg.inputs[0])
    e=r.color_ramp.elements;e[0].position=.0;e[0].color=(.05,.03,.02,1);e[1].position=1;e[1].color=(.25,.33,.5,1)
    for p,c in((.42,(.16,.10,.07,1)),(.55,(1.1,.62,.34,1)),(.66,(.55,.45,.45,1))):
        x=e.new(p);x.color=c
    bg.inputs[1].default_value=.55
    def area(loc,size,pw,col):
        L=D.lights.new('a','AREA');L.size=size;L.energy=pw;L.color=col;o=D.objects.new('a',L);s.collection.objects.link(o);o.location=loc;o.rotation_euler=(V((0,0,0))-V(loc)).to_track_quat('-Z','Y').to_euler()
    area((-3.4,3.8,3.6),1.6,250,(1,.84,.66));area((3.5,-1,3),2.5,45,(.6,.75,1));area((0,4.5,1.5),2,70,(1,.9,.8))
    c=D.cameras.new('c');c.lens=LENS;o=D.objects.new('c',c);s.collection.objects.link(o);a=math.radians(9);d=8.1;o.location=(0,-d*math.sin(a),d*math.cos(a));o.rotation_euler=(a,0,0);s.camera=o
PART=os.environ.get('PART','');ST=os.environ.get('ST','a');CAKE={'a':0,'b':.30,'c':.0,'d':.02}[ST]
DUST=(.60,.49,.375)
def mat(n,col,rough=.4,metal=0,coat=0,wear=.0,wcol=(.55,.44,.33),bump=.0,emi=None,img=None,icol=None,trans=0,brushed=0,haz=False,scale=1.5,dust=1.0,thumb=0):
    m=D.materials.new(n);m.use_nodes=True;N_=m.node_tree.nodes;l=m.node_tree.links;b=N_['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.08;b.inputs['Transmission Weight'].default_value=trans
    tc=N_.new('ShaderNodeTexCoord');cur=N_.new('ShaderNodeRGB');cur.outputs[0].default_value=(*col,1);cur=cur.outputs[0]
    def mix(f,a,c):
        x=N_.new('ShaderNodeMix');x.data_type='RGBA';l.new(f,x.inputs[0]);l.new(a,x.inputs[6])
        if isinstance(c,tuple):x.inputs[7].default_value=(*c,1)
        else:l.new(c,x.inputs[7])
        return x.outputs[2]
    def ma(op,a,b=None):
        x=N_.new('ShaderNodeMath');x.operation=op
        for i,q in enumerate((a,b)):
            if q is None:continue
            if isinstance(q,(int,float)):x.inputs[i].default_value=q
            else:l.new(q,x.inputs[i])
        return x.outputs[0]
    if haz:
        s=N_.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Object'],s.inputs[0]);a=ma('ARCTAN2',s.outputs[1],s.outputs[0]);r=ma('SQRT',ma('ADD',ma('MULTIPLY',s.outputs[0],s.outputs[0]),ma('MULTIPLY',s.outputs[1],s.outputs[1])));t=ma('FRACT',ma('ADD',ma('MULTIPLY',a,12/6.28318),ma('MULTIPLY',r,2.6)));cur=mix(ma('GREATER_THAN',t,.5),cur,(.018,.016,.014))
    ic=None
    if img:
        t=N_.new('ShaderNodeTexImage');t.image=D.images.load(os.path.abspath(f'icons/{img[0]}.png'));t.extension='CLIP';mp=N_.new('ShaderNodeMapping');k=1/(2*img[1]);mp.inputs['Scale'].default_value=(k,k,k);mp.inputs['Location'].default_value=(.5,.5,0);l.new(tc.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],t.inputs[0]);ic=t.outputs[0]
        if icol:cur=mix(ic,cur,icol)
        m['img']=t.name
    nz=N_.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=scale*2.2;nz.inputs['Detail'].default_value=8;nz.inputs['Roughness'].default_value=.68;l.new(tc.outputs['Object'],nz.inputs[0])
    if wear:
        r=N_.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.62-wear*.35;r.color_ramp.elements[1].position=.78-wear*.15;r.color_ramp.elements[1].color=(.75,)*3+(1,);l.new(nz.outputs[0],r.inputs[0]);cur=mix(r.outputs[0],cur,wcol)
        x=ma('ADD',ma('MULTIPLY',r.outputs[0],.35),rough);l.new(x,b.inputs['Roughness'])
        if metal:l.new(ma('SUBTRACT',metal,ma('MULTIPLY',r.outputs[0],.55)),b.inputs['Metallic'])
    ao=N_.new('ShaderNodeAmbientOcclusion');ao.inputs['Distance'].default_value=.22;ao.samples=12
    dn=N_.new('ShaderNodeTexNoise');dn.inputs['Scale'].default_value=3.0;dn.inputs['Detail'].default_value=9;dn.inputs['Roughness'].default_value=.72;l.new(tc.outputs['Object'],dn.inputs[0])
    cre=ma('MULTIPLY',ma('SUBTRACT',1.0,ao.outputs['AO']),1.5);gr=N_.new('ShaderNodeTexNoise');gr.inputs['Scale'].default_value=26;gr.inputs['Detail'].default_value=5;gr.inputs['Roughness'].default_value=.8;l.new(tc.outputs['Object'],gr.inputs[0]);blo=ma('ADD',ma('MULTIPLY',ma('SUBTRACT',dn.outputs[0],.43),1.7),ma('MULTIPLY',ma('SUBTRACT',gr.outputs[0],.5),1.5))
    x=ma('ADD',ma('ADD',cre,blo),.16+CAKE)
    if thumb:
        s=N_.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Object'],s.inputs[0]);rr=ma('SQRT',ma('ADD',ma('MULTIPLY',s.outputs[0],s.outputs[0]),ma('MULTIPLY',s.outputs[1],s.outputs[1])))
        x=ma('MULTIPLY',x,ma('ADD',.25,ma('POWER',ma('DIVIDE',rr,thumb),2.5)))
    if img and img[0][:2]=='c_':x=ma('MULTIPLY',x,ma('SUBTRACT',1.0,ma('MULTIPLY',ic,.8)))
    cl=N_.new('ShaderNodeClamp');cl.inputs['Max'].default_value=.9;l.new(ma('MULTIPLY',x,dust),cl.inputs[0]);df=cl.outputs[0]
    cur=mix(df,cur,DUST);inv=ma('SUBTRACT',1.0,df)
    for nm,base in(('Metallic',metal),('Coat Weight',coat*.5)):
        k=b.inputs[nm];l.new(ma('MULTIPLY',inv,k.links[0].from_socket if k.links else base),k)
    k=b.inputs['Roughness'];l.new(ma('MINIMUM',ma('ADD',k.links[0].from_socket if k.links else rough+.10,ma('MULTIPLY',df,.6)),.95),k)
    l.new(cur,b.inputs['Base Color'])
    if bump or brushed:
        bp=N_.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump or brushed;bp.inputs['Distance'].default_value=.03
        n2=N_.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=9 if bump else 4;n2.inputs['Detail'].default_value=6
        if brushed:
            mp=N_.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.6,30,1);l.new(tc.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],n2.inputs[0])
        else:l.new(tc.outputs['Object'],n2.inputs[0])
        l.new(n2.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    if emi:
        if ic:l.new(mix(ic,(lambda q:(setattr(q.outputs[0],'default_value',(*emi,1)),q.outputs[0])[1])(N_.new('ShaderNodeRGB')),icol or emi),b.inputs['Emission Color'])
        else:b.inputs['Emission Color'].default_value=(*emi,1)
        b.inputs['Emission Strength'].default_value=0
    return m
def em(m,v):m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
def add(me,m,loc=(0,0,0),rot=(0,0,0),par=None,smooth=True,bev=0):
    o=D.objects.new('o',me);C.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;me.materials.clear();me.materials.append(m);o.parent=par
    for p in me.polygons:p.use_smooth=smooth
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4;b.limit_method='ANGLE';b.angle_limit=.6
        if smooth:o.modifiers.new('wn','WEIGHTED_NORMAL')
    return o
def lathe(p,m,seg=96,flute=None,**k):
    vs=[];fs=[];n=len(p)
    for i in range(seg):
        a=2*math.pi*i/seg;f=flute(a) if flute else 1
        for r,z in p:vs.append((r*f*math.cos(a),r*f*math.sin(a),z))
    for i in range(seg):
        for j in range(n-1):
            a=i*n+j;b=((i+1)%seg)*n+j;fs.append((a,b,b+1,a+1))
    me=D.meshes.new('l');me.from_pydata(vs,[],fs);me.update();k.setdefault('bev',0);return add(me,m,**k)
def box(x,y,z,m,**k):
    X,Y,Z=x/2,y/2,z/2;v=[(a*X,b*Y,c*Z) for c in(-1,1) for b in(-1,1) for a in(-1,1)];f=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)];me=D.meshes.new('b');me.from_pydata(v,[],f);me.update();k.setdefault('bev',.05);return add(me,m,**k)
def torus(R,r,m,**k):return lathe([(R+r*math.cos(t*math.pi/10),r*math.sin(t*math.pi/10)) for t in range(21)],m,**k)
def ball(r,m,sq=1,**k):return lathe([(r*math.sin(t*math.pi/24),-r*sq*math.cos(t*math.pi/24)) for t in range(25)],m,**k)
def emp(par=None,loc=(0,0,0)):
    o=D.objects.new('e',None);C.scene.collection.objects.link(o);o.location=loc;o.parent=par;return o
def rnd(pts,r=.05,seg=5):
    "round the corners of a lathe profile"
    o=[pts[0]]
    for a,b,c in zip(pts,pts[1:],pts[2:]):
        a,b,c=V(a),V(b),V(c);u=(a-b);w=(c-b);q=min(r,u.length*.45,w.length*.45);p=b+u.normalized()*q;s=b+w.normalized()*q
        for i in range(seg+1):
            t=i/seg;o.append(tuple((1-t)**2*p+2*t*(1-t)*b+t*t*s))
    o.append(pts[-1]);return o
def screws(R,n,m,z,ph=0,r=.085):
    for i in range(n):
        a=ph+i*2*math.pi/n;e=emp(loc=(R*math.cos(a),R*math.sin(a),z));e.rotation_euler=(0,0,i*1.7);lathe(rnd([(r,0),(r,.03),(0,.055)],.02),m,seg=32,par=e);box(r*1.5,.02,.02,DK,par=e,loc=(0,0,.045),bev=0)
def mats():
    global STEEL,CHROME,BRASS,DK,WOOD,RUB,BAKE
    STEEL=mat('steel',(.42,.40,.38),.38,1,wear=.35,brushed=.25);CHROME=mat('chrome',(.72,.70,.67),.16,1,wear=.12);BRASS=mat('brass',(.78,.50,.19),.24,1,wear=.32,wcol=(.20,.13,.07));DK=mat('dk',(.012,.011,.01),.5);RUB=mat('rub',(.018,.017,.016),.45,wear=.35,wcol=(.20,.16,.12),bump=.12);BAKE=mat('bake',(.022,.015,.012),.2,coat=.6,wear=.16)
    WOOD=mat('wood',(.30,.12,.045),.35,coat=.4,bump=.15,wear=.1)
    n=WOOD.node_tree
def disc(R,z,m,t=.12):return lathe(rnd([(0,-t),(R,-t),(R,0),(R*.97,0),(0,0)],.03),m,loc=(0,0,z))
def mv(o,n):
    o['mv']=n;return o
ease=lambda i:(lambda t:t*t*(3-2*t))(i/(N-1))
def fire(i,col=(.62,.018,.010),icon='flame',glow=(1,.17,.0),haz=True,Rb=.62,big=False):
    t=ease(i)
    disc(1.0,0,mat('haz',(.80,.47,.03),.45,wear=.42,haz=True,wcol=(.33,.30,.28)) if haz else STEEL)
    torus(1.0,.045,STEEL,loc=(0,0,-.03))
    lathe(rnd([(.77,0),(.74,.16),(Rb+.05,.22),(Rb+.03,.05),(Rb+.03,-.1)],.05),CHROME)
    cap=mat('cap',col,.22,coat=.7,wear=.06,emi=glow,thumb=Rb,img=(icon,.50) if icon else None,icol=(.95,.86,.70) if icon else None)
    R=Rb;z=.42-.27*t
    lathe(rnd([(R,-.3),(R,z-.05),(R*.93,z),(R*.6,z+.035),(0,z+.045)],.06),cap)
    em(cap,.40*t)
    L=D.lights.new('p','POINT');L.energy=5*t;L.color=(1,.35,.1);L.shadow_soft_size=.3;o=D.objects.new('p',L);o.location=(0,-.2,1.1);C.scene.collection.objects.link(o)
    # light leaking round the cap
    lk=mat('leak',(.1,.02,.01),emi=glow);torus(R+.015,.02,lk,loc=(0,0,.17));em(lk,5*t)
def arcade(i,col,glow):
    t=ease(i);b=mat('bz',(.02,.018,.017),.3,coat=.5,wear=.2)
    lathe(rnd([(1.02,-.1),(1.02,.08),(.93,.20),(.84,.20),(.81,.05),(.81,-.1)],.05),b)
    cap=mat('cap',col,.16,coat=.9,wear=.03,emi=glow);z=.40-.24*t
    lathe(rnd([(.80,-.3),(.80,z-.06),(.74,z),(.5,z-.03),(0,z-.045)],.06),cap);em(cap,.05+.42*t)
def pellet(i):
    t=ease(i);b=mat('pb',(.012,.03,.42),.25,coat=.6,wear=.16,emi=(.02,.10,1))
    disc(.98,0,mat('pd',(.012,.012,.02),.35,coat=.3,wear=.22))
    for R in(.93,.80):torus(R,.035,b,loc=(0,0,.03))
    em(b,.22+1.6*t)
    lathe(rnd([(.70,0),(.66,.16),(.55,.16),(.53,-.1)],.05),CHROME)
    c=mat('pl',(.95,.66,.48),.35,coat=.4,dust=.6,emi=(1,.50,.20));z=.30-.24*t
    lathe([(.52,-.3),(.52,z)]+[(.52*math.cos(a*math.pi/24),z+.36*math.sin(a*math.pi/24)) for a in range(1,13)],c);em(c,.15+.9*t)
def face(i):
    t=ease(i);box(1.86,1.86,.2,BAKE,bev=.16,loc=(0,0,-.1))
    for a in(0,1):
        for s in(-1,1):
            box(*( (1.56,.13,.16) if a==0 else (.13,1.56,.16)),CHROME,loc=(0,s*.72,.05) if a==0 else (s*.72,0,.05),bev=.05)
    sg=mat('fc',(.012,.016,.012),.35,coat=.4,dust=.42,emi=(.0,.0,.0),img=('face0' if i<3 else 'face1',.56),icol=(.10,1,.28))
    z=.26-.2*t;box(1.28,1.28,.4,sg,loc=(0,0,z-.2),bev=.09);em(sg,1.1+.7*t)
def ghost(i):lights(i,[(1,.04,.02),(1,.16,.50),(.02,.75,.8),(1,.33,.01)])
def lights(i,own=None):
    t=ease(i);disc(1.0,0,STEEL);torus(1.0,.04,STEEL,loc=(0,0,-.03));cols=[(1,.05,.02),(1,.28,.01),(1,.62,.03),(.15,1,.08),(.02,.8,.7),(.03,.25,1),(.42,.06,1),(1,.05,.5)];cols=own or cols
    for k,c in enumerate(cols):
        a=math.pi/2-k*2*math.pi/len(cols);p=(.80*math.cos(a),.80*math.sin(a),0);lathe(rnd([(.135,0),(.135,.07),(.10,.09)],.02),CHROME,loc=p,seg=40)
        m=mat('j',dust=.35,col=tuple(.5*x for x in c),rough=.2,coat=.8,emi=c);lathe([(.105*math.cos(q*math.pi/16),.07+.12*math.sin(q*math.pi/16)) for q in range(9)],m,loc=p,seg=40);em(m,.12+1.1*t)
    e=mv(emp(),'knob');e.rotation_euler=(0,0,0)
    lathe(rnd([(.56,0),(.52,.10),(.46,.12)],.03),CHROME,par=e);fl=lambda a:1+.045*math.copysign(abs(math.cos(a*9))**.5,math.cos(a*9))
    lathe(rnd([(.47,.1),(.43,.50),(.36,.56),(0,.54)],.05),BAKE,seg=180,flute=fl,par=e)
    box(.055,.34,.03,mat('ptr',dust=.35,col=(.95,.88,.74),rough=.5,emi=(1,.8,.5)),loc=(0,.22,.562),par=e,bev=.01)
def horn(i):
    t=ease(i);disc(1.0,-.34,mat('pq',(.02,.24,.23),.5,wear=.36,wcol=(.34,.2,.1),bump=.05));torus(1.0,.045,BRASS,loc=(0,0,-.37));r=emp();r.rotation_euler=(0,0,math.radians(33+5*t));r.scale=(.9,)*3;r.location=(-.04,-.03,.42)
    ax=(0,math.pi/2,0) # lathe z -> +x
    bell=[(.58,-1.06),(.595,-1.05),(.57,-1.02),(.42,-.90),(.28,-.72),(.18,-.48),(.125,-.15),(.11,.16)]
    hb=emp(r);hb.rotation_euler=(0,math.radians(-16),0)
    lathe(rnd(bell,.02),BRASS,rot=ax,par=hb);lathe([(.55,-1.05),(.40,-.88),(.26,-.70),(.1,-.4),(0,-.3)],mat('in',(.34,.17,.05),.35,1),rot=ax,par=hb);torus(.58,.03,BRASS,rot=ax,loc=(-1.06,0,0),par=hb)
    for x in(.18,.30):torus(.115,.05,CHROME,rot=ax,loc=(x,0,0),par=hb)
    prof=[(.11,.26),(.15,.34),(.30,.50),(.42,.72),(.44,.90),(.36,1.10),(.20,1.22),(0,1.26)]
    b=mv(lathe(rnd(prof,.12,8),RUB,rot=ax,par=hb),'bulb');s=1-.34*t;b.scale=(1+.10*t,s,1+.06*t)
    # bracket
    box(.16,.3,.6,STEEL,loc=(-.12,0,-.42),par=r,bev=.03);torus(.15,.035,STEEL,rot=ax,loc=(-.12,0,0),par=hb)
def whistle(i):
    t=ease(i);disc(1.0,-.2,mat('pq',(.20,.075,.03),.42,coat=.3,wear=.2,wcol=(.42,.25,.13),bump=.12));torus(1.0,.045,BRASS,loc=(0,0,-.23));w=emp(loc=(-.30,.42,.1));w.scale=(1.15,)*3;_=0;up=(-math.pi/2,0,0)
    lathe(rnd([(0,-.0),(.20,0),(.20,.17),(.15,.19),(.15,.24),(.22,.26),(.22,.66),(.19,.72),(.06,.76),(.06,.84),(0,.86)],.02),BRASS,rot=(-math.pi/2,0,0),loc=(0,-.42,0),par=w)
    torus(.212,.022,CHROME,rot=up,loc=(0,-.24,0),par=w);torus(.222,.018,CHROME,rot=up,loc=(0,.20,0),par=w)
    lathe(rnd([(.09,0),(.09,.16),(.15,.17),(.15,.22),(0,.22)],.02),STEEL,rot=up,loc=(0,-.62,0),par=w)
    lv=mv(emp(loc=(-.28,-.12,.26)),'arm');lv.rotation_euler=(0,0,-.02-.34*t);box(.86,.085,.07,BRASS,loc=(.31,0,0),par=lv,bev=.03);ball(.07,CHROME,par=lv)
    ex,ey=-.28+.68*math.cos(-.02-.34*t),-.12+.68*math.sin(-.02-.34*t)
    for k in range(3):
        o=mv(torus(.042,.015,BRASS,loc=(ex,ey-.05-k*.072,.26),rot=(math.pi/2*(k%2)*1.0,0 if k%2 else .25,0),seg=32),'pull');o.scale=(.8,1.25,1) if not k%2 else (.8,1,1.25)
    h=ey-.26;mv(lathe(rnd([(0,0),(.05,0),(.075,-.05),(.055,-.10),(.10,-.2),(.125,-.36),(.10,-.50),(.06,-.55),(0,-.56)],.04),mat('hw',(.86,.62,.33),.3,coat=.5,bump=.1,wear=.1),rot=up,loc=(ex,h,.26)),'pull').scale=(1.15,1.15,1.05)
    
def lever(i):
    t=ease(i);C.scene.camera.data.lens=112;box(1.15,1.9,.16,STEEL,loc=(0,0,-.08),bev=.06);box(.40,1.50,.06,mat('slotrim',(.05,.05,.055),.45,.6,wear=.3,wcol=(.35,.3,.27)),loc=(0,0,.01),bev=.02);box(.20,1.30,.07,mat('slot',(.006,.005,.005),.8,dust=.35),loc=(0,0,.02),bev=.02)
    for x in(-.44,.44):
        for y in(-.8,.8):lathe(rnd([(.075,0),(.075,.03),(0,.05)],.02),CHROME,loc=(x,y,0),seg=32)
    for k in range(0):box(.12,.03,.02,mat('tk',(.9,.82,.68),.5),loc=(.30,-.5+.25*k,.005),bev=0)
    if PART=='ball':t=.5
    e=mv(emp(loc=(0,0,-.35)),'ball');e.rotation_euler=(math.radians(33-66*t),0,0);lathe([(.055,0),(.05,1.0)],CHROME,par=e);ball(.31,mat('kb',(.018,.015,.014),.2,coat=1,wear=.05,dust=.75),par=e,loc=(0,0,1.14));lathe(rnd([(.10,.84),(.10,.92),(.06,.95)],.02),CHROME,par=e)
def laser(i):
    t=ease(i);box(1.20,1.80,.16,mat('blk',(.03,.03,.032),.42,wear=.3,wcol=(.33,.29,.25)),loc=(0,0,-.08),bev=.08)
    for x in(-.47,.47):
        for y in(-.77,.77):lathe(rnd([(.075,0),(.075,.03),(0,.05)],.02),CHROME,loc=(x,y,0),seg=32)
    Y=-.10
    lathe(rnd([(.40,0),(.40,.05),(.37,.07),(0,.07)],.02),STEEL,loc=(0,Y,0));lathe(rnd([(.30,.05),(.30,.17),(.19,.20),(.19,.26),(0,.26)],.02),CHROME,loc=(0,Y,0),seg=6,smooth=False)
    e=emp(loc=(0,Y,.16));e.rotation_euler=(math.radians(30-60*(i/(N-1))),0,0);lathe(rnd([(.085,0),(.10,.42),(.145,.74),(.125,.86),(0,.89)],.05),CHROME,par=e)
    led=mat('led',dust=.35,col=(.02,.25,.06),rough=.2,coat=1,emi=(.03,1,.16))
    lathe(rnd([(.15,0),(.15,.06),(.12,.08)],.02),CHROME,loc=(0,.66,0),seg=40);lathe([(.12*math.cos(q*math.pi/16),.06+.12*math.sin(q*math.pi/16)) for q in range(9)],led,loc=(0,.66,0),seg=40);em(led,1.8 if i==N-1 else .03)
def sign(i,col,ink=None):
    t=i/(N-1);g=emp();g.rotation_euler=(math.radians(9*ease(i)),0,0);g.location=(0,0,-.12*ease(i))
    p=mat('pnt',col,.5,wear=.34,wcol=(.30,.15,.07),bump=.05,emi=col)
    nt=p.node_tree;d=disc(.99,0,p,.14);d.parent=g;em(p,.04+.16*ease(i))
    torus(.99,.05,mat('rim',(.22,.09,.035),.5,bump=.2),par=g,loc=(0,0,-.03))
    for k in range(14):
        a=math.pi/2+k*2*math.pi/14;q=(.88*math.cos(a),.88*math.sin(a),0);lathe([(.065,0),(.06,.04)],BRASS,loc=q,par=g,seg=24);b=mat('bu',(.75,.45,.18),.2,emi=(1,.66,.22));ball(.066,b,loc=(q[0],q[1],.08),par=g,seg=24);on=(k+i)%2 if i else 0;em(b,.5 if i==0 else (3.2 if on else .25))
def rustm(n,clean=(.66,.63,.58),amt=.5,dust=.55):
    "chrome that has given up: bright only where thumbs still rub it, blisters and bare rust everywhere else"
    m=D.materials.new(n);m.use_nodes=True;N_=m.node_tree.nodes;l=m.node_tree.links;b=N_['Principled BSDF'];tc=N_.new('ShaderNodeTexCoord').outputs['Object']
    def no(s,d=8,r=.68,ty='ShaderNodeTexNoise'):x=N_.new(ty);x.inputs['Scale'].default_value=s;x.inputs['Detail'].default_value=d;x.inputs['Roughness'].default_value=r;l.new(tc,x.inputs[0]);return x.outputs[0]
    def rg(v,a,c,lo=0,hi=1):x=N_.new('ShaderNodeMapRange');x.inputs[1].default_value=a;x.inputs[2].default_value=c;x.inputs[3].default_value=lo;x.inputs[4].default_value=hi;l.new(v,x.inputs[0]);return x.outputs[0]
    def mx(f,a,c):
        x=N_.new('ShaderNodeMix');x.data_type='RGBA'
        for q,i in((f,0),(a,6),(c,7)):
            if isinstance(q,tuple):x.inputs[i].default_value=(*q,1)
            else:l.new(q,x.inputs[i])
        return x.outputs[2]
    def ma(o,a,c):
        x=N_.new('ShaderNodeMath');x.operation=o
        for i,q in enumerate((a,c)):
            if isinstance(q,(int,float)):x.inputs[i].default_value=q
            else:l.new(q,x.inputs[i])
        return x.outputs[0]
    ao=N_.new('ShaderNodeAmbientOcclusion');ao.inputs['Distance'].default_value=.20;ao.samples=12;cv=ma('SUBTRACT',1.,ao.outputs['AO'])
    k=ma('ADD',no(2.1),ma('MULTIPLY',cv,.35));r=rg(k,.62-amt*.32,.70-amt*.24);pit=rg(no(21,5,.8),.52,.66);r=ma('MAXIMUM',r,ma('MULTIPLY',pit,.55))
    rc=mx(rg(no(7),.35,.66),(.16,.045,.014),(.46,.17,.045));rc=mx(rg(no(30,4,.8),.55,.72),rc,(.66,.31,.10));c=mx(r,clean,rc);d=ma('MULTIPLY',rg(ma('ADD',ma('MULTIPLY',no(3.,9,.72),.8),ma('MULTIPLY',cv,.7)),.36,.95),dust);c=mx(d,c,DUST);l.new(c,b.inputs['Base Color'])
    l.new(ma('MULTIPLY',ma('SUBTRACT',1.,r),ma('SUBTRACT',1.,d)),b.inputs['Metallic']);l.new(ma('ADD',.17,ma('ADD',ma('MULTIPLY',r,.62),ma('MULTIPLY',d,.3))),b.inputs['Roughness'])
    bp=N_.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.7;bp.inputs['Distance'].default_value=.035;l.new(ma('ADD',ma('MULTIPLY',r,.5),ma('MULTIPLY',ma('MULTIPLY',r,no(34,5,.8)),1.1)),bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal']);return m
def bell(i):
    t=ease(i);C.scene.camera.data.lens=112;R=rustm('bellr',amt=.60);R2=rustm('bellr2',amt=.72,dust=.7);S_=rustm('bells',(.5,.48,.45),.35)
    g0=emp();g0.rotation_euler=(math.radians(-27),math.radians(0),0);g0.location=(-.06,.10,-.2)
    # clamp round a stub of handlebar
    lathe([(.17,-1.05),(.17,1.05)],mat('bar',(.60,.58,.55),.22,1,wear=.3),rot=(0,math.pi/2,0),loc=(.02,-.02,-.36),par=g0);lathe(rnd([(.235,-.17),(.235,.17)],.02),R2,rot=(0,math.pi/2,0),loc=(.02,-.02,-.36),par=g0)
    # lower shell, then the dome with its rings and the worn nut on top
    lathe(rnd([(.20,-.18),(.62,-.10),(.79,.02),(.80,.11),(.78,.13)],.04),R2,par=g0)
    q=[(.835*math.cos(a*math.pi/2/20)**.82 if a<20 else 0,.14+.60*math.sin(a*math.pi/2/20)) for a in range(21)]
    lathe([(.80,.09),(.85,.085),(.865,.11),(.85,.14)]+q,R,par=g0)
    for r_,z_ in((.60,.565),(.335,.690)):torus(r_,.034,R,loc=(0,0,z_),par=g0)
    lathe(rnd([(.155,.70),(.155,.775),(.10,.80),(.10,.845),(.075,.875),(0,.885)],.03),S_,par=g0,seg=48)
    # thumb lever
    e=mv(emp(g0,(-.50,-.50,.03)),'arm');e.rotation_euler=(0,0,.30*t);box(.17,.62,.055,S_,loc=(-.10,-.26,0),rot=(0,0,-.35),par=e,bev=.025);o=lathe(rnd([(0,-.03),(.155,-.03),(.175,0),(.15,.05),(0,.075)],.03),R,loc=(-.235,-.60,.03),par=e);o.scale=(1.15,.9,1);lathe(rnd([(.10,-.03),(.10,.05),(.06,.07),(0,.075)],.02),S_,par=e,seg=32)
def spray(i):
    "a dented can of spray paint, and a splash of what comes out of it"
    t=ease(i);C.scene.camera.data.lens=112;can=emp();can.rotation_euler=(0,0,math.radians(-24));can.location=(.20,-.12,0)
    up=(-math.pi/2,0,0);wh=mat('can',(.78,.74,.66),.34,.25,coat=.3,wear=.26,wcol=(.33,.15,.06),bump=.05,dust=.8);tin=rustm('tin',amt=.35,dust=.5);P_=mat('pnt',(.9,.9,.9),.35,coat=.4,dust=.25)
    lathe(rnd([(0,-.98),(.36,-.98),(.385,-.95),(.385,-.90),(.37,-.88),(.37,.36)],.02),wh,rot=up,loc=(0,0,0),par=can)
    for y_ in(-.93,.37):torus(.378,.026,tin,rot=up,loc=(0,y_,0),par=can)
    lathe(rnd([(.37,.37),(.33,.47),(.21,.57),(.17,.58),(.17,.63),(.14,.65),(0,.65)],.03),tin,rot=up,par=can)
    n=mv(emp(can),'tip');lathe(rnd([(.095,.63-.05*t),(.10,.78-.05*t),(.085,.83-.05*t),(0,.835-.05*t)],.03),mat('tipm',(.86,.84,.78),.4,wear=.1,dust=.4),rot=up,par=n,seg=48);lathe([(.032,0),(.032,.03),(.012,.03),(.012,0)],DK,loc=(-.02,.75-.05*t,.085),par=n,seg=24)
    # a ball rattles in it, a label runs round it: here the paint shows
    lb=mv(lathe([(.3745,-.62),(.3765,-.60),(.3765,.10),(.3745,.12)],P_,rot=up,par=can),'paint')
    import random;random.seed(5)
    # the cloud it sprays
    for q in range(150):
        d=.14+1.12*random.random()**.8;y_=random.gauss(0,.20)*d;r_=(.012+.075*random.random()**2.2)*(.5+.8*d)*(1-min(.8,abs(y_)*1.3));mv(ball(r_,P_,sq=.35,loc=(.40-d,.63+y_+.04*d,-.1),seg=20),'paint')

def leds(i):
    "two fat little lamps on a twisted wire that has been through a few dust storms. 'one' and 'two' are the glass of each, for the light"
    C.scene.camera.data.lens=121;wire=mat('wire',(.018,.060,.030),.5,wear=.1,wcol=(.20,.16,.12),dust=.55);sock=mat('sock',(.012,.055,.026),.32,coat=.4,wear=.1,wcol=(.24,.19,.14),dust=.62);tape=mat('tape',(.62,.57,.47),.6,wear=.2,dust=.5)
    P=[V((-1.02,.60,-.12)),V((-.72,.46,0)),V((-.44,.30,.06)),V((-.12,.42,.02)),V((.10,.50,0)),V((.36,.34,.05)),V((.62,.16,.05)),V((.84,.30,0)),V((1.03,.52,-.12))];P=[p+V((-.05,.10,0)) for p in P]
    def cat(u):
        u=max(0,min(.9999,u))*(len(P)-1);k=int(u);f=u-k;g=lambda j:P[max(0,min(len(P)-1,j))];a,b,c,d=g(k-1),g(k),g(k+1),g(k+2);return .5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f*f*f)
    def tube(pts,r,m,seg=12,**k):
        vs=[];fs=[]
        for j,p in enumerate(pts):
            t=(pts[min(j+1,len(pts)-1)]-pts[max(j-1,0)]).normalized();x=t.cross(V((0,0,1))).normalized();y=t.cross(x)
            for q in range(seg):vs.append(p+(x*math.cos(q*2*math.pi/seg)+y*math.sin(q*2*math.pi/seg))*r)
        for j in range(len(pts)-1):
            for q in range(seg):a=j*seg+q;b=j*seg+(q+1)%seg;fs.append((a,b,b+seg,a+seg))
        me=D.meshes.new('t');me.from_pydata(vs,[],fs);me.update();return add(me,m,**k)
    for h in(0,math.pi):
        pts=[]
        for j in range(261):
            u=j/260;p=cat(u);t=(cat(u+.004)-cat(u-.004)).normalized();x=t.cross(V((0,0,1))).normalized();y=t.cross(x);w=u*58+h;pts.append(p+(x*math.cos(w)+y*math.sin(w))*.036)
        tube(pts,.040,wire)
    for nm,at,ang in(('one',(-.49,.37,.08),-10),('two',(.51,.27,.10),14)):
        e=emp(loc=at);e.rotation_euler=(0,0,math.radians(ang));dn=(math.pi/2,0,0)
        # the socket with its ribs, then the glass: fat below the collar, with a blunt tip
        lathe(rnd([(.09,-.10),(.165,-.07),(.185,.0),(.185,.30),(.205,.33),(.205,.37),(.17,.385)],.02),sock,rot=dn,par=e,flute=lambda a:1+.028*math.cos(a*16))
        lathe(rnd([(.196,.13),(.214,.15),(.214,.19),(.196,.21)],.01),sock,rot=dn,par=e)
        gl=mat('gl'+nm,(.86,.83,.78),.24,coat=.7,wear=.0,dust=.62,trans=.25)
        q=[(.165,.36),(.235,.44),(.285,.54),(.300,.64),(.288,.74),(.250,.84),(.195,.93),(.130,1.00),(.060,1.045),(0,1.055)]
        o=lathe(q,gl,rot=dn,par=e,flute=lambda a:1+.014*math.cos(a*10));mv(o,nm)
    lathe([(.085,-.07),(.088,.07)],tape,rot=(0,math.pi/2,.55),loc=(-.03,.585,.0))

GL=dict(fire=(1,.20,.0),laser=(.03,1,.16),lights=(.62,.10,1),face=(.08,1,.25),pellet=(.05,.22,1),horn=(1,.55,.08),whistle=(1,.55,.08),lever=(1,.10,.35))
def cut(i,k):
    t=ease(i);box(1.98,1.98,.12,mat('dark',(.03,.027,.024),.6,wear=.2),loc=(0,0,-.16),bev=.14)
    m=mat('plate',(.34,.25,.19),.5,.75,wear=.42,wcol=(.46,.19,.07),img=('c_'+k,.74),icol=(.055,.045,.04),emi=GL[k],bump=.10)
    N_=m.node_tree.nodes;e=emp(loc=(0,0,-.12*t));box(1.84,1.84,.14,m,loc=(0,0,.05),bev=.12,par=e);em(m,.05+1.2*t)
    # only the cut-out glows
    L=m.node_tree.links;b=N_['Principled BSDF'];mm=N_.new('ShaderNodeMix');mm.data_type='RGBA';mm.inputs[6].default_value=(0,0,0,1);mm.inputs[7].default_value=(*GL[k],1);L.new(N_[m['img']].outputs[0],mm.inputs[0]);L.new(mm.outputs[2],b.inputs['Emission Color'])
    for x in(-.77,.77):
        for y in(-.77,.77):lathe(rnd([(.07,0),(.07,.03),(0,.05)],.02),STEEL,loc=(x,y,.12),seg=32,par=e)
    if t>0:
        l=D.lights.new('p','POINT');l.energy=10*t;l.color=GL[k];l.shadow_soft_size=.4;o=D.objects.new('p',l);o.location=(0,0,.9);C.scene.collection.objects.link(o)
ALL=dict(fire=fire,pellet=pellet,face=face,lights=lights,ghost=ghost,horn=horn,whistle=whistle,lever=lever,laser=laser,bell=bell,spray=spray,leds=leds,
 b_red=lambda i:arcade(i,(.70,.028,.012),(1,.16,.0)),b_amber=lambda i:arcade(i,(.80,.33,.015),(1,.42,.03)),b_green=lambda i:arcade(i,(.02,.42,.08),(.04,1,.14)),
 s_orange=lambda i:sign(i,(.84,.155,.022)),s_teal=lambda i:sign(i,(.02,.30,.27)))
FLAT={'a':.55,'b':.32,'c':.42,'d':.5}[ST]
for w in WHAT:
    for i in FR:
        reset();mats();cut(i,w) if ST=='d' else ALL[w](i);g=emp();g.scale=(1,1,FLAT)
        if ST=='d':C.scene.camera.data.lens=116
        if ST=='c':
            C.scene.camera.data.shift_y=-.035;C.scene.camera.data.lens=117;q=.80 if w not in('lever','laser') else .84;g.scale=(q,q,FLAT);g.location=(0,.10 if w!='laser' else .0,.03)
        for o in list(C.scene.collection.objects):
            if o!=g and o.parent is None and o.type in('MESH','EMPTY'):o.parent=g
        if ST=='c':
            # the dashboard it is set into: old car paint over steel
            box(2.02,2.34,.16,mat('dash',(.045,.19,.20),.45,coat=.2,wear=.42,wcol=(.20,.085,.04),bump=.05),loc=(0,-.08,-.10),bev=.10)
            for x in(-.9,.9):
                for y in(-1.14,.98):lathe(rnd([(.06,0),(.06,.02),(0,.035)],.01),STEEL,loc=(x,y,-.02),seg=32)
        def top(o):
            while o:
                if o.get('mv'):return o['mv']
                o=o.parent
            return ''
        if PART:
            for o in C.scene.objects:
                if o.type=='MESH':o.hide_render=top(o)!=('' if PART=='base' else PART)
            if PART=='knob':
                for o in list(C.scene.objects):
                    if o.type=='LIGHT':o.hide_render=True
                L_=D.lights.new('o','AREA');L_.size=5;L_.energy=330;L_.color=(1,.88,.74);o=D.objects.new('o',L_);C.scene.collection.objects.link(o);o.location=(0,0,5)
        C.scene.render.filepath=os.path.abspath(f'r/{ST if ST!="a" else ""}{w}{PART}_{i}.png');bpy.ops.render.render(write_still=True)
