# shots.sh <site> <out> <set>: four pictures, two browsers
cd ~/w; J="document.querySelector('#go').click();A.blendDone();A.S.h="
case $3 in
video) V=("v1:18.5:7.4,1.7,-1.6,1.55,34:${J}4.1" "v2:18.5:5.6,1.9,1.2,2.0,26:${J}4.1"); W=("v3:18.5:4.6,1.0,1.6,.85,34:${J}4.1" "v4:18.5:2.9,2.5,-.9,2.35,40:${J}4.1");;
day) V=("d1:12.5:6.4,1.6,-3.4,1.55,36:${J}4.1" "d2:12.5:.4,1.5,6.9,1.6,36:${J}4.1"); W=("d3:12.5:-6.4,2.2,-3.0,1.6,36:${J}4.1" "d4:12.5:2.6,.9,-3.0,.9,40:${J}4.1");;
night) V=("n1:19.9:6.4,1.6,-3.4,1.55,36:${J}4.1" "n2:22:6.4,1.6,-3.4,1.55,36:${J}4.1"); W=("n3:22:4.0,1.5,1.6,1.6,42:${J}4.1" "n4:6.6:6.4,1.6,2.4,1.55,36:${J}4.1");;
esac
( SITE=$1 timeout 115 node ts.js walking-pod $2 "${V[@]}" > $2.$3a.log 2>&1 & SITE=$1 timeout 115 node ts.js walking-pod $2 "${W[@]}" > $2.$3b.log 2>&1; wait ); grep -hE "LOG|ERR|404|FAIL" $2.$3?.log | grep -v "ERR_FAILED\|UniformsUtils" | cut -c1-500
python3 - $2 $3 <<'P'
import sys; from PIL import Image
o,k=sys.argv[1:]; c={'video':'v','day':'d','night':'n'}[k]; s=Image.new('RGB',(2200,1240))
for i in range(4): s.paste(Image.open(f'{o}/{c}{i+1}.png'),((i%2)*1100,i//2*620))
s.save(f'{o}_{k}.jpg',quality=92)
P
