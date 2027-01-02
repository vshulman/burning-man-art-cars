cd ~/hum; timeout 105 v/bin/python pony/mk.py pony-$1 ${2:-512} > pony/out/$1.log 2>&1; grep -E "DONE|packed|^lod|Error|line [0-9]+" pony/out/$1.log | grep -v "Not freed" | tail -8
