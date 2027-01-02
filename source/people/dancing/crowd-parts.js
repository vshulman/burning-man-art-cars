// What the dancing crowd costs, measured inside one page: each part is switched off for a few seconds, in turns, several rounds.
// Run in the page once people stand in place and the view is set: await crowdParts() -> ms per frame for each variant
window.crowdParts=async(secs=6,rounds=3,only)=>{const F=__app.life.folk,all=F.mesh.flat(),keep=[F.near,F.mid,F.cap],shape=all.map(m=>m.castShadow),end=F.end;
 const V={normal(){},noShadow(){all.forEach(m=>m.castShadow=false)},fewDetailed(){F.cap=4},noneDetailed(){F.near=F.cut=0},allSimple(){F.near=F.cut=0;F.mid=0},
  noPeople(){F.end=function(){for(const m of all)m._n=0;end.call(this)}},noGlow(){F.glowOff=__app.life.puddle;__app.life.puddle=()=>{}}};
 const back=()=>{[F.near,F.mid,F.cap]=keep;F.cut=keep[0];all.forEach((m,i)=>m.castShadow=shape[i]);delete F.end;if(F.glowOff){delete __app.life.puddle;F.glowOff=null}};
 const names=only||Object.keys(V),out=Object.fromEntries(names.map(k=>[k,[]])),run=ms=>new Promise(r=>{const t0=performance.now();let n=0;const f=()=>{n++;const t=performance.now();t-t0<ms?requestAnimationFrame(f):r((t-t0)/n)};requestAnimationFrame(f)});
 try{for(let i=0;i<rounds;i++)for(const k of i&1?names.slice().reverse():names){back();V[k]();await run(1500);out[k].push(+(await run(secs*1000)).toFixed(2))}}finally{back()}
 return Object.fromEntries(names.map(k=>{const a=out[k].slice().sort((x,y)=>x-y);return[k,{ms:a[a.length>>1],all:out[k]}]}))};
