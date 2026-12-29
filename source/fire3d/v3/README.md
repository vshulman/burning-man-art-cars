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
Mac numbers (Apple M5 MacBook Air, Chrome, El Pulpo Mecanico at night, about 2300 x 1400, two passes): whole frame with no fire 23 to 34 ms; fire adds about 4 to 8 ms at grades 3 and 6, 6 to 17 at grades 5, 7 and 8, 12 to 24 at grade 9, 12 to 22 at grade 10. Passes varied a lot.
