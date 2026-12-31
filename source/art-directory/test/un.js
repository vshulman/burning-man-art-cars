const os=require('os');
module.exports=async({pg,log})=>{await pg.evaluate("document.querySelector('#hear')?.remove();__app.setMode('drive');1");await pg.waitForTimeout(2500);
const f="(()=>{const q=e=>{const r=document.querySelector(e).getBoundingClientRect();return[e,Math.round(r.left),Math.round(r.right),Math.round(r.top),Math.round(r.bottom)].join(' ')};const fx=[...document.querySelectorAll('body *')].filter(e=>getComputedStyle(e).position=='fixed'&&e.offsetWidth).map(e=>e.id||e.className);return[document.documentElement.className,q('#exit'),q('#tm'),q('#sw'),q('#map'),q('#pm'),'fixed: '+fx]})()";
log(await pg.evaluate(f));log(await pg.evaluate("__bars"));await pg.tap('#tm');await pg.waitForTimeout(1500);await pg.screenshot({path:os.homedir()+'/out/un.png'})}
