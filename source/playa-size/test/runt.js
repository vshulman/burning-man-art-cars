// SITE Q W H job
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [,,job,q,w='1280',h='720']=process.argv,SITE=process.env.SITE||'/home/user/w/s2',T='/home/user/w/three/package',mt={'.js':'text/javascript','.json':'application/json','.html':'text/html','.webp':'image/webp','.jpg':'image/jpeg','.png':'image/png'};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const pg=await(await b.newContext({viewport:{width:+w,height:+h}})).newPage();pg.setDefaultTimeout(280000);
pg.on('pageerror',e=>console.log('ERR',e.stack.slice(0,500)));pg.on('console',m=>{if(/root: full/.test(m.text())||m.type()=='error'&&!/Failed to load|ERR_FAILED/.test(m.text()))console.log('LOG',m.text().slice(0,300))});
await pg.route('**/*',r=>{const u=r.request().url().split('?')[0];const f=u.startsWith('http://app.test/')?path.join(SITE,u.slice(16)||'index.html'):u.includes('three@0.186.1')?T+u.split('three@0.186.1')[1]:null;if(f&&fs.existsSync(f)){let B=fs.readFileSync(f);if(f.endsWith('/app.js'))B=B+'\nimport {where as where_} from "./link.js";window.__ev=s=>eval(s);window.__evA=s=>eval("(async()=>{"+s+"})()");';r.fulfill({status:200,body:B,contentType:mt[path.extname(f)]||'application/octet-stream'})}else r.abort()});
const t0=Date.now(),log=(...a)=>console.log(q,((Date.now()-t0)/1000).toFixed(0)+'s',...a.map(x=>typeof x=='string'?x:JSON.stringify(x)));
await pg.goto('http://app.test/?still&'+q);await pg.waitForFunction("window.__ev&&document.body.classList.contains('ready')");log('ready');
await require(path.resolve(job))({pg,log,q});await b.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,600));process.exit(1)});
