# pv.sh out.png "name view view" "name view" : previews side by side
o=$1;shift;i=0;for a in "$@";do set -- $a;n=$1;shift;(sed "s#/tmp/r{i}#/tmp/r$i-{i}#g" rend.py > /tmp/rend$i.py;python3 /tmp/rend$i.py $PWD/out/${n}_raw.blend /tmp/pv$i.png "$@" >/tmp/pv$i.log 2>&1)& i=$((i+1));done;wait
python3 -c "
from PIL import Image
im=[Image.open(f'/tmp/pv{i}.png') for i in range($i)];w=sum(m.width for m in im);S=Image.new('RGB',(w,640));x=0
for m in im:S.paste(m,(x,0));x+=m.width
S.save('$o')"
