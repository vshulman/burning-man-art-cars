# Rhino Redemption (2014): how to put it on the page

## Install
`python3 source/install.py <site folder>` once, on a copy first (needs Pillow). It finds every line it changes before writing and writes nothing if one moved. Cars already there are skipped. Tested on a fresh copy of showcase/site, 2026-12-30 16:35 Pacific (22 cars before, 23 after).
It replaces nextcars.js (Walter's lights are in it unchanged), adds models/rhino-redemption.json, pictures in tex/cars, the entry at the end of cars.js, song `charge` with SIZE and SUBS, and its picture in garage.webp.
Then copy site/models/crowd.json over the old one. **It was made from those 22 cars plus the rhino.** If a car changed since, make it again with source/far.mjs. Check that the console does not say "root: full".
Shared-link picture: ../renders/rhino-redemption-link-preview.jpg (1200x630), to be hosting/previews/rhino-redemption.jpg. The car standing behind it is Neverwas Haul. The live rewrite rule needs `rhino-redemption` added once its c/ page answers. `pz:1.2` is set for upright phones.

## Checked (software drawing)
Compared with photos from the same angles; day, sunset, night, driver's seat, driving, back, horn fire, phone layout, garage picture, light version, no page errors. Not checked: a real graphics card or phone, how the song sounds. About 85,000 triangles, 0.65 MB plus about 0.8 MB of pictures, loaded only when needed; crowd.json grows by 0.07 MB (it loads after the start).

## Guesses and gaps
- Back: no photo. Night: no photo, plain warm lamps.
renders/*-PRIVATE.jpg contain other people's photos: never publish, keep out of GitHub.
