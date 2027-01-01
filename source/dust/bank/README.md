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
