# Puts the film look into a FINISHED site folder (after photo-button):  python3 install.py <site>      Undo: python3 install.py <site> undo
import sys,shutil,pathlib
D=pathlib.Path(__file__).parent;S=pathlib.Path(sys.argv[1]);undo=sys.argv[2:]==['undo']
E={'app.js':[
 ("import {makeTour} from './tour.js';","import {makeTour} from './tour.js';\nimport {film,filmU,FILM} from './film.js';"),
 ("tBloom:{value:bloomOnly(bloom)},uBk:bankG,","tBloom:{value:bloomOnly(bloom)},...filmU,uBk:bankG,"),
 (" ${FIN}${LAY}${TOUCH}"," ${FIN}${FILM}${LAY}${TOUCH}"),
 ("void main(){vec4 c0=texture2D(tDiffuse,vUv);vec3 c=fin(c0.rgb);","void main(){vec4 c0=texture2D(tDiffuse,vUv);vec3 bl,c=fin(c0.rgb);"),
 ("+fin(texture2D(tBloom,vUv).rgb*uBl)*(","+(bl=fin(texture2D(tBloom,vUv).rgb*uBl))*("),
 # halation: bright lights throw a red edge back through the film
 ("vec2 q=vUv-.5;\n","vec2 q=vUv-.5;if(uF>0.)c+=uF*dot(bl,vec3(.45,.45,.1))*vec3(.62,.13,.02);\n"),
 ("  s+=(hh(gl_FragCoord.xy+fract(uT)*61.)-.5)*(.012+.010*(1.-l))*uGr;","  if(uF>0.)s=mix(s,film(s,vUv),uF);\n  s+=uF>0.?filmGrain(s,vUv)*uF*uGr:vec3((hh(gl_FragCoord.xy+fract(uT)*61.)-.5)*(.012+.010*(1.-l))*uGr);"),
 # film has no glare beyond white: most of the extra HDR brightness goes
 ("  if(uHdr>.5){float m=max(raw.r,max(raw.g,raw.b));float k=1.+uHdr*(","  if(uHdr>.5){float m=max(raw.r,max(raw.g,raw.b));float k=1.+(1.-.75*uF)*uHdr*("),
 ("h=max(s,0.)*(1.+.5*x/(x+6.));","h=max(s,0.)*(1.+(1.-.75*uF)*.5*x/(x+6.));"),
 ("grade.uniforms.uT.value=t;snd.tick(","grade.uniforms.uT.value=t;film.tick(t,innerWidth,fullH(),L.night,shared.uSunDir.value.y,calm);snd.tick("),
 ("const PF=[['moon',","const PF=[['film','Film look',[['Off',0],['Portra 400',1]]],['moon',"),
 ("Q={moon:0,","Q={film:0,moon:0,"),
 ("{const u=new URLSearchParams(location.search).get('up');","if(new URLSearchParams(location.search).has('film'))Q.film=1;\n{const u=new URLSearchParams(location.search).get('up');"),
 ("function applyQ(){moonQ();","function applyQ(){moonQ();film.set(qv('film'));"),
],'sharp.js':[
 ("import {FullScreenQuad}","import {filmU,FILM} from './film.js';\nimport {FullScreenQuad}"),
 ("uHdr:{value:0}};","uHdr:{value:0},...filmU};"),
 ("uniform float uK,uT,uHdr;\n","uniform float uK,uT,uHdr;\n${FILM}"),
 (" float g=hh("," if(uF>0.){vec3 v=uHdr>.5?3.3*c*c:c;v=max(v+filmGrain(v,vUv)*uF,0.);c=uHdr>.5?sqrt(v/3.3):v;}else{float g=hh("),
 ("c+=g*(.012+.010*(1.-pow(lu(c)*.5,2.2)));","c+=g*(.012+.010*(1.-pow(lu(c)*.5,2.2)));}"),
],'photo.js':[# a picture is woven from several drawings: the grain stays in place and moves by the same part of a pixel
 ("t:u.uT.value,time:","t:u.uT.value,fo:u.uFo&&u.uFo.value.clone(),time:"),
 ("u.uT.value=keep.t+(j*k+i)*.37;","u.uT.value=keep.t+(j*k+i)*.37;if(keep.fo)u.uFo.value.set(keep.fo.x+((i+.5)/k-.5)/w*u.uFz.value.x,keep.fo.y-((j+.5)/k-.5)/h*u.uFz.value.y);"),
 ("u.uT.value=keep.t;time.value","u.uT.value=keep.t;if(keep.fo)u.uFo.value.copy(keep.fo);time.value"),
]}
out={}
for f,L in E.items():
 t=(S/f).read_text()
 for a,b in L:
  if undo:a,b=b,a
  if t.count(a)!=1:sys.exit(f'{f} has changed ({t.count(a)}): {a[:90]}')
  t=t.replace(a,b)
 out[f]=t
for f,t in out.items():(S/f).write_text(t)
if undo:(S/'film.js').unlink()
else:shutil.copy(D/'film.js',S/'film.js')
print('film look','out' if undo else 'in')
