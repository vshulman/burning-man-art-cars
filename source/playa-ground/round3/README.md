# Matte, rough playa again (2027-01-01)
The last ground looked too shiny: the crust had lost its cracks and grain, so nothing broke up the mirrored streaks of the cars. Fine contrast near Sepia Lux at night 16 % old, 7 % live, 17 % here; Robot Heart 13, 5, 14.
- `python3 rough.py <site>` once, on 36-before-size (or the finished 36). Changes world.js, app.js (one line) and tex/ground.webp. rough.json and cracks.webp (the same picture as site/tex/ground.webp) must lie beside it. Includes ../round2/next-step (denser prints, scuffs), don't install that too.
- Dry: no mirror on the ground at night (app.js no longer draws it), light from a car rakes over the ground. After rain: unchanged, shiny.
- Cost, RTX 3090, ground alone drawn 24 times per reading at 3840x2160 (micro.js): +0.9 to 1.1 % of a frame by day, 0 at night, 0.2 % looking down; two equal copies differ by 0.1 %. The saved mirror picture at night is not counted.
- Looked at: day, low sun, sunset button, night, dawn, from above, after rain, phone size. No page errors. Not done: the full update check, a real phone or Mac.

## Softer in the distance (added after the film, 11:00 Pacific)
Cracks, grain, scuffs and raking light lose up to 40 % where one pixel covers more than 6 to 45 mm of ground. Up close nothing changes. Included in rough.json.
Flicker with the camera's motion taken out (% of brightness), night, middle distance / up close: Sepia Lux old 2.0 / 3.4, filmed 2.5 / 3.5, final 2.3 / 3.5; Robot Heart old 2.1 / 2.8, filmed 2.7 / 3.4, final 2.3 / 3.4. By day the filmed version already equals the old one (1.5 / 1.6 and 1.4 / 1.7). Most of the larger raw frame-to-frame change is real motion of finer detail. Filmed and final in software drawing, old on a card, other spot.
Looked at again in software drawing, no page errors: day, low sun, sunset button, night, dawn, from above. Cost of this step not measured again (a few multiplications).

## Order with other packages
Loose dust covers a little less ground than in 36 (the dust map is read 0.13 lower), trodden places did not move. dust/by-ground/install.py must come AFTER this one, and its version of 10:00 Pacific stops here with "the ground is not the one this was made for": it has to read the -0.13 (fix tested).
