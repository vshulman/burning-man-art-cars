# per-part paint colour on top of lib.py: B2 stores a tint with every face, bake.py multiplies it into the baked shading
from lib import *
M.update(matte=mat('matte',tex='matte_c.jpg',orm='matte_orm.jpg',nor='matte_n.jpg'),rust=mat('rust',tex='rust_c.jpg',orm='rust_orm.jpg',nor='rust_n.jpg'),paint=mat('paint',tex='paint_c.jpg',orm='paint_orm.jpg',nor='paint_n.jpg'),alu=mat('alu',tex='alu_c.jpg',orm='alu_orm.jpg',nor='alu_n.jpg'),
 steel=mat('steel',tex='steel_c.jpg',orm='steel_orm.jpg',nor='steel_n.jpg'),dark=mat('dark',(.02,.019,.018),.6,.4),glow=mat('glow',(1,.8,.5),.3,0,emit=(1,.62,.25)),red=mat('red',(.5,.02,.01),.3,0,emit=(1,.06,.02)),sign=mat('sign',(.6,.03,.02),.5,0,emit=(1,.05,.02)),wood=mat('wood',tex='wood_c.jpg',nor='wood_n.jpg',rough=.75))
class B2(B):
    def __init__(s): super().__init__(); s.t={}; s.tint=(1,1,1); s.X=None
    def add(s,m,verts,faces,uv=None,smooth=True):
        if s.X is not None:
            if uv is None: uv=[(v[0]*.8+v[1]*.8,v[2]*.8) for v in verts]
            verts=[s.X@V(v) for v in verts]
        super().add(m,verts,faces,uv,smooth); s.t.setdefault(m,[]).extend([s.tint]*len(verts))
    def make(s,name,parent=None,origin=(0,0,0)):
        obs=super().make(name,parent,origin)
        for ob,m in zip(obs,s.p):
            a=ob.data.color_attributes.new('tint','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.hstack([np.array(s.t[m],np.float32),np.ones((len(s.t[m]),1),np.float32)]).ravel())
            ob.data.validate()
        return obs
def empty(n,loc=(0,0,0),parent=None,rz=0):
    e=bpy.data.objects.new(n,None); sc.collection.objects.link(e); e.location=loc; e.rotation_euler=(0,0,rz); e.parent=parent; return e
def rr(a,b): return random.uniform(a,b)
def T(loc=(0,0,0),rz=0,ry=0,rx=0,s=1): return Matrix.Translation(loc)@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(ry,4,'Y')@Matrix.Rotation(rx,4,'X')@Matrix.Scale(s,4)
def wheel(name,x,y,R,W,b=None,rim=(1,1,1)):
    e=empty('wheel_'+name,(x,y,R)); w=B2(); sd=1 if y>0 else -1; a=(0,sd,0); h=W/2
    pr=[(-h*.8,R*.62),(-h,R*.72),(-h,R*.88),(-h*.82,R*.975),(-h*.3,R),(h*.3,R),(h*.82,R*.975),(h,R*.88),(h,R*.72),(h*.8,R*.62)]
    w.lathe('rubber',(0,0,0),a,pr,36)
    n=30
    for i in range(n):
        t=2*pi*i/n
        for q in(-1,1): w.box('rubber',(math.cos(t)*R*.995,q*W*.25,math.sin(t)*R*.995),(.022,W*.42,.05*R/.4),Matrix.Rotation(-t,3,'Y')@Matrix.Rotation(q*.35,3,'X'),.004)
    w.tint=rim; w.lathe('paint',(0,0,0),a,[(h*.75,R*.64),(h*.62,R*.6),(h*.1,R*.56),(h*.12,R*.42),(h*.45,R*.30),(h*.5,R*.16),(h*.95,R*.14),(h,R*.06),(h,.0)],28)
    for i in range(8): t=i*pi/4; w.rivet('steel',(math.cos(t)*R*.23,sd*h*.5,math.sin(t)*R*.23),a,.016)
    w.make('wheel_'+name,parent=e); return e
