cd ~/work
for c in robot-heart mayan-warrior; do timeout 58 ~/v/bin/python t8.py $c 390x844 >/tmp/ph_$c 2>&1 & done
timeout 58 ~/v/bin/python t9.py >/tmp/sw 2>&1 & wait
grep -v "LOG warn\|ERR_F" /tmp/sw; grep -h "ERR \|LOG error" /tmp/ph_* | grep -v ERR_F
