// several browsers on one playa, against the real worker run by: npx wrangler dev --port 8788
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const T=process.env.THREE||process.env.HOME+'/mp/node_modules/three',U=process.env.URL_||'http://127.0.0.1:8788/';
const MT={'.js':'text/javascript','.json':'application/json','.wasm':'application/wasm'};
exports.t0=Date.now();exports.say=(...m)=>console.log(((Date.now()-exports.t0)/1e3).toFixed(0)+'s',...m);
exports.open=async()=>exports.b=await chromium.launch({...(process.env.URL_?{proxy:{server:process.env.HTTPS_PROXY}}:{}),args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--autoplay-policy=no-user-gesture-required']});
exports.page=async(name,q,o={})=>{const c=await exports.b.newContext({viewport:o.v||{width:200,height:120},deviceScaleFactor:o.s||1,isMobile:!!o.touch,hasTouch:!!o.touch,permissions:['microphone','clipboard-write','clipboard-read']});const p=await c.newPage();p.setDefaultTimeout(150000);p.on('pageerror',e=>exports.say(name,'ERR',String(e.stack||e).slice(0,500)));p.on('console',m=>{if(m.type()=='error'&&!/ERR_FAILED/.test(m.text()))exports.say(name,'CON',m.text().slice(0,300))});
 await exports.three(p);
 await p.goto(U+'?'+q,{waitUntil:'commit'});await p.waitForFunction("document.body?.classList.contains('ready')",null,{polling:500});exports.say(name,'ready');
 await p.evaluate(()=>{const A=__app,r=A.R.render,c=A.comp.render,n=()=>{};A.comp.render=n;window.__draw=on=>{if(on){A.R.render=r;delete A.comp.render;if(!A.comp.render)A.comp.render=c}else{A.R.render=n;A.comp.render=n}}});return p};

exports.three=async p=>{await p.route(/three@|cdn\.|fonts\./,r=>{const u=r.request().url().split('?')[0],m=/three@[\d.]+(.*)/.exec(u),f=m&&T+m[1];if(!f||!fs.existsSync(f))return r.abort();r.fulfill({status:200,body:fs.readFileSync(f),contentType:MT[path.extname(f)]||'application/octet-stream'})});};
