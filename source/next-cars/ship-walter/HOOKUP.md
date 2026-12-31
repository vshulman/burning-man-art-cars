# Walter the Bus (2009): how to put it on the page

## Install
`python3 source/install.py <site folder>` once, on a copy first (needs Pillow). It finds every line it changes before writing and writes nothing if one moved. Cars that are already there are skipped. Tested on a fresh copy of showcase/site, 2026-12-30 15:43 Pacific (21 cars before, 22 after).
It adds nextcars.js (one hook for all coming cars), models/walter.json, pictures in tex/cars, the entry at the end of cars.js, song `cruise` with SIZE and SUBS, its picture in garage.webp, and raises CELL in root.js if needed (one ground shadow slot per car and art kind).
Then copy site/models/crowd.json over the old one. **It was made from those 21 cars plus Walter.** If a car changed since, make it again with source/far.mjs. If new art kinds went in at the same time, check that the console does not say "root: full".
Shared-link picture: ../renders/walter-link-preview.jpg (1200x630), to be hosting/previews/walter.jpg. The live rewrite rule needs `walter` added once its c/ page answers.

## Checked (software drawing)
Camera-matched against six photos; day, sunset, night, driver's seat, driving, back, phone layout, garage picture, light version, no page errors. Not checked: a real graphics card or phone, how the song sounds. 115,000 triangles, 0.57 MB plus 0.36 MB of pictures, loaded only when needed; crowd.json grows (it loads after the start).

## Guesses and gaps
- Back: no photo, plain purple wood.
- Night: the light pattern is approximate.
renders/*-PRIVATE.jpg contain other people's photos: never publish, keep out of GitHub.
