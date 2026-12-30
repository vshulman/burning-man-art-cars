# Hooks night.js into the page. Usage: python3 patch_night.py <site folder>. Stops if a place it needs has changed.
import sys,os
D=sys.argv[1]
def sub(f,pairs):
    p=os.path.join(D,f);s=open(p).read()
    for a,b in pairs:
        if b in s: continue
        assert s.count(a)==1,(f,s.count(a),a[:80]); s=s.replace(a,b)
    open(p,'w').write(s)
sub('world.js',[("}inst('bike',bikes,4);","}"),("return{group:G,","return{group:G,bikes,")])
sub('app.js',[
 ("lit();queue()}","lit();queue();people()}\n"+r"""// ---- the people of the playa: riders, walkers, dancers, fire spinners. They arrive after the first picture
let life=null,lifeM=null;const lifeE={foc:null,cam:null,cp:new THREE.Matrix4(),cars:[]};async function people(){try{await new Promise(r=>setTimeout(r,1500));const{Life}=await import('./night.js');await next();const lim=(x,z)=>{let c=Math.atan2(x,-z)/Math.PI*6;if(c<0)c+=12;return c>1.9&&c<10.1?CITY_R-9:880};
 const l=new Life({R,low,solid:world.solid,parked:world.bikes,limit:lim,get spots(){const s=world.solid;if(s.n!=s.length){s.n=s.length;s.big=s.filter(q=>q[2]>2.4&&q[2]<40)}return s.big}});await next();const v=views(),jobs=[];l.group.traverse(o=>{if(o.isMesh||o.isLine)for(const x of v)jobs.push(prebuild(R,scene,x,o))});jobs.push(prebuild(R,GL_.s,[GL_.c,GL_.rt],l.pool));await Promise.all(jobs);scene.add(l.group);GL_.s.add(l.pool);life=l}catch(e){console.error(e)}}
function crowd(dt){if(!life)return;life.group.visible=life.pool.visible=!life.off;if(life.off)return;const e=lifeE,L_=[];cam.updateMatrixWorld();e.cp.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);e.cam=cam.position;e.foc=state.mode=='row'?foc:S.pos;e.mode=state.mode;e.drive=state.mode=='drive';
 for(const k in rigs){const r=rigs[k],me=r==rig;if(!r.root.visible&&!me&&!r.c.song)continue;L_.push({id:k,x:r.root.position.x,z:r.root.position.z,h:r.root.rotation.y,box:r.c.box,song:r.c.song,play:state.mus[k]!==false})}e.cars=L_;Object.assign(e,{x:S.pos.x,z:S.pos.z,h:S.h,v:e.drive?S.v:0,box:C.box,rowz:ROWZ,roww:SLOT[SLOT.length-1].x,px:2*Math.tan(cam.fov*Math.PI/360)/(innerHeight*dpr)});
 const M=snd.music;e.song=null;let b=70;for(const c of L_)if(c.song){const d=Math.hypot(c.x-e.foc.x,c.z-e.foc.z);if(d<b&&state.mus[c.id]!==false){b=d;e.song=c}}e.kick=e.song&&M&&snd.on&&M.c.state=='running'&&M.kicks.length?M.since():null;life.update(dt,e);life.poolU.value.copy(GL_.u.uC.value)}"""),
 ("carGlow();camera(dt,t);caption();","carGlow();camera(dt,t);caption();crowd(dt);"),
 ("car:{get:()=>car},","car:{get:()=>car},life:{get:()=>life},GL_:{get:()=>GL_},"),
])
p=os.path.join(D,'night.js');assert os.path.exists(p),'copy night.js into the site folder too'
