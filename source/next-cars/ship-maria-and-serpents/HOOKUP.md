# Maria del Camino (2010) and the Serpent Twins (2011): how to put them on the page
Captions:
- "A 1959 El Camino drilled full of holes, riding on excavator tracks. It stands up on its tail."
- "Two 50-foot serpents made from barrels. The black one breathes fire, the white one glows like a rainbow."

## Install (on a copy first; needs Pillow)
1. `python3 source/install.py <site folder>`: checks every line it changes before writing, writes nothing if one moved, skips cars already there. Adds both entries at the end of cars.js, the songs, the garage pictures, two models, 7 pictures in tex/cars, and a new nextcars.js.
2. `python3 source/throw.py <site folder>`: changes flame.js and app.js so a car with `throw:<degrees>` in cars.js shoots its fire ahead. For every other car the added lines do nothing (Abraxas and El Pulpo Mecanico compared before and after). It stops by itself if already installed.
3. Copy site/models/crowd.json over the old one. **Made from the 24 cars on the shared site at 21:04 Pacific plus these two.** If a car changed since, make it again with source/far.mjs.
Tested on a fresh copy of showcase/site of 2026-12-30, 21:04 Pacific: 24 cars before, 26 after. nextcars.js keeps your 18:58 change (shade 'cupcake', r.loose).

Shared-link pictures, 1200x630: ../renders/maria-del-camino-link-preview.jpg and ../renders/serpent-twins-link-preview.jpg, to be hosting/previews/<id>.jpg. The car behind is The Golden Mean in both. The live rewrite rule needs `maria-del-camino` and `serpent-twins` once their c/ pages answer.

## Checked (software drawing)
Day, night, driver's seat, driving, fire at night, upright phone 390x780, garage pictures, no page errors. The cupcakes still look the same. Not checked: a real graphics card or phone, how the songs sound. Loaded only when needed: Maria 0.65 MB plus 0.6 MB of pictures, Serpents 0.94 MB. crowd.json grows by 0.24 MB (loads after the start).

## Guesses and gaps
Maria: parts under the car simplified; the exact wear pattern is made up in the style of the photos. Serpents: the movement and timing of the night colours is guessed.
