# Quieter tire tracks that fade (2026-12-30)
tracks looked like too much, and old ones should vanish quickly in dust. B, patchy, was picked (2026-12-30); it is the default.

Photos: during the event the open playa is pale, worn ground with faint, broken scuffs, no ruts. Clear long bands only show on untouched crust outside the event, and are flat (americansouthwest.net playa-tracks). Deep ruts come from driving on mud.
Before: marks about 1 m wide with raised ridges, never fading, plus 16 old ones drawn at load.

`python3 hook.py`, once, inside the site folder; patches tracks.js, world.js, app.js by anchor and stops before writing if anything doesn't fit. Tested with grounding/site/install.sh and dust/ground-edge/hook.py applied first.
Looks, `tkSet(i)` in app.js; the default is the number in `let tkI=2`: 0 old, 1 A light, 2 B patchy, 3 C barely there.
Seconds to lose two thirds (calm, light wind, dust storm): A 150/80/10, B 45/22/5, C 20/10/3. Nearly gone after about 2.3 times that.
After rain: ruts keep their old width and depth and do not fade. The Walking Pod's footprints fade with the rest.
Cost on an RTX A4000, driving at low sun, 3x pixels: 13.9 ms a frame before, 14.1 / 13.8 / 13.8 for A / B / C, within noise. Phone settings noisy, no added cost seen. No real Mac or phone measured.
