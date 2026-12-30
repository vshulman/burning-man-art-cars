// node shots.js ver list.json : every shot {n,q,js,frames,pic}
const {chromium}=require('/w/node_modules/playwright'),fs=require('fs'),http=require('http');
const ver=process.argv[2],jobs=JSON.parse(fs.readFileSync(process.argv[3])),port=9000+Math.floor(Math.random()*900);
const mt={js:'text/javascript',html:'text/html',json:'application/json',webp:'image/webp',jpg:'image/jpeg',png:'image/png'};
http.createServer((q,s)=>{let u=decodeURIComponent(q.url.split('?')[0]);let f=u.startsWith('/three/')?'/w/node_modules'+u:'/w/s/'+ver+(u=='/'?'/index.html':u);if(!fs.existsSync(f)){s.writeHead(404);return s.end()}let b=fs.readFileSync(f);
 if(f.endsWith('index.html'))b=b.toString().replaceAll('https://cdn.jsdelivr.net/npm/three@0.186.1/','/three/');
 if(f.endsWith('/app.js'))b=b.toString()+'\nwindow.__ev=s=>eval(s);window.__evA=s=>eval("(async()=>{"+s+"})()");';
 s.writeHead(200,{'content-type':mt[f.split('.').pop()]||'text/plain'});s.end(b)}).listen(port);
(async()=>{const br=await chromium.launch({headless:false,args:['--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=vulkan','--enable-features=Vulkan','--ignore-gpu-blocklist','--enable-gpu']});
 const pg=await br.newPage({viewport:{width:+(process.env.W||1400),height:+(process.env.H||840)},deviceScaleFactor:1});pg.setDefaultTimeout(80000);const seen={};pg.on('pageerror',e=>console.log('ERR',String(e).slice(0,400)));pg.on('console',m=>{const t=m.text().slice(0,700);if((m.type()=='error')&&!seen[t.slice(0,80)]){seen[t.slice(0,80)]=1;console.log('LOG',t)}});
 await pg.addInitScript(()=>{let s=12345;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647}});
 await pg.goto(`http://localhost:${port}/?still${process.env.Q||''}`);await pg.waitForFunction('window.__ev&&document.body.classList.contains("ready")');
 await pg.waitForFunction('__ev("farCars&&art&&art.list.length>18&&life&&Object.keys(rigs).length>=CARS.length")',null,{timeout:70000}).catch(()=>console.log('partial load'));
 await pg.addStyleTag({content:'body *:not(canvas#c):not(:has(canvas#c)){opacity:0!important}'});
 for(const j of jobs){try{const r=await pg.evaluate(async([js,n])=>{const x=await __evA(js);for(let i=0;i<n;i++){__ev('tick')(1/30);if(i%6==5)await new Promise(r=>setTimeout(r,0))}return x},[j.js,j.frames||50]);if(r!=null)console.log(j.n,JSON.stringify(r));if(j.clip)for(let i=0;i<j.clip;i++){await pg.evaluate(async s=>{await __evA(s);__ev('tick')(1/24)},j.each||'');await pg.screenshot({path:`/w/o/${j.n}_${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:88})}else if(j.pic!==0)await pg.screenshot({path:`/w/o/${j.n}.jpg`,type:'jpeg',quality:93})}catch(e){console.log(j.n,String(e).slice(0,300))}}
 await br.close();process.exit(0)})();
