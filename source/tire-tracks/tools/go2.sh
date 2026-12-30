# go2.sh a.json b.json ... : each list in its own browser, side by side
cd ~/work; tar czf js.tgz -C ~/w/site $(cd ~/w/site; ls *.js index.html); ./rx -p js.tgz /w/js.tgz >/dev/null; ./rx -p shots.js /w/shots.js>/dev/null; C=""
for f in "$@"; do ./rx -p $f /w/$f >/dev/null; C="$C (timeout 200 node shots.js v $f > $f.log 2>&1) &"; done
./rx "cd /w; rm -rf o fin; mkdir -p o; tar xzf js.tgz -C s/v; export DISPLAY=:9 W=$W H=$H Q='$Q'; (setsid nohup sh -c '$C wait; touch fin' >/dev/null 2>&1 &)" >/dev/null
for i in $(seq 110); do sleep 2; ./rx 'ls /w/fin 2>&1' | grep -q '^/w/fin' && break; done
./rx "cd /w; tail -n +1 $(printf '%s.log ' "$@") | cut -c1-600; cd o; tar cf /w/o.tar *"; ./rx -g /w/o.tar o.tar; rm -rf o; mkdir -p o; tar xf o.tar -C o
