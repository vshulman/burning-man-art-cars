// node pack.mjs in.json out.glb : same shapes and pictures, geometry packed losslessly (meshopt)
import {NodeIO} from '@gltf-transform/core';import {ALL_EXTENSIONS,EXTMeshoptCompression} from '@gltf-transform/extensions';import {reorder} from '@gltf-transform/functions';import {MeshoptEncoder,MeshoptDecoder} from 'meshoptimizer';import fs from 'fs';
await MeshoptEncoder.ready;await MeshoptDecoder.ready;const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.encoder':MeshoptEncoder,'meshopt.decoder':MeshoptDecoder});
const j=JSON.parse(fs.readFileSync(process.argv[2]));const d=await io.readBinary(new Uint8Array(Buffer.from(j.glb,'base64')));
for(const m of d.getRoot().listMeshes().slice(0,process.env.V?2:0))for(const p of m.listPrimitives())console.log(m.getName(),p.listSemantics().map(s=>{const a=p.getAttribute(s);return s+':'+a.getArray().constructor.name+a.getElementSize()+(a.getNormalized()?'n':'')}).join(' '),p.getIndices()?.getArray().constructor.name);
await d.transform(reorder({encoder:MeshoptEncoder,target:'size'}));d.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({method:EXTMeshoptCompression.EncoderMethod.FILTER});
const o=await io.writeBinary(d);fs.writeFileSync(process.argv[3],o);
