cd ~/work; (timeout 110 ~/v/bin/python ft.py 19.95 fs $1 $2 2>&1 | grep -v "LOG\|ready")& (timeout 110 ~/v/bin/python ft.py 21.8 fn $1 $2 2>&1 | grep -v "LOG\|ready")& (timeout 110 ~/v/bin/python ft.py 19.95 fs $1 $3 2>&1 | grep -v "LOG\|ready")& (timeout 110 ~/v/bin/python ft.py 21.8 fn $1 $3 2>&1 | grep -v "LOG\|ready")& wait
~/v/bin/python -c "
from PIL import Image
s=Image.new('RGB',(2560,1240))
for j,p in enumerate(('fs','fn')):
  for i in range(4): s.paste(Image.open(f'out/{p}{i+1}.png').convert('RGB'),(i*640,j*620))
s.save('out/q1.jpg',quality=88)"
