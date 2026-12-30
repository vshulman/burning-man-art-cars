# Night life: bikes, riders, crowds (night.js)
1. Copy `night.js` into the site folder, then `python3 patch_night.py <site folder>`. It changes one line in world.js (the plain parked bikes are now drawn by night.js; `build()` also returns `bikes`) and four places in app.js (`people()`, `crowd(dt)`, the call after `caption()`, two test handles). It stops with a message if a line it needs has changed, and running it twice is safe.
2. Nothing new to download except night.js itself (about 50 KB, loaded after the first picture). Add it to any list of files to host or preload; do not preload it before the first picture.

## What it does
- 60 riders (20 on phones), 30 people on foot (10), 46 dancers (14), 3 fire spinners (1), one balloon chain, 76 or so parked bikes plus 18 around a sound car that stands still.
- Wheels: 12 pictures (spiral, rainbow, beating heart, star, flames, rings, checkers, confetti, flower, eye, comets, lightning). Strips and wire: 12 patterns.
- A music car (`c.song`, music not muted) that rolls picks up about 21 riders. They ride behind and beside it, and gather round when it has stood still for a second. Read from each rig's root position and rotation, so self-driving cars work without extra code.
- They avoid cars, art and anything in `world.solid` (radius 2.4 to 40 there also counts as a place to visit), and keep the view between camera and car clear. The front of the lineup stays empty.
- Turn off: `life.off = true`. Fewer people: pass `n:{ride,walk,dance,spin}` to `new Life`.
- Cost: about 11 draw calls plus shadows for the nearest ones, no lights, not in layer 1. Light on the ground is one extra draw into GL_'s map.
