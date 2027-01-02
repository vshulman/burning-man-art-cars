cd ~/hum; for i in ${@:-uni mirror capt coat stallion}; do echo $i; done | xargs -P 3 -I{} sh -c 'echo "== {}"; bash pony/one.sh {}; timeout 60 v/bin/python pony/look.py pony-{} > pony/out/l{}.log 2>&1'
python3 -I ~/sheet.py pony/s.jpg $(for i in ${@:-uni mirror capt coat stallion}; do echo pony/out/pony-${i}_v0.png pony/out/pony-${i}_v1.png; done)
python3 -I ~/sheet.py pony/f.jpg $(for i in ${@:-uni mirror capt coat stallion}; do echo pony/out/pony-${i}_v2.png; done)
