module.exports=async({pg,log,shot})=>{await new Promise(r=>setTimeout(r,2500));await pg.addStyleTag({content:'body>*:not(#c):not(:has(#c)){display:none!important}'});
await pg.evaluate(`(()=>{const A=__app;A.setMode('show');A.setMode('drive');A.blendDone();A.snd.on=false;A.set(16.3,0);A.setAir(0);for(let i=0;i<30;i++)A.tick(.05)})()`);
for(let k=0;k<38;k++){const n=await pg.evaluate(`(()=>{const A=__app;for(let i=0;i<10;i++)A.tick(.05);return __ev('traffic').cars.length+' '+!!A.farCars})()`);if(k%6==0)log(n);if(parseInt(n)>3&&/true/.test(n))break;await new Promise(r=>setTimeout(r,1000))}
await pg.evaluate(`(()=>{const A=__app;A.freecam=null;for(const c of __ev('CARS'))A.wear.set(c.id,.7,0);__ev('setTour')(true);})()`);
for(let k=0;k<40;k++){const on=await pg.evaluate(`(()=>{try{for(let i=0;i<5;i++)__app.tick(.05)}catch(e){return 'E '+e.message}return __ev('tour').on})()`);if(on===true)break;if(k%10==0)log('wait',on);await new Promise(r=>setTimeout(r,500))}
for(let k=0;k<3;k++){await pg.evaluate(`(()=>{const A=__app;for(let i=0;i<160;i++)A.tick(.05)})()`);log(await pg.evaluate(`[__ev('tour').on,__app.S.v,__app.S.pos.x]`));await shot('tour_'+k)}}
