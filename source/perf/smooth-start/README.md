# Smooth start, sharper Auto, loading percent, "Better with audio" (2026-12-30)
Install once: `python3 install.py <site folder>/`. Every text must be found exactly once or nothing is written; a second run is refused. Checked against showcase/site at 12:01 Pacific, 2026-12-30 (20 cars). It changes app, art, flame, fx, load, people, perf (.js) and index.html. No change to hosting/build.mjs or unpack-hosted.js. Names built at run time must stay in the form 'models/art/'+(x)+'.json'.

## What it does
- The rest of the page (art, light cars, fire, people, realistic people, then detailed cars) arrives one after the other in small bites after the start, instead of side by side. Downloads start while the first shaders build.
- load.js prebuild() waits for all shaders of an object. compileAsync only watched the last of the two views, so the first froze the page. After the start a new shader gets 0.3 s more, because some browsers report it done too early. Anything new in the scene must go through prebuild() before it is shown.
- Cars with the same shader code share one program. Fire data is unzipped in slices.
- Behind the loader everything loaded is drawn once out of sight.
- Auto: phones draw at up to 2x (was 1.25x). Lowest: 75% of full size (1.5x on an iPhone 17 Pro, 1.31x on a 2x laptop, 0.85x on a 1x screen). Never lowers while things load. At the floor and under about 22 fps it gives up reflections, glow, then shadows. Fire stays at 8. 50% is only a manual choice.
- Loading screen: percent, 3 new captions, headphones line. "Better with audio" mid-screen pulses, shrinks into the music icon after 5.5 s; not on the art tour, nor for visitors who turned the sound off.

## Numbers (RTX 3070, first visit, 25 Mbps, shader cache off, about 34 s after the start)
| | load | longest freeze | time lost to frames over 34 ms |
|---|---|---|---|
| Phone (processor halved), before | 5.4 to 5.6 s | 2.3 s | 5.7 to 6.0 s |
| Phone, after | 5.6 s | 0.25 s | 2.3 s |
| Computer, before | 5.2 to 5.4 s | 2.2 to 2.4 s | 4.4 to 4.6 s |
| Computer, after | 4.7 s | 0.2 s | 0.8 s |

"After" is one run each of the final version; earlier versions ran several times. Fire, people and detailed cars finish arriving about 17 to 22 s after the start.
Not tested: a real iPhone or Mac, HDR, phone memory at 2x (estimated 45 MB more). The claude.ai form (json models) was only checked to start, in software.

## The cars-only page (/cars, hosting/live-source, the older code)
It has the same 1.25x phone limit and the same prebuild() flaw, so the same fixes should help. This installer does not fit it.

Scripts: trace2.js (DESK=1 for a computer, CPU=2, MBPS, V=1, PROF=1), links2.js (which shaders block, and on what), eye.js (pictures).
