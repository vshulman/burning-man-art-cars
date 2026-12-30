# python3 hook.py, once, inside a site folder. Quieter tire tracks that the wind wears away. Stops before writing if anything doesn't fit.
import sys
F={n:open(n,encoding='utf8').read() for n in('tracks.js','world.js','app.js')}
if 'uTk' in F['world.js']:sys.exit('already installed')
def rep(f,a,b):
    n=F[f].count(a)
    if n!=1:sys.exit(f'{f}: expected one match, found {n}: {a[:70]}')
    F[f]=F[f].replace(a,b)
# tracks.js: narrower marks, and a pass that lets old ones sink back into the ground
rep('tracks.js','this.mip=0;','this.mip=0;this.wk=1;this.ft=0;this.fi=0;')
rep('tracks.js','const hw=w*1.75,',"const hw=w*1.75*(id=='pod'?1:this.wk),")
rep('tracks.js',' // the far-away copies',''' // wind wears the tracks away: tau is the seconds in which they lose two thirds. One of 16 strips a time, so it costs next to nothing
 fade(dt,tau){if(!(tau>0))return;if(!this.fs){this.fm=new THREE.Mesh(new THREE.PlaneGeometry(2,2/16),new THREE.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,toneMapped:false,vertexShader:'void main(){gl_Position=vec4((modelMatrix*vec4(position,1.)).xy,0.,1.);}',fragmentShader:'void main(){gl_FragColor=vec4(.50196,0.,0.,.12);}'}));this.fm.frustumCulled=false;this.fs=new THREE.Scene();this.fs.add(this.fm)}
  this.ft+=dt/(tau*.128/16);if(this.ft<1)return;this.ft=Math.min(this.ft-1,1);this.fm.position.y=-1+(this.fi+.5)/8;this.fi=(this.fi+1)%16;this.draw(this.fs,2000)}
 draw(s,ms){const n=performance.now(),tx=this.rt.texture,R=this.R,o=R.getRenderTarget(),ac=R.autoClear,sa=R.shadowMap.autoUpdate;tx.generateMipmaps=n-this.mip>ms;if(tx.generateMipmaps)this.mip=n;R.autoClear=false;R.shadowMap.autoUpdate=false;R.setRenderTarget(this.rt);R.render(s,this.c);R.setRenderTarget(o);R.autoClear=ac;R.shadowMap.autoUpdate=sa}
 // the far-away copies''')
# world.js: how strongly the ground shows them. x darkness, y relief, z how broken up, w how much the crust under them is smoothed
rep('world.js','uTrk:{value:null},','uTrk:{value:null},uTk:{value:new THREE.Vector4(.42,1.5,0,.6)},')
rep('world.js','uniform vec3 uTrkC;','uniform vec3 uTrkC;uniform vec4 uTk;')
rep('world.js','gTrk=(h-.502)*2.*m;}','''gTrk=(h-.502)*2.*m;}
 // dry ground only takes a mark where loose dust lies on the crust; after rain it takes the whole rut
 vec4 tk=mix(uTk,vec4(.42,1.5,0.,.6),uWet);{float s=texture2D(uNz,p*.055+.13).r*.55+texture2D(uNz,p*.27+.6).r*.45;float pk=mix(1.,smoothstep(.36,.58,s),tk.z);gTrk*=pk;gRut*=pk;}''')
rep('world.js','(gTrk<0.?.42*gTrk:.16*gTrk)','(gTrk<0.?tk.x*gTrk:.38*tk.x*gTrk)')
rep('world.js','(1.-.6*clamp(-gTrk,0.,1.))','(1.-tk.w*clamp(-gTrk,0.,1.))')
rep('world.js','-gRut*vec2(1.,-1.)*1.5','-gRut*vec2(1.,-1.)*tk.y')
# app.js: [look, width, seconds to lose two thirds: calm, light wind, dust storm]
rep('app.js','contacts();tracks.flush();','contacts();wearTracks(dt);tracks.flush();')
rep('app.js','function marks(f,s,dt){','''const TKS=[[[.42,1.5,0,.6],1,0,0,0],[[.50,.80,.35,.4],.62,150,80,10],[[.85,1.1,1,.5],.62,45,22,5],[[.42,.6,1,.3],.55,20,10,3]];let tkI=DEFAULT_;const tkSet=i=>{tkI=i;gr.u.uTk.value.set(...TKS[i][0])};
// dry tracks fade with the wind, muddy ruts stay
function wearTracks(dt){const k=TKS[tkI];tracks.wk=lerp(k[1],1,mud.wet);if(!k[2]||mud.wet>.05)return;tracks.fade(dt,1/lerp(lerp(1/k[2],1/k[3],clamp(state.wind,0,1)),1/k[4],clamp(state.dust,0,1)))}
function marks(f,s,dt){'''.replace('DEFAULT_','2'))
rep('app.js','gr.u.uTrkC.value.z=1/tracks.n;','gr.u.uTrkC.value.z=1/tracks.n;tkSet(tkI);tracks.wk=TKS[tkI][1];')
for n,t in F.items():open(n,'w',encoding='utf8').write(t)
print('installed')
