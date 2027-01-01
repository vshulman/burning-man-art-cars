# python3 install.py <site folder>, once, on a copy. Checks every line it changes first and writes nothing if one moved.
import sys,os,shutil
S=sys.argv[1];here=os.path.dirname(os.path.abspath(__file__));F={f:open(S+'/'+f,encoding='utf8').read() for f in('world.js','app.js')}
def r(f,a,b):
    n=F[f].count(a);assert n==1,(f,n,a[:80]);F[f]=F[f].replace(a,b)
w='world.js'
# --- one grey picture in, two textures out: crust and dust, each with shade and both slopes
r(w,"export function ground(texC,texN,noise){\n for(const t of[texC,texN,noise]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=t==noise?2:8}texC.colorSpace=THREE.SRGBColorSpace;",
"""// the ground's picture holds six grey panes: shade, slope x, slope y; cracked crust above, loose dust below. The card sorts them into two textures
export function groundTex(){const t=()=>new THREE.WebGLRenderTarget(1024,1024,{depthBuffer:false,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter,magFilter:THREE.LinearFilter,wrapS:THREE.RepeatWrapping,wrapT:THREE.RepeatWrapping,anisotropy:8});return[t(),t()]}
export function groundPack(R,img,rts){const t=new THREE.Texture(img);t.format=THREE.RedFormat;t.flipY=false;t.generateMipmaps=false;t.minFilter=t.magFilter=THREE.NearestFilter;t.unpackAlignment=1;t.needsUpdate=true;
 const m=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{t:{value:t},k:{value:0}},vertexShader:'void main(){gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'uniform sampler2D t;uniform int k;void main(){ivec2 p=ivec2(gl_FragCoord.xy)+ivec2(0,k*1024);gl_FragColor=vec4(texelFetch(t,p,0).r,texelFetch(t,p+ivec2(1024,0),0).r,texelFetch(t,p+ivec2(2048,0),0).r,1.);}'}),q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),m),s=new THREE.Scene(),c=new THREE.Camera(),o=R.getRenderTarget(),ac=R.autoClear,sa=R.shadowMap.autoUpdate;
 q.frustumCulled=false;s.add(q);R.autoClear=false;R.shadowMap.autoUpdate=false;rts.forEach((x,i)=>{m.uniforms.k.value=i;R.setRenderTarget(x);R.render(s,c)});R.setRenderTarget(o);R.autoClear=ac;R.shadowMap.autoUpdate=sa;t.dispose();m.dispose();q.geometry.dispose()}
export const PG={value:new THREE.Vector4(-.8,1,1,1)}; // loose dust (how much), colour difference, slopes, far streaks
export function ground(texC,texN,noise){
 noise.wrapS=noise.wrapT=THREE.RepeatWrapping;noise.anisotropy=2;""")
