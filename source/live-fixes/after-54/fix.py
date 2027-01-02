"""fix.py <site, before-size or finished>: after sparkle-ponies. The burn tour gives every kind of person room for more people; it took 28 numbers a person, the ponies have 32,
so their shapes burst over the whole picture from the second burn on. Found in the full check of 55."""
import sys
f=sys.argv[1].rstrip('/')+'/burn/burnnight.js';s=open(f).read()
a="const n=new THREE.InstancedInterleavedBuffer(new Float32Array(cap*28),28);n.setUsage(THREE.DynamicDrawUsage);for(let i=0;i<7;i++)"
b="const Z=m._st||28,n=new THREE.InstancedInterleavedBuffer(new Float32Array(cap*Z),Z);n.setUsage(THREE.DynamicDrawUsage);for(let i=0;i<Z/4;i++)"
if b in s:sys.exit(print('there already'))
assert s.count(a)==1;open(f,'w').write(s.replace(a,b));print('burn tour: room for ponies')
