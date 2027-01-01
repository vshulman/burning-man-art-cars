cd ~/work
for v in A B; do for f in garage.js index.html cars.js; do cp --remove-destination v37/$f s$v/; done; done
python3 kinds/install.py sA; python3 kinds/B/install.py sB
(for a in "A 390 844 1 f" "A 1440 900 0 f" "B 390 844 1 f" "B 1440 900 0 f"; do timeout 75 python3 shot.py $a 2>&1 | tail -14 & done; wait)
