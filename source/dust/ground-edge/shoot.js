// node shoot.js <ver> <jobs.json> ; jobs: {setup, shots:[[name,js]], clips:[[name,js,seconds]]}
const {chromium}=require('/w/node_modules/playwright'),fs=require('fs'),http=require('http'),cp=require('child_process');
const ver=process.argv[2],J=JSON.parse(fs.readFileSync(process.argv[3])),port=9000+Math.floor(Math.random()*900);
const mt={js:'text/javascript',html:'text/html',json:'application/json',jpg:'image/jpeg',png:'image/png',webp:'image/webp'};
http.createServer((q,s)=>{let u=decodeURIComponent(q.url.split('?')[0]);let f=u.startsWith('/three/')?'/w/node_modules'+u:'/w/s/'+ver+(u=='/'?'/index.html':u);if(!fs.existsSync(f)){s.writeHead(404);return s.end()}let b=fs.readFileSync(f);
 if(f.endsWith('index.html'))b=b.toString().replaceAll('https://cdn.jsdelivr.net/npm/three@0.186.1/','/three/');
 if(f.endsWith('/app.js'))b=b.toString()+'\nwindow.__ev=s=>eval(s);window.__evA=s=>eval("(async()=>{"+s+"})()");';
 s.writeHead(200,{'content-type':mt[f.split('.').pop()]||'text/plain'});s.end(b)}).listen(port);
(async()=>{const W=J.w||1428,H=J.h||1172;const br=await chromium.launch({headless:false,args:['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=vulkan','--enable-features=Vulkan','--ignore-gpu-blocklist','--disable-gpu-vsync','--disable-frame-rate-limit']});
 const pg=await br.newPage({viewport:{width:W,height:H},deviceScaleFactor:1});pg.on('pageerror',e=>console.log('ERR',String(e)));pg.on('console',m=>{if(m.type()=='error')console.log('LOG',m.text().slice(0,900))});
 await pg.addInitScript(()=>{let s=12345;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647}});
 await pg.goto(`http://localhost:${port}/?still`);await pg.waitForFunction('window.__ev&&document.body.classList.contains("ready")',null,{timeout:60000});
 await pg.waitForFunction('__ev("Object.keys(rigs).length==CARS.length")',null,{timeout:60000}).catch(()=>console.log('not all cars'));
 const run=async js=>{const x=await pg.evaluate(async s=>await __evA(s),js);if(x!=null)console.log(JSON.stringify(x))};
 await run('window.ST=async n=>{for(let i=0;i<n;i++){__ev("tick")(1/30);if(i%6==5)await new Promise(r=>setTimeout(r,0))}};'+J.setup);
 for(const[n,js]of J.shots||[]){await run(js);await pg.screenshot({path:`/w/out/${n}.png`})}
 for(const[n,js,sec]of J.clips||[]){await run(js);fs.mkdirSync('/w/out/'+n,{recursive:true});for(let i=0;i<sec*30;i++){const d=await pg.evaluate(()=>{__ev('tick')(1/30);return __ev('R.domElement').toDataURL('image/jpeg',.93)});fs.writeFileSync(`/w/out/${n}/${String(i).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}}
 if(J.cmp)for(let i=0;i<J.cmp;i++){const d=await pg.evaluate(()=>{const o=[];const S=__ev('S'),k=1/30*2.6;S.pos.x+=Math.cos(S.h)*k;S.pos.z-=Math.sin(S.h)*k;__ev('tick')(1/30);for(let j=0;j<4;j++){window.SV(j);o.push(__ev('R.domElement').toDataURL('image/jpeg',.94))}return o});d.forEach((x,j)=>{fs.mkdirSync('/w/out/v'+j,{recursive:true});fs.writeFileSync(`/w/out/v${j}/${String(i).padStart(4,'0')}.jpg`,Buffer.from(x.split(',')[1],'base64'))})}
 await br.close();process.exit(0)})().catch(e=>{console.log(String(e.stack));process.exit(1)});
