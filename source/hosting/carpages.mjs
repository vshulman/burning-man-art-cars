// One page per car, c/<id>.html: the same page as index.html with that car's link preview (picture, title, alt text).
// Cloudflare rewrites /?car=<id> to /c/<id> (see rule.json and README, "Link preview per car"); visitors keep the address they opened.
// build.mjs calls this for the main page. On its own: node carpages.mjs <out> <site folder>
// Pictures: previews/<id>.jpg, 1200x630. BAAAHS uses the main preview.jpg. A car without a picture gets no page, so its links show the plain preview.
import fs from 'fs';import path from 'path';import crypto from 'crypto';import {fileURLToPath,pathToFileURL} from 'url';
const here=path.dirname(fileURLToPath(import.meta.url));
const SHORT={axolotl:'¡AXOLOTL!',walter:'Walter'};// names that read badly inside the title
// other words people use in ?car= links; link.js understands them too
const ALSO={snail:'golden-mean',pacman:'retroman',cuttlefish:'sepia-lux',sheep:'baaahs',lucy:'lucy-escargo',pulpo:'el-pulpo-mecanico',galaxyer:'mayan-warrior-galaxyer',lighthouse:'burnstream-lighthouse'};
export async function carPages(out,site,url='https://driveplaya.com'){
 const {CARS}=await import(pathToFileURL(path.resolve(site,'cars.js'))),shots=JSON.parse(fs.readFileSync(path.join(here,'previews/shots.json')));
 const esc=s=>s.replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;'),index=fs.readFileSync(path.join(out,'index.html'),'utf8');
 fs.rmSync(path.join(out,'c'),{recursive:true,force:true});fs.mkdirSync(path.join(out,'c'),{recursive:true});const ids=[],nm=c=>(SHORT[c.id]||c.n).replace(/^The /,'');
 for(const c of CARS){let h=index;const set=(k,n,v)=>{const re=new RegExp(`<meta ${k}="${n}" content="[^"]*">`);if(!re.test(h))throw Error('index.html has no '+n);h=h.replace(re,()=>`<meta ${k}="${n}" content="${esc(v)}">`)};
  const title=`Explore the playa with the ${nm(c)} mutant vehicle`;
  if(c.id!='baaahs'){const f=path.join(here,'previews',c.id+'.jpg');if(!fs.existsSync(f)){console.log('no preview picture for '+c.id+': its links keep the plain preview');continue}
   const b=fs.readFileSync(f),pic=`a/preview-${c.id}.${crypto.createHash('sha256').update(b).digest('hex').slice(0,10)}.jpg`;fs.writeFileSync(path.join(out,pic),b);
   const S=shots.find(s=>s.car==c.id),o=CARS.find(q=>q.id==S.bg),alt=`The ${nm(c)} art car on the desert${S.t?' at dusk':''}${o?`, with ${o.n} in the distance`:''}`;
   for(const[k,n]of[['property','og:image'],['name','twitter:image']])set(k,n,`${url}/${pic}`);for(const[k,n]of[['property','og:image:alt'],['name','twitter:image:alt']])set(k,n,alt)}
  set('property','og:title',title);set('name','twitter:title',title);
  // without these two an app keeps the whole address that was shared (place, time, weather) instead of a shorter one
  h=h.replace(/<meta property="og:url"[^>]*>\n?/,'').replace(/<link rel="canonical"[^>]*>\n?/,'');
  for(const n of[c.id,...Object.keys(ALSO).filter(a=>ALSO[a]==c.id)]){fs.writeFileSync(path.join(out,'c',n+'.html'),h);ids.push(n)}}
 // the rewrite rule for the zone. It must list exactly the pages that are live
 const rule={ref:'car_preview',description:'Link preview per car: /?car=<id> is answered with the page /c/<id>',action:'rewrite',enabled:true,expression:`(http.request.uri.path eq "/" and http.request.uri.args["car"][0] in {${ids.map(i=>`"${i}"`).join(' ')}})`,action_parameters:{uri:{path:{expression:'concat("/c/", http.request.uri.args["car"][0])'}}}};
 fs.writeFileSync(path.join(here,'rule.json'),JSON.stringify(rule,null,1)+'\n');console.log(ids.length+' car pages in c/');return ids}
if(process.argv[1]==fileURLToPath(import.meta.url)){const[,,out,site]=process.argv;if(!site)throw Error('usage: node carpages.mjs <out> <site folder>');await carPages(out,site)}
