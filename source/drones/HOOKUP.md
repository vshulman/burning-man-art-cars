# Night drone show (drones.js)
1. Copy `drones.js` into the site folder, then `python3 patch_drones.py <site folder>`. It adds one call in app.js's tick (`droneShow(dt);` before `carGlow()`) and one function at the end of app.js. Stops if the line has changed; safe to run twice; works before or after night.js and the art patch.
   Seen while testing: patch_art.py stops if patch_night.py ran first. Run art before night.
2. Nothing else to download. drones.js (about 25 KB) is fetched the first time it gets dark after the page is up. Add it to the list of hosted files; do not preload.

## What it does
- 1,000 drones past the Temple at x -160, z -520 (PAD), 28 to 140 m up, so it fits in the opening view above the car, on a computer and a phone. Off by day.
- Running order in ACTS: grid lights up, four coloured sheets, orb, WELCOME HOME, butterfly, bicycle, 5 MPH, snail, jellyfish, swarm, heart, helix, a figure that burns, SEE YOU IN THE DUST, landing. 5.5 minutes, 35 s on the ground, again.
- Each new shape turns to face where the camera is when the flight starts. Drones on the ground hop over a car that drives through the grid.
- Adds {k:'show', n:'Drone show'} to world.places at night and removes it by day. It has no `by`, `y` or `d`, so the art blurb should skip it (check k=='art').
- Cost: one draw of 1,000 points, plus one of 1,000 small bodies (100 triangles or so each) within 170 m of the grid. About 0.3 ms a frame on the processor in the cloud machine. No lights, no shadows. Not measured on a real card.
- Test: `__app.drones.seek('butterfly', 3)` jumps to a shape. `source/run.js` flies the whole show without a browser and prints speeds and heights.
