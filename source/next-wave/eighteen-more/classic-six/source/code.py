# small pieces of code the six need, each put in place of text that occurs once
def repf(f,*P):
    t=open(C+'/'+f).read()
    for a,b in P:
        if t.count(a)!=1:sys.exit(f'does not fit {f} ({t.count(a)}): '+a[:80])
        t=t.replace(a,b)
    open(S+'/'+f,'w').write(t)
# no dust mound over the flamingo's lawn
repf('root.js',("s.k.id!='hybycozo'","s.k.id!='hybycozo'&&s.k.id!='phoenicopterus-rex'"),
 # green lawn keeps its colour: only a third of the dust that other things get near the ground
 ("*uBase;\n#ifdef USE_INSTANCING\nb*=.4;\n#endif\n","*uBase;\n#ifdef USE_INSTANCING\nb*=.4;\n#endif\nb*=1.-.72*smoothstep(.015,.05,diffuseColor.g-max(diffuseColor.r,diffuseColor.b));\n"))
# Aurora: light strips and metal leaves, colours that drift through the crown, light from the crown on the white trunk
AUR='''
uniform vec4 uAu;vec3 aurC(vec3 p,float t){p.xz-=uAu.xy;float a=.5+.5*sin(p.x*.62+t*.23+sin(p.z*.55-t*.11)*1.5),b=.5+.5*sin(p.z*.66-p.y*.42-t*.19+1.7);vec3 c=mix(mix(vec3(1.,.06,.52),vec3(.03,.62,1.),smoothstep(.25,.75,a)),mix(vec3(.03,1.,.42),vec3(.40,.05,1.),a),smoothstep(.62,.90,b));float w=smoothstep(.45,1.,sin(t*.083+p.x*.10+p.y*.06));return mix(c,vec3(.55,.80,1.),w*.22);}
'''
def AURM(hi):
    q='vColor.rgb*vColor.rgb'+('*2.' if hi else '')
    return ('bool au_=%s;if(au_){vec3 q=%s;vec3 c=vAc;float s=q.b,wv=.5+.5*sin(6.283*(s*1.15-uTime*.16+q.r*5.));wv*=wv;float px=.72+.28*sin(s*210.+q.r*40.)*smoothstep(22.,8.,length(vViewPosition));'
     'if(%s){float e=(.62+1.15*wv)*px;totalEmissiveRadiance+=mix(c,vec3(1.),.03+.10*wv)*e*uNight*mix(2.,.85,smoothstep(50.,80.,length(vViewPosition)));diffuseColor.rgb=mix(vec3(.30,.285,.26),vec3(.05),uNight);}'
     'else{%sfloat e=(.35+wv)*q.g*q.g;float f_=.35+.65*abs(normal.y)+.5*pow(1.-abs(dot(normal,normalize(vViewPosition))),2.);totalEmissiveRadiance+=c*(diffuseColor.r*.9+.1)*e*f_*uNight*2.2;diffuseColor.rgb*=mix(1.,.45,uNight);}}'
     'else if(em<.01&&vAw.y>.12){vec3 c=vAc;float k=smoothstep(2.2,6.,vAw.y)*(.55+.45*clamp(dot(inverseTransformDirection(normal,viewMatrix),normalize(vec3(vAw.x-uAu.x,2.,vAw.z-uAu.y))),-1.,1.));totalEmissiveRadiance+=diffuseColor.rgb*c*(k*.75+.04)*uNight;}'
     'if(!au_)')%('em>.22&&em<.26' if hi else 'em>.36&&em<.41',q,'em<.241' if hi else 'em<.3885',
       'diffuseColor.rgb=mix(ta*1.05,vec3(.40,.325,.235),du*.7)*mix(vec3(1.),vec3(.92,.62,.42),fract(q.r*17.)*.9)*(.6+.55*fract(s*23.7+q.r*11.));' if hi else 'diffuseColor.rgb=mix(vec3(.55,.52,.48),vec3(.60,.42,.30),fract(q.r*17.)*.6)*(.55+.9*fract(s*23.7+q.r*11.));')
