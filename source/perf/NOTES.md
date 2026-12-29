# Speed edits, written against page version 1798577081-7b29
Apply: copy `perf.js` into the site folder, then `python3 patch.py <site folder>`. It edits app.js, world.js and tracks.js by exact text and stops with an error if any text is missing or found twice.

What changes
- world.js: camps, lamps and art are only drawn into the shadow maps when their shadow can reach the cars (new `world.cast`). Lamp loop skips lamps out of range, and all of them by day. Texture filtering on the ground 12 -> 8, on the noise 2.
- app.js: glow is added in the final pass, not drawn back into the big anti-aliased picture (perf.js `bloomOnly`). `grade.needsSwap=false`, so the composer only ever uses `comp.readBuffer`.
- app.js: on dry ground the reflection is a quarter of the pixels and drawn every other frame. In mud mode it is as before.
- app.js: sun or moon shadow every other frame unless driving. The reflection probe reuses its texture.
- app.js: automatic resolution rewritten (perf.js `AutoRes`). It aimed for 37 fps and could never go back up on a 60 Hz screen.
- tracks.js: the smaller copies of the 4096 track map are rebuilt twice a second, not on every wheel step.

Checked on a real NVIDIA card with the same random numbers, 10 scenes: at most 1.1% of pixels differ visibly (fine ground grain in the rain at sunset), the other nine 0.2% or less.

Measured, before -> after (RTX PRO 4500, 1470x840 at 1.75)
| scene | triangles a frame | draw calls | card time, 8x pixels |
|---|---|---|---|
| lineup, sunset | 2.87M -> 1.24M | 392 -> 201 | 14.8 -> 10.2 ms |
| driving, sunset | 4.59M -> 2.44M | 745 -> 539 | not measured |
| driving, night | 4.44M -> 2.05M | 780 -> 551 | 19.8 -> 16.6 ms |
| lineup, night (8x run) | 4.51M -> 1.89M | 924 -> 555 | 16.8 -> 13.0 ms |

Tried and dropped: redrawing the lamp shadows less often while driving. It made the shadows on the ground jump.
