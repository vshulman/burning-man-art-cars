# The Sleeping Fox, the temple at 12:00 (replaces today's lattice spire)
Live since 2027-01-01. Invented for this game, not a real piece. Light comes from inside through the gaps, and the camera swings clear of the fox. On a real iPhone 14 (two visits each, rough): outside 15.4 and 15.1 fps against 17.2 and 13.9 with the old Temple, inside about 13% slower, no errors.

Install (on a "before-size" copy, newest tested 33-before-size): `python3 pkg/source/add.py <site>`, then playa-size/patch-size.py, then portos/source/install.py. It brings its own models, ground picture and art card.

What changes in the game: art.js (the piece, its light), world.js (spire, its circle and light go), map.js (keeps the Temple's triangle), link.js (place=temple, 38 m out), app.js (the camera tucks in behind the car at the doors and inside; world.swing() turns it around the car when it would stand inside the fox while the car is outside).

Checked: day, sunset, night, inside, from 340 m; in one door and out the other with the Golden Mean, both ways, 0.0 m into the walls; cars taller than 4.9 m (Robot Heart, Mayan Warrior) can't get in; other cars find their way around; about 1,000 simulated seconds of traffic never touched the fox; art tour stops there, never stuck; map, link, art page, caption, computer and phone size; switching cars twice and back.
Speed, RTX 3090, full 2940 x 1680: fox costs about 0.6 ms a frame outside and 1.6 ms inside. Phone settings against today's Temple: outside 0.78 to 0.89 (faster), inside 1.17 to 1.25 with the close-up version, 1.03 before it loads. No real phone or Mac tried. Downloads: far 42 KB, near 0.47 MB, close-up 0.92 MB.
Known: Robot Heart and other tall cars can only look in. One promenade lamp stands in front of the nose seen from straight ahead.

pictures/: night, door, inside-night, inside-day, sunset.
source/: foxgeo.py (shape), build.py hq|near|far|ground (light), pack.py, hpack.mjs, hits.py, piece.py, site.sh (test copy), look.js (pictures), test-with-fox.js (collisions test plus "fox"), clip.js, desk.js, cost-fox.js (speed).
Camera check: `CAR=robot-heart node camt.js`, then `python3 camt.py robot-heart`. Wait until world.solid is filled, or cars drive through everything.
Lesson: with gate.pass=true the fox is missing for half a second while its colors build and its depth is drawn already. That is only the test: appr.js drives up to it the normal way and shows no gap.
Lesson: changed materials are held back by load.js "gate" until built; in test scripts set `(await import('/load.js')).gate.pass=true` or nothing you change shows.
