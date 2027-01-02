# Moon phases (2027-01-01)
`python3 install.py <copy of the site>`, once. Works on 35-before-size and on 36-trodden-ground (after the size patch). NEW FILE moon.js; changes sky.js (small spots: moon, stars, Milky Way, night sky brightness, not the clouds), app.js, link.js. index.html stays as it is.

- Phases: none, crescent, half, full. Each sets disc, glow, moonlight and shadows, brightness of the night sky, stars, Milky Way. All numbers are in PHASES in moon.js (lt = strength of the moonlight, lc = its color). Second version, 16:30 UTC: full moon much brighter (1.55) and lower (20 degrees), so the playa is silver with long shadows; no moon is fully dark.
- Place: as over Black Rock City in late August. Evening: crescent and half in the south to southwest (over the city, above the Man seen from the Temple), full moon low in the east. The disc is drawn about twice its real size.
(Later: a gentler full moon that Random no longer picks, see softer-full.)

- Setting: first row in the settings panel, "Moon": Random (default), None, Crescent, Half, Full. Random: a new roll every visit and every time the game goes from day or sunset to night, never the same twice in a row; picking night at night changes nothing. Remembered on the device (artcars-moon, artcars-mine).
- Address: ?moon=none|crescent|half|full. Links made with Share at night carry it.
- Without a moon the moon shadow isn't drawn.
- man-neon/moon.py is replaced by this; don't install both.
- With sunset-sky/install.py: install that one FIRST, then thick cloud passes in front of the moon. Both orders install. Seen together (option 2, on 35) in software drawing: dusk, all phases, sunset.

Checked: on 36 plus this, rented RTX 4090, 19 of 19, no page errors (test/check-on-36.log). AFTER that run the moonlight was made stronger and the disc's edge softer: seen in software drawing only (open playa by Coyote, Robot Heart, start view, phone driving view, no page errors). Needs the normal full check before going live. Setting clicks, nightly change and the phone panel seen in software drawing on 35.
Speed, RTX 4090, full sky at 2880x1800: 0.09 to 0.12 ms, before 0.11 to 0.13. Whole frame 1.7 to 2.5 ms in both. No measurable cost. Real Mac and iPhone not measured.
Third version, 10:05 Pacific: Random instead of a fixed order. Rolls, settings row and switching between times of day seen in software drawing, no page errors. Also installs on 36-before-size plus crowd fix, clear start, VERTICA and sunset sky 1 (run it after the sunset sky, before the size patch).
