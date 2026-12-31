# Far cars that stand on the ground (2026-12-31)
Asked for the art tour: cars away from your own looked "janky, no dust, kinda floaty". Live since 2026-12-31.

## Install
`python3 hook.py <site folder>`, then `python3 devil_hook.py <site folder>` (separate, optional; changes fx.js and app.js), each once, on a copy first. Made against showcase/site of 2026-12-31 06:20 UTC (version 1798697186-8ab6). It edits app.js, kickup.js, root.js, traffic.js and crowd.js, checks every edit first and writes nothing if a line it needs has moved.

## Cause
Detail is measured from your own car, and the tour camera looks far past it. A car more than 26 m from yours on a phone (44 m on a computer) is the light version: it did not sway, only the single nearest one had dust (three on computers), and on phones a moving car cast no shadow beyond 30 m, because the wide shadow was only redrawn for cars on computers.

## What changes
1. Dust: one extra patch of the same simulated dust, 200 m wide (240 on computers), sits ahead of the camera and takes every moving car that has no patch of its own (`kd.wide`, `KickUp.plume`, the end of `othersDust`). About 1 m cells; each car feeds it from its two rear wheels, so it reads as a trail behind the car. `OV.wk` is the amount, `OV.wl` how long it hangs, big cars raise more (`gn`, from the car's `k`), and at low sun it is tinted towards the ground's colour (`uTn`).
2. Shadows: the wide shadow is now two layers. What stands still is drawn only when the sun or the middle moves (`frs`); moving cars are drawn over a copy of it (`cs`), and only the small squares the cars stood on are copied back. So phones get far car shadows, and computers no longer redraw all the art every other frame. If a phone's browser refuses the depth copy, `noCopy` is set once and phones fall back to what they had (no far car shadows); computers fall back to the full redraw.
3. Sway: light versions get the same sway and lean as detailed cars, and all other cars now dip their nose when they brake (`a.rx`, `a.rz` in traffic.js, `Crowd.add` takes them).
4. Max on computers: six cars get their own fine dust patch instead of three, and the shadows of moving cars update every frame instead of every other.
5. For comparing on a real phone: `?wide=0` no far dust, `?farsh=0` no far car shadows on phones.

## Measured
RTX 4090, the test scene (test/stage.js: six cars 30 to 260 m ahead, sunset and night), phone settings 390x844: far dust about 0.1 ms, far car shadows about 0.3 to 0.4 ms, on a 4 to 6 ms frame. The whole frame varies more than that from run to run, so these come from the off-screen passes alone (test/abl4.json). Computer settings: no difference beyond noise; off-screen triangles fall from about 880,000 to 185,000 a frame because the art is no longer redrawn into the wide shadow.
Real iPhone 16, Safari 26.5 (TestingBot, 2026-12-31, test/iphone_blit.py, 12 seconds): copying all or part of a 1024 depth buffer works, no errors, right pixels. That is the one new graphics call. The whole patched page was NOT run on a real iPhone or a Mac: the live site's code is packed, so the patch can't be applied inside the phone's page, and the copy isn't hosted. Its cost on a phone is unmeasured.
The numbers above are from the first round; the trail version adds one more source per car and a finer grid, not re-timed.

## Not done
- Wheels of light versions still don't turn. They are merged into one shape per car; turning them needs the light models rebuilt with the wheels marked (perf/crowd/tools/far.mjs) and a new crowd file.
- Detail and the sharp shadow are still centred on your own car, not on what the camera looks at.
- devil_hook.py: in the tour the dust devil stays at least 55 m from the camera (it slides aside as the camera comes near). Before, the tour car could drive through it and the screen went brown for seconds. Outside the tour nothing changes.
- The page reports a graphics error (1282) after a walk through all modes, with and without this patch.

## Test (test/)
A machine with a graphics card (see ../perf/gpu-bench/README.md; on some machines Chrome needs `--disable-vulkan-surface`, already in run.js). `node run.js <version> phone|desk stage.js <prefix>` with env `AT=14` for a still or `CLIP=16 OUT=name` for frames, `TIME`, `MAXQ=1`. clip.sh makes the side by side film, tourclip.js films the real tour once moving cars are in view (`FIND=2`), regress.js walks through all modes, bench.js with jobs_*.json times it.

## Third round (2026-12-31, about 08:15 UTC)
- The walker that showed as shoes only is not from this patch and is in the live version: one person's far shape is broken in models/people.json. Own small patch: walker/ (README.md there).
- clips/sunset-before-after.mp4 and the two sunset stills were recorded again with the repaired walker in both halves (versions basew and v6 = live files and this patch, each with walker/people.json).
- Turning wheels: own patch in wheels/ (README.md there). crowd.json unchanged.

## Fourth round (2026-12-31, about 09:00 UTC)
- The sunset clip of the third round showed no far dust. Cause: the machine rented for that recording drew no simulated dust at all, in the untouched live version too (its "before" half has no dust behind the nearest car, which the live site always has). Same card and driver as the others; why is not known, the machine is gone. Not a patch or order problem.
- Checked on a fresh machine: 12 cold starts of the staged scene, the far dust simulation starts every time with identical numbers (test/dn.js, test/many.sh); it stays through sunset, night, midday and back to sunset (test/tod.js).
- Final order: hook.py, devil_hook.py, wheels/wheels_hook.py, plus walker/people.json. clips/sunset-before-after.mp4 and the two sunset stills are recorded with exactly that set (right half) against the live files with the walker repair (left half).
- Lesson: before sending a clip, look at the untouched half for the dust the live site has; if it is missing, the machine is at fault.
