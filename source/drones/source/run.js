import {DroneShow,ACTS,N,PAD} from './drones.js';
const d=new DroneShow(),e={cam:{x:0,y:3,z:150},px:.001,night:1,places:[]};let T=0,last=null,bad=0,vm=0,log={},ms=0,n=0,cyc=0,mm=0;const dt=1/30;let pi=-1;
while(T<900){const t0=performance.now();d.update(dt,e);const q=performance.now()-t0;ms+=q;mm=Math.max(mm,q);n++;T+=dt;const nm=(d.rest>0?'rest':d.fly?'fly from ':'')+ACTS[d.i][0];const L=log[nm]||(log[nm]={at:+T.toFixed(1),v:0,lo:1e9,hi:-1e9,sep:1e9,top:0});
 for(let i=0;i<N*3;i++)if(!isFinite(d.pos[i])||!isFinite(d.col[i]))bad++;
 const vs=[];if(last){for(let i=0;i<N;i++){const v=Math.hypot(d.pos[i*3]-last[i*3],d.pos[i*3+1]-last[i*3+1],d.pos[i*3+2]-last[i*3+2])/dt;vs.push(v)}vs.sort((a,b)=>a-b);L.v=Math.max(L.v,vs[N-1]);L.p95=Math.max(L.p95||0,vs[950])}last=d.pos.slice();
 for(let i=0;i<N;i++){L.lo=Math.min(L.lo,d.pos[i*3+1]);L.hi=Math.max(L.hi,d.pos[i*3+1])}
 if(d.rest>0){cyc=T;break}}
for(const k in log){const l=log[k];console.log(k.padEnd(34),'at',l.at,'v',l.v.toFixed(1),'p95',(l.p95||0).toFixed(1),'y',l.lo.toFixed(0),l.hi.toFixed(0))}
console.log({bad,avgms:ms/n,maxms:mm,cycle:cyc,places:e.places.length});for(let i=0;i<1300;i++)d.update(dt,e);console.log('restarted',d.i,d.rest);d.update(dt,{...e,night:0});console.log('day',d.group.visible,e.places.length);
