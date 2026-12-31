# python3 add.py <site folder>: Head Maze into art.js. Run once. Writes nothing if something doesn't fit
import sys,os
S=sys.argv[1].rstrip('/');here=os.path.dirname(os.path.abspath(__file__));art=open(S+'/art.js').read();P=open(here+'/pieces.txt').read()
def need(c,m):
    if not c:sys.exit('does not fit: '+m)
need("id:'headmaze'" not in art,'already in');need(art.count("export const PIECES=[\n")==1,'PIECES');need(art.count('const SURF={')==1,'SURF')
art=art.replace("export const PIECES=[\n","export const PIECES=[\n"+P).replace('const SURF={','const SURF={hm0:[0,.05,.05,0],hm1:[0,.05,.05,0],hm2:[0,.05,.05,0],hm3:[0,.05,.05,0],')
# GLIT: the stained glass, lit from behind at night by slow amber and magenta lamps
G=lambda q:"if(em>.350&&em<.356){vec3 q="+q+";float w=.5+.5*sin(vAw.x*.8+vAw.y*1.1-vAw.z*.7+uTime*.23),b=.55+.45*sin(vAw.y*1.9+vAw.z*1.3-uTime*.31);vec3 L=mix(vec3(1.,.13,.004),vec3(.75,.004,.55),w);float mq=max(q.r,max(q.g,q.b))+.001,st=1.-min(q.r,min(q.g,q.b))/mq;vec3 sq=q/mq;totalEmissiveRadiance+=mix(L*(.12+.75*mq*mq),sq*sq*mix(vec3(1.),L*1.4+.12,.45),smoothstep(.35,.8,st))*(.35+b)*.95*uNight;diffuseColor.rgb*=mix(1.,.06,uNight);}else "
for a,q in(("if(em>.01&&em<.30&&!cl_){","vColor.rgb*vColor.rgb*2."),("else if(em>.01){vec3 c=vColor.rgb*vColor.rgb;","vColor.rgb*vColor.rgb")):
    need(art.count(a)==1,a);art=art.replace(a,(G(q)+a) if not a.startswith('else') else 'else '+G(q)+a[5:])
# a piece may carry one picture for its middle version (models with a part called pic): its colours are multiplied in
for a,q in(("async extra(k){","async extra(k){if(k=='pic'){if(this.xP.value)return;const b=await again(async()=>{const r=await fetch('tex/art_headmaze.webp');if(!r.ok)throw Error('picture '+r.status);return createImageBitmap(await r.blob(),{premultiplyAlpha:'none',colorSpaceConversion:'none',...(this.low?{resizeWidth:512,resizeHeight:512,resizeQuality:'high'}:{})})});if(this.xP.value)return;const t=new THREE.Texture(b);t.flipY=false;t.anisotropy=this.low?4:8;t.colorSpace=THREE.SRGBColorSpace;t.needsUpdate=true;this.xP.value=t;this.R.initTexture(t);return}"),
 ("this.xS={value:null};","this.xS={value:null};this.xP={value:null};"),("uSg:kind=='signq'?this.xQ:this.xS,","uSg:kind=='signq'?this.xQ:this.xS,uPc:this.xP,"),
 ("   if(kind=='solid'){f=","   if(kind=='solid'||kind=='pic'){f="),("   // the close-up version: real surfaces, soft shading","   if(kind=='pic')f=f.replace(HOLE,HOLE+'\\nuniform sampler2D uPc;').replace('vec3(vAu*.9,ly)','vec3(vAu*24.,ly)').replace('#include <roughnessmap_fragment>','').replace('float gnt=0.;','diffuseColor.rgb*=texture2D(uPc,vAu).rgb;float gnt=0.;');\n   // the close-up version: real surfaces, soft shading")):
    need(art.count(a)==1,a);art=art.replace(a,q)
# the reflection of the mirror ball hid only the ball itself. The far version of another piece wears the same mirror material and was drawn into the very picture it reads: hide every mesh with it
a="P.G.traverse(x=>{if(x.isMesh&&x.material===this.mm)"
if art.count(a)==1:art=art.replace(a,a.replace('P.G.','this.group.'))
open(S+'/art.js','w').write(art);print('added headmaze')
