# Hooking up BAAAHS (2013)
Tested 2026-12-29 in a private copy of the shared site files as they stood at about 22:00 UTC: day, dusk, night, all four light programs, lineup, driving, seat view. No script or shader errors. Software rendering only, so frame rate is unmeasured. About 84,000 triangles, 5.9 MB.
## Run this
`python3 source/baaahspatch.py <site folder>` on your copy. It makes seven small edits to app.js and puts the cars.js entry (source/baaahsentry.txt) before `ghost`. It prints anything it could not place and refuses to run twice.
Already in place: `site/baaahs.js` (light programs, materials, eyes and searchlights) and `site/models/baaahs.json`.
## Behaviour
- "Change lights" steps through four programs, which also rotate by themselves. `whistle:[]` in the entry is only there to show that button.
- Eyes are mirrored domes by day and searchlights at night. Parked, the beams wander the sky; driving, they drop to light the road (the crew does both).
- `song:'heart'` is a stand-in.
## Credit
The panel shapes come from the crew's own model, MIT licence, Copyright (c) 2013-2019 BAAAHS. Keep source/data/baaahs-model.LICENSE.txt with it.
## Rebuild
`ship.sh baaahs baaahs` from a real ~/work folder; needs scipy and shapely, and data/baaahs-model.obj.
## Left out, no photo
Right side by day (built from the crew's model only), mirror-ball testicles, tail, roof deck details.
