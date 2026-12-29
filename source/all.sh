cd ~/work; for p in "golden-mean robot-heart" "el-pulpo-mecanico mayan-warrior"; do for c in $p; do timeout 110 ~/v/bin/python t8.py $c > /tmp/t_$c 2>&1 & done; wait; done
grep -HE "LOG|ERR|Error|_drive \[|_drive [0-9]" /tmp/t_*|grep -vE "ERR_F|cloned|KHR"|cut -c1-700|head -${1:-20}
~/v/bin/python - <<'P'
from PIL import Image
import os
o='/root/work/out/';im=Image.new('RGB',(5*640,4*384))
for i,c in enumerate(['go','ro','el','ma']):
  for j,k in enumerate(['set','night','fire','drive','seat']):
    if os.path.exists(o+f'{c}_{k}.png'): im.paste(Image.open(o+f'{c}_{k}.png').convert('RGB').resize((640,384)),(j*640,i*384))
im.crop((0,0,1920,1536)).save(o+'s1.jpg');im.crop((1920,0,3200,1536)).save(o+'s2.jpg')
P
