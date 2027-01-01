# The close 747 no longer shows up in pieces
Install: `python3 whole.py <site>`, undo: `python3 whole.py <site> undo`. Changes one line of art.js. Installs and undoes cleanly on 27-white-cog and 28-before-size. No new files. OK from the owner for the next version, 2026-12-31, 20:22 Pacific.
Pictures: before-after.jpg. The 747 looks the same once everything is loaded.
## What was wrong (live version 27, rented RTX A4000, fresh browser, shader cache off, no ?gate=0)
Time during which parts were missing while the far version was already hidden:
| | as the card is | each shader made to cost 130 ms more, like a Mac's first visit |
|---|---|---|
| driving up, computer | 0 | 0 |
| "Take me there", computer | 0.5 s | 2.0 to 2.1 s |
| "Take me there", phone settings | 0.8 s | over 51 s (end of test) when pressed 1 s after loading |
Cause: as the build thread thought. On a slow phone the 747 also waits behind everything else the page is still building.
## What whole.py does
1. The far version stays until every close part was drawn once. 2. Until then the close parts are not culled, so parts behind the camera don't keep both versions up. 3. Near the 747, the seven parts of the far version go first in the queue.
## With it
Computer, with and without the 130 ms: never in pieces. Phone settings with the 130 ms, 1 s and 20 s after loading: the far version itself is incomplete for 1.2 to 1.5 s right after the jump (without step 3: 4 to 39 s), then whole. The close version may take longer than 30 s to take over there; the far one shows meanwhile. No flicker in the pictures while both are up, day and night.
Checked: looking away after the jump (finishes too), driving up at night, leaving and coming back twice on phone and computer settings, hosting/back.mjs 3,21,3: no errors. Price: during those first seconds both versions are drawn. Not tried on a real phone or Mac.
Other art close-ups use the same loader and were not measured.
Test: parts.js pc|phone take|drive|away|leave <wait s> <hour> <name>, VER=folder, SLOW=ms per shader, LEN=ms.
