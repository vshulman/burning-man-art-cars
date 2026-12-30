# Realistic people (2026-12-30)
`bash install.sh <site folder>`, on a copy first. Made for version 1798612856-2d77. New: people.js, models/people.json, tex/people/ (20 files). Changed: night.js (whole file), app.js (one spot in people(), checked by the patch). `?old` in the address keeps the earlier people.
- Ten characters, three levels of detail (about 10,000 to 17,000 triangles within 9 m of the camera, 2,600 within 30 m, 700 beyond; phones 5 m and 15 m). Recorded movement: 3 walks, 7 dances, 3 ways of standing, plus riding worked out from the bike's shape.
- Download: about 3.0 MB for shapes and movement as base64 (2.3 MB as .bin for the hosted site) plus 3.3 MB of pictures, fetched last. If it fails, the earlier people stay.
- Turn off while running: `__app.life.folk=null` (then hide `folk.group`). Force one level: `folk.force=0|1|2`.
- Sources: bodies, skins, hair, most clothes from MakeHuman's CC0 asset packs, made with MPFB in Blender; movement from mocap.cs.cmu.edu (free to use, credit suggested). Goggles, scarves, fur, light strips: our own.
- Rebuild: source/ (make.py builds and bakes one person, clips.py and loops.py the movement, pack.py the files).
- Speed on an RTX A4000 (page speed thread, 2026-12-30, before the cap below): Robot Heart at night 5.4 to 5.9 ms of graphics time, old people 4.5 to 4.8; phone settings 1.5, old 1.3. Not measured on a Mac or iPhone.
- Full detail is capped at the nearest 14 people (`folk.cap`, 8 on phones). Phones shrink the pictures to 512, about 28 MB of graphics memory for all 20 (worked out, not measured).
