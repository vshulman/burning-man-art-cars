const WS=require('ws'),nap=t=>new Promise(r=>setTimeout(r,t)),U='ws://127.0.0.1:8788/room/';const con=(room,k,o={})=>new Promise(r=>{const w=new WS(U+room+'?k='+k,{origin:'origin'in o?o.origin:'http://127.0.0.1:8788'});w.L=[];w.on('message',(m,b)=>w.L.push(b?[...m].slice(0,3):JSON.parse(m)));w.on('open',()=>setTimeout(r,150,w));w.on('error',e=>r(e.message));w.on('close',c=>w.code=c);w.on('unexpected-response',(q,s)=>r('HTTP '+s.statusCode))});
(async()=>{const R='abuse'+Date.now().toString(36);const j=(w,o)=>w.send(JSON.stringify(o));
console.log('foreign page',await con(R,'x1',{origin:'https://evil.example'}),'| no origin',await con(R,'x1',{origin:undefined}),'| bad code',await con('SHORT','x1'));
const a=await con(R,'ka'),b=await con(R,'kb');j(a,{t:'me',n:'<img src=x onerror=1>',car:'baaahs'});j(b,{t:'me',n:'B',car:'abraxas'});await nap(200);
console.log('hi',JSON.stringify(b.L[0]));console.log('name',JSON.stringify(b.L.filter(m=>m.t=='is').pop().p));
a.L.length=b.L.length=0;j(b,{t:'tune',s:'heart',k:'deep'});await nap(150);console.log('guest picks music ->',a.L.filter(m=>m.t=='tune').length);j(a,{t:'tune',s:'heart',k:'deep'});await nap(150);console.log('host picks ->',JSON.stringify(b.L.filter(m=>m.t=='tune')));
j(b,{t:'art',l:['moth','<b>','x'.repeat(99),5]});await nap(150);console.log('art',JSON.stringify(a.L.filter(m=>m.t=='art')));
j(b,{t:'me',deaf:1});await nap(100);b.L.length=0;a.send(Buffer.from([3,1,1]));a.send(Buffer.from([1,1,1]));await nap(150);console.log('after End call b gets',JSON.stringify(b.L.filter(Array.isArray)));
b.L.length=0;for(let i=0;i<300;i++)j(a,{t:'world',h:12+i/1000,air:1});await nap(400);console.log('flood of 300 passed on',b.L.filter(m=>m.t=='world').length);
a.send(Buffer.alloc(5000));await nap(200);console.log('too big -> closed',a.code);
const M=[];for(let i=0;i<9;i++)M.push(await con(R,'m'+i));await nap(1500);console.log('last',JSON.stringify(M[8].L).slice(0,200),M[8].code);console.log('places',M.map(m=>m.code||'in').join(' '));
M.forEach(m=>m.close?.());b.close();await nap(300);process.exit(0)})()
