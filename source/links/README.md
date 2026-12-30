# Links to a scene (?car= ?place= ?time= ?weather= ?drive)
Install: `python3 hook.py <site folder>` once. Adds link.js, patches app.js (6 spots) and index.html (2). Writes nothing unless every spot is found exactly once. What visitors can type: links.md.
- index.html: the early request for golden-mean.json is now made by a small script, only when the address names no car.
- app.js: the first car, time and weather are set before the first picture; the car is moved to its place right after useRig(first), as if it had been driven there.
- A new car or art piece works by its id with no change here. New named spots: PLACES in link.js.
- parkAt() keeps the car clear of world.solid, all art and the other cars' places (gh).
- Checked on showcase/site of 2026-12-30 16:18 UTC: 1292 car/place/mode combinations keep car and camera clear; 9 links opened in a software-rendered browser, computer and phone sizes, no page errors; hosted build with --page art goes through.
