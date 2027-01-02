# s1.py <w|m>: body, clothes and hair standing, fingers already closed around a grip -> out/<id>_s1.blend, out/<id>_rest.json
import sys,json;sys.path[:0]=['/root/hum','/root/hum/hero']
from human import *
from spec import *
from scipy.optimize import minimize
import numpy as np
id_=sys.argv[1];b,P,arm=build(SPEC[id_]);VL=bpy.context.view_layer;VL.update();pb=arm.pose.bones;G={}
toP=lambda v:[-v[1],v[2],-v[0]] # Blender to the page: forward x, up y, right z
RG,RF=.0172,.0095
for q,s in(('_l',1),('_r',-1)):
    hh=pb['hand'+q].head.copy();f=(pb['middle_01'+q].head-hh);f.normalize();w=(pb['index_01'+q].head-pb['pinky_01'+q].head);w=(w-f*w.dot(f)).normalized();n=f.cross(w)*(1 if 1 else 1)
    th=pb['thumb_03'+q].tail-hh
    if n.dot(th)<0:n=-n
    # the grip lies across the palm, where the fingers begin to bend
    R0=RG+RF;kn=(pb['index_01'+q].head+pb['pinky_01'+q].head+pb['middle_01'+q].head+pb['ring_01'+q].head)/4-hh;a=kn.dot(f)+.004;c0=hh+f*a+n*(kn.dot(n)+R0+.002);skew=(w+f*-.16).normalized()
    def dist(p):
        d=p-c0;d=d-skew*d.dot(skew);return d
    # fingers next to each other, as on a bar
    for fi,sp in(('index',-.15),('ring',.13),('pinky',.27),('middle',0.)):
        B=pb[f'{fi}_01{q}'];h=B.head.copy();d=(pb[f'{fi}_03{q}'].tail-h);d=d-n*d.dot(n);cur=math.atan2(d.dot(w),d.dot(f));want=-.02-sp*.45;ax=f.cross(w);B.matrix=Matrix.Translation(h)@Matrix.Rotation(want-cur,4,ax)@Matrix.Translation(-h)@B.matrix;VL.update()
    for fi in('index','middle','ring','pinky'):
        for k in(1,2,3):
            B=pb[f'{fi}_0{k}{q}'];h=B.head.copy();M0=B.matrix.copy();best=None
            for deg in range(-10,115,2):
                M=Matrix.Translation(h)@Matrix.Rotation(math.radians(deg),4,w if n.cross(f).dot(w)<0 else -w)@Matrix.Translation(-h)
                # ends on the grip's surface: both the middle and the end of this bone stay just outside it
                t=M@B.tail;m=M@((B.head+B.tail)/2);e=abs(dist(t).length-R0)+.6*max(0,R0*.97-dist(m).length)*3+(deg<0)*.002
                if best is None or e<best[0]-1e-5:best=(e,M)
            B.matrix=best[1]@M0;VL.update()
    # thumb: under the grip, toward the fingertips
    T=[pb[f'thumb_0{k}{q}'] for k in(1,2,3)];M0=[t.matrix.copy() for t in T];J=[T[0].head.copy(),T[1].head.copy(),T[2].head.copy(),T[2].tail.copy()]
    def run(x):
        Ms=[];A=Matrix.Identity(4);p=[v.copy() for v in J]
        for k in range(3):
            h=A@J[k];R=Matrix.Rotation(x[k*2],4,w)@Matrix.Rotation(x[k*2+1],4,f if k==0 else n)
            A=Matrix.Translation(h)@R@Matrix.Translation(-h)@A;Ms.append(A.copy());p[k+1]=A@J[k+1]
        return Ms,p
    def cost(x):
        _,p=run(x);e=0
        for i,(q_,g) in enumerate(((p[1],.5),((p[1]+p[2])/2,1),(p[2],1),((p[2]+p[3])/2,1.5),(p[3],1.5))):
            r=dist(q_).length;e+=g*(max(0,R0+.001-r)*6+max(0,r-R0-.003)*(1.3 if i>1 else .0))**2*1e4
        d=dist(p[3]);tg=(n*.75+f*.65).normalized();e+=.8*(1-d.normalized().dot(tg));al=(p[3]-hh).dot(w)-(pb['index_01'+q].head-hh).dot(w);e+=40*max(0,abs(al+.012)-.006)**2*10
        return e+.05*float(np.dot(x,x))
    best=min((minimize(cost,np.array(s0),method='Nelder-Mead',options=dict(maxiter=1500,xatol=1e-3,fatol=1e-5)) for s0 in(np.zeros(6),np.array([.3,.3,.2,0,.2,0]),np.array([-.3,-.3,-.2,0,-.2,0]))),key=lambda r:r.fun)
    for t,m0,M in zip(T,M0,run(best.x)[0]):t.matrix=M@m0;VL.update()
    print('thumb',q,round(best.fun,3),best.x.round(2))
    G[q]=dict(o=toP(hh),f=toP((f-skew*f.dot(skew)).normalized()),n=toP(n),c=toP(c0),w=toP(skew))
aw=arm.matrix_world;J={k:[toP(aw@arm.data.bones[k].head_local),toP(aw@arm.data.bones[k].tail_local)] for k in KEEP}
ey=P['eyes'];ez=sum((ey.matrix_world@v.co).z for v in ey.data.vertices)/len(ey.data.vertices)
json.dump(dict(rest=[J[k][0] for k in KEEP],tail=[J[k][1] for k in KEEP],grip=[G['_l'],G['_r']],eye=ez),open(f'/root/hum/out/{id_}_rest.json','w'))
for k,o in P.items():o['part']=k
b['part']='body'
bpy.ops.wm.save_as_mainfile(filepath=f'/root/hum/out/{id_}_s1.blend')
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=12;sc.cycles.use_denoising=True;sc.render.resolution_x=sc.render.resolution_y=500;w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True
L=bpy.data.lights.new('s','SUN');L.energy=3;o=bpy.data.objects.new('s',L);sc.collection.objects.link(o);o.rotation_euler=(.9,0,.6)
me=bpy.data.meshes.new('g');c=Vector((-G['_l']['c'][2],-G['_l']['c'][0],G['_l']['c'][1]));wv=Vector((-G['_l']['w'][2],-G['_l']['w'][0],G['_l']['w'][1]))
bpy.ops.mesh.primitive_cylinder_add(radius=RG,depth=.2,location=c,rotation=wv.to_track_quat('Z','Y').to_euler())
cd=bpy.data.cameras.new('c');cd.lens=90;cam=bpy.data.objects.new('c',cd);sc.collection.objects.link(cam);sc.camera=cam
for i,d in enumerate((Vector((.3,-.5,.5)),Vector((.2,-.4,-.55)),Vector((.6,.3,.1)))):
    cam.location=c+d;cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();sc.render.filepath=f'/tmp/s1{id_}_{i}.png';bpy.ops.render.render(write_still=True)
print('OK1')
