# NO DANCING: lamps on the ground throw the shadows of dancers on to the letters (dn:1). Only the light of the piece's own lamps is held back, so nothing changes by day. Needs the key 'dn'
DSH=r"""float dseg(vec2 p,vec2 a,vec2 b,float r){vec2 q=p-a,d=b-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.))-r;}
float dsh(vec3 w){vec2 ax=normalize(uAE[0].xz);float x=dot(w.xz-uAL[0].xz,ax),s=1.;if(w.y<1.5||uNight<.01)return 1.;
 for(int k=0;k<5;k++){float f=float(k),t=uTime*(1.55+.11*f)*3.1416+f*2.1,sz=.88+.22*fract(f*.618+.2),b=sin(t),h=sin(t*.5+f);vec2 o=vec2(3.6+f*6.7+1.6*sin(uTime*.13+f*2.4)+.9*fract(f*.37),4.25*sz+.10*abs(b)),p=vec2(x,w.y)-o;if(abs(p.x)>2.||p.y>1.9)continue;p/=sz;
  vec2 hp=vec2(-.16*b,-1.75),sh=vec2(.10*b,-.38);float d=length((p-vec2(.15*b,.16))*vec2(1.12,.92))-.27;d=min(d,dseg(p,sh,hp,.27-.03*p.y));d=min(d,dseg(p,sh+vec2(-.36,.02),sh+vec2(.36,.02),.13));
  float up=.5+.5*sin(t*.25+f*1.7);for(int j=0;j<2;j++){float g=j==0?-1.:1.,a=mix(-.9,1.1,up)+.45*sin(t*.5+g*1.3),c=a+.9+.5*sin(t+g);vec2 e0=sh+vec2(g*.38,.02),e1=e0+vec2(g*cos(a),sin(a))*.58,e2=e1+vec2(g*cos(c)*.6,sin(c))*.56;d=min(d,min(dseg(p,e0,e1,.095),dseg(p,e1,e2,.075)));d=min(d,dseg(p,hp+vec2(g*.14,0.),hp+vec2(g*(.36+.1*h),-2.),.17));}
  s*=1.-.80*smoothstep(.07,-.07,d);}return s;}
"""
rep("const LAMP=`","const DSH=`"+DSH+"`;\nconst LAMP=`")
rep(":LAMP)+",":U.dn?LAMP.replace('uNight*w*w','uNight*w*w*ds_').replace('{vec3 wn=','{float ds_=dsh(vAw);vec3 wn='):LAMP)+")
rep("dusty(s)","dusty(s);if(U.dn)s.fragmentShader=s.fragmentShader.replace('void main()',DSH+'void main()')")
rep("ex.key='art'+kind","ex.key='art'+kind+(U.dn?'dn':'')")
rep("const U=lampU();P.U=U;","const U=lampU();P.U=U;if(P.dn)U.dn=1;")
