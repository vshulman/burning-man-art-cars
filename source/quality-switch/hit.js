// touch areas: which control answers at every point of the top of the screen
module.exports=async({p,go,shot,log})=>{
const LS=process.env.LS;if(LS)await p.setViewportSize({width:760,height:360});if(process.env.W)await p.setViewportSize({width:+process.env.W,height:640});
await go('&still');
const map=(n,draw)=>p.evaluate(([n,draw])=>{const W=innerWidth,H=Math.min(innerHeight,420),S=2,m={};document.querySelector('#hitc')?.remove();
 const key=e=>{if(!e)return;const q=e.closest('#ql');const b=e.closest('button,input,a');if(q){return 'ql'}return b?(b.id||b.dataset.t||(b.dataset.a!=null?'air'+b.dataset.a:b.className)):null};
 const cols=['#4fc3ff','#7dff8a','#ffd24f','#ff7ad1','#b39bff','#ff9a5a'],cv=document.createElement('canvas');cv.id='hitc';cv.width=W;cv.height=H;cv.style.cssText='position:fixed;left:0;top:0;z-index:99999;pointer-events:none;opacity:.5;width:'+W+'px;height:'+H+'px';const g=cv.getContext('2d'),ks=[];
 for(let y=1;y<H;y+=S)for(let x=1;x<W;x+=S){const e=document.elementFromPoint(x,y);let k=key(e);if(!k)continue;if(k=='ql'){const r=document.querySelector('#ql').getBoundingClientRect();k='ql'+Math.max(0,Math.min(3,Math.floor((x-r.left)/r.width*4)))}
  const o=m[k]||=[x,y,x,y,0];o[0]=Math.min(o[0],x);o[1]=Math.min(o[1],y);o[2]=Math.max(o[2],x);o[3]=Math.max(o[3],y);o[4]++;if(!ks.includes(k))ks.push(k);g.fillStyle=cols[ks.indexOf(k)%6];g.fillRect(x-1,y-1,S,S)}
 if(draw)document.body.append(cv);return n+'\n'+Object.entries(m).filter(([k,o])=>o[2]>W*.35).map(([k,o])=>`  ${k}: ${o[2]-o[0]+S}x${o[3]-o[1]+S} at ${o[0]-1},${o[1]-1} fill ${(o[4]*S*S/((o[2]-o[0]+S)*(o[3]-o[1]+S))).toFixed(2)}`).join('\n')},[n,draw]);
const tag=(LS?'ls-':'')+(process.env.W||'');
const clear=()=>p.evaluate("document.querySelector('#hitc')?.remove()");
const open=()=>p.evaluate("(()=>{const b=document.querySelector('#qb');if(!document.querySelector('#ql').classList.contains('open'))b.click();clearTimeout(0)})()");
log(await map('START closed'));await p.evaluate("document.querySelector('#hear')?.remove();document.querySelector('#qb').click()");await p.waitForTimeout(450);log(await map('START open',1));await shot((process.env.LS?'ls-':'')+(process.env.W||'')+'start-map');await p.evaluate("document.querySelector('#hitc').remove();document.querySelector('#qb').click()");
await p.evaluate("__app.setMode('drive');for(let i=0;i<3;i++)__app.tick(.1);document.querySelector('#lpl')?.classList.remove('on');document.querySelector('#hear')?.remove()");await p.waitForTimeout(600);
log(await map('DRIVE closed',1));await shot(tag+'closed-map');await clear();
await open();await p.waitForTimeout(450);log(await map('DRIVE open',1));await shot(tag+'open-map');await clear();await shot(tag+'open');log(await p.evaluate("getComputedStyle(document.querySelector('#tm'),'::before').backgroundImage"));
if(process.env.TAP)await require('./tap.js')({p,log})}
