# python3 soft.py <site>, once, after install.py: edges on computers use 2 samples on Auto, Low and Medium, 4 on High. Phones keep 4.
# The reflection pictures get the same number: on Macs a different number would make every shader build twice (see glow.js, same).
import sys,os
d=sys.argv[1]
def sub(f,L):
    p=os.path.join(d,f);s=open(p,encoding='utf-8').read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:70]);s=s.replace(a,b)
    return p,s
W=[sub('glow.js',[
("const FLAT=new Map();let fq=null;","const FLAT=new Map();let fq=null;\n// edge samples of the main picture and of everything drawn into the same kind. app.js sets it, aa()\nexport const edge={n:4,set(n){this.n=n;if(same)for(const t of FLAT.values()){t.samples=n;t.dispose()}}};"),
("type:THREE.HalfFloatType,samples:4}));","type:THREE.HalfFloatType,samples:edge.n}));"),
("samples:same?4:0","samples:same?edge.n:0"),
]),sub('app.js',[
("import {GroundLight,Mirror,drawFace,same} from","import {GroundLight,Mirror,drawFace,same,edge} from"),
("const rt=new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,samples:4,","// edges: 2 samples on Auto, Low and Medium, 4 on High and on phones. Known before the first shader is built: hi0 until the level a visitor chose earlier is set\nlet hi0=false;{let p=new URLSearchParams(location.search).get('quality');try{p=p||localStorage.getItem('artcars-quality')}catch(e){}hi0=p=='high';edge.n=low||hi0?4:2}\nconst rt=new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,samples:edge.n,"),
("function aa(){if(same&&/Mac/.test(navigator.platform))return;const n=!maxed&&lite>1&&!low?2:4,t=comp.renderTarget2;if(t.samples!=n){t.samples=n;t.dispose()}}",
 "// Auto's own step up to High keeps 2 on Macs: another number makes the Mac build every shader again, a freeze nobody asked for\nfunction aa(){const n=low||hi0||pick=='high'||maxed&&!/Mac/.test(navigator.platform)?4:2;if(edge.n!=n){edge.set(n);const L=[comp.renderTarget2];if(mir&&same)L.push(mir.rt);for(const t of L){t.samples=n;t.dispose()}}}"),
("pick=v;loOn=","pick=v;hi0=false;loOn="),
])]
for p,s in W: open(p,'w',encoding='utf-8').write(s)
print('soft in')
