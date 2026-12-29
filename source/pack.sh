cd ~/work; n=$1; ~/v/bin/python $n.py 2>&1 | grep -E "TRIS|Err|line"; ~/v/bin/python bake.py out/${n}_raw.blend out/${n}_b.glb 1.6 2>&1 | tail -1
G=~/three/node_modules/.bin/gltf-transform; $G quantize out/${n}_b.glb out/${n}_q.glb --quantize-position 14 --quantize-normal 10 --quantize-texcoord 12 --quantize-color 8 >/dev/null 2>&1; ls -la out/${n}_q.glb | awk '{print $5,$9}'
