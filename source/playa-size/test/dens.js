// how many cars are near you, and how far you drive between pieces, over some minutes of traffic
module.exports=async({pg,log,q})=>{await pg.waitForFunction("__ev(\"!!farCars\")",null,{timeout:60000});log("cars");const o=await pg.evaluate(()=>__evA(`
setMode('drive');R.render=()=>{};tick=()=>{};
const out=[];for(const f of [[4.5,.55],[8,.6],[6,.3]]){const a=f[0]/12*Math.PI*2,r=f[1]*CITY_R,x=Math.sin(a)*r,z=-Math.cos(a)*r;S.pos.set(x,0,z);S.vx=S.vz=S.v=0;foc.copy(S.pos);spread();let n60=0,n120=0,n200=0,k=0,deep=0;const N=700;
const c0=()=>{let a=0,b=0,c=0;for(const g of traffic.cars){if(g.me)continue;const d=Math.hypot(g.x-S.pos.x,g.z-S.pos.z);if(d<60)a++;if(d<120)b++;if(d<200)c++;if(Math.hypot(g.x,g.z)>CITY_R+5)deep++}return[a,b,c]};
const T=[0,0,0];for(let i=0;i<N*4;i++){traffic.tick(.1,tctx);if(i%4==3){const v=c0();v.forEach((q,j)=>T[j]+=q/N)}if(i%200==0)await new Promise(r=>setTimeout(r,0))}const tr=T.map(v=>+v.toFixed(1));out.push({at:f,n:traffic.cars.length,near60:tr[0],near120:tr[1],near200:tr[2],deep:+(deep/N).toFixed(1)})}return out`));log(o)}
