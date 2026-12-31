# Eight cars, approved by the owner 2026-12-31, 08:52 Pacific ("bring in new and reworked cars and art work")
New: heavy-meta, airpusher, nautilus, gon-kirin, titanics-end. Reworked: neverwas-haul, abraxas, sepia-lux.
Titanic's End was added after the owner's "Crew said yes", 2026-12-31, 09:01 Pacific. Replaces ship-seven and ship-all.
Its credit, with source and license links, shows in "Who made these cars": all.py puts it in (credit.py). models/titanics-end.LICENSE.txt must stay next to the model, on GitHub too: the model is CC BY-NC-SA 4.0, so it is an exception to any other license of the repository.
## Install, on a copy of showcase/site
1. Unpack ship-eight.tar.gz in an empty folder. (An archive, because this shared folder adds about 6 KB to every picture file.)
2. `python3 source/all.py <site copy>` (needs Pillow). It stops at the first line it can't place; then throw that copy away and start again. Run it once only per copy.
3. `bash source/crowd.sh <site copy>`: rebuilds models/crowd.json. Needs @gltf-transform/core, extensions, functions, meshoptimizer and sharp in source/node_modules. site/models/crowd.json is ready made, valid only while no other car changed since showcase/site of 2026-12-31, 17:00 UTC.
The garage strip garage.webp gets all eight cells, reworks included.
## Link pictures
previews/<id>.jpg, 1200x630, go to showcase/hosting/previews/: three replace existing ones, five are new. previews/shots-new-lines.json holds the five new lines for shots.json; the three reworks keep theirs. The link rule on driveplaya.com needs the five new ids once their pages answer.
Six other cars' link pictures show a reworked car small in the distance with its old look (the-bull, rhino-redemption, robot-heart, axolotl, valyrian-steel, mayan-warrior-galaxyer). Left as they are.
## Wheel lines
wheel-lines.txt: for the five new cars, only if the wheels change goes live.
## Fire
fire2.py brings newer fire only to Heavy Meta and Gon KiRin. All other cars keep theirs.
## Tested
2026-12-31, 17:00 to 17:10 UTC, on fresh copies of showcase/site: 31 cars, all eight opened (Titanic's End, Heavy Meta and Abraxas with all eight installed, the others with seven) in software drawing, no page errors.
Earlier the same day, on the site of 11:44 UTC: start loading +0.31 MB (3.1 %), same on phone and desktop. The garage picture grows from 710 to about 884 KB, loaded when the garage opens. The three reworks were also seen on a real graphics card.
