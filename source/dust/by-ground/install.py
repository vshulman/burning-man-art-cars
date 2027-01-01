# python3 install.py <copy of the site>: dust follows the ground under the wheels. Needs the ground "Trails and trodden ground". Run once.
# Checks every spot first, changes nothing if one is missing. The ground's own numbers are read out of world.js, so a later version of the same ground fits too: install after it.
import sys,os,re
d=sys.argv[1]+'/';F={n:open(d+n,encoding='utf8').read() for n in('app.js','kickup.js','rides.js','world.js')}
if 'loose.js' in F['app.js']:sys.exit('already installed')
def put(n,a,b):
    assert F[n].count(a)==1,(n,F[n].count(a),a[:90]);F[n]=F[n].replace(a,b)
def after(n,a,b):put(n,a,a+b)
# --- the ground's numbers
w=F['world.js'];num=r'([\d.]+)'
fn=re.search(r'float gH\(vec2 p\)\{.*?float gV\(vec2 p\)\{.*?\}(?=vec2 gSl)',w).group(0)
m=re.search(r'wd_='+num+r'\+.*?mA(-[\d.]+)?\+e1\*'+num+r'\+e2\*'+num+r'\+\(1\.-min\(kr,1\.1\)\)\*'+num+r'\*sf\),ww='+num+r'\+.*?mB\+e1\*'+num+r'\+e2\*'+num,w);assert m,'the ground is not the one this was made for'
wd,sh,d1,d2,fy,ww,w1,w2=(float(x or 0) for x in m.groups());KR=.0014 # mean of 1-min(kr,1.1) over the crust picture (kr.py)
t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'loose.js'),encoding='utf8').read()
# the dust's edges are a little softer than the drawn ones, so a plume swells and dies down over some metres
for k,v in dict(FN=fn,WD='%.3f'%(wd+.06),DS='%.3f'%(d1+d2),KR='(%.3f)'%(KR*fy+sh),WW='%.3f'%(ww+.08),WS='%.3f'%(w1+w2)).items():t=t.replace('/*'+k+'*/',v)
assert '/*' not in t
# --- the dust simulation: what a wheel lifts is weighed with the ground at every point of its patch
after('kickup.js',"import {shared,FOG} from './sky.js';","\nimport {looseU,looseGLSL} from './loose.js';")
put('kickup.js','uniforms:{uG,uE,t0:{value:null},t1:{value:null},t2:{value:null},uV:','uniforms:{...looseU,uG,uE,t0:{value:null},t1:{value:null},t2:{value:null},uV:')
put('kickup.js','\n   vec4 at(vec2 p){vec2 u=(p-uO)/G+.5;',"\n`+looseGLSL+`\n   vec4 at(vec2 p){vec2 u=(p-uO)/G+.5;")
put('kickup.js','for(int i=0;i<nS;i++){vec2 a=sA[i].xy','float ld=-1.;for(int i=0;i<nS;i++){vec2 a=sA[i].xy')
put('kickup.js','g=exp(-D*D/(R*R));\n','g=exp(-D*D/(R*R)),lk=1.;if(g>.002&&(sC[i].w<.5||sC[i].w>1.5)){if(ld<0.)ld=dustAt(P);lk=sC[i].w>1.5?max(ld,uLk.z):ld;}// a bass hit keeps its own strength\n')
put('kickup.js','float k=.5+texture(uNz,P*.4+sB[i].w).r;','float k=(.5+texture(uNz,P*.4+sB[i].w).r)*lk;')
# thin dust also stays lower
put('kickup.js','k=(.12+1.7*k*k)*(1.-smoothstep(.15,1.,s.x));s.x+=sB[i].y*g*k;s.y+=sB[i].y*g*k*sB[i].z;','k=(.12+1.7*k*k)*(1.-smoothstep(.15,1.,s.x))*lk;s.x+=sB[i].y*g*k;s.y+=sB[i].y*g*k*sB[i].z*(.45+.55*min(1.,lk));')
# --- the grains: fewer fly where there is less. They start at .03 from a wheel, at .02 from a scrape, at 0 from the bass
put('kickup.js','uniforms:{uNow:{value:0},uPx:{value:1}','uniforms:{...looseU,uNow:{value:0},uPx:{value:1}')
put('kickup.js','vertexShader:`attribute vec4 vt;','vertexShader:looseGLSL+`attribute vec4 vt;')
put('kickup.js','float h=fract(sin(dot(position.xz,vec2(12.98,78.23)))*43758.5);','float h=fract(sin(dot(position.xz,vec2(12.98,78.23)))*43758.5);if(on>.5&&position.y>.01){float l=dustAt(position.xz);if(position.y<.025)l=max(l,uLk.z);on*=step(fract(h*57.31),l);}')
# --- the bikes' wisps
after('rides.js',"import {shared,FOG} from './sky.js';","\nimport {looseU,looseGLSL} from './loose.js';")
put('rides.js','uniforms:{uNow:{value:0},uAir:','uniforms:{...looseU,uNow:{value:0},uAir:')
put('rides.js','vertexShader:`attribute vec4 iA,iB;','vertexShader:looseGLSL+`attribute vec4 iA,iB;')
put('rides.js','float e=(1.-exp(-2.6*t))/2.6,R=iB.z*(.42+1.25*sqrt(a));','float e=(1.-exp(-2.6*t))/2.6,ld=dustAt(iA.xy)*mix(1.,uLk.w,looseAt(iA.xy)),R=iB.z*(.42+1.25*sqrt(a))*(.7+.3*min(ld,2.));')
put('rides.js','vK=vec2(iA.w*smoothstep','vK=vec2(ld*iA.w*smoothstep')
# --- the page
after('app.js',"import {KickUp,DUSTS,LAY,layU} from './kickup.js';","\nimport {LOOSE,looseU,looseAir} from './loose.js';")
after('app.js',"gr=ground(gt[0].texture,gt[1].texture,nzT);","looseU.uLb.value=gt[0].texture;looseU.uLa.value=gt[1].texture;window.__app.loose=LOOSE;")
put('app.js','wheelDust(dt);othersDust(dt);','looseAir(state.wind,state.dust);wheelDust(dt);othersDust(dt);')
for n in F:
    if n!='world.js':open(d+n,'w',encoding='utf8').write(F[n])
open(d+'loose.js','w',encoding='utf8').write(t);print('dust by ground: installed')
