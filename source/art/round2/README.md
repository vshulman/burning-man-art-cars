# Art, round 2: 19 pieces (eight from round 1 plus eleven)

## Install
Copy `site/` over the page (art.js, models/art/, tex/art_*.webp). No change to app.js, world.js or index.html: PIECES, `new Art(...)`, `load`, `update`, `list` and `close` work as before. Keep models/art/serpent_fire.json. For the hosted site use `hosted/*.bin` instead of the .json models (same names).
Each piece is now two files: `<id>_far` (light version, all 19 loaded after the first car, 0.76 MB together) and `<id>` (detailed, loaded on demand). Old files of the same names are replaced; there are 39 files in models/art/.

## Limits built in (this.MAX, NEAR, LOAD, DROP in the Art constructor)
Detailed versions showing at once: 4, phones 2, nearest first, within 80 m of the edge (phones 45). Loaded one at a time from 150 m (phones 80), geometry freed past 230 m (phones 110). Detailed: at most 34,000 triangles, 1 to 2 draws (the Tree of Tenere, from round 1, 49,000). Light: 3,000 or fewer. No lamps, no live reflection besides the Orb's. Materials share seven shader programs. Extra pictures (road signs, cut steel) load with their piece, half size on phones.
Files over 300 KB: rose-wonders 371 KB, black-rock-lighthouse 336 KB, tree-of-tenere 492 KB (packed).
Phone-sized test: 3.9 MB of art geometry with three detailed versions loaded.

## Heaviest places to time (21:00)
1. Beside HYBYCOZO (x -50, z -64): cut steel with holes seen through each other, light pattern on the ground (three 18 m see-through squares, one draw), Pulse & Bloom, Tree and Space Whale in range.
2. In the middle of Pulse & Bloom (58, -46): two-sided petals, BELIEVE and Space Whale near.
3. Beside the lighthouses (254, -196), looking at the Tree House: most triangles, plus the turning beam.

## Positions (x, z), radius
hybycozo -50,-64 7.5 | pulse-and-bloom 58,-46 9.5 | shrumen-lumen -142,-42 7.5 | red-hood 152,-46 2.8 | ursa-mater -34,-168 2.6 | im-fine 62,-196 15.5 | trojan-horse -236,-66 9.5 | steampunk-tree-house 240,-62 5 | black-rock-lighthouse 254,-196 13 | rose-wonders -246,-196 4.8 | looners-balloon 86,-346 9 (its tether ropes reach 30 m; cars pass under the balloon, the last metres of each rope have collision circles)

## Checked (software rendering)
Noon, sunrise, sunset, 21:00, dust, after rain, phone-sized screen, swap between light and detailed version, freeing of far away detailed versions, cars kept out of all 19 pieces, no invalid pixels at 21:00, no page errors. Not checked: a real graphics card, a real phone.

## No blurb
red-hood (a private photo): maker, name and year not found, so it has no text and no name on the map.

## Guessed, no photo
Night light of the red hood, Ursa Mater, I'm Fine, Rose Wonders and the balloon (plain lamps at the foot; burner glow). Back of the red hood, of the bear and of I'm Fine's scaffolding. The lighthouses' exact arrangement and the board pattern by day (only sunset and night photos). The road signs are redrawn from a few close photos, not one by one.

## Sources for credits and blurbs
- Steampunk Tree House: steamtreehouse.com, dogfish.com, history.burningman.org 2007
- Trojan Horse: trojanhorse2011.com/about, evsc.net, journal.burningman.org 2011/08
- Pulse & Bloom: pulsebloom.com/about, ofbrooklyn.com
- HYBYCOZO: americanart.si.edu, Kickstarter page
- The Black Rock Lighthouse Service: history.burningman.org 2016, structuremag.org
- Shrumen Lumen: foldhaus.com, ideo.com
- Ursa Mater: mr-and-mrs-ferguson.com, KQED
- I'm Fine: imfine.ukraine.ua, oleksiysai.com
- Rose Wonders: filoli.org, journal.burningman.org 2025/03
- Balloon: Looners Camp's GoFundMe page, lunarscamp.com, history.burningman.org theme camps 2023

## Rebuild
In `../source/`: `cat names | xargs -P4 -L1 bash one.sh`, then `art2.py art-round1.js art.js`. tex2.py makes the three pictures.
