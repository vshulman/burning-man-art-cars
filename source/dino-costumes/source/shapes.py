# The three costumes as rounded volumes. Page space: x forward, y up, z right, metres. Built round the rest pose of the person inside.
import numpy as np
B={k:i for i,k in enumerate('body neck head jaw tail1 tail2 thL caL foL thR caR foR uaL laL uaR laR bootL bootR tutu'.split())}
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def smax(a,b,k):return -smin(-a,-b,k)
def cone(p,a,b,ra,rb,sz=1.):  # a bar with two radii; sz: wider (>1) or narrower across
    a=np.array(a,np.float32);b=np.array(b,np.float32);q=p-a;d=b-a;q=q*np.array([1,1,1/sz],np.float32);d=d*np.array([1,1,1/sz],np.float32)
    t=np.clip((q@d)/(d@d),0,1);return np.linalg.norm(q-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def ell(p,c,r):
    r=np.array(r,np.float32);q=(p-np.array(c,np.float32))/r;k=np.linalg.norm(q,axis=-1);g=np.linalg.norm(q/r,axis=-1);return k*(k-1)/np.maximum(g,1e-6)
def plane(p,o,n):n=np.array(n,np.float32);n=n/np.linalg.norm(n);return (p-np.array(o,np.float32))@n
def sides(f,names):  # a limb on both sides: f works on z>0
    return lambda p:None
def P(name,bone,f,k=.03,pair=False):return dict(name=name,bone=bone,f=f,k=k,pair=pair)
V=lambda *a:a
def raptor():
    up=lambda p:smax(smin(smin(cone(p,V(.90,1.60,0),V(1.16,1.62,0),.225,.190,.84),cone(p,V(1.16,1.62,0),V(1.70,1.64,0),.190,.110,.92),.05),ell(p,V(1.70,1.66,0),(.125,.105,.115)),.05),-plane(p,V(.95,1.50,0),(-.10,1,0)),.03)
    lo=lambda p:smax(smin(cone(p,V(.90,1.44,0),V(1.20,1.30,0),.190,.140,.90),cone(p,V(1.20,1.30,0),V(1.68,1.12,0),.140,.062,1.1),.05),plane(p,V(.95,1.43,0),(.34,1,0)),.025)
    return dict(person='afro',lo=(-1.05,-.02,-.55),hi=(1.85,1.90,.55),parts=[
     P('rump','body',lambda p:smin(ell(p,V(-.06,.84,0),(.34,.27,.265)),cone(p,V(-.02,1.0,0),V(-.02,1.055,0),.20,.185),.08)),
     P('chest','body',lambda p:smin(ell(p,V(.46,.88,0),(.39,.36,.275)),cone(p,V(.56,1.0,0),V(.76,1.22,0),.29,.20,.9),.06),.05),
     P('neck','neck',lambda p:cone(p,V(.76,1.24,0),V(.86,1.52,0),.19,.185,.86),.03),
     P('upper','head',up,.02),P('lower','jaw',lo,.02),
     P('tailA','tail1',lambda p:cone(p,V(-.26,.90,0),V(-.62,.99,0),.20,.115,.9),.05),P('tailB','tail2',lambda p:cone(p,V(-.62,.99,0),V(-1.0,1.05,0),.115,.012,.9),.03),
     P('thigh','th',lambda p:cone(p,V(-.01,.80,.14),V(.04,.50,.15),.205,.158),.025,1),P('shin','ca',lambda p:cone(p,V(.05,.50,.145),V(.035,.20,.168),.143,.100),.03,1),
     P('cuff','fo',lambda p:smax(smin(cone(p,V(.03,.19,.17),V(.05,.10,.172),.098,.115),cone(p,V(.05,.09,.172),V(.17,.045,.174),.105,.062,1.15),.03),-plane(p,V(0,.018,0),(0,1,0)),.01),.015,1),
     P('upperarm','ua',lambda p:cone(p,V(.42,.82,.245),V(.43,.52,.30),.145,.140),.02,1),P('forearm','la',lambda p:smin(cone(p,V(.43,.51,.30),V(.84,.62,.26),.138,.078),cone(p,V(.88,.61,.255),V(1.05,.555,.255),.052,.072,.7),.02),.03,1),
     P('navy','boot',lambda p:smin(cone(p,V(.0,1.03,.15),V(.27,1.09,.245),.10,.108),cone(p,V(.27,1.09,.245),V(.29,1.02,.27),.108,.095),.02),.008,1),
     P('boot','boot',lambda p:smin(cone(p,V(.285,.985,.285),V(.31,.865,.31),.105,.118),cone(p,V(.33,.85,.315),V(.43,.835,.325),.112,.092),.03),.008,1)])
def trex():
    up=lambda p:smax(smin(smin(smin(cone(p,V(.48,1.27,0),V(.76,1.28,0),.25,.235,1.34),cone(p,V(.76,1.26,0),V(1.02,1.24,0),.225,.175,1.34),.04),cone(p,V(.44,1.47,.0),V(.82,1.41,0),.06,.05,2.8),.06),ell(p*np.array([1,1,1],np.float32),V(1.09,1.30,0),(.11,.095,.19)),.04),-plane(p,V(.5,1.125,0),(-.02,1,0)),.03)
    def brow(p):q=p.copy();q[...,2]=np.abs(q[...,2]);return cone(q,V(.48,1.475,.20),V(.76,1.455,.17),.085,.05)
    a=np.radians(-56);ux,uy=np.cos(a),np.sin(a)
    def lo(p):
        q=p-np.array([.50,1.06,0],np.float32);u=q[...,0]*ux+q[...,1]*uy;w=-q[...,0]*uy+q[...,1]*ux;z=q[...,2] # u along the jaw, w towards the mouth
        L=.62;hw=.335*np.sqrt(np.clip(1-np.clip((u-.22)/(L-.22),0,1)**2.6,0,1))+1e-3;e=np.abs(z)-hw;e2=u-L;o=np.maximum(np.maximum(e*.8,e2),-u-.06)
        th=.085;bulge=.045*np.clip(1-(z/.34)**2,0,1);d=np.maximum(np.abs(w+.05+bulge*.5)-(th*.5+bulge*.5),0)
        return np.hypot(np.maximum(o+.05,0),d)-.05+np.minimum(np.maximum(o+.05,0),0)
    return dict(person='vest',lo=(-1.0,-.02,-.68),hi=(1.35,1.68,.68),parts=[
     P('rump','body',lambda p:smin(ell(p,V(-.06,.93,0),(.37,.29,.31)),cone(p,V(-.01,1.12,0),V(-.01,1.20,0),.20,.19),.10)),
     P('chest','body',lambda p:ell(p,V(.22,.93,0),(.30,.28,.285)),.05),
     P('neck','neck',lambda p:cone(p,V(.26,1.05,0),V(.47,1.17,0),.235,.235,1.12),.03),
     P('upper','head',lambda p:smin(up(p),brow(p),.02),.015),P('lower','jaw',lo,.012),
     P('tailA','tail1',lambda p:cone(p,V(-.28,.93,0),V(-.58,.86,0),.20,.12),.05),P('tailB','tail2',lambda p:cone(p,V(-.58,.86,0),V(-.90,.83,0),.12,.014),.03),
     P('thigh','th',lambda p:cone(p,V(-.01,.84,.165),V(.03,.52,.175),.215,.165),.03,1),P('shin','ca',lambda p:smin(cone(p,V(.03,.52,.175),V(.025,.42,.18),.160,.128),cone(p,V(.02,.36,.19),V(.01,.20,.205),.132,.112),.012),.012,1),
     P('cuff','fo',lambda p:smax(smin(cone(p,V(.01,.20,.205),V(.03,.11,.208),.112,.130),cone(p,V(.04,.10,.208),V(.15,.065,.212),.118,.075,1.15),.03),-plane(p,V(0,.045,0),(-.15,1,0)),.01),.015,1),
     P('stump','boot',lambda p:cone(p,V(-.02,1.04,.25),V(.00,.99,.37),.085,.075),.008,1),
     P('boot','boot',lambda p:smin(smin(cone(p,V(.00,.97,.385),V(.01,.82,.455),.098,.088),cone(p,V(.01,.81,.455),V(.03,.71,.49),.085,.100),.015),cone(p,V(.05,.70,.495),V(.19,.675,.525),.100,.062),.03),.008,1)])
def horned():
    toes=lambda p:np.minimum.reduce([ell(p,V(.15,.12,.165+d),(.125,.080,.080)) for d in(-.105,0,.105)])
    return dict(person='suit',lo=(-1.05,-.02,-.72),hi=(1.15,2.12,.72),parts=[
     P('belly','body',lambda p:smin(ell(p,V(-.06,.80,0),(.37,.50,.375)),ell(p,V(-.06,1.08,0),(.35,.40,.37)),.10)),
     P('hump','neck',lambda p:ell(p,V(-.17,1.46,0),(.37,.50,.43)),.025),
     P('head','head',lambda p:smin(smin(smin(ell(p,V(.27,1.42,0),(.34,.34,.375)),cone(p,V(.30,1.34,0),V(.62,1.08,0),.31,.265,1.15),.07),ell(p,V(.72,1.00,0),(.22,.235,.285)),.07),ell(p,V(.36,1.08,0),(.32,.26,.40)),.06),.015),
     P('nosehorn','head',lambda p:smin(cone(p,V(.72,1.18,0),V(.90,1.33,0),.125,.075),cone(p,V(.90,1.33,0),V(1.00,1.53,0),.075,.006),.03),.006),
     P('browhorn','head',lambda p:smin(cone(p,V(.36,1.62,.23),V(.50,1.80,.34),.095,.060),cone(p,V(.50,1.80,.34),V(.58,1.99,.40),.060,.005),.02),.006,1),
     P('tailA','tail1',lambda p:cone(p,V(-.30,.60,0),V(-.56,.42,0),.22,.13),.05),P('tailB','tail2',lambda p:cone(p,V(-.56,.42,0),V(-.80,.31,0),.13,.02),.03),
     P('thigh','th',lambda p:cone(p,V(-.02,.46,.165),V(.01,.33,.165),.20,.185),.03,1),P('shin','ca',lambda p:cone(p,V(.01,.34,.165),V(.03,.22,.165),.185,.150),.02,1),
     P('foot','fo',lambda p:smax(smin(ell(p,V(.085,.145,.165),(.20,.105,.165)),cone(p,V(.02,.22,.165),V(.03,.16,.165),.14,.15),.02),-plane(p,V(0,.045,0),(0,1,0)),.012),.012,1),
     P('upperarm','ua',lambda p:cone(p,V(-.02,1.30,.36),V(.16,1.05,.46),.155,.140),.02,1),P('forearm','la',lambda p:cone(p,V(.17,1.04,.46),V(.33,.90,.425),.138,.115),.02,1)])
S=dict(raptor=raptor,trex=trex,horned=horned)
def expand(c):  # pairs become a left (z<0) and a right (z>0) one
    o=[]
    for q in c['parts']:
        if not q['pair']:o.append((q['name'],q['bone'],q['f'],q['k']));continue
        for s,t in((-1,'L'),(1,'R')):
            def f(p,g=q['f'],s=s):r=p.copy();r[...,2]*=s;return g(r)
            o.append((q['name']+t,q['bone']+t if q['bone']+t in B else q['bone'],f,q['k']))
    return o
def field(c,p,each=False):
    E=expand(c);D=[f(p).astype(np.float32) for _,_,f,_ in E];d=D[0]
    for x,(_,_,_,k) in zip(D[1:],E[1:]):d=smin(d,x,k)
    if c['person']=='suit':d=np.maximum(d,-np.maximum(np.abs(p[...,2])-.02,p[...,1]-.37))  # two separate legs, or a web of cloth hangs between the feet
    return (d,np.stack(D,-1),E) if each else d
