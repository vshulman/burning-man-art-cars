// node split_playa.mjs <in playa.json> <out playa.json> <out man-classic.json>: takes the Man out of the playa file into its own
import fs from 'fs';import{createRequire}from'module';const base=process.env.GT||process.env.HOME+'/three/node_modules/';
const{NodeIO}=await import(base+'@gltf-transform/core/dist/index.modern.js').catch(()=>import(createRequire(base).resolve('@gltf-transform/core')));
const{ALL_EXTENSIONS}=await import(createRequire(base).resolve('@gltf-transform/extensions'));const{prune}=await import(createRequire(base).resolve('@gltf-transform/functions'));
const[,,i,o,m]=process.argv,io=new NodeIO().registerExtensions(ALL_EXTENSIONS),raw=Buffer.from(JSON.parse(fs.readFileSync(i)).glb,'base64');
const save=async(d,f)=>{const b=await io.writeBinary(d);fs.writeFileSync(f,JSON.stringify({glb:Buffer.from(b).toString('base64')}));console.log(f,(fs.statSync(f).size/1e6).toFixed(2)+' MB')};
{const d=await io.readBinary(raw);const n=d.getRoot().listNodes().find(n=>n.getName()=='man');if(!n)throw Error('no man in '+i);const kill=n=>{n.listChildren().forEach(kill);n.dispose()};kill(n);await d.transform(prune({keepAttributes:true,keepLeaves:true}));await save(d,o)}
{const d=await io.readBinary(raw);const s=d.getRoot().listScenes()[0];for(const n of s.listChildren())if(n.getName()!='man'){const k=n=>{n.listChildren().forEach(k);n.dispose()};k(n)}
 for(const t of d.getRoot().listTextures())t.dispose();await d.transform(prune({keepAttributes:true}));await save(d,m)}