rep("   if(U.mz&&(kind=='solid'||kind=='hq')){","   if(U.au&&(kind=='solid'||kind=='hq'))s.vertexShader=s.vertexShader.replace(HOLE,HOLE+`"+AUR+"uniform float uTime;varying vec3 vAc;`).replace('vAn=normalize(',`{float r=vColor.r*vColor.r*(${kind=='hq'?'2.':'1.'});vAc=aurC(vAw+vec3(sin(r*91.),0.,cos(r*57.))*(vPk.a>.05?.8:0.),uTime);}vAn=normalize(`),f=f.replace(HOLE,HOLE+'\\nuniform vec4 uAu;varying vec3 vAc;').replace('bool cl_=abs(em-.15)<.03&&uCl.y>1.5;if(cl_)',(kind=='hq'?`"+AURM(1)+"`:`"+AURM(0)+"`).replace('if(!au_)','bool cl_=au_||abs(em-.15)<.03&&uCl.y>1.5;if(au_){}else if(cl_)'));\n   if(U.mz&&(kind=='solid'||kind=='hq')){")
rep("+(U.mz?'mz':'')","+(U.mz?'mz':'')+(U.au?'au':'')") if art.count("+(U.mz?'mz':'')")==1 else sys.exit('key')
rep("...(P.mz?{mz:1,","...(P.au?{au:1,uAu:{value:new THREE.Vector4(P.x,P.z,0,0)}}:{}),...(P.mz?{mz:1,")

# Charon: the wheel turns on a level axle. By night the crew is seen the way the strobe shows it: one place further at each flash, so that it rows
art=art.replace("/_9$/.test(","(P.wh?/_[39]$/:/_9$/).test(")
rep("   if(P.turn&&d<400){","""   if(P.wh&&d<400){const[H,N]=P.wh,S=2*Math.PI/N,w=2*Math.PI/84,v=nt>.35?1.25:.20,A=v*(t-.9*Math.sin(t*w)/w),k=nt>.35?Math.min(1,Math.max(0,(v*(1-.9*Math.cos(t*w))-.5)*1.4)):0,B=(Math.floor(A/S)+(A/S-Math.floor(A/S))*(1-k))*S;for(const g of[P.near,P.far,P.hi])for(const o of g.children){const p=o.userData.p0;if(p){const a=(/_9$/.test(o.name)?B:A)%(2*Math.PI),c=Math.cos(a),q=Math.sin(a),y=p.y-H;o.position.set(p.x*c-y*q,H+p.x*q+y*c,p.z);o.rotation.z=a}}}
   if(P.turn&&d<400){""")

# the crew glows blue-white under the black light, strongest at the bottom of the wheel; the steel and wood keep the warm light of the lamps outside
rep("   if(U.mz&&(kind=='solid'||kind=='hq')){","   if(U.wh&&(kind=='solid'||kind=='hq'))f=f.replace(HOLE,HOLE+'\\nuniform vec2 uWh;').replace('bool cl_=abs(em-.15)<.03&&uCl.y>1.5;if(cl_)',(kind=='hq'?'bool bn_=em>.241&&em<.26;':'bool bn_=em>.3885&&em<.41;')+`if(bn_){vec3 q=diffuseColor.rgb;vec3 n_=inverseTransformDirection(normal,viewMatrix);float k=mix(.13,1.,smoothstep(7.,2.2,vAw.y)),s=.38+.62*clamp(-n_.y*.7+.45,0.,1.)+.5*pow(1.-abs(dot(normal,normalize(vViewPosition))),2.);totalEmissiveRadiance+=q*vec3(.20,.78,1.30)*k*s*uNight*1.9+q*.20*(1.-uNight);diffuseColor.rgb*=mix(1.12,.22,uNight);}else{vec3 d_=vAw-vec3(uWh.x,1.15,uWh.y);totalEmissiveRadiance+=(diffuseColor.rgb*2.+.015)*vec3(.05,.80,1.15)*exp(-dot(d_,d_*vec3(.75,1.1,.75)))*uNight*1.5;}bool cl_=bn_||abs(em-.15)<.03&&uCl.y>1.5;if(bn_){}else if(cl_)`);\n   if(U.mz&&(kind=='solid'||kind=='hq')){")
rep("...(P.mz?{mz:1,","...(P.wh?{wh:1,uWh:{value:new THREE.Vector2(P.x,P.z)}}:{}),...(P.mz?{mz:1,")
rep("+(U.mz?'mz':'')","+(U.mz?'mz':'')+(U.wh?'wh':'')")

