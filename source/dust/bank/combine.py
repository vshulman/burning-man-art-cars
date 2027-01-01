# python3 combine.py <site folder>: one dust weather, "Dust storm", in place of "Dust storm" and "Rolling dust". Run once, after install.py, night-and-jumps.py and weave.py
# Banks with plumes roll past, the first and then every third one thickens to the old storm for about half a minute, then it clears. Old links with either name keep working; the storm names start with a thick one.
import sys,re
d=sys.argv[1]
def ed(f,*rs):
    p=d+'/'+f;s=open(p).read()
    for a,b in rs:
        assert s.count(a)==1,(f,s.count(a),a[:80]);s=s.replace(a,b)
    open(p,'w').write(s)
ed('bank.js',
 (" set(i,cam,at){this.to=i;if(i){this.i=i;"," // mix: now and then a bank thickens to a storm. big: it does so at once, otherwise the first plumes pass before the first one closes in\n set(i,cam,at,mix,big){if(i&&(!this.to||big)){this.n=0;this.late=!big;this.at0=big?-20:null}this.mix=!!(i&&mix);if(big)at=-20;this.to=i;if(i){this.i=i;"),
 (" _start(cam,at=-110){",""" // the first bank after the button is longer, because it turns into a storm later
 get len(){return BANKS[this.i].len+(this.mix&&this.late?90:0)}
 // 0 to 1 where the viewer stands. gust: how much of a storm it is, rises behind the front of a thick bank, gone again before its end. warm: the color of its plumes, a little ahead of it
 _in(a,b,c,d){if(!this.mix||!this.on||this.n%3)return 0;const s=this.f-this.o,e=(a,b)=>{const t=Math.min(1,Math.max(0,(s-a)/(b-a)));return t*t*(3-2*t)},l=this.late?85:0,m=this.late?40:0;return e(a+l,b+l)*(1-e(c+m,d+m))*Math.min(1,this.k*1.5)}
 get gust(){return this._in(20,85,165,220)}
 get warm(){return this._in(-30,60,190,270)*(1-.7*shared.uNight.value)}
 _start(cam,at=this.at0??-110){"""),
 ("(this.rest+=dt)>14)this._start(cam,-330)","(this.rest+=dt)>14){this.n++;this.late=false;this.at0=null;this._start(cam,-330)}"),
 ("const past=this.f-B.len-95","const past=this.f-this.len-95"),("u.uA.value.set(this.f,B.len,B.k,B.h);u.uB.value.set(B.p,B.ph,","const w=u.uW.value=this.warm;u.uA.value.set(this.f,this.len,B.k*(1+.7*w),B.h*(1+.8*w));u.uB.value.set(B.p*(1+.5*w),B.ph*(1+.35*w),"),
 ("ss(B.len*.35,B.len,s)","ss(this.len*.35,this.len,s)"),
 ("uC:{value:new THREE.Vector3(0,0,0)}","uW:{value:0},uC:{value:new THREE.Vector3(0,0,0)}"),("uniform float uStorm,uNight;","uniform float uStorm,uNight,uW;"),
 ("    c=mix(c,fogCol(fv)*mix(vec3(1.),al,.8)","    c*=mix(vec3(1.),vec3(.60,.48,.355),uW);c=mix(c,fogCol(fv)*mix(vec3(1.),vec3(1.07,1.,.89),uW)*mix(vec3(1.),al,.8)"),
 # the bank itself closes up: fewer gaps, denser, taller
 ("return vec2(e*(.20+1.25*","return vec2(e*(.20+.45*uW+1.25*"),("e*smoothstep(.41,.60,n*.45+f*.55));}","e*max(smoothstep(.41,.60,n*.45+f*.55),.55*uW));}"))
ed('app.js',
 ("['Dust storm',1,1],","['Dust storm',1,0,0,2,1],"),(",['Rolling dust',1,0,0,2]]","]"),
 ("function setAir(i){","function setAir(i,big){if(i==4)i=2;"),("const[n,w,d,r,k]=AIR[air];if(bank)bank.set(k||0,cam);","const[n,w,d,r,k,mix]=AIR[air];if(bank)bank.set(k||0,cam,void 0,mix,big);"),
 ("bank.set(AIR[air][4],cam)","bank.set(AIR[air][4],cam,void 0,AIR[air][5],link.storm)"),
 ("setAir(link.air);state.wind","setAir(link.air,link.storm);state.wind"),
 ("bank.update(dt,cam);","bank.update(dt,cam);if(bank.mix)state.dustTo=bank.gust;"))
ed('link.js',
 ("['dust','dust storm','storm','whiteout'],","['bank','dust','dust storm','storm','whiteout','rolling dust','dust bank','dust wall','plumes'],"),
 (",['bank','rolling dust','dust bank','dust wall','plumes']]","]"),
 ("air:air<0?null:air,","air:air<0?null:air,storm:air==2&&/^(dust|dust ?storm|storm|whiteout)$/.test(flat(get('weather','air'))),"))
p=d+'/index.html';s=open(p).read()
m=re.search(r'<button data-a="4"[^>]*>(<svg.*?</svg>)</button>',s);o=re.search(r'(<button data-a="2"[^>]*>)<svg.*?</svg></button>',s);assert m and o
s=s.replace(m.group(0),'').replace(o.group(0),o.group(1)+m.group(1)+'</button>');open(p,'w').write(s)
# While it thickens or clears, the light around (sky light, reflections in the car) is made new every 20th and 90th frame, not every frame: that was the costly part
ed('app.js',
 ("function applyTime(){","let soft=0;function applyTime(s8){s8=s8===true;const baked=!s8||++soft%20==1,seen=!s8||soft%90==11;if(!s8)soft=0;"),
 ("const env=sky.bake(gcol);scene.environment=env;","scene.environment=sky.bake(gcol,!baked);"),
 ("setCarLights();reflectDue=0;","setCarLights();if(seen)reflectDue=0;"),
 ("clamp(state.dustTo-state.dust,-dt*.35,dt*.35);dirty=1}","clamp(state.dustTo-state.dust,-dt*.35,dt*.35);dirty=dirty||(bank&&bank.mix?2:1)}else if(soft)dirty=1;"),
 ("if(dirty){applyTime();dirty=0;","if(dirty){applyTime(dirty==2);dirty=0;"))
ed('sky.js',(" bake(ground){"," bake(ground,keep){"),("const old=this.env;this.env=this.pm.fromScene(","if(keep&&this.env)return this.env.texture;const old=this.env;this.env=this.pm.fromScene("))
