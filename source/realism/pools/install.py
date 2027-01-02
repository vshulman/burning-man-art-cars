# install.py <site folder>: pools of light under every lamp and lit artwork, also far away. Run once. New: pools.js. Changes: app.js. ?pools=0 switches it off
from ed import *
put('pools.js')
ed('app.js',[("import {Touch,TOUCH,touchU,noTouch} from './touch.js';","import {Touch,TOUCH,touchU,noTouch} from './touch.js';import {Pools} from './pools.js';let pools_=null;"),
 ('glT-=dt;groundLights();','glT-=dt;groundLights();(pools_||(pools_=window.__app.pools=new Pools(scene,nzT))).tick(world.lights,carL,NL,L.night);')])
print('pools in')
