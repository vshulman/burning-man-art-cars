# one.sh script name : builds, bakes and packs one piece, near and far
python3 a_$1.py 2>&1 | grep -E "TRIS|Error|line|length|leaves"; FAR=far python3 a_$1.py 2>&1 | grep -E "TRIS|Error|line"
python3 exp.py $2 2>&1 | grep -E "Error|line"; python3 exp.py $2 far 2>&1 | grep -E "Error|line"; node pack-art.mjs $2 ${3:-3900}
