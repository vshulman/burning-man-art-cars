cd ~/work; L=${1:-shots.json}; tar czf js.tgz -C ~/w/site $(cd ~/w/site; ls *.js index.html); ./rx -p js.tgz /w/js.tgz >/dev/null; ./rx -p shots.js /w/shots.js>/dev/null; ./rx -p $L /w/shots.json>/dev/null
./rx "cd /w; rm -rf o fin; mkdir -p o; [ -d s/v ] || cp -r s/base s/v; tar xzf js.tgz -C s/v; export DISPLAY=:9 W=$W H=$H Q='$Q'; (setsid nohup sh -c 'timeout 200 node shots.js v shots.json > shots.log 2>&1; touch fin' >/dev/null 2>&1 &)" >/dev/null
for i in $(seq 45); do sleep 2; ./rx 'ls /w/fin 2>&1' | grep -q '^/w/fin' && break; done
./rx 'cat /w/shots.log; cd /w/o; tar cf /w/o.tar *'; ./rx -g /w/o.tar o.tar; rm -rf o; mkdir -p o; tar xf o.tar -C o
