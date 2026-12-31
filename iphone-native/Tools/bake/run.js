const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
(async()=>{const srv=http.createServer((q,r)=>{let u=decodeURIComponent(q.url.split('?')[0]);if(u.endsWith('.webp')&&u.startsWith('/none'))u='/site/tex/puff.webp';const f=path.join(__dirname,u);if(!fs.existsSync(f)){r.statusCode=404;return r.end()}r.setHeader('content-type',f.endsWith('.js')?'text/javascript':f.endsWith('html')?'text/html':'application/octet-stream');r.end(fs.readFileSync(f))}).listen(8124);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>/error/i.test(m.type())&&console.log(m.text().slice(0,300)));
await p.goto('http://localhost:8124/page.html');await p.waitForFunction('window.ok',{timeout:20000});
for(const[n,f]of[['car','car()'],['world','world()'],['night','sky(21.8)'],['sunset','sky(19.84)']]){const s=await p.evaluate(f);fs.writeFileSync('out/'+n+'.json',s);console.log(n,s.length)}
await b.close();srv.close()})().catch(e=>{console.error(e);process.exit(1)})
