cd /root/hum/hero; rm -f /tmp/mh.done
python3 s3.py m >/tmp/s3m.log 2>&1;python3 s4.py m join >/tmp/s4m.log 2>&1
for p in c,r,a n o; do (python3 s4.py m bake head $p >/tmp/mh$p.log 2>&1)& done;(python3 s4.py m bake body c,r,a,n,o >/tmp/mhb.log 2>&1)& wait
python3 s4.py m lo >/tmp/lm.log 2>&1;python3 pack.py m >/tmp/pm.log 2>&1;touch /tmp/mh.done
