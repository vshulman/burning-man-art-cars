"""install.py <site> [undo-check]: puts the sticker album into a site folder (any time before playa-size/patch-size.py). See README.md."""
import sys,pathlib,shutil
d=pathlib.Path(sys.argv[1]);here=pathlib.Path(__file__).parent;done={}
def r(f,a,b):
    t=done.get(f) or (d/f).read_text(encoding='utf8')
    if t.count(a)!=1:sys.exit(f'{f}: expected once, found {t.count(a)} times: {a[:70]}')
    done[f]=t.replace(a,b)
if (d/'stickers.js').exists():sys.exit('already installed')
r('app.js',"import {makeDirectory} from './directory.js';","import {makeDirectory} from './directory.js';import {makeStickers} from './stickers.js';")
r('app.js',"window.__app.guide=guide;","window.__app.guide=guide;\n"
"// stickers: the ones you drive up to come loose and go into your album\n"
"const stkV=new V3(),stk=window.__app.stk=makeStickers({PIECES,CARS,me:()=>({id:C.id,hit:C.hit,x:S.pos.x,z:S.pos.z,v:S.v}),cars:()=>mapCars().map(c=>({id:c.id,x:c.x,z:c.z,hit:CARS[c.i].hit})),\n"
" driving:()=>state.mode=='drive'&&!tour.on&&!tour.hold&&!taking&&!window.__burn?.on,seen(x,y,z){stkV.set(x,y,z).project(cam);return stkV.z<1&&Math.abs(stkV.x)<1.1&&Math.abs(stkV.y)<1.1?[(stkV.x+1)/2*innerWidth,(1-stkV.y)/2*innerHeight]:null},\n"
" lead:async p=>{if(await wheel())guide.start(p)},async drive(id){await go(CARS.findIndex(c=>c.id==id));await wheel()}});")
r('app.js',"if(guide.to)guide.tick(dt,S.pos,cam.getWorldDirection(gdir),C.hit)}","if(guide.to)guide.tick(dt,S.pos,cam.getWorldDirection(gdir),C.hit);stk.tick(dt)}")
# the game behind the open album only needs about 20 pictures a second
r('app.js',"if(document.hidden||paused)return;const dt=","if(document.hidden||paused||window.__app.stk?.open&&now-pt0<46)return;const dt=")
r('phone.js',"['Find art',null,'#dirb',1],","['Find art',null,'#dirb',1],['Stickers',null,'#stkb',1],")
r('index.html','<button id="dirb" aria-haspopup="dialog">Find art</button>','<button id="dirb" aria-haspopup="dialog">Find art</button><button id="stkb" aria-haspopup="dialog">Stickers</button>')
css=(here/'stickers.css').read_text(encoding='utf8').strip()
t=done['index.html'];i=t.rfind('</style>',0,t.find('<body'));assert i>0;done['index.html']=t[:i]+css+'\n'+t[i:]
for f,t in done.items():(d/f).write_text(t,encoding='utf8')
for f in('stickers.js','foil.js'):shutil.copyfile(here/f,d/f)
(d/'stickers').mkdir();[shutil.copyfile(f,d/'stickers'/f.name) for f in sorted((here/'stickers').glob('*.webp'))]
print('stickers are in')
