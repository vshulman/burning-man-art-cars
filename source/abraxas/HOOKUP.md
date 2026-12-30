# Abraxas, the golden dragon (second version, orange look): how to put it on the page
Replaces the first version, which followed the pale 2015 look. Photos show the later orange one.
If an earlier Abraxas is already on the page, run `python3 source/update.py <site folder>` instead of install.py.

## Install
`python3 source/install.py <site folder>` once, on a copy first (needs Pillow). It finds every line it changes before writing, and writes nothing if one moved. Tested on a fresh copy of showcase/site as of 2026-12-30, 19:18 UTC (with link.js and Share).
It adds: abraxas.js, models/abraxas.json (0.95 MB download), tex/cars/abx_n.webp, a new models/crowd.json with the light versions of all 20 cars, the song `dragon` (with its SIZE and SUBS lines), the cars.js entry before the Golden Mean, and its picture in garage.webp.
**crowd.json was made from the 19 cars on the site at that time.** If a car changed or was added since, run source/far.mjs again (it keeps the dragon's glowing materials) instead of using mine.
Small change in app.js: `jet` in cars.js may now be a number, how far forward a mouth flame leans. jet:1 looks as before.

## Checked (software drawing)
Day, sunset, night, driving, fire from the mouth, computer and phone layout, garage page, no page errors.
Not checked: a real graphics card, a real phone, how the song sounds, the light version seen from afar. 164,000 triangles.

## Guesses and gaps (don't fill in)
- Shape and colour follow a private photo; the front, hands, tail and lamps follow 2017 and 2018 photos of the same orange look. Bunting follows a 2019 photo.
- Red rising sun banner on the side of a private photo: left out. Deck furniture, underside and inside are kept simple, partly guessed.
- No night photo of the orange look: lamps and glowing eyes follow other years.
