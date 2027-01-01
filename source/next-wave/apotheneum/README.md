# Apotheneum (Anthony Fieldman, Mark Slee and team, 2025)
`sh source/install.sh <site folder>`, once, on a before-size site (made and tried on live-next/35-before-size), before playa-size/patch-size.py. It changes art.js and tour.js and adds apotheneum.js, three models and one art card. Blender sources: source/blender/ (hexp.py there is the shared one plus the word "open": a minimum shade for thin steel).

## What it is
A cube of LED nets with a lit cylinder inside. It first stood on the playa in 2025 and again in 2026; it is not in the official list of 2024. Sources: apotheneum.org, mcslee.com, archdaily.com/1034067.

## Measured
- Size from three pictures whose cameras were solved together (off by 2.5 pixels at most): 12.19 m wide, 11.07 m high, inner ring 4.34 m radius.
- Lights: four walls of 50 x 45, a cylinder of 120 x 43, eight doors cut out: 13,280 positions.
- Blue rings: rhythm, ring sizes, flash, break-up and the wavy line on the cylinder follow the video frame by frame.
- The other scenes (magenta clouds, rings on all sides, rainbow with white columns, violet stars, pale colours, orange arcs) each follow a photo or a public clip.

## Made up or missing
- Order and length of the scenes (26 s each).
- The benches outside come from a 2026 photo.
- Missing in the game: people lying on the soft floor, its own sound, the shaking floor.
- Details nobody photographed from close by: speaker backs, cable boxes, feet of the towers.

## How it works, and what it costs
- All lights are one draw of 13,280 points; the pattern is worked out on the graphics chip, nothing is sent per frame. From far away only a quarter of the points is drawn, each four times as strong.
- Models 89 KB, far 29 KB, close-up 236 KB. Three lamps, one light pool on the dust.
- The blue rings are as bright against their own flash as in the video. One soft sheet (this.air) makes the dusty air glow: clearly for the blue rings, as in the video, faintly for the other scenes.
- From 45 m on everything gets brighter, up to 3.4 times at 190 m, so that it shines from far away. That is taste, not measured.
- Near the lights the eye adapts (uX), or the inside would be blinding.
- `window.RT=<seconds>` holds the pattern at a fixed time for test pictures.

## Checked, 2027-01-01
- On 36-before-size with playa-size/patch-size.py and portos on top, all art loaded, at computer and phone size. No page errors. Two console warnings (texture format, UniformsUtils) also show before any art is loaded.
- Time on a rented RTX 3090, 1600 x 1000, night, with the cube hidden and shown (glow sheet included): 2.12 and 2.21 ms from 30 m, 4.13 and 4.73 ms from 12 m, 5.85 and 6.03 ms from 200 m. By day 5.53 and 5.61 ms (before the glow, which is off by day). Shadow and light on the dust stayed on in both, so they are not in the difference. Phone size: no measurable difference (before the glow). No real phone or Mac tried.
- Quality given up for speed: from far away a quarter of the lights is drawn, each four times as strong. To undo: `few=false` in tick().
