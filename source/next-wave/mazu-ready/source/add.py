# python3 add.py <site folder>: the Temple of Mazu into art.js. Run once. Writes nothing if something doesn't fit
import sys,os
S=sys.argv[1].rstrip('/');here=os.path.dirname(os.path.abspath(__file__));art=open(S+'/art.js').read();P=open(here+'/pieces.txt').read()
def rep(a,b):
    global art
    if art.count(a)!=1:sys.exit(f'does not fit ({art.count(a)}): '+a[:80])
    art=art.replace(a,b)
if "id:'mazu'" in art:sys.exit('already in')
rep("export const PIECES=[\n","export const PIECES=[\n"+P);rep('const SURF={','const SURF={mzwave:[0,.10,.30,0],perf:[0,.25,.15,0],lotus:[0,.05,.05,0],lantern:[0,.02,0,0],')
# the lights of the temple. em .0902 square lanterns, .1098 red lanterns, .1294 .1490 .1686 the three rings of petals; q = colour of the cloth, vAu.y runs from the foot of a petal to its tip
rep("const HEAD='varying vec4 vPk;","""/*MAZU*/// three looks seen on photos (red with yellow, green with blue, orange with pink), each ring of petals has a colour at its foot and one at its tip. 16 seconds a look, the last 5 fade over
const MZL=[[[1,.02,.02],[1,.09,.05]],[[1,.40,.02],[1,.48,.09]],[[1,.008,.035],[1,.05,.06]], [[.0,1,.10],[.06,.90,.16]],[[.02,.08,1],[.40,.09,.80]],[[.01,1,.05],[.72,.50,.03]], [[1,.13,.0],[1,.05,.03]],[[1,.02,.30],[.95,.10,.42]],[[1,.20,.0],[1,.03,.10]]];
const mzAt=t=>{const k=t/16,a=Math.floor(k)%3,m=Math.max(0,(k%1-.7)/.3);return[a,(a+1)%3,m*m*(3-2*m)]};
const MZD='\\nconst vec3 MZ[18]=vec3[18]('+MZL.flat().map(c=>`vec3(${c.map(v=>v.toFixed(3))})`).join()+');const vec3 MZF[8]=vec3[8](vec3(2.89,5.48,6.99),vec3(7.47,6.40,3.10),vec3(7.35,5.95,-3.04),vec3(2.87,6.16,-6.92),vec3(-3.10,6.40,-7.47),vec3(-7.35,5.95,-3.04),vec3(-7.33,6.35,2.86),vec3(-3.15,5.32,7.61));uniform vec4 uMz;';
// the fire in the mouth of each dragon lights the dragon and the roof under it: every spot looks at the mouth of its own hip
const MZF_=`if(uNight>.02&&!mz_&&vAw.y>4.3&&vAw.y<8.){vec3 w=vAw-vec3(uMz.x,0.,uMz.y),l=vec3(w.x*uMz.z-w.z*uMz.w,w.y,w.x*uMz.w+w.z*uMz.z);if(dot(l.xz,l.xz)<90.){int k=int(mod(floor((atan(-l.z,l.x)+1.5708)/.7853982),8.));vec3 m=MZF[k]-l;m=vec3(m.x*uMz.z+m.z*uMz.w,m.y,-m.x*uMz.w+m.z*uMz.z);float d2=dot(m,m);vec3 n=inverseTransformDirection(normal,viewMatrix),e=normalize(cameraPosition-vAw);m*=inversesqrt(d2+1e-4);float f=.85+.15*sin(uTime*11.+float(k)*2.)*sin(uTime*7.3+float(k));totalEmissiveRadiance+=vec3(1.,.36,.05)*uNight*f*(1.-smoothstep(1.8,3.6,sqrt(d2)))/(d2+.16)*(diffuseColor.rgb*(max(dot(n,m),0.)*.9+.12)+specularColor_*pow(max(dot(n,normalize(m+e)),0.),14.)*1.6)*2.1;}}`;
const MZE=(q,hi)=>`{vec3 q_=${q};float fc=abs(dot(normal,normalize(vViewPosition)));if(em<.1){totalEmissiveRadiance+=q_*vec3(1.,.66,.30)*uNight*1.1;diffuseColor.rgb*=mix(1.,.5,uNight);}
  else if(em<.12){float hb=${hi?'vAu.y/.70':'.5'},md=.30+1.0*fc*fc*fc,wb=smoothstep(.0,.35,hb)*(1.-.45*smoothstep(.55,1.,hb));if(hb>1.02)q_*=vec3(1.,.55,.10)*.6;vec3 c=mix(q_*vec3(1.15,.55,.25),vec3(1.,.21,.010)*(q_.r+q_.g)*1.5,hb>1.02?0.:.80);totalEmissiveRadiance+=c*md*(.40+.80*wb)*uNight*1.35;diffuseColor.rgb*=mix(1.,.45,uNight);}
  else{int l=em<.139?0:em<.158?1:2;float k=uTime/16.,a=mod(floor(k),3.),m=smoothstep(.7,1.,fract(k)),v=clamp(vAu.y,0.,1.);int i=int(a)*6+l*2,j=int(mod(a+1.,3.))*6+l*2;vec3 A=mix(MZ[i],MZ[i+1],smoothstep(.15,.95,v)),B=mix(MZ[j],MZ[j+1],smoothstep(.15,.95,v)),c=mix(A,B,m);
   float ink=clamp(q_.g/.62,0.,1.2);ink*=ink;float g=(.26+1.75*exp(-v*3.0)*smoothstep(-.02,.13,v)+.24*fc)*(gl_FrontFacing?1.:1.35);totalEmissiveRadiance+=(c*(.16+.84*ink)+c*c*.12*ink)*g*uNight*.62;diffuseColor.rgb*=mix(1.,.16,uNight);
   #if NUM_DIR_LIGHTS>0
   {float th=dot(-normal,directionalLights[0].direction);totalEmissiveRadiance+=q_*q_*directionalLights[0].color*smoothstep(.0,1.,th)*.10*(1.-uNight);}
   #endif
  }}`;
const HEAD='varying vec4 vPk;""")
a="bool cl_=abs(em-.15)<.03&&uCl.y>1.5;if(cl_)"
if art.count(a)!=2:sys.exit('does not fit: cl_')
rep("   // light"if False else"   // lit from inside: lotus petals, folded mushrooms, balloon cloth\n","""   if(U.mz&&(kind=='solid'||kind=='hq')){const h=kind=='hq',a='bool cl_=abs(em-.15)<.03&&uCl.y>1.5;if(cl_)';f=f.replace(HOLE,HOLE+MZD).replace(a,'bool mz_=em>.07&&em<.185,cl_=mz_;if(mz_)'+MZE(h?'q0':'vColor.rgb*vColor.rgb'+(1?'':''),h)+'else if(cl_)').replace('bool mz_=','vec3 specularColor_=mix(vec3(.03),diffuseColor.rgb,metalnessFactor);bool mz_=').replace('if(mz_)',MZF_+'if(mz_)');
    // the lattices of the friezes are cut through
    if(h)f=f.replace('vec3 wn_=normalize(vAn)','if(ly==0&&tb.b<mix(.42,.0,smoothstep(16.,34.,dn)))discard;vec3 wn_=normalize(vAn)')}
   // lit from inside: lotus petals, folded mushrooms, balloon cloth
""")
rep("...(P.or?{or:P.or}:{}),","...(P.or?{or:P.or}:{}),...(P.mz?{mz:1,uMz:{value:new THREE.Vector4(P.x,P.z,Math.cos(P.r),Math.sin(P.r))}}:{}),")
# its own program: without this the page hands it the one of another piece, and the lotus burns white
rep("ex.key='art'+kind+(U.lc||'')+(U.or||'')","ex.key='art'+kind+(U.lc||'')+(U.or||'')+(U.mz?'mz':'')")
rep("if(P.id=='paraluna')this.disc(P);","if(P.id=='paraluna')this.disc(P);if(P.mz)this.sea(P);")
rep(" // light through the cut steel, drawn on the ground around each lamp\n",""" // the sea Mazu crosses: blue and violet light running over the dust around her temple
 sea(P){const g=new THREE.RingGeometry(6.6,21.5,72,4).rotateX(-Math.PI/2),m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,toneMapped:false,uniforms:{uNight:shared.uNight,uTime:shared.uTime,uG:{value:this.tG}},vertexShader:'varying vec2 vP;void main(){vP=position.xz;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
   fragmentShader:`varying vec2 vP;uniform float uNight,uTime;uniform sampler2D uG;void main(){float r=length(vP),t=uTime*.35;vec2 p=vP*.42;for(int i=0;i<3;i++){float f=float(i)+1.;p+=vec2(sin(p.y*1.7*f*.6+t*1.1+f),cos(p.x*1.5*f*.6-t*.9+f*2.))*.55/f;}float w=abs(sin(p.x+p.y*.6)),c=pow(1.-w,3.),w2=abs(sin(p.y*1.3-p.x*.5+1.));c+=.6*pow(1.-w2,4.);
    float e=smoothstep(6.6,9.,r)*smoothstep(21.5,13.,r),fr=smoothstep(.55,.95,vP.y/max(r,.1));float k=.5+.5*sin(p.x*.35+t*.5+vP.x*.12);vec3 col=mix(vec3(.01,.06,1.),vec3(.24,.01,1.),k);gl_FragColor=vec4(col*(c*.85+.10)*e*(1.-.85*fr)*(.55+.9*texture2D(uG,vP*.31).g)*uNight*.20,1.);}`});
  const o=new THREE.Mesh(g,m);o.position.y=.045;o.name='fx';o.renderOrder=2;P.G.add(o);P.fx=o}
 // light through the cut steel, drawn on the ground around each lamp
""")
rep("(P.id=='medusa'?.55:1)","(P.id=='medusa'||P.mz?.55:1)")
rep("   if(P.id=='looners-balloon'){const x=(t*.115)%1,k=x<.27?1:.06;","""   if(P.mz&&nt>.01){// what the lotus throws on the roof, the dragons and the dust
    const[a,b,m]=mzAt(t),q=(l,e,j)=>MZL[a*3+l][e][j]*(1-m)+MZL[b*3+l][e][j]*m,U=P.U.uAC.value,s=[0,1,2];U[0].setRGB(...s.map(j=>q(2,0,j)*2.1+.02));U[2].setRGB(...s.map(j=>(q(2,0,j)+q(1,0,j))*1.1));U[1].copy(P.lc[1]).multiplyScalar(.96+.04*Math.sin(t*2.3));P.pl[0][0][4].copy(P.pl[0][1]);P.pl[1][0][4].setRGB(...s.map(j=>q(2,0,j)*.9));P.pl[2][0][4].copy(P.pl[2][1])}
   if(P.id=='looners-balloon'){const x=(t*.115)%1,k=x<.27?1:.06;""")
open(S+'/art.js','w').write(art);print('added mazu')
