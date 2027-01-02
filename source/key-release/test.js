const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const [n,port] of [[process.argv[2],process.argv[3]]]){const p=await b.newPage({viewport:{width:480,height:300}});const er=[];p.on('pageerror',e=>er.push(e.message));
await p.route(u=>!u.hostname.includes('127.0.0.1'),r=>{const m=new URL(r.request().url());const f='/tmp/cdn'+m.pathname.replace('/npm','');return m.hostname=='cdn.jsdelivr.net'&&require('fs').existsSync(f)?r.fulfill({path:f,contentType:'text/javascript',headers:{'access-control-allow-origin':'*'}}):r.abort()});
await p.goto(`http://127.0.0.1:${port}/?car=golden-mean&time=noon`,{waitUntil:'domcontentloaded'});
p.on('console',m=>m.type()=='error'&&!/ERR_FAILED/.test(m.text())&&console.log(n,m.text().slice(0,200)));await p.waitForFunction(()=>document.body.classList.contains('ready'),null,{timeout:150000});
const c=await p.context().newCDPSession(p);
await p.evaluate(()=>{const A=__app;A.quick=true;A.setMode('drive');A.zero=()=>{A.reset();for(let i=0;i<3;i++)A.tick(.02)};A.go_=()=>{const t0=A.S.v;for(let i=0;i<50;i++)A.tick(.04);return +A.S.v.toFixed(2)}});
const k=(type,code,key,vk,mod=0)=>c.send('Input.dispatchKeyEvent',{type,code,key,windowsVirtualKeyCode:vk,modifiers:mod});
const fwd=async()=>{await p.evaluate(()=>__app.zero());await k('keyDown','ArrowUp','ArrowUp',38);const f=await p.evaluate(()=>__app.go_());await k('keyUp','ArrowUp','ArrowUp',38);await p.evaluate(()=>__app.zero());await k('keyDown','ArrowDown','ArrowDown',40);const r=await p.evaluate(()=>__app.go_());await k('keyUp','ArrowDown','ArrowDown',40);return 'forward '+f+', back '+r};
const out={normal:await fwd()};
await k('keyDown','ShiftLeft','Shift',16,8);out.shiftReleaseLost=await fwd();
await k('keyUp','ShiftLeft','Shift',16);
await k('keyDown','ShiftLeft','Shift',16,8);out.realHandbrake=await p.evaluate(()=>{__app.zero();__app.keys.up=1;const v=__app.go_();__app.keys.up=0;return v});await k('keyUp','ShiftLeft','Shift',16);
await k('keyDown','KeyS','s',83,4);out.cmdS_releaseLost=await p.evaluate(()=>!!__app.keys.dn);await k('keyUp','KeyS','s',83);
await p.evaluate(()=>{__app.inp.touch=true});out.afterStick=await fwd();
await k('keyDown','ArrowUp','ArrowUp',38);await p.evaluate(()=>document.dispatchEvent(new Event('visibilitychange')));out.heldOnLeaving=await p.evaluate(()=>!!__app.keys.up);
console.log(n,JSON.stringify(out,null,1),er);await p.close()}await b.close()})().catch(e=>{console.error(e);process.exit(1)})
