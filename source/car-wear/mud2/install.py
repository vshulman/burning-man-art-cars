# python3 install.py <copy of the site that already has wear.js>: mud that sits in clumps on the tread. Checks first, run once. New wear.js and three spots in app.js
import sys,os,shutil
d=sys.argv[1];f=d+'/app.js';s=open(f,encoding='utf8').read()
if 'wearVert' in s:sys.exit('already installed')
def put(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
put("import {wear,wearFn,wearGLSL,wearBump}","import {wear,wearFn,wearGLSL,wearBump,wearVert}")
put("uniform mat4 uCarInv;uniform float uWoof,uWw;varying","uniform mat4 uCarInv;uniform float uWoof,uWw;uniform vec4 uWr;varying")
put("vEP=uWw>0.?position*length(modelMatrix[0].xyz):vO;","vEP=uWw>0.?position*length(modelMatrix[0].xyz):vO;'+wearVert+'")
shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),'wear.js'),d+'/wear.js');open(f,'w',encoding='utf8').write(s);print('mud2: installed')
