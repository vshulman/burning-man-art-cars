# lying.js: draw the near and far bodies only if three really drew the mesh just before
import sys
p=sys.argv[1]+'/lying.js';s=open(p,encoding='utf8').read()
a="e.onAfterRender=R=>{const gl=R.getContext();";assert s.count(a)==1
s=s.replace(a,"// the gate in load.js can hold a mesh back for a few frames while its shader is being built. three calls onAfterRender all the same, and then nothing is set up to draw with\n let seen=0;e.onBeforeRender=R=>{seen=R.info.render.calls};\n e.onAfterRender=R=>{if(R.info.render.calls==seen)return;const gl=R.getContext();")
open(p,'w',encoding='utf8').write(s);print('lying fix in')
