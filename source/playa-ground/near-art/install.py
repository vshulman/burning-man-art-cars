# python3 near.py <site>, once, after bicycles/install.py if the bicycles are in. Worn ground, tracks and potholes as before right by the art, fewer the further out.
# Changes world.js and bounce.js, and velo.js when it is there. Checks every spot first, writes nothing if one is missing. Needs no other package, patch-size before or after.
import sys,os
d=sys.argv[1]+'/';F={n:open(d+n,encoding='utf8').read() for n in('world.js','bounce.js','velo.js') if os.path.exists(d+n)}
if 'artNear' in F['world.js']:sys.exit('already installed')
def put(n,a,b):
    assert F[n].count(a)==1,(n,F[n].count(a),a[:90]);F[n]=F[n].replace(a,b)
# every piece counts: the list stopped at 64, the last ones got no worn ground
put('world.js',"L:{value:Array.from({length:64},(_,i)=>crowd()[i]||new THREE.Vector4())},nL:{value:Math.min(64,PIECES.length+2)}","L:{value:crowd()},nL:{value:PIECES.length+2}")
put('world.js','uniform vec4 L[64];','uniform vec4 L[${PIECES.length+2}];')
put('world.js','// ways people and cars take:','''// how close to the art a spot is: 1 around a piece, 0 in the open. Popular pieces reach further. For whatever should thin out with distance (potholes)
let nearL;export function artNear(x,z){nearL=nearL||crowd();let n=0;for(const p of nearL){const q=Math.max(0,Math.hypot(x-p.x,z-p.y)-p.z),b=70+70*p.w;if(q<b){const t=Math.max(0,(q-12)/(b-12));n=Math.max(n,1-t*t*(3-2*t))}}return n}
// ways people and cars take:''')
put('world.js','// single scuffed spots lying about','''// the same as artNear, with a frayed edge so it never makes a ring
float near(vec2 p){vec2 w=p+(vec2(F(p/60.+7.,3),F(p/60.+41.,3))-.5)*90.;float n=0.;for(int i=0;i<nL;i++)n=max(n,1.-smoothstep(12.,70.+70.*L[i].w,length(w-L[i].xy)-L[i].z));return n;}
// single scuffed spots lying about''')
put('world.js','if(h>keep)continue;','if(h>keep)continue;float fo=smoothstep(0.,.05,keep-h);')
put('world.js','*(.55+.45*H(c+7.5)));}return o;}','*(.55+.45*H(c+7.5))*fo);}return o;}')
put('world.js','+.17;B=max(B,.74*spots(p,76.,.42,vec2(3.,14.)));B=max(B,texture2D(tr,gl_FragCoord.xy/1024.).r*(.98+.25*F(p/26.,4)));',
 '+.17;float nr=near(p),op=1.-nr;B-=.10*op;B=max(B,.74*spots(p,76.,mix(.25,.47,nr),vec2(3.,14.)));float tw=texture2D(tr,gl_FragCoord.xy/1024.).r;tw-=.09*op*(1.-smoothstep(.55,.80,tw));B=max(B,tw*(.98+.25*F(p/26.,4)));')
# potholes: which ones are left out is settled per hole, so the wheels, the drawing and every bike agree
put('bounce.js',"import {RIDE,jolt as before} from './rides.js';","import {RIDE,jolt as before} from './rides.js';\nimport {artNear} from './world.js';")
put('bounce.js','// the hole a wheel will meet at x, z, for whoever draws it','''// the share of holes a place keeps: all of them by the art, THIN far out. Worked out once for every 12 m
export const THIN={far:.22};const TH=new Map();
export function thin(x,z){const i=floor(x/12),j=floor(z/12),k=i*4099+j;let v=TH.get(k);if(v===undefined){if(TH.size>6e3)TH.clear();v=artNear((i+.5)*12,(j+.5)*12)*(.75+.5*N(i*.31+3,j*.31+8));v=min(1,v*1.15);TH.set(k,v)}return THIN.far+(1-THIN.far)*v}
// the hole a wheel will meet at x, z, for whoever draws it''')
put('bounce.js','if(q>.25+.75*r)return 0;const l=','if(q>.25+.75*r||H(i*7+2,j*5+9)>thin(x,z))return 0;const l=')
put('bounce.js','H(i*3+11,j*3+5)>.25+.75*p)return null;','H(i*3+11,j*3+5)>.25+.75*p||H(i*7+2,j*5+9)>thin(i*CELL,j*CELL))return null;')
F['bounce.js']=F['bounce.js'].replace('H(i*7+2,j*5+9)>thin(x,z))return 0','H(i*7+2,j*5+9)>thin(i*CELL,j*CELL))return 0')
if 'velo.js' in F:
    put('velo.js',"import {groundAt,holeAt,","import {thin,groundAt,holeAt,")
    put('velo.js','if(noiseAt(i*5+3,j*7+29)>keep)continue;','if(noiseAt(i*5+3,j*7+29)>keep*thin(i*CE,j*CE))continue;')
for n in F:open(d+n,'w',encoding='utf8').write(F[n])
print('near art: installed',list(F))
