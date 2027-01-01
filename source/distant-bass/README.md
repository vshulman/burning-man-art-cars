# Faint bass in the distance (2026-12-31)
`python3 distant_patch.py <site>` edits music.js and app.js, built on live-next/15c-iphone-bars. Live since 2026-12-31.
- Your own song still always leads. Under it, far cars are heard as muffled drum and bass only, each for 16 to 38 s, then another or silence. Big sound systems carry furthest. Wind makes them swell.
- Two far cars at once on computers, one on phones. Starts once the other cars have loaded; silent in the lineup and with music off.
- Loudness: FAR in music.js (.26). About 13 to 18 dB under the player's own song, by car.
- Cost, measured here while rendering sound only: about 2 points of one processor core on top of 8 with two voices, under 1 with one voice. No new buffers, so no real memory. Not measured on a real iPhone.
- Samples: bass-before.mp3, bass-after.mp3 (Golden Mean by day, then Robot Heart at night), bass-alone.mp3 (only the far bass, real level).
