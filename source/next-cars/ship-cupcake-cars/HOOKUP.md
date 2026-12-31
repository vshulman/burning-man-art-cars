# Cupcake Cars (2004): how to put them on the page

## Install
`python3 source/install.py <site folder>` once, on a copy first (needs Pillow). It finds every line it changes before writing and writes nothing if one moved. Cars already there are skipped. Tested on a fresh copy of showcase/site, 2026-12-30 17:45 Pacific (23 cars before, 24 after).
It replaces nextcars.js (Walter and the rhino unchanged in it), adds models/cupcake-cars.json, 5 pictures in tex/cars, the entry at the end of cars.js, song `sugar`, its picture in garage.webp. It also changes one line in app.js (`plain`, not used yet) and one in root.js: a car with `solo` in cars.js gets its ground shade from the first car alone, because the five followers move on their own and bring their own soft shade (nextcars.js, `shade`).
Then copy site/models/crowd.json over the old one. **It was made from those 23 cars plus the cupcakes.** If a car changed since, make it again with source/far.mjs. Check that the console does not say "root: full".
Shared-link picture: ../renders/cupcake-cars-link-preview.jpg (1200x630), to be hosting/previews/cupcake-cars.jpg. The car behind is The Golden Mean. The live rewrite rule needs `cupcake-cars` added once its c/ page answers.

## Floating: what it was
The tins ended 4.2 cm above the ground (now 1.4 cm, wheels touch), and the followers had no contact shade once they moved: the page works out one shade per car from its resting shape.

## Checked (software drawing)
Day, sunset, night, driver's seat, driving, followers (never closer than 1.58 m), upright phone 390x780, garage picture, light version, no page errors. Not checked: a real graphics card or phone, how the song sounds. About 140,000 triangles, 0.78 MB plus 0.15 MB of pictures, loaded only when needed; crowd.json grows by 0.09 MB (loads after the start).

## Guesses and gaps
Night lights are borrowed from a photo of another cupcake. The drivers are simple stand-ins. renders/*-PRIVATE.jpg contain other people's photos: never publish, keep out of GitHub.
