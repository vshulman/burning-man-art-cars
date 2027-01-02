// four on e-bikes (one phone), look from each side; switch, leave, ride along
const M=require('./mp.js'),{nap,log,info}=M;(async()=>{const R=M.room('a'),D=process.env.T||'noon';const A=await M.player('Ann',`with=${R}&car=e-bike&time=${D}&drive&eyes=1`,{v:{width:1280,height:720},q:'high'});await A.ev(`if(state.mode!='drive')setMode('drive')`);await nap(1000);log('A',await info(A));
 const B_=await Promise.all([['Bob','e-bike','eyes=0'],['Cat','e-bike','eyes=1'],['Dan','beater-bike','']].map(([n,c,e])=>M.player(n,`with=${R}&car=${c}&time=${D}&${e}`,n=='Dan'?{touch:1,v:{width:390,height:700}}:{})));const[B,C,P]=B_;
 for(const p of B_){await p.evaluate(()=>document.querySelector('#tgj .alt')?.click());}await nap(2500);await B.ev(`velo.leds(3)`);await C.ev(`velo.leds(4)`);await nap(500);
 const h=await A.ev('return S.h');await M.bot(A,{h,v:5});await M.bot(B,{to:'Ann',a:2.2,f:-.5});await M.bot(C,{to:'Ann',a:-2.2,f:.6});await M.bot(P,{to:'Ann',a:4.4,f:-1.5});
 for(let k=0;k<3;k++){await nap(5000);for(const p of[A,...B_])log(p.name_,await info(p))}
 require('fs').mkdirSync('o/mp1',{recursive:true});await Promise.all([A,...B_].map(p=>p.screenshot({path:`o/mp1/${D}-${p.name_}.png`})));
 await C.ev(`cc.yaw=2.6`);await nap(1500);await A.ev(`cc.yaw=2.7`);await nap(600);await A.screenshot({path:`o/mp1/${D}-front.png`});
 // one gets off the e-bike and rides along with Ann
 await M.bot(C,null);await C.ev(`window.__o=null;keys.up=keys.l=keys.r=keys.dn=0`);await C.evaluate(()=>{const b=[...document.querySelectorAll('#tgl .rw')].find(b=>/Ann/.test(b.textContent));b.click();[...document.querySelectorAll('#tgl .ac button')].find(b=>/Ride along/.test(b.textContent)).click()});await nap(7000);log('C rides',await info(C));log('A',await info(A));await A.screenshot({path:`o/mp1/${D}-along-A.png`});await C.screenshot({path:`o/mp1/${D}-along-C.png`});
 await A.b_.close();await nap(6000);log('A gone: C',await info(C));log('B',await info(B));await C.screenshot({path:`o/mp1/${D}-heir-C.png`});await B.screenshot({path:`o/mp1/${D}-heir-B.png`});
 await C.keyboard.press(']');await nap(6000);log('C next car',await info(C));log('B',await info(B));
 log('errors',[A,...B_].map(p=>p.errs));for(const p of B_)await p.b_.close();log('DONE')})().catch(e=>{log('FAIL',e.stack);process.exit(1)})
