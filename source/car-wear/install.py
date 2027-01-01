# python3 install.py <copy of the site>: dust and mud on the cars. Checks every spot first, changes nothing if one is missing. Run once
import sys,os,shutil
d=sys.argv[1];f=d+'/app.js';s=open(f,encoding='utf8').read()
if 'wearGLSL' in s:sys.exit('already installed')
def put(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
put("import {Root,dusty} from './root.js';","import {Root,dusty} from './root.js';\nimport {wear,wearFn,wearGLSL,wearBump} from './wear.js';")
# wheels get their own copy of each material (same shader, same pictures), so that they can carry more mud than the body
put("g.scene.traverse(o=>{by[o.name]=o;if(o.isMesh)dress(o,r,seen)});","{const W={};g.scene.traverse(o=>{if(!/^wheel_[FR][LR]\\d?$/.test(o.name))return;const R=Math.round(o.getWorldPosition(new V3()).y*20)/20;o.traverse(m=>{if(m.isMesh){const k=m.material.uuid+R;m.material=W[k]||(W[k]=m.material.clone());m.material.userData.wheel=R}})})}\n g.scene.traverse(o=>{by[o.name]=o;if(o.isMesh)dress(o,r,seen)});")
put("const nm=m.name.replace(/\\.\\d+$/,'');if(seen[nm]){o.material=seen[nm];if(nm=='bplperf')bplMat(seen[nm],nm,o);if(m.userData.noCast||seen[nm].userData.noCast)","const nm=m.name.replace(/\\.\\d+$/,''),sk=nm+(m.userData.wheel?'@'+m.userData.wheel:'');if(seen[sk]){o.material=seen[sk];if(nm=='bplperf')bplMat(seen[sk],nm,o);if(m.userData.noCast||seen[sk].userData.noCast)")
put("finish(m,nm,r);o.material=seen[nm]=m;","finish(m,nm,r);o.material=seen[sk]=m;")
put("Object.assign(s.uniforms,{uAmt:{value:amt},","Object.assign(s.uniforms,{uAmt:{value:amt},uWr:wear.of(rg.c),uWm:{value:em?Math.min(amt,.12):Math.max(.5,Math.min(.75,amt*1.5))},uWw:{value:!g&&m.userData.wheel||0},")
put("uniform mat4 uCarInv;uniform float uWoof;","uniform mat4 uCarInv;uniform float uWoof,uWw;")
put("vEU=uv;vEP=vO;","vEU=uv;vEP=uWw>0.?position*length(modelMatrix[0].xyz):vO;")
put("uniform float uDustA,uAmt,","uniform vec4 uWr;uniform float uWm,uWw;${rg.far?'':'float gMud=0.;'}uniform float uDustA,uAmt,")
put("${/skin|eyed|dots|ax[onw]/.test(nm)?HUE:''}","${wearFn}\n${/skin|eyed|dots|ax[onw]/.test(nm)?HUE:''}")
put("float nz=texture2D(uNz,vO.xz*.21+vO.y*.13).r*.6+texture2D(uNz,vO.xy*.63+vO.z*.2).r*.4;float d=","float nz=texture2D(uNz,vEP.xz*.21+vEP.y*.13).r*.6+texture2D(uNz,vEP.xy*.63+vEP.z*.2).r*.4;float d=")
put("metalnessFactor=mix(metalnessFactor,0.,d);}`)};","metalnessFactor=mix(metalnessFactor,0.,d);${wearGLSL(nm=='glass',rg.far)}}`);if(!rg.far)s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\\n'+wearBump)};")
put("kd.px(cam);","kd.px(cam);wear.step(traffic.cars,dt,mud.wet,state.dust);")
put("window.__app.traffic=traffic;","window.__app.traffic=traffic;window.__app.wear=wear;")
shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),'wear.js'),d+'/wear.js');open(f,'w',encoding='utf8').write(s);print('wear: installed')
