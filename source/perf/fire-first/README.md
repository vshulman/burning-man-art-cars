# Fire ready first
On the start screen the Fire button did nothing for about ten seconds.

Cause: the fire's data (5 MB) and shaders came after all distant art and distant cars. The button was there from the start, with nothing to draw.

Install: `python3 install.py <site>` (13 edits in flame.js, app.js, index.html; `undo` takes them out; writes nothing if a line moved). Before playa-size/patch-size.py. Fits the live line (tested on live-next/8-side-view, installs on 8-before-size) and the try-out with before-drive and follow-start. No new words, no change to how the fire looks.

What it does
- The download starts while the start's shaders are built; the fire's three shaders go first after "ready".
- The data is unpacked in a background worker. If the browser refuses one (an artifact page may), the old way in small bites, still first in line.
- Until the first flame can be shown the Fire button is dimmed (40%). Holding it early works: the flame comes by itself.
- The fire's shaders were built for the wrong scene (with the playa's lights), so the first flame had to wait for three others. Fixed in fire0.

Results, rented card, no real iPhone. Phone settings: half processor speed, 25 Mbit. First flame, seconds after the start screen is ready, Drive pressed at once:
| | before | after |
|---|---|---|
| phone settings | 20 | 3 |
| phone settings + imitated slow shaders, with patch-phone-shader-queue.py | 40 | 3 to 5.5 |
| computer, 50 Mbit | 18 | 1.5 |
| phone settings, no worker | 20 | 7 |
Freeze at the first flame with slow shaders: 1.8 s before, 0.06 s after (live line).
Start time unchanged (4.6 s and 4.6 to 4.9 s; computer 3.8 and 3.9 s). Downloaded before ready: phone +0.1 to 0.8 MB, fast connection +2.6 MB (part of the fire's file, no waiting for it).
Distant art is complete about 1 s later. Stutter in the first 20 s: about equal; with slow shaders some of it moves from later into the first 5 s.
Tests: tests/fire.js <build> (env PHONE, CPU, MBPS, QMS, HOLD ms before pressing, NOW=1 without worker).
