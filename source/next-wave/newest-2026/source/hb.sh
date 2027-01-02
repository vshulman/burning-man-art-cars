# hb.sh script name near far hq [lods]
cd /home/user/w/b; for l in ${6:-0 1 2}; do (LOD=$l /home/user/w/v/bin/python $1.py 2>&1 | grep -E "TRIS|Error|line"; /home/user/w/v/bin/python nx.py $2 $l 2>&1 | grep -E "MESH|Error|line") & done; wait; node hpack.mjs $2 $3 $4 $5