r(w,"const u={uWv:","const u={uPG:PG,uWv:")
r(w,"uniform vec4 uWv;float gTrk","uniform vec4 uWv,uPG;vec2 gSl;float gTrk")
r(w,'n1=texture2D(uNz,p*.0043).r','n1=texture2D(uNz,vec2(p.x*.83+p.y*.56,p.y*.83-p.x*.56)*.0043).r')
a=F[w].index(" vec3 a=texture2D(uC,p*.24).rgb;");b=F[w].index(" c0*=.80+.34*n1")
F[w]=F[w][:a]+""" // how much loose dust lies here: patches, long streaks along the wind, and it fills the cracks before it covers the plates
 float lo=texture2D(uNz,p*.055+.13).r*.55+texture2D(uNz,p*.27+.6).r*.45,sk=texture2D(uNz,vec2(dot(p,vec2(.94,.34))*.0085+n1*.08,dot(p,vec2(-.34,.94))*.052+n3*.8+n1*.30)).r;
 vec2 pw=p+n3*vec2(9.,-7.);vec4 k1=texture2D(uC,pw*.24),k2=texture2D(uC,vec2(pw.x*.799+pw.y*.602,pw.y*.799-pw.x*.602)*.31+.31),d1=texture2D(uN,pw*.20+.4),d2=texture2D(uN,vec2(pw.x*.454-pw.y*.891,pw.y*.454+pw.x*.891)*.043);
 float kx=smoothstep(.46,.54,n2*.6+lo*.4),kr=mix(k1.r,k2.r,kx)*1.4375;kr=mix(kr,1.,.55*uWet);vec2 ks=mix(k1.gb*2.-1.,mat2(.799,-.602,.602,.799)*(k2.gb*2.-1.),kx);
 float cv=lo*.20+sk*.72*uPG.w+n1*.44+(1.-uPG.w)*.36+d2.r*.25-.395,fw=.10+.14*smoothstep(25.,140.,dist),cb=(cv-.5)*1.8-.10+.16*uPG.x,du=smoothstep(-fw,fw,cb+(1.-min(kr,1.1))*.50);
 vec3 c0=mix(vec3(.272,.209,.138)*mix(1.,kr*mix(1.,kr,.5),1.),vec3(.56,.431,.284)*pow(d1.r*1.4375,1.7)*(.3+.7*d2.r*1.4375)*mix(min(1.,.08+.92*kr*kr*sqrt(kr)),1.,smoothstep(-fw*.3,fw*1.3,cb)),du);c0=mix(vec3(.410,.320,.212)*dot(c0,vec3(.82,1.,1.38))*.999,c0,uPG.y);
 {float nf=1.-smoothstep(15.,130.,dist),nb=1.-smoothstep(60.,300.,dist);gSl=-(mix(ks*.95*mix(.15,1.,smoothstep(.45,1.,kr)),(d1.gb*2.-1.)*.85,du)*nf+mat2(.454,.891,-.891,.454)*(d2.gb*2.-1.)*(.05+.17*du)*nb)*uPG.z*(1.-.45*uWet);}
 c0=mix(c0,vec3(.427,.334,.222)*mix(.66,1.2,du),smoothstep(30.,260.,dist)*.45);
"""+F[w][b:]
r(w,"c0*=.80+.34*n1+.10*(n2-.5)+.10*(n3-.5);","c0*=.87+.20*n1+.10*(n2-.5)+.10*(n3-.5);")
r(w,"float s=texture2D(uNz,p*.055+.13).r*.55+texture2D(uNz,p*.27+.6).r*.45;float pk=","float s=lo;float pk=")
r(w,"float cr=dot(a,vec3(.4,.4,.2))/dot(texture2D(uC,p*.24,5.).rgb,vec3(.4,.4,.2));c0*=mix(vec3(1.)","float cr=min(kr,1.15);c0*=mix(vec3(1.)")
r(w,"float nf=1.-smoothstep(15.,130.,dist);vec3 t1=texture2D(uN,vW.xz*.24).xyz*2.-1.;vec3 t2=texture2D(uN,vW.zx*.071+.31).xyz*2.-1.;vec2 g=(t1.xy*1.05*(1.-tk.w*clamp(-gTrk,0.,1.)*(1.-gWear)+1.1*gBare-.72*gPile)+vec2(t2.y,t2.x)*.55)*nf+",
 "vec2 g=gSl*vec2(1.,-1.)*(1.-tk.w*clamp(-gTrk,0.,1.)*(1.-gWear)+1.1*gBare-.72*gPile)+")
p='app.js'
r(p,"const c1=early('tex/playa_c.webp'),c2=early('tex/playa_n.webp'),pf=","const gt=groundTex();pics.push(again(n=>TL.loadAsync('tex/ground.webp'+(n?'?again='+n:''))).then(x=>groundPack(R,x.image,gt),()=>console.error('missing ground')));const pf=")
r(p,"gr=ground(c1,c2,nzT)","gr=ground(gt[0].texture,gt[1].texture,nzT)")
import re
m=re.search(r"import \{([^}]*\bground\b[^}]*)\} from '\./world\.js'",F[p]);assert m;F[p]=F[p].replace(m.group(0),m.group(0).replace(m.group(1),m.group(1)+',groundTex,groundPack,PG'))
for f in F:open(S+'/'+f,'w',encoding='utf8').write(F[f])
shutil.copy(os.path.join(here,'..','ground.webp'),S+'/tex/ground.webp')
for f in('playa_c.webp','playa_n.webp'):
    if os.path.exists(S+'/tex/'+f):os.remove(S+'/tex/'+f)
print('ok')
