# python3 devils.py <site folder>: dust devils by day instead of the flat one. Run once
import sys,os,shutil
S=sys.argv[1].rstrip('/');H=os.path.dirname(os.path.abspath(__file__));F={f:open(f'{S}/{f}',encoding='utf8').read() for f in('app.js','fx.js','night.js')}
if 'devils.js' in F['app.js']:sys.exit('already in')
def rep(f,a,b):
    if F[f].count(a)!=1:sys.exit(f'does not fit: {f} ({F[f].count(a)}) '+a[:90])
    F[f]=F[f].replace(a,b)
rep('fx.js',"g.instanceCount=n+26;","g.instanceCount=n;")
rep('app.js',"import {Bank,bankG} from './bank.js';","import {Bank,bankG} from './bank.js';import {Devils} from './devils.js';")
rep('app.js',"let art,camps,kd,","let devils,art,camps,kd,")
rep('app.js',"dustP.m.uniforms.uGC,low);if(AIR[air][4])bank.set","dustP.m.uniforms.uGC,low);devils=window.__app.devils=new Devils(drift,n3t,bank.m.uniforms.tDi.value,low);if(AIR[air][4])bank.set")
rep('app.js',"const on=kd&&kd.render(cam,rd.depthTexture,key,neck,bank&&bank.on?bank.m:drift&&drift.st==3&&drift.mesh.visible?drift.layer.m:null);","let on=kd&&kd.render(cam,rd.depthTexture,key,neck,bank&&bank.on?bank.m:drift&&drift.st==3&&drift.mesh.visible?drift.layer.m:null);if(devils)on=devils.render(kd,cam,rd.depthTexture,on);")
# not in a storm, not in the mud, not in the garage row
rep('app.js',"bank.update(dt,cam);","bank.update(dt,cam);devils.update(dt,cam,state.mode!='row'&&!bank.on&&state.dust<.05&&mud.wet<.05&&mud.to<.5?1:0,tour.on?70:0,kd);")
# people and bikes keep well clear of it: from about 24 m they turn away, closer they hurry, and nobody is ever inside
rep('night.js',"  a.scare=Math.max(0,(a.scare||0)-dt);\n","  a.scare=Math.max(0,(a.scare||0)-dt);\n  for(const c of shared.devils||[]){if(c.k<.03)continue;const ox=a.x-c.x,oz=a.z-c.z,d=Math.hypot(ox,oz)||1,M=24+c.r*3,m=9+c.r*2;if(d>M)continue;const k=clamp((M-d)/(M-m),0,1),t=Math.hypot(a.tx-c.x,a.tz-c.z);px+=ox/d*(.5+3*k);pz+=oz/d*(.5+3*k);if(k>.25)hurry=Math.max(hurry,.5+.8*k);if(t<M&&!a.fol&&!a.lead&&!(a.dvt>this.age)){a.dvt=this.age+4;this.goal(a,e)}if(d<m){const s=Math.min(m-d,dt*3.4*c.k);a.x+=ox/d*s;a.z+=oz/d*s}}\n")
for f in F:open(f'{S}/{f}','w',encoding='utf8').write(F[f])
shutil.copy(H+'/devils.js',S+'/devils.js');print('added the dust devils')
