# light versions of both bikes, for the distance -> site/models/bikes-far.json
cd ~/work/source; rm -rf fin; mkdir fin; cp sh_beater-bike/in/*.bin sh_e-bike/in/*.bin fin/ 2>/dev/null; cat > unp.mjs <<'X'
import fs from 'fs';import zlib from 'zlib';for(const i of['beater-bike','e-bike']){const j=JSON.parse(fs.readFileSync('sh_'+i+'/out/models/'+i+'.json'));const b=Buffer.from(j.glb,'base64');fs.writeFileSync('fin/'+i+'.bin',b)}
X
node unp.mjs; node far.mjs fin ~/work/site/tex/cars bikes-far.bin 6000 && cp bikes-far.json ~/work/site/models/; ls -la bikes-far.json
