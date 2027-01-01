// Takes the game's anonymous notes at driveplaya.com/note. Its own small Worker ("driveplaya-notes"), so the game's files stay free and are served as before.
// Keeps only the fields below, cut to size. Adds the country Cloudflare knows. Never reads the IP address or stores the browser's full name.
const TEXT=['kind','visit','build','who','device','os','browser','car','mode','quality','before'];
const NUM={load:3600,seconds:3600,fps:500,slow:250,longest:600000,freezes:10000,mpx:100,scale:400,test:10000,since:604800,errors:10000};
const KIND=['start','ride','left early','failed','restart'];
export default{async fetch(q,env){
 if(q.method!='POST')return new Response(null,{status:405});
 if(!/^https:\/\/(www\.)?driveplaya\.com$/.test(q.headers.get('origin')||''))return new Response(null,{status:403});
 if(+(q.headers.get('content-length')||0)>1500)return new Response(null,{status:413});
 let j;try{const t=await q.text();if(t.length>1500)throw 0;j=JSON.parse(t)}catch(e){return new Response(null,{status:400})}
 if(!j||!KIND.includes(j.kind)||!/^[0-9a-f]{12}$/.test(j.visit))return new Response(null,{status:400});
 const s=v=>typeof v=='string'?v.replace(/[^\w .-]/g,'').slice(0,32):'',n=(v,m)=>typeof v=='number'&&isFinite(v)?Math.min(m,Math.max(0,v)):0;
 env.NOTES.writeDataPoint({indexes:[j.visit],blobs:[...TEXT.map(k=>s(j[k])),s(q.cf?.country)],doubles:Object.entries(NUM).map(([k,m])=>n(j[k],m))});
 return new Response(null,{status:204})}};
