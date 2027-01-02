// Builds the hosted version of the art car page from the shared site folder.
//   node build.mjs <site folder> <output folder> [--url https://driveplaya.com] [--page art]
// --page art writes art.html, which the host serves at /art; it can share the a/ folder with the main page (see pair.mjs).
// Changes nothing in the site folder. Needs: npm i (see package.json).
// What it does: one minified script with three.js inside, own fonts, models as shrunk gzipped .bin, a content hash in
// every file name (so they can be cached for a year), link preview tags, cache headers.
import fs from 'fs';import path from 'path';import zlib from 'zlib';import crypto from 'crypto';import os from 'os';
import {fileURLToPath} from 'url';
const here=path.dirname(fileURLToPath(import.meta.url));

// A model file of the site is {glb: base64 of a gzipped .glb}: the hosted page gets those bytes as they are.
// The fire is {z: base64, ...numbers}: it becomes gzip( u32 length of the numbers | numbers | bytes ), read by unpack-hosted.js
function pack(file){const j=JSON.parse(fs.readFileSync(file));if(j.glb){const b=Buffer.from(j.glb,'base64');if(b[0]!=0x1f||b[1]!=0x8b)throw Error(path.basename(file)+' is not packed, see showcase/perf/arrival/README.md');return b}
 if(!j.z)return null;const b=Buffer.from(j.z,'base64');delete j.z;const m=Buffer.from(JSON.stringify(j)),n=Buffer.alloc(4);n.writeUInt32LE(m.length);return zlib.gzipSync(Buffer.concat([n,m,b]),{level:9})}

 const [,,src,out,...rest]=process.argv;if(!src||!out)throw Error('usage: node build.mjs <site> <out> [--url https://…]');
 const url=(rest[rest.indexOf('--url')+1]&&rest.includes('--url')?rest[rest.indexOf('--url')+1]:'https://driveplaya.com').replace(/\/$/,'');
 const page=rest.includes('--page')?rest[rest.indexOf('--page')+1]:'';if(page&&!/^[a-z]+$/.test(page))throw Error('--page: one word');const here_=url+'/'+page;
 const meta=JSON.parse(fs.readFileSync(path.join(here,'preview.json')));
 if(fs.existsSync(out)&&fs.readdirSync(out).length&&!fs.existsSync(path.join(out,'.built-by-hosting')))throw Error(out+' has files this script did not make');
 fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(path.join(out,'a'),{recursive:true});fs.writeFileSync(path.join(out,'.built-by-hosting'),'');
 const hash=b=>crypto.createHash('sha256').update(b).digest('hex').slice(0,10);
 const put=(name,b)=>{const e=path.extname(name),n=`a/${path.basename(name,e)}.${hash(b)}${e}`;fs.writeFileSync(path.join(out,n),b);return n};

 const at={},big={},names=['','art/'].flatMap(d=>fs.existsSync(path.join(src,'models',d))?fs.readdirSync(path.join(src,'models',d)).filter(f=>f.endsWith('.json')).map(f=>d+f):[]);
 for(const f of names){const b=pack(path.join(src,'models',f));if(!b){at['models/'+f]=put(path.basename(f),fs.readFileSync(path.join(src,'models',f)));continue}// plain numbers, no model
  at['models/'+f]=put(path.basename(f).replace('.json','.bin'),b);big['models/'+f]=b.length;if(b.length>25*1048576)throw Error(f+' is over the host\'s 25 MiB limit')}
 const pics=/\.(jpe?g|png|webp|avif|svg|mp3)$/;for(const[dir,k]of[['tex','tex/'],['tex/cars','tex/cars/'],['tex/people','tex/people/'],['tex/hq','tex/hq/'],['art-cards','art-cards/'],['music','music/'],['stickers','stickers/'],['.','']])if(fs.existsSync(path.join(src,dir)))for(const f of fs.readdirSync(path.join(src,dir)))if(pics.test(f))at[k+f]=put(f,fs.readFileSync(path.join(src,dir,f)));

 // burn/, the burn night tour: pairs of <name>.json (numbers) and <name>.bin (plain bytes), named in full in its code ('burn/man.json'). The bytes are gzipped here, a third of the size, and unpacked in the page by gunzipped()
 const burn=path.resolve(src,'burn'),GUN='const gunzipped=async r=>{if(!r.ok)throw Error(r.url+" "+r.status);return new Response(new Blob([await r.arrayBuffer()]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer()};\n';let gun=0;
 if(fs.existsSync(burn))for(const f of fs.readdirSync(burn)){const b=fs.readFileSync(path.join(burn,f));if(f.endsWith('.js'))continue;if(!/\.(json|bin)$/.test(f))throw Error('burn/'+f+': build.mjs does not know this kind of file');if(f.endsWith('.bin')&&b[0]==0x1f&&b[1]==0x8b)throw Error('burn/'+f+' is gzipped already, update build.mjs');at['burn/'+f]=put('burn-'+f,f.endsWith('.bin')?zlib.gzipSync(b,{level:9}):b)}
 const burnt=(t,f)=>{if(/import\.meta/.test(t))throw Error('burn/'+f+' uses import.meta, which points elsewhere once it is packed');
  t=t.replace(/'(burn\/[\w-]+\.(?:json|bin))'/g,(m,p)=>{if(!at[p])throw Error('burn night asks for '+p+', which is not in the site folder');used.add(p);return`'${at[p]}'`}).replace(/\(await fetch\((\w+)\)\)\.arrayBuffer\(\)/g,(m,x)=>{gun++;return`(gunzipped(await fetch(${x})))`});
  return t.includes('gunzipped(')?GUN+t:t};
 // names inside the code. Every name must be found, and none may be left over
 const used=new Set();const swap=t=>t.replace(/(['"`(])(?!_)((?:(?:models|tex|art-cards|music|stickers)\/(?:\w+\/)?)?[\w-]+\.(?:json|jpe?g|png|webp|avif|svg|mp3))(?=['"`)])/g,(m,q,p)=>{if(!at[p])throw Error('the page asks for '+p+', which is not in the site folder');used.add(p);return q+at[p]});
 // names put together while the page runs, such as 'tex/cars/'+n+'.webp': they are looked up in a table. Everything the pattern can match goes in it
 const table={};const made=t=>t.replace(/'((?:models|tex|art-cards|stickers)\/[\w\/-]*)'\+((?:[\w.[\]]+|\([^()]*\))(?:\+(?:[\w.[\]]+|\([^()]*\)|'\w+'))*)\+'(\w*\.(?:json|webp))'/g,(m,a,e,z)=>{const hit=Object.keys(at).filter(p=>p.startsWith(a)&&p.endsWith(z)&&!p.slice(a.length).includes('/'));if(!hit.length)throw Error('no file fits '+m);for(const p of hit){table[p]=at[p];used.add(p)}return`hostedName(${m})`});
 const three=path.join(here,'node_modules/three');const esbuild=await import('esbuild');
 const want=fs.readFileSync(path.join(src,'index.html'),'utf8').match(/three@([\d.]+)\/build/)?.[1],have=JSON.parse(fs.readFileSync(path.join(three,'package.json'))).version;if(want&&want!=have)throw Error(`the page uses three.js ${want}, this build has ${have}`);
 const r=await esbuild.build({entryPoints:[path.join(src,'app.js')],bundle:true,minify:true,format:'esm',target:'es2022',write:false,legalComments:'eof',logOverride:{'duplicate-object-key':'silent'},plugins:[{name:'hosted',setup(b){
  b.onResolve({filter:/^hosted-names$/},()=>({path:'names',namespace:'hosted'}));b.onLoad({filter:/./,namespace:'hosted'},()=>({contents:'const T=__HOSTED_TABLE__;export const hostedName=p=>{const n=T[p];if(!n&&p.startsWith("art-cards/"))return p;if(!n)throw Error("no file "+p);return n}',loader:'js'}));
  b.onResolve({filter:/^three$/},()=>({path:path.join(three,'build/three.module.js')}));
  b.onResolve({filter:/^https:/},a=>{if(a.path.includes('meshopt_decoder_reference'))return{path:path.join(here,'node_modules/meshoptimizer/meshopt_decoder_reference.js')};throw Error('the page loads code from '+a.path+', add it to build.mjs')});
  b.onResolve({filter:/^three\/addons\//},a=>({path:path.join(three,'examples/jsm',a.path.slice(13))}));
  b.onLoad({filter:/\.js$/},a=>{if(path.dirname(a.path)==burn)return{contents:burnt(fs.readFileSync(a.path,'utf8'),path.basename(a.path)),loader:'js',resolveDir:burn};if(path.dirname(a.path)!=path.resolve(src))return;let t=fs.readFileSync(a.path,'utf8');
   if(a.path.endsWith('/load.js')){const k='export async function unpack(';if(t.split(k).length!=2)throw Error('load.js: unpack has changed, update build.mjs');t=t.replace(k,'async function unpackText(')+"\nexport {unpack} from '"+path.join(here,'unpack-hosted.js')+"';"}
   if(/\bON=false;export const CAMPS=/.test(t))t=t.replace(/\/\[\?&\]camps=1\/\.test\(location\.search\)\?ALL:\[\]/,'[]');// paused camps are not uploaded
   t=swap(made(t));if(t.includes('hostedName('))t="import {hostedName} from 'hosted-names';\n"+t;return{contents:t,loader:'js',resolveDir:path.resolve(src)}})}}]});
 if(Object.keys(at).some(p=>/^burn\/.*\.bin$/.test(p))&&gun!=1)throw Error('burn/: '+gun+' places read a .bin file, one expected, update build.mjs');
 let code=r.outputFiles[0].text;if(Object.keys(table).length){if(code.split('__HOSTED_TABLE__').length!=2)throw Error('name table not in the script');code=code.replace('__HOSTED_TABLE__',()=>JSON.stringify(Object.fromEntries(Object.entries(table).sort(([a],[b])=>a<b?-1:1)))/* sorted, so that the same site gives the same file */)}
 for(const p of[...code.matchAll(/["'`]((?:models|tex|art-cards|music|stickers)\/[^"'`]*)["'`]/g)].map(m=>m[1]))if((/\.\w+$/.test(p)?!(p in table)||code.includes(`fetch("${p}")`):!Object.keys(table).some(k=>k.startsWith(p)))&&!/^models\/camp-/.test(p))throw Error('the script still asks for '+p);
 const js=put('app.js',Buffer.from(code));

 // If the main script does not arrive (an upload is spreading, or a cut connection), ask again under a new address: the browser may keep a 404
 // for a year under the old one, so the page's own reload is not enough. After six tries the page's own handler takes over.
 const RETRY=`{let n=0;addEventListener('error',e=>{const s=e.target;if(!s||s.tagName!='SCRIPT'||!/\\/a\\/app\\./.test(s.src)||n>5)return;e.stopImmediatePropagation();setTimeout(()=>{const t=document.createElement('script');t.type='module';t.src=s.src.split('?')[0]+'?r='+Date.now();document.head.append(t)},500*2**n++)},true)}`;
 let h=fs.readFileSync(path.join(src,'index.html'),'utf8');const cut=(re,to,what)=>{if(!re.test(h))throw Error('index.html: '+what+' not found, update build.mjs');h=h.replace(re,()=>to)};
 let css='';for(const[fam,dir,ws]of[['Barlow','barlow',[400,500,600]],['Barlow Condensed','barlow-condensed',[600,700]]])for(const w of ws)for(const set of['latin','latin-ext']){const n=put(`${dir}-${set}-${w}.woff2`,fs.readFileSync(path.join(here,`node_modules/@fontsource/${dir}/files/${dir}-${set}-${w}-normal.woff2`)));css+=`@font-face{font-family:'${fam}';font-weight:${w};font-display:swap;src:url(${n}) format('woff2');unicode-range:${set=='latin'?'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD':'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+1EF2-1EFF,U+20A0-20AB,U+20AD-20C0'}}`}
 cut(/<meta name="models" content="json">/,'<meta name="models" content="bin">','models line');h=h.replace(/<link rel="modulepreload"[^>]*>/g,'').replace(/<link rel="preconnect"[^>]*>/g,'').replace(/<meta name="claude:[^>]*>\n?/g,'');h=h.replace(/<noscript>\s*<link[^>]*fonts\.googleapis[^>]*>\s*<\/noscript>/g,'');cut(/<link[^>]*fonts\.googleapis[^>]*>/,`<style>${css}</style>`,'font link');
 cut(/<script type="importmap">[\s\S]*?<\/script>\s*/,'','import map');cut(/<script type="module" src="app\.js"><\/script>/,`<script type="module" src="${js}"></script>`,'app.js');h=swap(h);
 const esc=s=>s.replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');const pic=put('preview.jpg',fs.readFileSync(path.join(here,'preview.jpg')));
 const tags=[['name','description',meta.description],['property','og:type','website'],['property','og:site_name',meta.site],['property','og:title',meta.title],['property','og:description',meta.description],['property','og:url',here_],['property','og:image',`${url}/${pic}`],['property','og:image:width','1200'],['property','og:image:height','630'],['property','og:image:alt',meta.alt],['name','twitter:card','summary_large_image'],['name','twitter:title',meta.title],['name','twitter:description',meta.description],['name','twitter:image',`${url}/${pic}`],['name','twitter:image:alt',meta.alt],['name','theme-color','#1a100b']].map(([k,n,v])=>`<meta ${k}="${n}" content="${esc(v)}">`).join('\n');
 cut(/<title>[\s\S]*?<\/title>/,`<title>${esc(meta.tab)}</title>\n${tags}\n<link rel="canonical" href="${here_}">\n<link rel="icon" href="data:image/svg+xml,${encodeURIComponent(fs.readFileSync(path.join(here,'icon.svg'),'utf8'))}">\n<script>${RETRY}</script>\n<link rel="modulepreload" href="${js}">`,'title');
 fs.writeFileSync(path.join(out,page?page+'.html':'index.html'),h);
 if(!page)await (await import('./carpages.mjs')).carPages(out,src,url);
 fs.writeFileSync(path.join(out,'_headers'),`/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n/a/*\n  Cache-Control: public, max-age=31536000, immutable\n`);
 fs.writeFileSync(path.join(out,'robots.txt'),'User-agent: *\nAllow: /\n');

 const left=[...h.replace(/<a [^>]*>/g,'').matchAll(/* links people click are fine, only what the page loads counts *//(?:src|href)="(https?:[^"]+)"/g)].map(m=>m[1]).filter(u=>!u.startsWith(url));if(left.length)throw Error('still loads from elsewhere: '+left);
 for(const p in at)if(!used.has(p)){fs.rmSync(path.join(out,at[p]));console.log('left out, the page never asks for it: '+p)};
 let n=0,all=0;for(const f of fs.readdirSync(path.join(out,'a'))){n++;all+=fs.statSync(path.join(out,'a',f)).size}console.log(`${n} files, ${(all/1e6).toFixed(1)} MB in ${out}`);
