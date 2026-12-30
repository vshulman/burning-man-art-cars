# New dust (kickup.js)
Try it: copy `kickup.js` into a copy of the site folder, then `python3 hook.py <folder>`. It patches app.js only and stops if any line it expects is missing (written against the site of 2026-12-29, 13:00 Pacific, with perf.js).
- One small simulation on the ground around the car plus one low-resolution pass. Pass order: RenderPass, dust (no swap), then fire, bloom, grade. The grade shader lays the dust over the picture.
- `kd.wheel`, `kd.thump` (each kick), `kd.hit` (body scrape, from rig.dig / rig.digAt).
- Styles: 1 Cloud, 2 Skim, 3 Grit, 4 Both (default). hook.py adds "Dust style" to the Performance panel. `kd.q=0` is the Dust off switch.
- The old puffs stay for the smokestack, steam whistle, roll-in and storm.
- Measured on an RTX PRO 4500 at 4x pixel ratio, Robot Heart at night with bass: old dust 10 to 15 ms a frame, new about 1 ms. Not measured on a Mac.
- `record-clip.js` records the clips on a RunPod machine (see ../perf/gpu-bench).

## Scrape dust (scrape_hook.py, 2026-12-29)
`python3 scrape_hook.py <site folder>`: run once, on a copy first. Changes app.js (finer `rig.low` list, `scrape()` replaces the single `dig` puff) and one line of kickup.js (caps grain size near the lens). It stops without writing app.js if any text it expects is missing.
Each corner of the car makes its own puff on contact and a plume while it drags. A corner within about 7 cm at most also counts. The bounce and dip are unchanged.

## Less dust (less_hook.py, 2026-12-29)
`python3 less_hook.py <site folder>`: run once, after scrape_hook.py. Changes app.js and kickup.js; checks every edit before it writes either. Wheel dust now grows with speed, body scrapes scale with how hard they land, bass no longer feeds a moving car's trail, dusty air takes on less, and dust settles sooner.

## Bass dust per car (subs_hook.py, 2026-12-30)
`python3 subs_hook.py <site folder>`: run once. Changes music.js and app.js; checks every edit before it writes either. New `SUBS` table under `SIZE` in music.js, 0 to 1, sets the dust (and After rain puddle rings) each kick lifts. A car that isn't listed lifts none, so a new car with real subwoofers needs a line there. Loudness (`SIZE`) and all other dust are unchanged.

## Bass dust with the sound off (beat_hook.py, 2026-12-30)
`python3 beat_hook.py <site folder>`: run once, after subs_hook.py. Changes app.js and music.js; checks every edit before it writes either. With no music playing (sound off, not started, or audio paused by the phone) dust follows the same clock as the lights. Morning track no longer weakens it. Robot Heart and both Mayan Warriors go from 1 to 1.3. A car with speakers on one side lifts 40% on the other.

## Dust behind the other cars (others_hook.py, 2026-12-30)
`python3 others_hook.py <site folder>`: run once. Changes app.js, kickup.js and fx.js; checks every edit before it writes any. The nearest 6 moving cars (3 on touch devices) within 150 m trail dust: under 26 m in the same ground dust as your car (two cars at most), farther out as a few soft puffs. Walking Pod is left out.
Graphics time on an RTX A4000, eight cars circling a parked car (worst case, includes switching the ground dust on): about 0.8 ms on a 12 ms frame at desktop settings, 0.6 ms on 8 ms at phone settings.

## Better dust behind the other cars (ground_hook.py, 2026-12-30, version d, live on driveplaya.com; do not run again)
`python3 ground_hook.py <site folder> a|b|c|d`: replaces what others_hook.py added (works with or without others_off.py; the site must have others_hook.py). Changes app.js, kickup.js and fx.js; checks every edit before it writes any. A 40 m patch of the same simulated dust as your own car follows each of the nearest moving cars (within 115 m), drawn far to near into the same picture, sharing the same shaders. a: no extra patch, only within 26 m of you. b: one car. c: three (one on phones). d: like c, low wisps. Clip: clips/other-cars-choices.mp4.
Extra graphics time on an RTX 4090 (three cars, desktop frame about 7 ms / phone settings about 1.9 ms): a 0.8 / 0.3 (while your own dust isn't out), b 0.2 / 0.1, c 0.35 / 0.27, d 0.3 / 0.25 ms.
others_hook.py's far puffs were rejected (flat sprites with hard edges).

## Soft shadows in the dust (lace_hook.py, 2026-12-30, live, do not run again)
`python3 lace_hook.py <site folder>`: run once, after ground_hook.py. Changes kickup.js; checks every edit before it writes. Thin parts (Lucy's wire frame, railings) printed sharp stripes into the dust, because each step through the dust read the shadow at a single point. Each step now reads three points within 0.8 m, turned step by step. Picture: clips/soft-shadow-before-after.jpg. Graphics time on an RTX A4000, Lucy circling at 16 mph with dust in view: no difference beyond noise (under 0.1 ms on 4 to 10 ms frames, computer and phone settings).
