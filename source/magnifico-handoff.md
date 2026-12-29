# El Pulpo Magnifico: adding it to the page
Model: `site/models/el-pulpo-magnifico.json`. Tested in a private copy of the site; the shared site files were not touched.

## 1. site/cars.js: insert before the mayan-warrior-galaxyer entry
```js
 {id:'el-pulpo-magnifico',w:13,b:'The silver octopus that followed El Pulpo Mecanico, bigger and just as fiery.',file:'models/el-pulpo-magnifico.json',size:11.7e6,y:2022,n:'El Pulpo Magnifico',by:'Duane Flatmo, Jerry Kunkel, Will Startare and crew, Eureka, California',
  d:'A 28-foot octopus skinned in muffin tins, cake molds and thrift store pans, riding behind an anglerfish. Eight arms, eight eyes and four mouths, with a fire button for every burner. Its maker, Duane Flatmo (1957–2026), brought it to the playa in 2022.',
  f:[['Height','28 ft'],['Flames','Up to 30 ft'],['Propane','200 gallons']],src:['Artist’s page','https://www.elpulpomecanico.com/about.html'],
  k:2.0,view:[13.6,1.3,11.2],ty:4.2,tall:9,wb:3.88,R:.385,hit:3.1,top:14,acc:2.7,grip:1.1,chase:17,seat:[1.86,2.02,-.52],box:[.3,3.4,1.2],under:[.42,.03,.015],act:'Fire',
  fire:['fire_0','fire_1','fire_2','fire_3','fire_4','fire_5','fire_6','fire_7','fire_8'],fk:1.45,flame:[.4,8.6,0],flameI:3.4,eyeOut:.42,
  rig:{head:[0xffe2c0,14,[5.6,1.0,0],[16,-.3,0]],neck:[0xffe6c8,46,[.4,5.6,0],[.45,0,0]],a:[0xfff0dc,7,[1.4,3.0,-3.6]],b:[0xfff0dc,7,[1.4,3.0,3.6]],c:[0xff1a08,5,[4.2,.35,0]],d:[0xffe8cc,8,[4.4,4.6,0]]},
  glow:{glow:3,red:8},beams:[],bl:12},
```

## 2. site/app.js: three small text replacements
1. Arms, eyes and jaws move for both octopuses. Replace `&&c.id=='el-pulpo-mecanico')` with `&&/^el-pulpo/.test(c.id))`
2. The eyes slide out on their rods (photo 36). Replace `a=1+f*.10*Math.sin(t*1.3+p.i*1.1)/l` with
   `a=1+f*(r.c.eyeOut?r.c.eyeOut*Math.pow(.5+.5*Math.sin(t*.8+p.i*1.1),2):.10*Math.sin(t*1.3+p.i*1.1))/l`
3. Dust amounts for the new metals. In `DUST`, replace `alu:.5,matte` with `alu:.5,aluham:.5,gold:.3,ball:.35,redp:.3,matte`

## Rebuilding
`python3 texmag.py`, then `AO_FLOOR=.26 bash ship.sh magnifico el-pulpo-magnifico`. The published file also went through `gltf-transform weld` and `simplify --ratio 0.6 --error 0.0006` before quantize (14.8 to 11.7 MB).
AO_FLOOR needs one change in bake.py: replace `v=.10+.90*np.clip(v*1.12,0,1)**.9` with
`f=float(os.environ.get('AO_FLOOR','.10')); v=f+(1-f)*np.clip(v*1.12,0,1)**.9`

## Worth knowing for the other cars
`lib.py`'s `tube()` winds its faces inwards, so pipes and hoses bake too dark. magnifico.py has a corrected copy.

## Left plain or approximate (no clear photo)
- Printed panel on the black tail box: blank. The small white figure in front of it is left out.
- No headlights are visible in any photo, so there are no lamps or beams. The soft light ahead of the fish at night is only so you can see to drive.
- Red glow under the truck follows photo 33. Where its lamps sit is not visible.
- Number of tanks (5) and the layout of the machinery inside the tower are approximate.
- The molds are generic shapes; the bear, Batman and bunny ones are not copied.
