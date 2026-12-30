import sys
d=sys.argv[1]
def ed(f,prs):
    s=open(f'{d}/{f}').read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f'{d}/{f}','w').write(s); print('ok',f)
ed('world.js',[
("import {wetGround} from './mud.js';","import {wetGround} from './mud.js';\nimport {man,manWood} from './man.js';"),
("export function build(gltf,low){","export function build(gltf,low,manG){\n const own={};gltf.scene.traverse(o=>{if(o.isMesh)own[o.material.name]=o.material});manG.scene.updateMatrixWorld(true);if(man.glow)own.manwood=manWood(own.wood);"),
("const root=gltf.scene.getObjectByName(name);","const root=(name=='man'?manG:gltf).scene.getObjectByName(name);"),
("m=fix(o.material);for(const s of S)","m=name=='man'&&man.glow&&o.material.name=='wood'?own.manwood:fix(own[o.material.name]||o.material);for(const s of S)"),
("inst('man',[{p:new THREE.Vector3(),r:0,c:new THREE.Color('#2f7bff')}]);solid.push([0,0,7.6]);lights.push([0,9,0,60,new THREE.Color(.45,.7,1.6),120],[0,5,3.4,24,new THREE.Color(1.5,.85,.35),60]);",
 "inst('man',[{p:new THREE.Vector3(),r:0,c:man.neon}]);solid.push([0,0,man.hit]);lights.push(...man.lights);"),
("for(const m of em)m.emissiveIntensity=(m.name=='neon'?3.4:4.2)*night;","for(const m of em)m.emissiveIntensity=(m.name=='neon'?3.4:m.name=='lightsoft'?1.5:4.2)*night;"),
])
ed('app.js',[
("glb('models/playa.json','w'),","glb('models/playa.json','w'),glb(man.file,'m'),"),
("const[a,b,c1,c2,pf]=await","const[a,b,mb,c1,c2,pf]=await"),
("const[g,w]=await Promise.all([parse(a),parse(b)]);world=build(w,low);","const[g,w,mg]=await Promise.all([parse(a),parse(b),parse(mb)]);world=build(w,low,mg);"),
])
s=open(f'{d}/app.js').read(); i=s.index("from './world.js'"); j=s.index('\n',i); s=s[:j]+"\nimport {man} from './man.js';"+s[j:]; open(f'{d}/app.js','w').write(s)
