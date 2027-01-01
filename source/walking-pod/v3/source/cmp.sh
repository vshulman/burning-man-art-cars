# cmp.sh <site> <out>: five pictures at the new video's angles, evening
cd ~/w; J="document.querySelector('#go').click();A.blendDone();A.S.h="
A1=("a1:18.5:6.8,1.5,3.0,1.5,34:${J}4.1" "a2:18.5:3.6,.9,2.6,.75,34:${J}4.1" "a3:18.5:2.6,1.35,.5,1.25,36:${J}4.1")
A2=("a4:18.5:.5,.9,3.6,.85,34:${J}4.1" "a5:12.5:2.9,.9,2.6,.85,38:${J}4.1" "a7:18.5:2.75,1.15,2.15,1.0,30:${J}4.1" "a6:18.5:3.6,2.3,1.2,2.1,34:${J}4.1")
(SITE=$1 timeout 170 node ts.js walking-pod $2 "${A1[@]}" >$2.a.log 2>&1 & SITE=$1 timeout 170 node ts.js walking-pod $2 "${A2[@]}" >$2.b.log 2>&1; wait); grep -hE "LOG|ERR|404|FAIL" $2.?.log | grep -v "ERR_FAILED\|UniformsUtils"|cut -c1-300
