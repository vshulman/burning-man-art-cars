# usage: sheet2.sh times prefix views
cd ~/work; IFS=, read -ra T <<<"$1"; n=0
for t in "${T[@]}"; do timeout 110 ~/v/bin/python t2.py $t $2 $3 > /tmp/l$n 2>&1 & n=$((n+1)); [ $((n%2)) = 0 ] && wait; done; wait
grep -h -E "ERR|LOG|Error" /tmp/l[0-9] | grep -v -E "ERR_FAILED|cloned|KHR_par" | cut -c1-400 | sort -u
~/v/bin/python - $1 $2 $3 <<'P'
import sys
from PIL import Image
o='/root/work/out/';T=sys.argv[1].split(',');K=sys.argv[3]
im=Image.new('RGB',(640*len(K),400*len(T)))
for i,t in enumerate(T):
  for j,k in enumerate(K): im.paste(Image.open(f'{o}{sys.argv[2]}{float(t)}_{k}.png').convert('RGB'),(j*640,i*400))
im.save(o+'sheet.jpg',quality=88)
P
