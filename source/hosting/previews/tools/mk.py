import json,math,re,subprocess
cars=json.loads(subprocess.check_output(['node','-e',"import('./site/cars.js').then(m=>console.log(JSON.stringify(m.CARS.map(c=>({id:c.id,view:c.view,tall:c.tall,w:c.w})))))"]))
P={ # car: background car, who drives (m: main car breathes fire / plays, bg: the one behind does), extras
'la-contessa':('el-pulpo-mecanico','bg',{}),'neverwas-haul':('abraxas','bg',{}),'abraxas':('baaahs','m',{}),'golden-mean':('lucy-escargo','m',{}),
'robot-heart':('sepia-lux','m',{}),'el-pulpo-mecanico':('baaahs','m',{}),'mayan-warrior':('axolotl','m',{'las':1}),'mister-fusion':('el-pulpo-magnifico','bg',{}),
'walking-pod':('el-pulpo-mecanico','bg',{}),'ghost':('retroman','m',{'fire':0}),'valyrian-steel':('abraxas','bg',{}),'axolotl':('sepia-lux','m',{}),
'burnstream-lighthouse':('la-contessa','m',{'fire':0}),'sepia-lux':('el-pulpo-magnifico','bg',{}),'el-pulpo-magnifico':('lucy-escargo','m',{}),'lucy-escargo':('golden-mean','bg',{}),
'mayan-warrior-galaxyer':('abraxas','m',{'las':1}),'retroman':('ghost','m',{'fire':0}),'dont-panic':('el-pulpo-mecanico','bg',{'fire':1}),'baaahs':('el-pulpo-mecanico','bg',{}),'the-bull':('neverwas-haul','m',{})}
try: X=json.load(open('extra.json'))
except FileNotFoundError: X={}
o=[]
for c in cars:
    b,d,e=P[c['id']];v=c['view'];s=dict(car=c['id'],bg=b,drv=d,t=20.4,dir=1.2,at=[20,-200],yaw=-math.atan2(v[2],v[0]),byaw=-.7,fov=48,bh=1.72,bw=1.05,cx=-.24,cy=.02,y=1.0,**e);s.update(X.get(c['id'],{}));o.append(s)
json.dump(o,open('shots.json','w'))
