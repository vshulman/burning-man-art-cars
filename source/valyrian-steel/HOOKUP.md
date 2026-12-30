# Valyrian Steel (Henry Chang, 2015): how to put it on the page

New car between Mister Fusion/Ghost and the axolotl in cars.js order (2015). Tested on a fresh copy of showcase/site
taken 2026-12-30, on a computer-size and a phone-size page, software rendering only.

## Install
1. Copy `site/valyrian.js`, `site/icons.webp` (16 pictures, this car is number 10 from the left) and `site/models/valyrian-steel.json` into the page folder.
2. Run once: `python3 source/valyrianpatch.py <site>/app.js <site>/index.html`
   It changes app.js (import, EMIT, GLOW, DUST, material, defs, tick, PACK size 1542844), index.html (icon strip 1600%, 18 columns, 9 per row on phones) and cars.js (entry from `cars-entry.txt`).
   It prints "COULD NOT PLACE" for anything that moved since; put those in by hand. Do not run it twice.
3. If another new car is added at the same time, icons.webp, the 1600% and the column counts need one more.

## What moves (valyrian.js)
- Gear cage (tb_cage) and dragon wheel (tb_dragon) turn, slowly when parked and faster when driving.
- Front fenders (fender_L, fender_R) steer with the wheels.
- At night colored lights wash the steel. Three color programs change every 18 seconds or with the "Change lights" button.

## Still open
- Song: once the beats round (../beats) is in, add song:'forge' to the entry. That song was written for this car. Until then the car is silent, and its lights do not follow music.
- Not checked: frame rate on a real graphics card, a real phone. 201,950 triangles, 1.5 MB download.

## Files
source/valyrian.py builds the model (needs lib.py, lib2.py, vic.py from ../source and hose_n.png in tex/), then bake.py with .7, then packv.sh.
