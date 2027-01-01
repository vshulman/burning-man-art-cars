# New playa ground: cracked crust under loose dust
Live since 2026-12-31 in the mix called Mixed, the default. Install once on a copy: `python3 source/install.py <site>`. It changes world.js and app.js, checks every line first and writes nothing if one moved. Adds tex/ground.webp, deletes tex/playa_c.webp and playa_n.webp.
- Mix: first number of PG in world.js. -2.1 mostly cracked, -0.8 mixed (default), 0.7 mostly dusty.
- The picture is made by source/tex.py (code only, no photo in it): six grey panes, shade and two slopes for crust and for dust. The card sorts them into two textures at the start, so the ground reads as many textures as before plus one noise lookup.
- Dust lies in patches and wind streaks and fills cracks first. Tire tracks still need loose dust (Patchy). Worn ground, mounds of dust and after-rain mode use the new ground too.
- Size: about 440 KB, was 394 KB for the two old pictures.
- Cost, rented RTX A4000, 2 runs each, whole frame: desk day 10.7/10.5 ms before, 10.7/10.9 after; desk night 11.9/11.5 before, 10.9/11.7 after; phone settings day 7.5/7.6 before, 7.7/7.9 after; night 8.6/8.8 before, 8.6/8.5 after. No clear difference. Timed on the first version; the second reads as many textures and has slightly more arithmetic, not timed again. No real Mac or phone tried.
- Motion: 120 frames driving at low sun, software drawing. Flicker for the amount of detail: same as before close by, about a tenth higher in the middle distance.
- Second version (after the coordinator's look): cracks split in stages and end on older ones, no pale rims, stains and crumbs, stronger wind streaks, warmer. tex-first.py is the first one.
- Checked on 30-before-size with Mixed, software drawing, computer and phone size: start, day, low sun, driving, menu, art tour start, car switch there and back twice. No page errors (test/std.js, test/menu.js).

## Varied across the playa
Live since 2026-12-31. `python3 source/around-art.py <site>`, once, after install.py. Changes only world.js. A small map made in code: a little dustier near popular pieces, the Man and the Temple, uneven and off to one side, with slow changes elsewhere. `DUSTY` in world.js holds the strengths and the list of pieces. The map sits in the unused fourth channel of the dust texture, because the ground already uses up to 15 textures and many phones and Macs stop at 16.

## Orange flecks at sunset
Fixed 2026-12-31. `python3 source/low-sun.py <site>`, once, before or after around-art.py, only world.js: the dust's bumps flatten as the sun goes down. Day is unchanged.
