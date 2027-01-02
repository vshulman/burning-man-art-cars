const L=require('./lib.js');(async()=>{await L.open();const room='testroom'+Date.now().toString(36);
 const a=await L.page('A','with='+room+'&car=robot-heart&drive&phone');
 const b=await L.page('B','with='+room+'&phone');
 const st=p=>p.evaluate(()=>{const A=__app,t=__tg;return{sel:A.state.sel,mode:A.state.mode,car:t.me.car,id:t.me.id,ride:t.me.ride,x:+A.S.pos.x.toFixed(1),z:+A.S.pos.z.toFixed(1),h:+A.S.h.toFixed(2),v:+A.S.v.toFixed(1),note:document.querySelector('#tgt').textContent,list:document.querySelector('#tgl').innerText.replace(/\n/g,' | '),tags:[...document.querySelectorAll('#tgo .tg')].map(g=>g.className+':'+g.innerText.replace(/\n/g,' ')+g.style.transform),peers:[...t.peers.values()].map(p=>[p.id,p.car,p.ride,p.i,p.pos&&[p.pos.x.toFixed(1),p.pos.z.toFixed(1)]])}});
 L.say('A',JSON.stringify(await st(a)));L.say('B',JSON.stringify(await st(b)));
 await b.evaluate(()=>__app.setMode('drive'));await a.evaluate(()=>{__app.setMode('drive');__app.keys.up=1});await new Promise(r=>setTimeout(r,8000));
 L.say('A',JSON.stringify(await st(a)));L.say('B',JSON.stringify(await st(b)));
 // how smooth A's car looks at B
 L.say('B sees A',JSON.stringify(await b.evaluate(async()=>{const t=__tg,p=[...t.peers.values()][0],o=[];let l=null,lt=0,jerk=0,n=0,vs=[];for(let i=0;i<90;i++){await new Promise(r=>requestAnimationFrame(r));const s=p.tr.at(performance.now()),q=performance.now();if(l){const v=Math.hypot(s.x-l.x,s.z-l.z)/((q-lt)/1e3);vs.push(v)}l=s;lt=q;n++}vs.sort((a,b)=>a-b);return{n,p5:vs[4]?.toFixed(2),med:vs[vs.length>>1]?.toFixed(2),p95:vs[vs.length-5]?.toFixed(2),said:l.v.toFixed(2)}})));
 L.say('cars on B from A',JSON.stringify(await b.evaluate(async()=>{const T=(await import('/traffic.js')).traffic;return Object.entries(T.A).filter(([k,a])=>a?.net).length+' of '+T.cars.length})));
 const cmp=async()=>{const f=()=>{};const g=p=>p.evaluate(async()=>{const T=(await import('/traffic.js')).traffic;return Object.fromEntries(T.cars.filter(c=>!c.me).map(c=>[c.id,[c.x,c.z]]))});const[x,y]=await Promise.all([g(a),g(b)]);let m=0,n=0,w='';for(const k in x)if(y[k]){const d=Math.hypot(x[k][0]-y[k][0],x[k][1]-y[k][1]);n++;if(d>m){m=d;w=k}}return n+' shared, furthest apart '+m.toFixed(1)+' m '+w};L.say('same traffic?',await cmp());
 // taken car, next car
 L.say('B wants A\'s car',await b.evaluate(async()=>{const s=__app.state.sel;__app.go((await import('/cars.js')).CARS.findIndex(c=>c.id=='robot-heart'));return document.querySelector('#tgt').textContent}));
 await require('fs').promises.writeFile('/tmp/room',room);
 await L.b.close()})().catch(e=>{console.log('FAIL',e);process.exit(1)});