# Future's Past: walls and tree are flat sheets with holes cut by the picture tex/hq/fpcut.webp (red: distance to the edge, green: share of metal)
FU='\nuniform sampler2D uFp;float mt_=1.;\n'
def FUC(hi):
    return 'vec2 fw_=fwidth(vAu)*2048.;float cA=1.;bool cu_=%s,bu_=%s;if(cu_){float w=max(fw_.x,fw_.y);vec2 m=texture2D(uFp,vAu).rg;cA=mix(clamp((m.r-.5)*16./max(w,1.)+.5,0.,1.),m.g,smoothstep(2.,5.,w));/*HZ*/if(cA<.06)discard;}'%(('vPk.a>.22&&vPk.a<.241','vPk.a>.241&&vPk.a<.26') if hi else ('vPk.a>.37&&vPk.a<.3885','vPk.a>.3885&&vPk.a<.41'))
def FUM(hi):
    return 'diffuseColor.a*=cA;if(cu_||bu_)totalEmissiveRadiance=vec3(0.);if(cu_){vec2 p=abs(vAn.x)>abs(vAn.z)?vAw.zy:vAw.xy;%sdiffuseColor.rgb=mix(diffuseColor.rgb,vec3(.40,.325,.235),.10*smoothstep(1.4,.0,vAw.y)+.04);if(diffuseColor.r>diffuseColor.b*1.5){vec3 g_=mix(diffuseColor.rgb,vec3(dot(diffuseColor.rgb,vec3(.33))),.5);float y=vAw.y;totalEmissiveRadiance+=(g_*vec3(1.,.58,.45)*smoothstep(3.55,4.0,y)*exp(-max(y-4.2,0.)*.34)*6.2+diffuseColor.rgb*vec3(1.,.72,.22)*smoothstep(1.9,3.3,y)*smoothstep(3.9,3.5,y)*4.2)*(.75+.5*abs(normal.y))*uNight;}/*IN*/}if(bu_){vec3 q=vColor.rgb*vColor.rgb%s;totalEmissiveRadiance+=q*uNight*9.;diffuseColor.rgb=vec3(.4);}bool cl_=cu_||bu_||abs(em-.15)<.03&&uCl.y>1.5;if(cu_||bu_){}else if(cl_)'%(
      'vec3 tt=texture(uQA,vec3(p*.8,diffuseColor.r>diffuseColor.b*1.6?1.:0.)).rgb;float tl=dot(tt,vec3(.33)),ml=diffuseColor.r>diffuseColor.b*1.6?.126:.097;diffuseColor.rgb=vColor.rgb*vColor.rgb*2.*clamp(tl/ml,.45,2.2);' if hi else 'diffuseColor.rgb=vColor.rgb*vColor.rgb*(.72+.56*texture2D(uG,p*.37).g);if(diffuseColor.r>diffuseColor.b*1.5)diffuseColor.rgb=mix(diffuseColor.rgb,vec3(dot(diffuseColor.rgb,vec3(.33))),.22)*.62;','*2.' if hi else '')
