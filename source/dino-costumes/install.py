# python3 install.py <site folder> : adds the three people in dinosaur costumes, once. Writes nothing if a line is not as expected.
import sys,os,shutil
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));n=open(S+'/night.js',encoding='utf8').read();a=open(S+'/app.js',encoding='utf8').read()
if 'costumes.js' in a:sys.exit('already installed')
def r(s,x,y,f):
    if s.count(x)!=1:sys.exit(f'{f}: expected once, found {s.count(x)}: {x}')
    return s.replace(x,y)
N=lambda x,y:r(n,x,y,'night.js')
# the first group of walkers is the three friends: room between them, out of the rain, a slower step
n=N("const m=Math.min(n.walk-c,pick([1,2,2,3,4]));let lead=null;for(let j=0;j<m;j++){const a=add('walk',{cr:.90+rnd()*.28});","const m=c?Math.min(n.walk-c,pick([1,2,2,3,4])):3;let lead=null;for(let j=0;j<m;j++){const a=add('walk',{cr:.90+rnd()*.28});if(!c0)a.suit=j;")
n=N("let kw=0;for(let c=0;c<n.walk;){","let kw=0;for(let c=0,c0=0;c<n.walk;c0++){")
n=N("else lead=a;c++}}","else lead=a;c++;if(a.suit!=null){a.dry=1;a.cr=.86;a.s=1;if(j)a.off=[-.5-.3*j,j>1?-1.9:1.9]}}}")
# who is dressed up right now: by day, when the costumes are there. Nobody changes while you look
n=N("if(this.away){a.fade=Math.max(0,a.fade-dt*4);","if(a.suit!=null){const on=this.suits&&uN.value<(a.wear?.75:.6)?1:0;if(on!=(a.wear||0)&&(a.fade<=.01||!this.sees(a.x,a.z,e)&&(a.R||99)>7)){a.wear=on;a.pi=a.kind=a.pr=a.lr=null}}if(this.away){a.fade=Math.max(0,a.fade-dt*4);")
# standing friends dance at most stops, with or without a sound car
n=N("this.steer(a,e,want,wx,wz,dt,cars,dn);","if(a.wear){const l=a.lead||a;if(l===a&&a.dw>0)a.dw+=dt*.6;if(l.dw>0&&!want&&(a.at||l===a)&&((l.stand||0)+l.i)%4)a.dance=1}this.steer(a,e,want,wx,wz,dt,cars,dn);")
n=N("gy=rd?1.0:.45;let dx","gy=rd?1.0:a.wear?1.05:.45;let dx")
n=N("m=rd&&b.k=='ride'?1.25:gy+.35;","m=rd&&b.k=='ride'?1.25:a.wear&&b.wear?2.3:a.wear||b.wear?1.55:gy+.35;")
n=N("const R=a.m>3?.95:.72,","const R=a.wear?1.75:a.m>3?.95:.72,");n=N("*(.82+a.seed*.35),u=","*(a.wear?2.35:.82+a.seed*.35),u=")
n=N("a.lr=w>.5?r1:r0;if(a.ct>0","if(a.wear){this.suits.wear(a,c,r0-c.at,r1-c.at,w,dt,this,e);return}a.lr=w>.5?r1:r0;if(a.ct>0")
n=N("if(F)this.real(a,dt,put);","if(F)this.real(a,dt,put,e);");n=N(" real(a,dt,put){"," real(a,dt,put,e){")
n=N("F.group.visible=true;F.begin()}","F.group.visible=true;F.begin();if(this.suits)this.suits.begin()}")
a=r(a,"root_.folk(f.mesh.flat())}","root_.folk(f.mesh.flat());costumes(l,f)}\n// ---- people in inflatable dinosaur costumes, fetched after everyone else\nasync function costumes(l,f){try{await next();const{loadCostumes}=await import('./costumes.js');const c=await loadCostumes(f),ms=c.group.children;for(const w of c.W)for(const x of views())await prebuild(R,scene,x,w.mesh[0]);for(const w of c.W)for(const t of[w.mesh[0].material.map,w.mesh[0].material.normalMap]){R.initTexture(t);await next()}await prepare(c.group,1);for(const m of ms){m.visible=false;m.userData.first=1}scene.add(c.group);l.suits=c}catch(e){console.error(e)}}",'app.js')
# the fire fan dancers (fans.js) take every live body from their first place on for one of theirs: tell them where they end
p=S+'/people.js';q=open(p,encoding='utf8').read();x="if(vFn<0)return;"
if x in q and 'vFn>=${FAN_MAX}' not in q:open(p,'w',encoding='utf8').write(r(q,x,"if(vFn>=${FAN_MAX})vFn=-1;"+x,'people.js'))
for f in os.listdir(H+'/tex/people'):shutil.copy(H+'/tex/people/'+f,S+'/tex/people/'+f)
shutil.copy(H+'/models/costumes.json',S+'/models/costumes.json');shutil.copy(H+'/costumes.js',S+'/costumes.js');open(S+'/night.js','w',encoding='utf8').write(n);open(S+'/app.js','w',encoding='utf8').write(a);print('installed: costumes.js, models/costumes.json, 6 pictures, night.js, app.js')
