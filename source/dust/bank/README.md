# Rolling dust bank as weather (2027-01-01)
A pale bank of dust drifts across the playa with the wind, taller plumes rise from it against blue sky, and art fades in and out as it passes.
- Made and filmed on live-next/36-before-size. Installs before or after the sunset sky package (tried both orders). Changes app.js, fx.js, kickup.js, link.js, adds bank.js.
- Three versions in BANKS in bank.js: 1 Low bank, 2 Bank and plumes (recommended, closest to the clip), 3 Rolling wall.
- Switch on: link `weather=bank` (see link.js for the others) or setAir(4). Button "Rolling dust" in the weather row, between Dust storm and After rain, in index.html (so index.html changes too); checked at 1100x620 and iPhone 14 size in software drawing.
- It passes in about 105 s (version 2), then about 20 s of clear air, then the next one. Another weather switches it off.
- While it is there, the orange dust devil and the old haze sheets fade out. Your own trail and other cars' dust are drawn inside it.
- Second version, after the coordinator's look: the sun's sharp shadows soften with the thickness of the dust around you (bank.shade, only the strength of the main light's shadow, no shader rebuild), the day color is matched to the clip (about 197,191,181 against 193,189,178), brighter toward the sun, thick and thin parts inside, other cars' dust no longer drawn over the bank.
- Second version on an RTX 4090: 0.08 ms, phone settings 0.03 ms, whole frame the same with and without it.
- First version on an RTX PRO 4500, 1280x720: 0.06 to 0.09 ms per frame, phone settings 0.02 to 0.06 ms. The whole frame with and without it differs by less than the noise (about 0.3 ms). NOT measured on a Mac or a real phone.
- Known gaps: at night it hardly shows, it mostly dims lights. The strength of shadows changes for the whole scene at once, by the dust around your car. With the weather off, the picture was not compared pixel by pixel with the live site.
## Woven stripes at night (2027-01-01, 12:05 Pacific)
- Cause: the regular dither in front of the steps, strongest in thin dust about 100 m away. Not the striped lamp columns that night-and-jumps.py fixed.
- `python3 weave.py <site>/bank.js`: run once, after install.py and night-and-jumps.py. Changes bank.js only: an irregular dither, 44 steps instead of 26 (phones 22 instead of 14), the finest wisps fade with distance, two lamp looks per step instead of three.
- Cost on an RTX 4090 at 1280x720: 0.055 to 0.086 ms and 0.073 to 0.10 ms (first number before); phone settings 0.02 to 0.04 ms at most. Not measured on a Mac or phone.

## One combined dust weather (combine.py), in the game since version 39
`python3 combine.py <site>`, once, after weave.py. Replaces "Dust storm" and "Rolling dust" with one button, "Dust storm" (index 2).
- Banks with plumes as before. First plumes about 20 s after the button, the first storm full at about 50 s, then every 3rd bank thickens, for 25 to 30 s. As it thickens the plumes turn tan, denser and taller (uW in bank.js), a little ahead of the storm.
- Old links: weather=dust, dust storm, storm, whiteout start in a thick one; bank, rolling dust, plumes start with a normal bank. New links say weather=bank.
- While it thickens or clears, sky light is made new every 20th frame and reflections every 90th. Every frame cost 4.5 ms extra on an RTX 4090, now about 1 ms (RTX A4000, last version: 0.6 to 1.7 ms while thickening). Not measured on a Mac or phone.
- Changes app.js, bank.js, link.js, sky.js, index.html. share-text.py is not needed with it.
- Film: MX=mix with film.js, NB=3 for a later bank.