# by night the lamps inside fill the pyramid: the inner faces glow, and the cut lines shine from outside
art=art.replace('const foxLit=(f,hi)=>','''const FPH=`if(gl_FrontFacing&&vColor.r<vColor.b*1.2){mt_=cA;cA=max(cA,.62*uNight*smoothstep(.0,.5,length(vAw.xz-cameraPosition.xz)-2.));}`,FPI=`else{float y=vAw.y,g=texture2D(uG,p*.19).g;vec3 L=mix(vec3(.13,1.,.24),vec3(.52,1.,.14),smoothstep(2.3,3.5,y));if(!gl_FrontFacing)totalEmissiveRadiance+=L*(.30+.55*smoothstep(.4,3.3,y))*(.6+.8*g)*uNight*.36;else{totalEmissiveRadiance+=L*(1.-mt_)*(.75+.55*smoothstep(.2,3.2,y))*(.7+.6*g)*uNight*.80+vec3(.34,.36,.03)*mt_*smoothstep(2.0,3.6,y)*(.5+g)*uNight*.22;diffuseColor.rgb*=mix(1.,mt_,uNight);}}`;\nconst foxLit=(f,hi)=>''',1)
art=art.replace('const foxLit=(f,hi)=>','const VIC=`float bl_=0.;if(cu_){vec3 q=texture2D(uFp,vAu).rgb;bl_=step(.5,q.b);mt_=cA;if(bl_>.5){vec2 h=vAu*mix(vec2(2048./400./.0135),vec2(1.),0.);h.x*=1.1547;h.y+=.5*mod(floor(h.x),2.);float w=max(fwidth(h.x),fwidth(h.y)),r=length((fract(h)-.5)*vec2(.866,1.)),p=smoothstep(.33-w*.6,.33+w*.6,r);cA=max(cA,mix(p,.46,smoothstep(.25,.7,w)));}if(cA<.06)discard;}`,VIM=`if(cu_){if(bl_>.5){float g=texture2D(uG,vAu*3.1).g,y=vAw.y;diffuseColor.rgb=mix(vec3(.60,.585,.55)*(.72+.56*g),diffuseColor.rgb,mt_);vec2 q=vAw.xz-uVi.xy,l=vec2(q.x*uVi.z-q.y*uVi.w,q.x*uVi.w+q.y*uVi.z);float a=atan(l.y,l.x+.9),rd=clamp(smoothstep(1.5,-1.6,l.x+1.1*sin(uTime*.37+l.y*.5))+.25*sin(a*3.+uTime*.5),0.,1.),s=.22+.95*pow(.5+.5*cos(a*5.+.5*y+.6*sin(uTime*.23)),2.);vec3 L=mix(vec3(1.,.34,.24)*.40,vec3(1.,.0,.022)*.80,rd);totalEmissiveRadiance+=(diffuseColor.rgb*mix(1.,.55,mt_)+.02)*L*s*exp(-max(y-3.,0.)*.13)*smoothstep(2.2,3.6,y)*(gl_FrontFacing?.75:1.15)*uNight*1.15*(1.+uBt*.4);}}else if(bu_){}`;\nconst foxLit=(f,hi)=>',1)
rep("   if(U.mz&&(kind=='solid'||kind=='hq')){","   if(U.fu&&(kind=='solid'||kind=='hq')){m.alphaToCoverage=true;f=f.replace(HOLE,HOLE+`"+FU+"`).replace('bool wz=',(kind=='hq'?`"+FUC(1)+"`:`"+FUC(0)+"`)+'bool wz=');if(U.fu>1)f=f.replace('if(cA<.06)discard;}','}'+VIC).replace(HOLE,HOLE+'\\nuniform vec4 uVi;');if(U.fu==1)f=f.replace('/*HZ*/',FPH);f=f.replace('bool cl_=abs(em-.15)<.03&&uCl.y>1.5;if(cl_)',(kind=='hq'?`"+FUM(1)+"`:`"+FUM(0)+"`).replace('float y=vAw.y;',U.fu>1?'float y=-9.;':'float y=vAw.y;').replace('/*IN*/',U.fu==1?FPI:'').replace('if(cu_||bu_){}',()=>U.fu>1?VIM:'if(cu_||bu_){}'))}\n   if(U.mz&&(kind=='solid'||kind=='hq')){")
rep("+(U.au?'au':'')","+(U.au?'au':'')+(U.fu?'fu'+U.fu:'')")
rep("...(P.au?{au:1,","...(P.fu?{fu:P.fu,uVi:{value:new THREE.Vector4(P.x,P.z,Math.cos(P.r||0),Math.sin(P.r||0))},uFp:await this.cutPic(P.fu)}:{}),...(P.au?{au:1,")
rep(" mat(kind,U){"," async cutPic(k){this.fpT||={};if(!this.fpT[k]){const i=new Image();i.src=k>1?'tex/hq/vicut.webp':'tex/hq/fpcut.webp';await again(()=>i.decode());const q=this.low?.5:1,c=document.createElement('canvas');c.width=c.height=i.width*q;c.getContext('2d').drawImage(i,0,0,c.width,c.width);const t=new THREE.CanvasTexture(c);t.flipY=false;t.anisotropy=this.low?4:8;t.colorSpace=THREE.NoColorSpace;this.fpT[k]={value:t};this.R.initTexture(t)}return this.fpT[k]}\n mat(kind,U){")


# light beams of La Victrola's stage lamps
if 'P.rays' not in art:exec(open(H+'/rays.patch.py').read())
