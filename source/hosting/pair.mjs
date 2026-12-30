// Puts the main page and a second page (built with --page) in one folder for upload.  node pair.mjs <main build> <second build> <out>
// Both use the a/ folder. Names carry a content hash, so the same name is always the same file.
import fs from 'fs';import path from 'path';const [,,A,B,out]=process.argv;if(!out)throw Error('usage: node pair.mjs <main> <second> <out>');
if(fs.existsSync(out)&&!fs.existsSync(path.join(out,'.built-by-hosting')))throw Error(out+' has files this script did not make');
fs.rmSync(out,{recursive:true,force:true});fs.cpSync(A,out,{recursive:true});let same=0,add=0,by=0;
for(const f of fs.readdirSync(path.join(B,'a'))){const t=path.join(out,'a',f),b=fs.readFileSync(path.join(B,'a',f));if(fs.existsSync(t)){if(!b.equals(fs.readFileSync(t)))throw Error(f+' differs');same++}else{fs.writeFileSync(t,b);add++;by+=b.length}}
for(const f of fs.readdirSync(B))if(f.endsWith('.html')){if(fs.existsSync(path.join(out,f)))throw Error('both have '+f);fs.copyFileSync(path.join(B,f),path.join(out,f))}
const html=fs.readdirSync(out).filter(f=>f.endsWith('.html'));if(html.length<2)throw Error('the second build has no page of its own, build it with --page');
console.log(`${html.join(' and ')}: ${same} files shared, ${add} added (${(by/1e6).toFixed(1)} MB)`);
