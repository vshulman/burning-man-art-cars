# The Bull (2026), the black and white cow car: how to put it on the page

Second version, same day: the nose was fatter in the first one and less defined than the real one. The head is narrower in front, the nose is now a separate squared-off pad with nostrils, mouth line and a thin lower lip, and the halter sits lower. renders/back.jpg is from the first version; the back did not change.
Note: nostril shape is partly guessed, the photos only hint at it.

## Install
`python3 source/install.py <site folder>` once, on a copy first (needs Pillow). It finds every line it changes before writing, and writes nothing if one moved. Tested on a fresh copy of showcase/site on 2026-12-30 (20 cars before, 21 after).
It adds: bull.js, models/the-bull.json (0.41 MB download), two pictures in tex/cars (0.71 MB), a new models/crowd.json, the song `stampede` (with SIZE and SUBS lines), the entry at the end of cars.js, its picture in garage.webp.
**crowd.json was made from the 20 cars of that day plus this one.** If a car changed or was added since, run source/far.mjs again (it keeps the bull's glowing materials) instead of using mine.
**root.js: CELL goes from [8,6] to [8,7].** The ground shadows had 48 slots and the 21st car did not get one ("root: full" in the console). Any 21st car needs this. 56 slots now; that picture is one sixth larger.
Preview picture for shared links: showcase/hosting/previews/the-bull.jpg (made 2026-12-30). The live rewrite rule needs the-bull added once its c/ page answers.

## Checked (software drawing)
Side by side with both photos from the same angles. Clean install: day, sunset, night, fire from both horns, back, light version from about 100 m, driver's seat, garage page, no page errors and no "root: full". On the first test copy: driving with dust, phone layout and driving.
Not checked: a real graphics card or frame rate, a real phone, how the song sounds. 88,000 triangles.

## Guesses and gaps (don't fill in)
- Back: no photo. The painted hide simply continues round it.
- Roof from above, engine and inside of the booths: simplified from what the two photos show.
- Paint in daylight: both photos are at dusk or night, so the white and black are judged from the least lit parts. The strokes follow the look, not every single mark.
- Lamps: the photos show different colours, so they drift slowly between them. Unlit eye colour is guessed.
- Size: worked out from the tyres (0.66 m across), not a published figure.
- 2026 is the year of the list, not a confirmed first year. No individual makers found.

