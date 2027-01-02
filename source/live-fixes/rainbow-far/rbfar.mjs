// node rbfar.mjs <new crowd.json> <old crowd.json> <car> <out.json>: takes one car's far version from the old file
import {NodeIO} from '@gltf-transform/core';import {ALL_EXTENSIONS,EXTMeshoptCompression} from '@gltf-transform/extensions';import {mergeDocuments,unpartition,prune,dedup} from '@gltf-transform/functions';import {MeshoptEncoder,MeshoptDecoder} from 'meshoptimizer';import fs from 'fs';import zlib from 'zlib';
await MeshoptDecoder.ready;await MeshoptEncoder.ready;const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.decoder':MeshoptDecoder,'meshopt.encoder':MeshoptEncoder});
const[,,A,B,id,O]=process.argv,rd=async f=>{let b=Buffer.from(JSON.parse(fs.readFileSync(f)).glb,'base64');if(b[0]==31)b=zlib.gunzipSync(b);return io.readBinary(new Uint8Array(b))};
const a=await rd(A),b=await rd(B),s=a.getRoot().getDefaultScene()||a.getRoot().listScenes()[0],kids=s.listChildren();for(const n of b.getRoot().listScenes()[0].listChildren())if(n.getName()!=id){n.traverse(x=>x.getMesh()&&x.setMesh(null));n.dispose()}
const old=kids.find(n=>n.getName()==id);old.listChildren().forEach(x=>x.dispose());old.dispose();
await b.transform(prune({keepAttributes:true}));mergeDocuments(a,b);const S=a.getRoot().listScenes();const nw=S[1].listChildren()[0];S[1].removeChild(nw);S[1].dispose();s.addChild(nw);
// same order as before
const L=kids.map(n=>n===old?nw:n);L.forEach(n=>s.removeChild(n));L.forEach(n=>s.addChild(n));
await a.transform(unpartition(),prune({keepAttributes:true}));a.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({method:EXTMeshoptCompression.EncoderMethod.QUANTIZE});
const z=zlib.gzipSync(await io.writeBinary(a),{level:9});fs.writeFileSync(O,'{"glb":"'+z.toString('base64')+'"}');console.log(z.length)
