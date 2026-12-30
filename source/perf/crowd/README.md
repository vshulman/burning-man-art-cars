# Many cars at once (2026-12-30)

## Install
`bash install.sh <site folder>`, once, on a copy first. Made for the merged site (version 1798608515-a1c5). It checks every line it changes and stops before writing if one moved. The camps patch works before or after it. All of it goes live in one version: car models lose their inner pictures, so models, tex/cars/, crowd.js and app.js belong together.
- 17 car models, now 13.2 MB plus 5.3 MB of pictures that cars share (tex/cars/, 42 files, each loaded once). Sizes in PACK are updated by the patch.
- models/crowd.json: light versions of all 17 cars (about 7,000 to 14,000 triangles each), 1.4 MB, loaded after the first car is up.
- hosted/: the same as .bin for driveplaya.com, plus files/tex/cars. Needs this patch; the old page can't read them.

## What changes
- Every car always shows. Full detail for the one you drive and the nearest ones within 44 m (26 m on phones); the rest are light versions, drawn together.
- Cars that aren't loaded yet drive around too, show on the map, block the way and are followed by bikes. When one finishes loading it takes over in place. Phones load the nearest cars while driving, at most about 5.
- The setting "Cars shown" is now "Cars in full detail".
- `__app.extra`: put {i,x,z,h} here for extra copies of car i. Up to 12 of one car (4 on phones). Not used by the page.
- Music plays from cars shown as light versions too.

## A new or changed car
Put its packed .bin in showcase/packed, then in tools/ (npm i): `node share.mjs <packed> <out>`, `node far.mjs <out>/models <out>/tex/cars <out>/crowd.bin`. New glowing materials go in KEEP in far.mjs. Copy <out>/list.json beside patch4.py, or on a patched site update PICS in load.js and PACK in app.js by hand.

## Measured
RTX 2000 Ada on a slow processor, 1470x840 at 1.75, night 22.5, everything on, all cars in view and moving. Graphics / processor / whole frame, ms:
- before, 4 cars shown 6.5 / 16.1 / 20.7; all 17 shown 9.8 / 28.4 / 38.6
- now, 17 cars 7.3 / 17.4 / 23.9; 30 cars 7.7 / 17.6 / 24.1; 60 cars 8.2 / 17.4 / 25.7
Phone settings (844x390 at 1.25, no phone chip): before, 2 cars 1.5 / 9.8 / 12.7; all 17 8.3 / 27.7 / 35.0; now 17 cars 1.7 / 8.1 / 10.6; 30 cars 1.8 / 7.8 / 10.3.
Phone graphics memory after visiting all 17 cars, camps and art included: at most 206 MB.
On top of that: camps up to 0.7 ms (Pink Heart), drones 0.1, art about 0, bikes and dancers up to 0.5 plus 1 to 2 ms of processor, new Mayan Warrior light show 0.
Not measured: a real iPhone, a Mac.

## First-visit freezes (still open)
On a slow machine with nothing cached, the first 5 to 8 seconds still have a few freezes of 0.2 to 0.6 s while shaders are built, the same with and without this patch. Building the shadow shaders ahead of time was tried: fewer late shaders, but no measurable gain over two runs each, so it is not included.
