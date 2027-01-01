# Big Imagination's 747, parked: an art piece, not a car
APPROVED 2026-12-31, 17:14 Pacific: spot, look and blurb ("Yes, put it live").
Install: `python3 install.py <site>` on live-next/21-before-size (or later without the 747 as a car), before patch-size.py. If showcase/collisions is used, install that first. Stops before writing anything if a line has moved.
- art.js: one piece, id big-imagination-747. park.js: new, dresses it with the cars' materials. nextcars.js: the 747's lights (the file is replaced; the installer checks that it is the one it knows). app.js: lights, glow, and low roof circles. traffic.js: roof circles (skipped with collisions). world.js: softer shade and glow under a high belly, no change for cars.
- New files: models/art/big-imagination-747.json (1.10 MB, loads when you come near), _far.json (193 KB, at the start), art-cards/big-imagination-747.webp.
- No entry in cars.js, garage, music or self-driving cars.
- Spot: x 255, z 0 in the old size, which is 432, 238 in the larger playa: 493 m from the Man, on the city side near 4:00.
- Low cars, people and bikes pass under the belly (2.2 m) and the wings (3.3 to 4 m); taller cars bump into them. hit entries with a fourth number go to world.roof.
Tested, software drawing only: driving at it from seven sides, other cars passing it, hosting/back.mjs 3,21,3 without errors, computer and phone layout, also with collisions installed first. Not tried on a real graphics card or phone; the drawing time was not measured.
Sources for the blurb: USA Today, 2018-10-18 (5,000 people on the top deck and wings, says the crew's CEO) and 2018-08-16 (roof cut open).
- The collisions thread also tested it with showcase/collisions installed first (node test.js park747drive, park747cars, park747crowd): overlaps 0.3 m at most. Six small wheel circles were added afterwards on its advice, and tpark.js was run again with two cars.

## Cost on a real graphics card
Rented RTX A5000, 2026-12-31, live-next/26-747-art-and-fixes, source/card-timing.js: the 747 shown and removed in turn, every frame, 3 rounds of 160 frames per scene. Medians of the differences. Graphics time; then processor time.
| | computer, 2940x1680 | phone settings, 773x1681 |
|---|---|---|
| close, day (38 m, and driving under it) | +0.9 to 1.4 ms of 6 to 17; +1 to 1.8 of 19 to 28 | +0.6 to 1.3 ms of 9 to 11; +0.9 to 2.3 of 20 to 23 |
| close, night | +1.0 to 1.6 ms of 8 to 18; +2 to 3.5 of 22 to 31 | +1.0 to 2.3 ms of 10 to 12; +1.5 to 3.2 of 22 to 27 |
| far, 260 m | +0.1 to 0.3 ms; within noise | +0.2 to 0.3 ms by day, 0.3 to 1.2 by night; within noise |
| behind you | at most 0.2 ms; 0.5 to 3.5 | at most 0.7 ms; within noise |
About 145 more draw calls close by on a computer by day, 220 by night; 92 and about 140 on a phone. So up close on phone settings about 10 to 20% more graphics time, above the 10% guide.
First drive up to it by night, compared with the same drive without it (one run each, shader cache off): nothing when it first comes into view. Computer: longest frame 124 ms with, 132 without, none of the longest ones while it loads. Phone settings: while the close version loads, 102 to 111 m away, five frames of 89 to 148 ms; without it the longest was 117 ms. No long freeze. A real phone's processor is slower, not tried.
