# Banks of portable toilets
APPROVED by the owner on a card, 2026-12-31, 17:01 Pacific: "Yes, put them live". LIVE on driveplaya.com since 17:49 Pacific that day, version 24-portos-start-notes.

Seven banks, 204 toilets, scenery only: no caption, no map entry, no new wording. Parked bikes, two light poles per bank with a blue lamp at night. Cars stop at them.

## Install
`python3 source/install.py <site>` after playa-size/patch-size.py. Stops with nothing written if a line has changed. Applies cleanly to live-next/15b-steady-camera, 17-steady-camera and 21-loading-notes-start. Built into 24-portos-start-notes by the build thread.
Adds 5 files (portos.js, tex/portos_a, _b, _a_s, _b_s .webp). The main claude.ai artifact is at its limit of 512 files, so 5 must go there first. Undo: build without this step.

## Places
From the city's published 2026 map data (github.com/burningmantech/innovate-GIS-data, toilets.geojson), 580.5 m = 2,500 ft. Coordinates in portos.js (BANKS) are final, not "size 1".
- Three deep playa banks are really farther out than one can drive, so they stand closer, in the same direction.
- The 3:00 and 9:00 banks moved a few metres to stand clear of the lamps. Banks in the city streets and at 2:00 and 10:00 are left out.
- Nearest waiting art: Mazu 84 m, Stone 27 91 m.

## Cost
- One bank in view, night, 1280x720: 208 draw calls instead of 202, 48,000 more triangles. No measurable difference in frame time, in software drawing. No real phone or Mac was timed.
- On a rented RTX A4000, 2026-12-31, live-next/24-portos-start-notes, bank near the Man (source/tests/card-timing.js):
  - Toilets shown and hidden in turn, every frame: computer settings at 2940x1680 cost 0.1 to 0.3 ms of graphics time by day, 0.2 to 0.6 by night, of 5 to 8 ms. Phone settings at 773x1681: 0.05 to 0.15 ms by day, by night -0.3 to 0.4 (noise).
  - Whole version with against without the package, computer settings: graphics time +0.15 to +0.35 ms standing and by day, +0.8 driving past by night (two of six rounds were high). Whole frame, with the processor: +0.4 to +2.3 ms of 20 to 27, where people and cars also differ between the two.
- Download, last in the background: 312 KB on computers, 110 KB on phones.

## Checked (software drawing)
Day, dusk, night, close up, phone settings; driving into a bank stops the car; switching car and back twice at phone size; no page errors. Self-driving cars, about 15 simulated minutes, three cars loaded: none entered a bank, none got stuck. Art tour runs, but its random routes make before and after hard to compare. Not checked in motion on a real device.
Tests: source/tests (paths point to a scratch folder).

## Guessed or left out
- No night photo of a real bank found. The blue solar lamps come from the event's survival guide text, their look is a guess.
- Backs of the toilets; two rows back to back (worked out from the size of the banks on the map).
- The company's sign is a neutral drawing without its name. Notices, stickers and scribbles are invented and hold no words. Inside of the open doors is plain dark.

## People
The people who already walk around may now choose the front of a bank as a place to go (`spots`, one line in app.js). No extra people. Standing beside the bank near the Man: about 7.5 of 50 on average, before 0.7.
To take a picture with people in it, test with `?gate=0`: otherwise new things wait their turn to be drawn and are missing for many frames.
