import sys,os,math,glob,random,re
sys.path.insert(0,'/root/hum')
from mpfb_boot import *
from mathutils import *
def build(s):
    'one person from a spec; returns the list of mesh objects and the armature, metres, Z up'
    m={'gender':s['g'],'age':s.get('age',.5),'muscle':s.get('mus',.55),'weight':s.get('w',.5),'proportions':s.get('prop',.65),'height':s.get('h',.5),'cupsize':s.get('cup',.45),'firmness':.6,'race':dict(zip(('asian','caucasian','african'),s['race']))}
    b=HS.create_human(macro_detail_dict=m,scale=.1)
    R=random.Random(s['seed']);T='/root/hum/mp/data/targets/'
    k=s.get('var',.5)
    for d in ('nose','cheek','chin','head','mouth','forehead','eyes','ears'):
        F=[f for f in sorted(glob.glob(T+d+'/*.target.gz')) if not re.search('asym|incr-trans|decr-trans|backforward|-trans-',f)]
        for f in R.sample(F,min(3,len(F))):
            try:TS.load_target(b,f,weight=R.uniform(.1,k))
            except Exception as e:print('target',f,e)
    U='/root/hum/mp/data/targets/expression/units/caucasian/'
    for n,w in {'mouth-corner-puller':.45,'eye-left-opened-up':.15,'eye-right-opened-up':.15,**s.get('face',{})}.items():TS.load_target(b,U+n+'.target.gz',weight=w)
    HS.add_builtin_rig(b,s.get('rig','game_engine'))
    sk=glob.glob(f"{A}/skins/{s['skin']}/*.mhmat")[0]
    HS.set_character_skin(sk,b,skin_type='GAMEENGINE',material_instances=False)
    def add(kind,name,typ):
        f=[x for x in glob.glob(f'{A}/{kind}/{name}/*.mhclo')]
        assert f,name
        return HS.add_mhclo_asset(f[0],b,asset_type=typ,subdiv_levels=0,material_type='GAMEENGINE' if 0 else 'MAKESKIN')
    P={}
    P['eyes']=add('eyes','low-poly','Eyes')
    P['brow']=add('eyebrows',s.get('brow','eyebrow001'),'Eyebrows')
    P['lash']=add('eyelashes','eyelashes01','Eyelashes')
    for c in s['wear']:P[c]=add('clothes',c,'Clothes')
    if s.get('hair'):P['hair']=add('hair',s['hair'],'Hair')
    arm=b.parent or [o for o in bpy.data.objects if o.type=='ARMATURE'][0]
    return b,P,arm
