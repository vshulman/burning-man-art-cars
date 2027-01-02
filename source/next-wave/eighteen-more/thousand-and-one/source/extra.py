# the heart and eyes of the steel robot (blue and violet, green now and then) and the window of the wooden one (amber heart, then green), after night photos
ROB='''if(em>.3785&&em<.3825){/* bare aluminum at night: dark, mirroring the blue lamp at its feet and the rose sky lamp, never an even glow */
vec3 mn=inverseTransformDirection(normal,viewMatrix),mv=normalize(vAw-cameraPosition),mr=reflect(mv,mn),la=normalize(uAL[0].xyz-vAw),lb=normalize(uAL[1].xyz-vAw);
float ma=max(dot(mr,la)*.5+.5,0.),mb=max(dot(mr,lb)*.5+.5,0.),br=MB,ho=smoothstep(.10,.0,abs(mr.y-.06)),fz=pow(1.-max(-dot(mv,mn),0.),3.);
ma*=ma;ma*=ma;mb*=mb;mb*=mb;vec3 me=vec3(.030,.050,.52)*(ma*.55+ma*ma*ma*1.5)+vec3(.34,.105,.13)*(mb*.40+mb*mb*mb*1.3)+vec3(.05,.045,.09)*(ho*.5+fz);
totalEmissiveRadiance+=me*br*(vColor.rgb*vColor.rgb*MC)*uNight;diffuseColor.rgb*=mix(1.,.22,uNight);}else if(em>.3705&&em<.3785){vec3 q=vColor.rgb*vColor.rgb*2.;float T=uTime;
if(em<.3745){float g=smoothstep(.86,.95,sin(T*.13+2.)),h=mix(.64+.09*sin(T*.37)+.03*sin(vAw.y*3.+T),.37,g);vec3 c=mix(vec3(1.),clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.),.93)*q.g*q.g;totalEmissiveRadiance+=c*(uNight*6.8+.04);diffuseColor.rgb=vec3(.9,.95,1.)*q.g*.15;}
else{float g=smoothstep(-.15,.15,sin(T*.21)),l=dot(q,vec3(.5,.4,.1));totalEmissiveRadiance+=mix(q*q*.9+q*.55,vec3(.03,1.,.16)*(l*1.9+.03),g)*(uNight*2.2+.05);diffuseColor.rgb=q*mix(1.,.3,uNight);}}else '''
K_='if(em>.350&&em<.356){'
if 'em>.3705&&em<.3785' not in art:
    if art.count(K_)!=2:sys.exit('does not fit: robots')
    a,b,c=art.split(K_) # far, then near
    art=a+ROB.replace('MB','.93').replace('MC','1.')+K_+b+ROB.replace('MB','.35+1.3*tb.b').replace('MC','2.')+K_+c
