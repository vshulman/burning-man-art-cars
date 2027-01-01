# rims/install.py <site> : thin gold edges on clouds near a low sun, and wisps that glow through. Run once, AFTER ../install.py <site> 1 (with or without ../drift). Changes sky.js and one line of app.js
import sys
S=sys.argv[1].rstrip('/')+'/';s=open(S+'sky.js',encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r("     float a=(1.-exp(-th*th*60.-th*3.))*uCloud*","""     // gold: a hair-thin line where a cloud ends towards the sun, and wisps lit from behind. Gold close to the sun, orange further off, and only in some places
     float gA=low*uCloud*smoothstep(.70,.96,mp)*smoothstep(.0,.03,d.y)*smoothstep(-.06,.0,uSunDir.y),gM=0.;vec3 gold=vec3(0.);
     if(gA*th>.0002){float some=max(smoothstep(-.35,.15,sin(uv.x*43.9823+el*.37)*sin(uv.x*69.115-el*.29+1.)),smoothstep(.985,.998,mp)),t3=textureLod(tCloud,uv-st*.9,0.).r-t2;
      float line=smoothstep(.02,.045,th)*exp(-max(0.,th-.055)*30.)*smoothstep(.02,.14,abs(t3))*mix(.55,1.,step(0.,t3)),wisp=smoothstep(.02,.10,th)*exp(-max(0.,th-.1)*6.);
      gold=dot(c,vec3(.3,.55,.15))*mix(vec3(6.0,1.75,.12),vec3(9.0,3.9,.25),smoothstep(.90,.995,mp));gM=gA*clamp(line*some*.95+wisp*(.05+.16*some),0.,1.);}
     float a=(1.-exp(-th*th*60.-th*3.))*uCloud*""")
r("vec3 cl=body+uCSun*","vec3 cl=body*mix(vec3(1.),vec3(.30,.27,.33),low*smoothstep(.70,.96,mp)*smoothstep(.06,.40,th))+mix(vec3(1.),vec3(.34,.17,.05),low)*uCSun*");s=s.replace("     body*=1.-.30*gA*smoothstep(.15,.6,th);\n","")
r("c=mix(c,cl,a)+uCSun*rim*fw*.24*uCloud*","c=mix(c,cl,a)+mix(vec3(1.),vec3(1.,.66,.30),low)*uCSun*rim*fw*.24*(1.-.72*low)*uCloud*")
r("thru=exp(-th*15.*uCloud*uCloud)","c=mix(c,gold,gM);thru=exp(-th*15.*uCloud*uCloud)")
# a cloud in front of the sun also takes away part of the glow around it
r("c+=uSunCol*mix(.30,1.,thru)*(","c+=uSunCol*mix(.30-.20*smoothstep(.34,.0,uSunDir.y),1.,thru)*(")
a=open(S+'app.js',encoding='utf8').read();k="u.uSunC.value.multiplyScalar(1-.62*k);";assert a.count(k)==1
a=a.replace(k,"u.uSunC.value.multiplyScalar((1-.62*k)*(1-1.9*(1-(key.userData.sh??1))*k));");open(S+'app.js','w',encoding='utf8').write(a)
open(S+'sky.js','w',encoding='utf8').write(s);print('gold rims in')
