# Picture quality switch (2026-12-31)
Auto, Low, Medium, High. Computers: "Quality" and an always visible slider left of the camera icon; it shows the chosen level, the other names come with the pointer. Phones: an icon under the weather icons (sideways: left of the sunrise icon) opens the slider. Replaces the Max button and the Resolution row under Advanced.

`python3 install.py <site>`: after start-buttons/cog and, if used, iphone-perf/patch-phone-size-at-start.py, patch-phone-sharp-climb.py and perf/mac-stutter. Works without them. Before or after playa-size/patch-size.py.

| Level | Computer | Phone |
|---|---|---|
| Auto | as before | as before |
| Low | 60% of full size on each side (70% of a point at least), no reflections, softer edges (not with the Mac stutter patch), two cars in detail, lighter fire, simpler far people | 50%, sharpened, no reflections, two cars in detail, lighter fire |
| Medium | full size (up to 1.75), usual effects, fixed | 80%, sharpened, usual effects, fixed |
| High | Max as before | Max as before |

- Shadows and glow stay on Low: they carry the night look and cost only 7 to 8% each.
- A visitor's own choice is remembered (localStorage artcars-quality). After a restart for lack of graphics memory it starts on Auto, and High is forgotten.
- Link: `?quality=low|medium|high`, this visit only. It gives way to Auto when frames stay over 45 ms. High from a link becomes Medium on phones.
- `window.__app.quality`: get(), set(level) for this visit, choose(level) as if the visitor did it, tell() shows the message now.
- Message: one small line without a box, once per visit, only on Auto, only while driving, never while "Loading playa", the guide arrow or the audio hint shows. Computer: under 87% of full size for 10 s. Phones: no message, because a warm phone is slow already and Medium makes it slower (measured in "Stop iPhone crashes while driving": iPhone 18 Pro 31.7 fps at 75%, 35 to 40 at 62.5%). Its link chooses Medium. After 12 s, or a press, it fades and the slider opens for a moment.
- `python3 update.py <site>`: for a site that already has an earlier version of this package.

Checked in software drawing on computer 1100x640 and phone 390x760 and 760x360: all levels, message conditions, remembering, link. Installs into live-next/8-side-view and try-out/site. Not checked: speed of the levels, real Mac or iPhone.
- Auto shows the level it comes closest to with a small dot and a faint name. nearLevel() in app.js: computers Low under 80% of full size or without glow, High with the extras of a fast computer, otherwise Medium; phones Low under 65%, Medium under 90%, High above. Changes only after 2 s. No hint on phones: Auto always draws 62.5% there, sharpened (patch-phone-sharp-climb.py was dropped).
- Phone icon: a gauge with A, L, M or H in light blue. Other takes: icon-takes.js and pictures/letter-icons.png.
- Touch areas on phones: each level 58x50 to 68x78 points, gauge 40x36 to 68x48, time of day and weather 40x38 to at least 44x44, time slider 28 to 40 high. The slider sits 36 points further left, because the cog covered part of High on the start screen. While it is open the car's name above it is faint and takes no taps. Open 8 s instead of 6. pictures/touch-before-after.png, test: hit.js and tap.js. Computers unchanged.
