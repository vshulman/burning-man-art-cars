# site.sh: fresh test copy ~/f/site with the fox, size patch and toilets
cd ~/f; S=~/showcase; [ -d base ] || cp -r $S/live-next/33-before-size base; rm -rf site; cp -rl base site; for f in art.js world.js map.js link.js app.js traffic.js drones.js tour.js root.js index.html;do cp --remove-destination base/$f site/$f;done
python3 pkg/source/add.py site && cp out/pk/sleeping-fox*.json site/models/art/ && cp out/art_fox.webp site/tex/; python3 $S/playa-size/patch-size.py site; for f in site/*.js;do cp --remove-destination $f $f.t; mv $f.t $f;done; python3 $S/portos/source/install.py site | tail -1
for f in art map world link;do cp site/$f.js /tmp/$f.mjs; node --check /tmp/$f.mjs;done
