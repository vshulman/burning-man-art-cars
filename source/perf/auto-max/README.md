# Auto graphics and the Max button
Install once, inside the site folder: `python3 perf/auto-max/install.py`. Changes app.js, index.html, perf.js. Every anchor must match exactly once, otherwise it stops before writing. No new files or folders. Do not run twice.

## What it does
- Auto (default): aims for 30 fps or better. Levels in app.js `level(n)`: -1 extras for fast computers (all cars in detail, resolution up to 2x), 0 normal, 1 two cars in detail and fewer rays in the fire (still grade 8), 2 lighter edge smoothing and people simplified sooner, 3 no reflections. It takes level 1 first, then resolution down to about 1x, then levels 2 and 3, then lower resolution. Steps come back when there is room. A slow processor goes straight to 3, because only reflections help it.
- Max (`setMax`): full resolution up to 2x, all cars and people in detail farther out, more art in detail, reflections, shadows, glow, Full wind dust, fire 10 (22 MB more to download). Phones: fire 8, and the picture is capped at 2.4 million pixels. Pressing again goes back to Auto and the visitor's own choices. Not remembered between visits, so a phone that can't take it starts normally.
- HDR is left to its own button.

## Timings (RTX A4000, 2026-12-30, 4480x2520 so the card is the limit)
Night by Robot Heart, 12 to 13 ms a frame: resolution 75% -35%, 50% -57%; all dust off -21%; Full wind dust +12%; edge smoothing 4 to 2 -7%, off -12%; shadows -7%; glow -8%; people none about 0, all in full detail +7%; art about 0; reflections about 0 on the card but -14% processor time.
El Pulpo firing, 20 to 25 ms: no fire -36%; grade 8 with fewer rays -21%; grade 6 -26%; grade 10 +56%.
Repeats vary by about 5%, so treat anything smaller as nothing.
Real driving loop, 1470x840 at 2x: Auto 55 to 60 fps, Max 39 to 52. At 3000x1700 at 2x: Auto 33 to 44, Max 17 to 25.
Not tested on a real Mac or phone. HDR can't be timed in the cloud.
