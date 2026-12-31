# Sonic Runway (Rob Jensen, Warren Trezevant and team, 2016), live since 2026-12-31
`sh source/install.sh <site folder>`, once, on a site that has Medusa Madness, Paraluna and Stone 27 (tried on that order). It patches art.js, app.js, world.js and tour.js and adds runway.js, five models and the picture for Find art.
- Size: 32 gates, 9.83 m apart, 1,000 feet. The hoop, its cut at the bottom, feet, crates and lamps are measured in photos of 2016 and 2018; the model lines up with the day photo of 2018.
- One named spot in front of the first gate (map, tour, Find art, "Take me there") and four pieces of eight gates without a name. The feet are solid. By the sizes only the smallest car (1 m half width) fits between them, all others drive beside the row; not tried by driving.
- Checked: 10 minutes of 26 self-driving cars, none touched a gate, though none went that far out in that time; the art tour stops there and touches nothing; map, minimap and places come from the named spot.
- Lights (runway.js): what the first gate shows reaches the last one .9 s later, at 343 m/s, as in the real one. With music playing nearby the kick runs down the row, without music a slow beat of its own.
- The glow on the dust is drawn into the page's own picture of light on the ground.
- Position: head at -408,-425, running outwards. `source/place.py x z turn` writes pieces.txt again.
- Download: 667 KB in all before compression, and only when you come near; the far version is 18 KB.
- Speed (RTX 4090 kept at full clock): .08 ms of a 1.17 ms frame by night, .07 by day, .08 on phone settings. No real phone or Mac measured.
- For the list of speed tradeoffs: the light tubes have 132 segments within 26 m (14 m on phones) and 56 beyond, the glow on the dust shows within 90 m of the camera. Undo: `NR` and `d<90` in runway.js.
Gaps:
- The order and timing of the seven light patterns are made up; each follows a photo or a still. How the real ones moved is not known from the photos.
- The base station where people could play their own music is left out: no photo.
- Daytime details come from the 2018 photo; which way it pointed on the playa in 2016 is not known.
- The microphone on the first gate follows the team's description ("mounted to the top of the first gate with some zip ties"), not a photo.
Text (needs the owner's yes): "Thirty-two rings of light, 1,000 feet long. Music played at one end races down them at the speed of sound."
