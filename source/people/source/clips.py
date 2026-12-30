import bpy,sys,os,json,numpy as np
from mathutils import *
KEEP=['pelvis','spine_01','spine_02','spine_03','neck_01','head']+[a+s for s in('_l','_r') for a in('clavicle','upperarm','lowerarm','hand','thigh','calf','foot')]
MAP={'pelvis':'hip','spine_01':'abdomen','spine_02':'abdomen','spine_03':'chest','neck_01':'neck','head':'head'}
for s,q in(('_l','l'),('_r','r')):MAP.update({'clavicle'+s:q+'Collar','upperarm'+s:q+'Shldr','lowerarm'+s:q+'ForeArm','hand'+s:q+'Hand','thigh'+s:q+'Thigh','calf'+s:q+'Shin','foot'+s:q+'Foot'})
JT=json.load(open('/root/hum/out/coat.json'))['joints']
FPS=20
# name: kind, shortest and longest loop in seconds
C={'103_07':'walk','104_19':'walk','132_34':'walk','105_30':'walk','07_01':'walk','111_05':'dance','113_04':'dance','141_12':'dance','120_05':'dance','120_06':'dance','60_01':'dance','60_05':'dance','61_01':'dance','55_02':'dance','143_35':'dance','103_03':'dance','94_01':'dance','111_28':'idle','140_06':'idle','140_07':'idle','113_21':'idle','141_16':'idle'}
def qv(q):return np.array([q.x,q.y,q.z,q.w])
out={}
for f,kind in C.items():
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.fbx(filepath=f'/root/hum/mc/{f}.fbx');o=[x for x in bpy.data.objects if x.type=='ARMATURE'][0];sc=bpy.context.scene
    a,b=o.animation_data.action.frame_range;fps=sc.render.fps;mw=o.matrix_world.to_3x3().normalized();n=int((b-a)/fps*FPS);D=o.data.bones
    rest={k:(mw@D[k].matrix_local.to_3x3()).normalized() for k in set(MAP.values())}
    al={}
    for t,s in MAP.items():
        if t[:-2] in('upperarm','lowerarm','hand','thigh','calf'):
            u=(Vector(JT[t][1])-Vector(JT[t][0])).normalized();e=(mw@(D[s].tail_local-D[s].head_local)).normalized();al[t]=u.rotation_difference(e).to_matrix()
        else:al[t]=Matrix.Identity(3)
    hip0=(o.matrix_world@D['hip'].head_local).z;Q=np.zeros((n,20,4));P=np.zeros((n,3));F=np.zeros((n,2,3))
    fl=min((o.matrix_world@D[x].head_local).z for x in('lFoot','rFoot'))
    for i in range(n):
        fr=a+i*fps/FPS;sc.frame_set(int(fr),subframe=fr-int(fr));pb=o.pose.bones
        for j,t in enumerate(KEEP):
            s=MAP[t];R=(mw@pb[s].matrix.to_3x3()).normalized()@rest[s].transposed()
            if t=='spine_01':  # half of the way between hip and abdomen
                R0=(mw@pb['hip'].matrix.to_3x3()).normalized()@rest['hip'].transposed();R=R0.to_quaternion().slerp(R.to_quaternion(),.5).to_matrix()
            Q[i,j]=qv((R@al[t]).to_quaternion())
        P[i]=(o.matrix_world@pb['hip'].head)[:]
        for k,x in enumerate(('lFoot','rFoot')):F[i,k]=(o.matrix_world@pb[x].head)[:]
    leg=np.median(P[:,2])-F[:,:,2].min();P=P/leg;F=F/leg
    for i in range(1,n):
        s=np.sign((Q[i]*Q[i-1]).sum(-1,keepdims=True));s[s==0]=1;Q[i]*=s
    out[f]=dict(kind=kind,Q=Q,P=P,F=F,leg=leg,hip0=(hip0-fl)/leg)
    print('@@',f,kind,n/FPS,'leg',round(leg,1),'range',np.ptp(P,0).round(2),flush=True)
import pickle;pickle.dump(out,open('/root/hum/mc/raw.pkl','wb'));sys.stdout.flush();os._exit(0)
