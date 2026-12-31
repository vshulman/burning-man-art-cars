const v=require('./v.js'),J=JSON.parse(require('fs').readFileSync(process.argv[2])),k=+process.argv[3],n=3;
v(async(pg,i)=>{for(const [t,s]of J[i].entries())for(const [y,m]of[[0,'a'],[.8,'b'],[-.8,'c']]){await pg.evaluate(([s,y])=>drv(s,560,315,y),[s,y]);await pg.locator('canvas').screenshot({path:`/tmp/w/out/d_${i}_${t}_${m}.png`})}},Object.keys(J).filter((_,j)=>j%n==k))
