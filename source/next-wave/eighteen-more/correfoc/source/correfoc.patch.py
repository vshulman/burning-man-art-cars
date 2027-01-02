# Correfoc (cf:1): six warm floodlights (two at the foot of the ladder, four on blocks around), and fluorescent paint that gives back more light than ordinary paint. Own shader, key 'cf'
CFG_=r"""uniform vec4 uCf;
const vec3 CFL[6]=vec3[6](vec3(.47,2.93,.50),vec3(-.47,2.93,.50),vec3(-6.72,-1.45,.53),vec3(6.30,-1.80,.53),vec3(5.85,2.55,.53),vec3(-5.9,2.4,.53));
vec3 cfLit(vec3 w,vec3 wn){float sz=length(uCf.zw);vec2 c=uCf.zw/sz,d=w.xz-uCf.xy;vec3 q=vec3(d.x*uCf.z-d.y*uCf.w,-(d.x*uCf.w+d.y*uCf.z),w.y*sz),n=vec3(wn.x*c.x-wn.z*c.y,-(wn.x*c.y+wn.z*c.x),wn.y),s=vec3(0.);
 for(int i=0;i<6;i++){vec3 l=CFL[i]-q;float r2=dot(l,l),r=sqrt(r2);l/=r;vec3 ax=normalize(vec3(0.,0.,4.3)-CFL[i]);float co=dot(-l,ax),k=smoothstep(.72,.95,co)+.05,a=max(dot(n,l),0.);s+=vec3(1.,.60,.215)*(i<2?9.:58.)*k*a/(r2+.5);}
 return s;}
"""
CFB_="""{vec3 wn_=inverseTransformDirection(normal,viewMatrix),dc_=material.diffuseColor;float fl_=step(dc_.g,dc_.r*.55)*step(.25,dc_.r);reflectedLight.indirectDiffuse*=1.+.55*fl_;reflectedLight.directDiffuse*=1.+.12*fl_;
if(em>.4)totalEmissiveRadiance=vec3(1.,.66,.28)*2.6*pow(clamp(uNight,0.,1.),.45);else if(uNight>.003){vec3 l_=cfLit(vAw,wn_)*pow(clamp(uNight,0.,1.),.45)*(.35+.65*clamp(1.,0.,1.));reflectedLight.directDiffuse+=l_*dc_*.5;totalEmissiveRadiance+=fl_*(dc_+vec3(0.,.010,.26*step(dc_.g,.10)))*dot(l_,vec3(.25,.5,.25))*.75;}}"""
rep("const LAMP=`","const CFG_=`"+CFG_+"`,CFB_=`"+CFB_+"`;\nconst LAMP=`")
rep("U.mo?MOL:","U.cf?CFB_:U.mo?MOL:")
rep("dusty(s)","dusty(s);if(U.cf){s.uniforms.uCf=U.cf;s.fragmentShader=s.fragmentShader.replace('void main()','\\n'+CFG_+'void main()')}")
rep("ex.key='art'+kind","ex.key='art'+kind+(U.cf?'cf':'')")
rep("const U=lampU();P.U=U;","const U=lampU();P.U=U;if(P.cf)U.cf={value:new THREE.Vector4(P.x,P.z,Math.cos(P.r)/sz,Math.sin(P.r)/sz)};")
