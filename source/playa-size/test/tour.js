module.exports=async({pg,log,q})=>{await pg.waitForFunction("__ev(\"!!farCars&&!!art\")",null,{timeout:60000});log(await pg.evaluate(()=>__evA(`R.render=()=>{};const r=[];
for(const s of ['3:00','deep palya','deep playa','the orb','sonic runway','1100,-600','12:00']){const w=where_(s);r.push([s,w&&Math.round(w.x),w&&Math.round(w.z)])}
setMode('drive');setTour(true);let st=new Set(),nan=0,mx=0;const t0=performance.now();let n=0;while(performance.now()-t0<30000){tick(.05);n++;if(tour.stop)st.add(tour.stop.n);if(!isFinite(S.pos.x))nan++;mx=Math.max(mx,Math.hypot(S.pos.x,S.pos.z));if(n%20==0)await new Promise(r=>setTimeout(r,0))}
return{r,secs:n*.05,stops:[...st],nan,mx:Math.round(mx),stuck:tour.stuck||0,here:tour.why}`)))}
