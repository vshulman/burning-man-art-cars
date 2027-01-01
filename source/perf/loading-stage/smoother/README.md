# Smoother picture while "Loading playa..." shows (second version, 2026-12-31, 15:50 Pacific)
Live since 2027-01-01, together with no-check.py.

`python3 install.py <site> [undo]`, then playa-size/patch-size.py last. 22 edits in load.js, art.js, root.js, app.js, ahead.js, tracks.js, runway.js; writes nothing if a line moved; undo checked byte for byte. Installs on live-next/14-before-size and try-out/site, before or after night-start/start-art.py, same result.

What it does:
- Colored light of Dream Slide and Space Whale, long shadows of distant things, wind on the tracks: shaders are built in the background first (`later()` in load.js). Before, the first draw waited for the whole shader queue. Sonic Runway: `visible` was undefined until ready, and three.js draws undefined.
- After each new thing during the caption a pause of 0.4 times what it cost. A whole pause was smoother still, but cars and people came 12 s later.
- Fix (the live version has this fault too): what a piece needs in order to appear moves up even if it is already built or if forty others are open. Before, it could wait behind 100 less important things, and distant art stopped arriving for 10 to 30 s.
- Fix (live too): the people's 130 or so shader jobs go to the bottom of the queue, not on top of everything.
- The fire's three shaders skip the queue: the Fire button is ready about 0.3 s after an immediate Drive (version 14: 0.9 and 12 s).
- prebuild() gives up after 30 s instead of 9, and no longer waits for a shader that was thrown away.
Off, same build: ?late=0 (the first and fourth, and 9 s again), ?pace=full (the second). The third stays on: for a true "before" use version 14.

Rented card made to behave like a slow Mac (tests/like-a-mac.js: MAC=1 QMS=150 STALL=100), final build, two pairs on the same card with the same seeds, seconds after Drive:
| | version 14 | with this |
|---|---|---|
| Drive after 1 s: all distant art | 37, 16 | 12, 10 |
| distant cars / people | 46, 50 / 51, over 52 | 42, 41 / 46, 46 |
| Drive after 6 s: all distant art | 28, 28 | 9, 8 |
| distant cars / people / everything | 32, 32 / 36, 36 / 47, 46 | 31, 31 / 36, 35 / 46, 45 |
| slowest 5 s of the caption | 10, 10 fps | 28, 25 fps |
| longest freeze, first 15 s | 0.6, 0.7 s | 0.2, 0.5 s |
The build before the fire change ran 16 more drives (10 of them with start-art.py): no stuck art, all distant art there 8 to 23 s after Drive. The start screen and the caption take as long as before.
Checked without errors: driving, night, art tour, Max, phone settings, switching to another car and back, same picture at Dream Slide (day, night), Sonic Runway, Space Whale.
Not measured: this second version on a real Mac, real phones, Safari. The first version was: two runs on a Mac in Low Power Mode, longest freeze after a 6 s wait 0.1 to 0.2 instead of 0.4 s.

# 2026-12-31, 23:10 Pacific: second version, smoother loading plus no-check.py
Install on the newest before-size, before patch-size.py: `python3 install.py <site>` and `python3 no-check.py <site>`; undo each with `undo`. Fits 33-before-size, undo gives back every byte.
Why: on the real Mac (set 1, built on 21) the smoother loading alone was no better than the live one, 11.5 against 11.8 s lost in the first minute. With the error log question switched off it was 8.9 s (three runs, 8.9 to 9.0, against six runs, 10.7 to 12.8), freezes over 100 ms 51 against 64, all distant art 26 against 33 s after Drive. During the caption (first 15 s) 2.1 against 2.8 s. Details: ../variants/mac/mac-set1-results.md.
On 33, rented card: no errors by day, at night, in the art tour, on High, with phone settings, with "Take me there"; picture the same. Not run: back.py. Not measured on a Mac on top of 33.
Real iPhone test asked for, with the scripts in test-33/ (car texture names differ from the live ones, swap them). iPhone 14: Fire works before Drive instead of 3 to 11 s after, no smoother otherwise. OK for live everywhere from the owner, 2027-01-01, 4:32 Pacific.
