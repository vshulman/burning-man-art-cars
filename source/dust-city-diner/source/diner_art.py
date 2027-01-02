# python3 diner_art.py <site folder>: the Dust City Diner into art.js, directory.js and map.js. Run once. Writes nothing if something doesn't fit
import sys,os,json
S=sys.argv[1].rstrip('/');H=os.path.dirname(os.path.abspath(__file__))
F={f:open(f'{S}/{f}',encoding='utf8').read() for f in('art.js','directory.js','map.js','world.js')}
if "id:'dust-city-diner'" in F['art.js']:sys.exit('already in')
def rep(f,a,b,n=1):
    if F[f].count(a)!=n:sys.exit(f'does not fit: {f} ({F[f].count(a)}) '+a[:90])
    F[f]=F[f].replace(a,b)
L=json.load(open(H+'/lamps.json'))
# nobody there: no parked bikes round it either
rep('world.js',"if(p.m=='sonic-mic')continue;","if(p.m=='sonic-mic'||p.lone)continue;")
rep('art.js',"export const PIECES=[\n","export const PIECES=[\n"+open(H+'/piece.txt').read())
rep('art.js',"// when each player of Dance Dance",open(H+'/spots.js').read()+"// when each player of Dance Dance")
rep('art.js',"/*PARALUNA*/",open(H+'/shader.js').read().replace('LAMPS_',','.join(f'vec2({x},{z})' for x,z in L)).replace('STOOLS_',','.join(f'vec2({x},{z})' for x,z in json.load(open(H+'/stools.json'))))+"/*PARALUNA*/")
# its own light and its own materials, told apart by the last number of _pack
rep('art.js',"   if(U.mz&&(kind=='solid'","   if(U.dc)f=f.replace('float em=pv.a','float dc_=pv.a>.78?pv.a:0.,em=dc_>0.?0.:pv.a').replace(HOLE,HOLE+DCH).replace('#include <lights_physical_fragment>',DCE+(kind=='hq'?'\\n'+DCW:'')+'\\n#include <lights_physical_fragment>');\n   if(U.mz&&(kind=='solid'")
rep('art.js',"(U.mo?MOL:LAMP)","(U.dc?DCL+(kind=='hq'?'\\n'+DCG+(U.gl?DCZ:''):''):U.mo?MOL:LAMP)")
rep('art.js',"+(U.mo?'mo':'')+","+(U.mo?'mo':'')+(U.dc?'dc':'')+(U.gl?'gl':'')+")
rep('art.js',"...(P.mo?{mo:1}:{}),","...(P.mo?{mo:1}:{}),...(P.dc?{dc:1,uDc:{value:new THREE.Vector4(P.x,P.z,Math.cos(P.r),Math.sin(P.r))},uDA:this.xN||(this.xN={value:null}),uDW:this.xDw||(this.xDw={value:null})}:{}),")
rep('art.js'," async extra(k){"," async extra(k){if(k=='diner'){if(this.xN.value)return;const b=await again(async()=>{const r=await fetch('tex/diner.webp');if(!r.ok)throw Error('picture '+r.status);return createImageBitmap(await r.blob(),{premultiplyAlpha:'none',colorSpaceConversion:'none',...(this.low?{resizeWidth:512,resizeHeight:512,resizeQuality:'high'}:{})})}),t=new THREE.Texture(b);t.flipY=false;t.anisotropy=this.low?4:8;t.colorSpace=THREE.NoColorSpace;t.needsUpdate=true;this.xN.value=t;this.R.initTexture(t);const w=await again(async()=>{const r=await fetch('tex/diner_wear.webp');if(!r.ok)throw Error('picture '+r.status);return createImageBitmap(await r.blob(),{premultiplyAlpha:'none',colorSpaceConversion:'none'})}),u=new THREE.Texture(w);u.flipY=false;u.wrapS=u.wrapT=THREE.RepeatWrapping;u.anisotropy=this.low?4:8;u.colorSpace=THREE.NoColorSpace;u.needsUpdate=true;this.xDw.value=u;this.R.initTexture(u);return}")
rep('art.js',"if(P.sun)this.vert=new Vertica(this,P);","if(P.dc)await this.extra('diner');if(P.sun)this.vert=new Vertica(this,P);")
# clear glass (lamp shades, rims) gets its own see-through mesh, cut out of the close-up one
rep('art.js',"o.receiveShadow=true;o.castShadow=!!P.cast&&k!='laser';if(k=='laser')","o.receiveShadow=true;o.castShadow=!!P.cast&&k!='laser';if(P.dc&&k=='hq'){const g=o.geometry,w=g.attributes._pack,I=g.index.array,A=[],B=[];for(let i=0;i<I.length;i+=3){const q=I[i],c=Math.round(w.getW(q)*50),gl=c==46||c==50&&Math.round(w.getX(q)*10)==6;(gl?B:A).push(I[i],I[i+1],I[i+2])}const z=o.clone();z.geometry=new THREE.BufferGeometry();for(const k in g.attributes)z.geometry.setAttribute(k,g.attributes[k]);z.geometry.setIndex(B);z.geometry.boundingSphere=g.boundingSphere;g.setIndex(A);const m=z.material=P.mgl||(P.mgl=this.mat('hq',{...U,gl:1}));m.transparent=true;m.depthWrite=false;m.premultipliedAlpha=false;z.renderOrder=3;z.castShadow=false;P.hi.add(z)}if(k=='laser')")
# a find, not a sight: no dot on the map, no card in the directory, no stop on the art tour
rep('art.js',"push({k:'art',","push({k:P.lone?'lone':'art',")
rep('directory.js',"PIECES.filter(p=>p.n)","PIECES.filter(p=>p.n&&!p.lone)")
rep('map.js',"for(const p of places){const x=p.x*k","for(const p of places){if(p.k=='lone')continue;const x=p.x*k")
rep('map.js',"places.filter(p=>p.n)","places.filter(p=>p.n&&p.k!='lone')")
for f in F:open(f'{S}/{f}','w',encoding='utf8').write(F[f])
print('added the diner')