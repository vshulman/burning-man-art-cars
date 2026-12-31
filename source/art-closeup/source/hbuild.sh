# hbuild.sh script name [near far hq]: builds, shades and packs the three versions of one piece
for l in 0 1 2; do (LOD=$l python3 $1.py 2>&1 | grep -E "TRIS|Error|line"; python3 hexp.py $2 $l 2>&1 | grep -E "MESH|Error|line") & done; wait; node hpack.mjs $2 $3 $4 $5
