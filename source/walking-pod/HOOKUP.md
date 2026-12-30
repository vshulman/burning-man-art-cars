# Walking Pod (2012) and Burnstream Point Lighthouse (2017): install both

## Install
`python3 source/install.py <site folder>` once, on a copy first (needs Pillow). It finds every line it changes before writing anything, and writes nothing if one moved. Tested on showcase/site as of 2026-12-30 06:40 UTC, with the many-cars patch in it. If nothing is written, the list it prints says which lines moved.
It adds: walkingpod.js, lighthouse.js, two models, two pictures (tex/cars/stone_*.webp), a new models/crowd.json with the light versions of all 19 cars, two songs (beacon, stride), two dock pictures, 19 cars in the dock (21 columns, 10 on phones).
**crowd.json was made from the 17 cars on the site at that time.** If a car changed or was added since, run source/far.mjs again (it keeps the new glowing materials), don't use mine.
driveplaya.com later: hosted/ has the same models as .bin.

## What is new in the page
- Walking Pod has `walk:1` in cars.js: footprints instead of tyre tracks, no wheel dust, legs solved every frame from how far each side has moved. wpdTick must run after all cars have moved (end of roll()).
- Traffic: a car never cruises faster than 80% of its own top speed.
- Lighthouse: `bplTick` turns the beacon and draws its two beams; the action button sounds the horns.
- Light versions in the distance don't move their legs, and their beacon doesn't sweep.

## Checked
Day, sunset, night, driving, computer and phone layout, light versions by day and night, no page errors. A standing foot slips 3 mm a frame while the pod moves 33 mm, more in turns. Not checked: a real phone, a real graphics card, how the horn and songs sound to an ear.

## Guesses and gaps (don't fill in)
- Lighthouse: no full night photo. Rope lights, warm beacon and blue glow are from a dusk photo; beam length and turning speed are guesses.
- Walking Pod: no night photo and none of the inside. At night only the lamp on the front is lit, which is a guess. The rusty look is from a private video; the sides and back in that state were not filmed and follow the 2012 photos. Left off: the 2012 solar panel, wind turbine and ladder, not visible in the video.
