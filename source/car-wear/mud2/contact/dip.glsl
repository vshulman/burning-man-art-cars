  // where a tire stands: dark water around the print, a lip of clay squeezed up beside it
  if(dist<45.)for(int i=0;i<4;i++){vec2 q=p-uCar[i].xy;vec2 w=abs(vec2(dot(q,vec2(uCar[i].z,-uCar[i].w))-uWh[i].w,dot(q,vec2(uCar[i].w,uCar[i].z))))-uWh[i].xy;if(max(abs(w.x),abs(w.y))>.95)continue;
   w=abs(w)-vec2(.15,uWh[i].z-.03);float a=gV(mat2(.8,.6,-.6,.8)*p*9.),b=gV(mat2(.5,.866,-.866,.5)*p*21.+a*2.5)*.65+gV(mat2(.94,-.34,.34,.94)*p*47.+a*3.)*.35,d=length(max(w,0.))+min(max(w.x,w.y),0.)+(a-.5)*.10+(b-.5)*.035;
   float in_=1.-smoothstep(-.01,.05,d),lip=smoothstep(-.01,.06,d)*(1.-smoothstep(.06,.24,d))*smoothstep(.15,.55,a*.6+b*.5),ht=lip*(.020+.012*b)*uWet;
   vec2 px=dFdx(p),py=dFdy(p);float hx=dFdx(ht),hy=dFdy(ht),dt_=px.x*py.y-px.y*py.x;if(abs(dt_)>1e-9)gRdg+=clamp(vec2(hx*py.y-hy*px.y,hy*px.x-hx*py.x)/dt_,-.30,.30);
   gDip=max(gDip,max(.85*exp(-max(d,0.)*7.)*(1.-lip),lip*.6)*uWet);gPud*=1.-max(lip,in_);gFilm=mix(gFilm,1.,in_*uWet);
   diffuseColor.rgb*=1.-uWet*(.55*in_+.34*exp(-max(d,0.)*6.)*(1.-lip));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.225,.180,.118)*(.75+.6*b),lip*.75*uWet);}
