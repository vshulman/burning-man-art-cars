# Puts the picture button into a copy of a site folder:  python3 install.py <site>   Run it AFTER multiplayer's install.py (the turntable's tab is there).
# Undo: throw the copy away, or delete photo.js and the two lines in app.js.
import sys,shutil,pathlib
D=pathlib.Path(__file__).parent;S=pathlib.Path(sys.argv[1]);p=S/'app.js';t=p.read_text()
if 'photo.js' in t:sys.exit('already in')
a="import {makeTour} from './tour.js';"
if t.count(a)!=1:sys.exit('app.js has changed')
t=t.replace(a,a+"\nimport {photoButton} from './photo.js';")
t+="""
// the picture button (photo.js)
window.__app.photo=photoButton({R,comp,grade,cam,time:shared.uTime,get fire(){return fl&&fl.pass},lens:()=>lensE,W:()=>innerWidth,H:fullH,name:()=>'playa-'+C.id,ok:()=>document.body.classList.contains('ready')&&(state.mode=='drive'||tour.on)&&!window.__burn?.on&&!document.body.classList.contains('burnw')&&!R.getContext().isContextLost()&&!$('#ti').classList.contains('on')});
"""
p.write_text(t);shutil.copy(D/'photo.js',S/'photo.js');print('picture button in')
