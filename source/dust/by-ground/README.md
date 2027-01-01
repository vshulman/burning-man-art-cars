# Dust that follows the ground (2027-01-01)

`python3 install.py <site>`, once, on a copy that already has the ground "Trails and trodden ground" (made on live-next/36-trodden-ground; the anchors don't depend on patch-size). Checks every spot first. Changes app.js, kickup.js, rides.js; NEW FILE loose.js. It reads the ground's own numbers out of world.js, so install it AFTER any change to the ground; if the ground's formula gets another shape it stops with a message. Turn off on the page: `__app.loose.on=0`.

How: the ground shader draws from two maps of the playa (how dusty, how churned up). The wheels' dust, its grains and the bikes' wisps read the same maps with the same noise, on the graphics card. No new texture in the ground shader, nothing read back.
- Smooth crust: next to nothing. Soft dusty patches: the trail as it is today, same look. Ground churned by feet and tyres counts as 0.75 dusty, as the ground's own shader already has it. That was first built the other way (trodden = packed);
- Map: within 580 m of the Man about 28 % packed, 38 % loose, the rest between; deep playa 54 % packed, 17 % loose.
- Weather, packed to loose, 1 is today's trail: calm .02 to .85, light wind .04 to 1, dust storm .28 to 1.3, after rain none (as before). Numbers in LOOSE (loose.js).
- Bikes raise twice today's wisps on loose ground (today's are hardly visible) and none on crust.
- A scrape of the body still lifts at least half. Dust from the bass is unchanged. Other cars, near and far, follow the ground too: same code.

Cost, RTX 4090: one dust step 0.031 to 0.039 ms before, 0.033 to 0.043 after (about 0.004 ms; there are up to five steps a frame). Whole frames at 3200x1800: 6.5 and 6.6 ms before, 6.6 and 7.7 after; 780x1688: 4.9 and 4.8 before, 5.6 and 4.5 after. The runs differ among themselves more than before from after, so no whole-frame cost could be shown. Not measured on a cheap card, a Mac or a real phone.


Checks, all passed: page loads without shader or page errors (software drawing and RTX 4090); standard check back.py (menu, switching cars twice) at computer and phone size in software drawing; drives by day from the side, above and behind, at night, bikes, four weathers on the 4090; no more flicker than before. Another car's dust: seen in ten stills in software drawing, thin on crust and full on loose ground (my film script did not show the car's body, only its shadow and dust).
Not checked: real Mac or phone, the real low phone settings on a card.
Later the same day, stills in software drawing, no page errors: one minute of the art tour with and without it (test/tour.js, drive, stop at a piece, drive on), a drive with Mayan Warrior, and the package on the denser ground (playa-ground/round2/next-step, options-3-and-5.py with 5, on 35-before-size): installs unchanged, same numbers, dust comes and goes there too.

Fitted to the rougher ground (playa-ground/round3/rough.py), 2027-01-01, about 11:05 Pacific: install AFTER rough.py. That ground reads the dust map 0.13 lower; install.py now reads this out of world.js, and writes the same numbers as before on the older ground. test/cmp.js compares how loose the drawn ground is (its own lines out of world.js) with what the dust asks, in 2 m cells on three 300 m squares: correlation 0.97 to 0.99, mean difference 0.02 to 0.03, no cell with full dust on crust or none on loose ground; as good as on the older ground. One drive looked at in stills: no dust on cracked crust, full on tracked-up ground.
