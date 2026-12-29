~/v/bin/python snail2.py 2>&1 | grep -E 'SIZE|Error|line|error' ; ~/v/bin/python render.py $PWD/out/snail_raw.blend $PWD/out/a ${1:-right,q3,front,back} ${2:-24} 900 640 2>&1 | grep -iE 'error|line'
~/v/bin/python - "$1" <<'P'
import sys
from PIL import Image
n=(sys.argv[1] or 'right,q3,front,back').split(',')
s=Image.new('RGB',(1800,640*((len(n)+1)//2)))
for i,x in enumerate(n): s.paste(Image.open(f'out/a_{x}.png').convert('RGB'),((i%2)*900,i//2*640))
s.save('out/sheet.jpg')
P
