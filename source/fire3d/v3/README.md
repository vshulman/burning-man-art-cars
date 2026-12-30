# Fire grades and the speed test (v3)
Base: site folder as of 2:25 PM Pacific 2026-12-29 (flame.js with load.js/unpack/sendVolume). Tested as one patch on that base.
1. Copy `site/flame.js` over the site's flame.js (it is the live file plus `fl.setLevel(n)`; merged with the load.js changes). Copy `site/models/flame-fine.json` (22 MB) into models/. It is fetched only when grade 9 or 10 is chosen or the test is pressed.
2. Run `python3 patch3.py <site folder>` on a copy. It edits app.js and index.html by exact text and stops with ('missing', ...) if a line changed.
   - Performance row "Fire detail" becomes "Fire grade": 3, 5, 6, 7, 8, 9, 10. Default 6 (same cost as the old Medium, new hot-core look), 3 on ?low and when the page lightens itself (setQ('fireq',0) still means lightest).
   - applyQ calls setFire(grade) instead of setting steps and resolution.
   - New button "Test fire speed" in the Performance panel: times whole frames (tick + readPixels) with no fire and with grades 3 to 10 where the visitor stands, prints a table in the panel and copies it. `__app.ftn` shortens it for tests.
Grades: 1 flat card, 2 bare volume, 3 = old Low, 4 = old Medium, 5 = old High, 6 hot core shading, 7 + feathered edges at full resolution, 8 + air glow and heat shimmer, 9 + fine simulation, 10 + inner light, 64 steps.
Fire pass alone, RTX 5090, 1440x900 x1.5, close view, median ms: .03 .04 .08 .11 .37 .10 .39 .40 .78 1.42.
Comparison clip: ten-fires.mp4, ten-fires.jpg.
GPU note: on the 5090 pod headless Chrome fell back to software; headed on Xvfb with --use-angle=vulkan --enable-features=Vulkan and DISPLAY exported before Python starts used the card.

## Fire brightness switch (3:20 PM Pacific 2026-12-29)
Base: the live site with patch3 in (setting called fgrade). Copy `site/flame.js` over the site's flame.js (adds `fl.setBright(b)`), then run `python3 patch4.py <site folder>` on a copy. Adds Performance row "Fire brightness" 1 to 5 (.35 .5 .65 .8 1 of the old strength), default 3. Old look = 5. Checked at grades 5 and 6 with HDR off; HDR on can't be shown on the test machines.
Mac numbers (a Mac laptop, Chrome, El Pulpo Mecanico at night, about 2300 x 1400, two passes): whole frame with no fire 23 to 34 ms; fire adds about 4 to 8 ms at grades 3 and 6, 6 to 17 at grades 5, 7 and 8, 12 to 24 at grade 9, 12 to 22 at grade 10. Passes varied a lot.

## Phones and the fine flame (3:50 PM Pacific 2026-12-29)
A recent iPhone restarted the page at grade 9. Cause by arithmetic, not measured on a phone: the fine flame is 80 x 96 x 96 x 240 = 177 MB raw; while loading the page holds the 22 MB download, the 177 MB unpacked, a 177 MB tiled copy and the 177 MB texture on the graphics chip, about 550 MB on top of the cars. iOS ends pages well before that.
Fix: copy `site/flame.js` (now frees the old flame textures when a new one loads), then `python3 patch5.py <site folder>`. On phones and tablets (user agent, or `?phone` for testing) the Fire grade row stops at 8, setFire never fetches flame-fine.json, and the speed test skips 9 and 10. Tested with ?phone and without.

## Phone sharpness and final defaults (4:05 PM Pacific 2026-12-29)
Feedback from real devices: on laptop and monitor every grade from 5 looks decent; on the iPhone they look bad until 8; brightness 5 is right on both.
Why phones looked bad: the fire's resolution floor was counted against the picture's height, so an upright phone never reached it, and the page there is drawn at 1.25x. Grade 6 marched about 200 rays across the whole screen. Phones (touch = low) also got the coarser 32-cell noise.
Fix in `site/flame.js`: the floor counts the shorter side, the fire may be drawn up to 1.25x finer than the page (`fl.cap`), noise is 48 cells everywhere. On an iPhone grade 6 goes from about 200 to 400 rays across, grade 8 from about 440 to 610. Landscape computers are unchanged unless the page has lowered its own resolution below the floor.
`python3 patch6.py <site folder>`: defaults become grade 8 and brightness 5 on every device; when the page lightens itself the first step goes to grade 6, the second to grade 3. Checked at phone size with ?low&phone in software only, not on a real phone.

## Slow devices keep the look of grade 8 (4:15 PM Pacific 2026-12-29)
Feedback from real devices: on the iPhone 7 and 8 are still the best fires, 8 better; 6 is not good enough there. So the automatic easing no longer changes the grade. `site/flame.js`: when `fl.ease` is set, setLevel keeps the grade's shading, feathered edges, glow and shimmer, and caps steps at 18, rays at .8 of the fire's resolution, scale .7, floor 640 (about 40% of grade 8's cost, by ray and step count, not measured). `python3 patch7.py <site folder>`: lighter() sets fease instead of grade 6, unless the visitor chose a grade themselves; setFire passes it to fl.ease. The Fire grade row keeps showing 8. Checked at phone size in software.
