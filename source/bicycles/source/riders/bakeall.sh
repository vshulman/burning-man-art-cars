cd /root/hum/hero
for i in w m; do for s in head body; do (timeout 500 python3 s4.py $i bake $s c,r,a,n,o >/tmp/b$i.$s.log 2>&1)& done; done; wait
for i in w m; do (timeout 100 python3 s4.py $i lo>/tmp/l$i.log 2>&1;python3 pack.py $i>/tmp/p$i.log 2>&1)& done; wait; echo ALLDONE > /tmp/bakeall.done
