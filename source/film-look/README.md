# Film look

Settings has a row "Film look: Off / Portra 400". It is off at first and remembered; `?film` in the address turns it on for one visit.

- `install.py <site>` adds it to a site without it, after the picture button; `undo` as a second word takes it out again. It expects `site/film.js`.
- Colors, curve, grain and the red glow around lamps sit in the last pass that was there already. On enlarged pictures the grain is added in `sharp.js`, after the sharpening. The grain itself is made in code.
- By day the pale ground goes almost gray; low sun and lamps stay warm. With HDR on, a quarter of the extra brightness is left.
- The day look was matched to scanned film. The night look is a guess.
- Cost: about 0.1 ms on 33 million pixels on a fast card. Not measured on a real phone or a Mac.
