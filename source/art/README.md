# Real playa art: eight pieces
**Newer: `round2/` holds all 19 pieces and replaces `site/` and `hosted/` here. Read round2/README.md first.**
Files for the page: `site/` (art.js, models/art/, tex/art_d.webp, tex/art_g.webp). For the hosted site the packed models are in `hosted/*.bin` (same names, go in models/art/). `serpent_fire.json` stays plain JSON on both.

## Hookup
1. Copy everything in `site/` over the page.
2. `python patch_art.py <site>/` once. It adds an import, one line in boot (after the first car), one call per frame and a test hook in app.js; in world.js it removes the six generic pieces and leans their bikes on the real ones. It stops if a text it needs has changed. Made against version 1798605673-54b1.

art.js adds by itself: collision circles (world.solid), ground glow (world.lights) and the minimap and blurb entry (world.places: k, x, z, n, by, y, d, r). Names, credits, years, blurbs and positions are in PIECES at the top of art.js. `art.close` is the piece you are next to, or null.

## Cost
All eight: about 2.3 MB of base64 (1.7 MB as .bin) after the first car, one piece at a time. About 197,000 triangles if all were near, 1 to 2 draws per piece. Near version within 80 m (45 m on phones), far version under 4,000 triangles. No lamps added to the scene: light is worked out in the shaders. The Orb redraws one side of its reflection per frame while near, every 12 s when far, and all six sides once after a jump in time.
Measured by the speed thread on an RTX 2000 Ada (1470x840 at 1.75), with / without art: opening view 6.34 / 6.30 ms, beside the Tree 5.0 to 5.5 / 5.0, beside the Orb 4.34 / 4.35. Phone settings with art, camps and 17 cars: 206 MB graphics memory. Not measured on a real phone.

## Checked (software rendering)
Noon, sunset, night, dust, after rain, phone-sized screen; the car is kept out of every piece; no invalid pixels at 21:00. No page errors.

## Guessed, no photo
Night lighting of Big Rig Jig, Church Trap and the Orb (plain lamps at the foot, warm light inside the church). Serpent Mother's exact coil (from several photos; 61 m along the curve, the real one is 51 m). Back sides of the Church Trap and the rocket.
The Space Whale's calf is bare steel, as in the 2016 photos.

## Rebuild
`source/`: `cat names | xargs -P4 -L1 bash one.sh` (needs bpy, Pillow, numpy, and node with @gltf-transform and meshoptimizer; lib.py and textures from showcase/source). Pictures: `shotart.py`, `par.sh`.

## Sources for credits and blurbs
- Serpent Mother: flaminglotus.com/sculptures/serpent-mother (168 ft, buttons, egg)
- Big Rig Jig: mikerossart.net/bigrigjig (two discarded tankers, 42 ft platform)
- Raygun Gothic Rocketship: history.burningman.org 2009 art, and /art-history/civic-arts-program/rgr (40 ft, three chambers). The 2009 list also names John Manyjohns; later pages say "and their crew".
- BELIEVE: history.burningman.org 2013 art; artrail.washoecounty.us/sites/believe.php (birds and Kimpton's father)
- Church Trap: 2013 honorarium guide, history.burningman.org (box trap, pole, rope, working organ)
- The Space Whale: history.burningman.org 2016 art (full scale, credit)
- Tree of Ténéré: journal.burningman.org 2017/06 (four leads, namesake); domusweb.it 2017-09-07 (Studio Drift as design collaborator)
- The Orb: indiegogo page (83 ft 8 in), Burning Man 2018 annual report (84 ft, 1/500,000)
