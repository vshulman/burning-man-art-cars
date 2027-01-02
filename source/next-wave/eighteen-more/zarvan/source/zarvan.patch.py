# Zarvan (zv:1): the crown glows amber from inside and warms the brow, the eyes glow, a cool flood from the front left and an amber one from the front right. Own shader, key 'zv'
ZVG_=r"""uniform vec4 uZv;
vec3 zvLit(vec3 w,vec3 wn,out vec3 sp){sp=vec3(0.);float sz=length(uZv.zw);vec3 v_=cameraPosition-w,ve;vec2 c=uZv.zw/sz,d=w.xz-uZv.xy;vec3 q=vec3(d.x*uZv.z-d.y*uZv.w,-(d.x*uZv.w+d.y*uZv.z),w.y*sz),n=vec3(wn.x*c.x-wn.z*c.y,-(wn.x*c.y+wn.z*c.x),wn.y),s=vec3(0.);ve=normalize(vec3(v_.x*c.x-v_.z*c.y,-(v_.x*c.y+v_.z*c.x),v_.y));
 for(int i=0;i<4;i++){vec3 p=i==0?vec3(-5.2,-5.6,.4):i==1?vec3(5.4,-4.9,.4):i==2?vec3(-5.5,6.,.4):vec3(5.5,5.6,.4);vec3 l=p-q;float r2=dot(l,l);l/=sqrt(r2);float a=max(dot(n,l),0.),hf=pow(max(dot(n,normalize(l+ve)),0.),14.);vec3 lc=(i==1?vec3(1.,.50,.12):i==3?vec3(.85,.6,.3):vec3(.62,.82,1.))*(i==0?62.:i==1?60.:40.)/(r2+14.);s+=lc*a;sp+=lc*hf*step(.001,a);}
 float cr=smoothstep(3.6,4.75,q.z)*step(q.z,4.85+.158*-(q.y+1.08));vec3 o=vec3(0.,.1,6.2)-q;float rr_=length(o);s+=vec3(1.,.26,.045)*(.10+.9*cr)*1.5*max(.25+.75*dot(n,normalize(vec3(n.xy*1.2,1.))),0.)*smoothstep(2.2,4.7,q.z);
 return s;}
"""
ZVB_="""{vec3 wn_=inverseTransformDirection(normal,viewMatrix),dc_=mix(material.diffuseColor,diffuseColor.rgb,.8);float nI_=pow(clamp(uNight,0.,1.),.45);
if(em>.4){float s_=dc_.r+dc_.g+dc_.b,g_=dc_.g/max(s_,1e-4),fl_=.86+.14*sin(uTime*1.7+vAw.x*2.1+vAw.y*1.3)*sin(uTime*.9+vAw.z*1.7);totalEmissiveRadiance=vec3(1.,max(.02,1.45*g_-.10),.012+.05*g_)*(s_<.06?.35:1.45)*nI_*fl_*(.75+.5*clamp(s_,0.,1.));}
else if(uNight>.003){vec3 sp_;vec3 l_=zvLit(vAw,wn_,sp_);reflectedLight.directDiffuse+=l_*nI_*dc_*.75;reflectedLight.directSpecular+=sp_*nI_*(.09+.8*dc_+.10*step(dc_.r,dc_.b*.5));}}"""
rep("const LAMP=`","const ZVG_=`"+ZVG_+"`,ZVB_=`"+ZVB_+"`;\nconst LAMP=`")
rep("U.mo?MOL:","U.zv?ZVB_:U.mo?MOL:")
rep("dusty(s)","dusty(s);if(U.zv){s.uniforms.uZv=U.zv;s.fragmentShader=s.fragmentShader.replace('void main()','\\n'+ZVG_+'void main()')}")
rep("ex.key='art'+kind","ex.key='art'+kind+(U.zv?'zv':'')")
rep("const U=lampU();P.U=U;","const U=lampU();P.U=U;if(P.zv)U.zv={value:new THREE.Vector4(P.x,P.z,Math.cos(P.r)/sz,Math.sin(P.r)/sz)};")
