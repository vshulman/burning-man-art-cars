#!/usr/bin/env python3
# hybrid.py <site folder>: run once. Bass dust of a parked car keeps its tight shape but catches less light. Changes kickup.js only.
import sys
p=sys.argv[1]+'/kickup.js';s=open(p,encoding='utf8').read()
def ed(a,b):
    global s
    if s.count(a)!=1: sys.exit('kickup.js changed (%d), nothing written: %s'%(s.count(a),a[:70]))
    s=s.replace(a,b)
ed("t2:{value:null},uVe:{value:0},","t2:{value:null},uBs:{value:0},uVe:{value:0},")
ed("uniform float uShOn,uStorm,uT;uniform vec3 uTn;","uniform float uShOn,uStorm,uT,uBs;uniform vec3 uTn;")
# lamps and lit ground: new dust (.15+1.25*w*w) swells pink in the thick parts; bass dust gets about what the old puffs got
ed("+li*(.15+1.25*w*w)*mix(1.,T,.35);","*mix(1.,.70,uBs)+li*mix(.15+1.25*w*w,.04+.33*w,uBs)*mix(1.,T,.35);")
# uBs: 1 while only the bass raises dust, 0 as soon as wheels roll or the body scrapes, so the trail behind a moving car stays as it is
ed("if(!this.lite){u.t2.value","u.uBs.value=this.lite?0:(this.bs??1)*(this.dim??1);if(!this.lite){u.t2.value")
# eased over about half a second, so dust still in the air does not jump when the car pulls away
ed("update(dt,x,z,wx,wz){this.time+=dt;","update(dt,x,z,wx,wz){this.time+=dt;this.bs=(this.bs??1)+(1-Math.min(1,(this.roll||0)*2)-(this.bs??1))*(1-Math.exp(-Math.max(0,dt)*4));")
open(p,'w',encoding='utf8').write(s)
