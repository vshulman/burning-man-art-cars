const os=require('os');
module.exports=async({pg,log})=>{const J=x=>pg.evaluate(x),pic=n=>pg.screenshot({path:os.homedir()+'/out/'+process.argv[2]+n+'.png',timeout:100000}),W=ms=>pg.waitForTimeout(ms);
 await pg.waitForFunction("__app.art&&__app.art.list.length>=19");await J("document.querySelector('#hear')?.remove();window.t=async s=>{const a=__app;a.quick=1;for(let i=0;i<s*20;i++)a.tick(.05);a.quick=0;for(let i=0;i<3;i++)a.tick(.03)};1");
 await pg.tap('#dirb');await W(400);await pg.tap('[aria-label="Guide me to Church Trap"]');await W(500);await J('t(2)');await W(500);await pic('_guide');
 await pg.tap('#map');await J('t(.3)');await W(300);await pic('_map');await pg.tap('#map');
 await pg.tap('#share');await W(600);log(await J("(r=>JSON.stringify([document.querySelector('#shn').innerText,r.left,r.right,r.top]))(document.querySelector('#shn').getBoundingClientRect())"));
 await J("(async()=>{const a=__app,S=a.S;for(let i=0;i<90;i++){S.v=6;S.vx=6*Math.cos(S.h);S.vz=-6*Math.sin(S.h);a.quick=i%30!=29;a.tick(.05)}for(let i=0;i<8;i++){S.v=6;S.vx=6*Math.cos(S.h);S.vz=-6*Math.sin(S.h);a.tick(.5)}})()");await W(1500);await pic('_sign');log(await J("(r=>JSON.stringify([r.left,r.top,r.width,document.querySelector('#sign').className]))(document.querySelector('#sign').getBoundingClientRect())"))}
