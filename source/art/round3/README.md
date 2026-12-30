# Art, round 3: Embrace and Dance Dance Immolation
Made against the shared site/art.js of 2026-12-30, 14:00 Pacific.

## Install
1. `python3 art3.py site/art.js site/art.js`: 16 small replacements, stops without writing if one doesn't fit, refuses a second run. `site/art.js` here is the result, if nothing changed since.
2. Copy `site/models/art/*` (5 files). Hosted site: `hosted/*.bin` in place of the .json models, plus `ddi_fire.json` as it is (like serpent_fire.json).
Nothing else changes. Both arrive through part(), so prebuild(); the new flames hang in the piece the same way as Serpent Mother's.

## The pieces
| | place x, z | radius | detailed | light |
|---|---|---|---|---|
| embrace | -180, -142 | 13 (props to 17) | 28,515 triangles, 364 KB | 2,131, 47 KB |
| dance-dance-immolation | 172, -134 | 8.5 | 20,736 triangles, 118 KB | 2,999, 26 KB |
One draw each, no real lamps, no new pictures. The flames are one more draw, playing the page's own fire. The shared "solid" shader has three additions: gaps that light up from inside, the game on the screen, and drawn wooden strips for the far Embrace.
Each player gets the fire about every 8 seconds, in turn, also by day. The light on the ground and on the suits follows.

## Checked (software rendering)
Day, sunrise, sunset, 21:00, dust, after rain, phone size, change between light and detailed version, cars kept out, no invalid pixels, no page errors. Timed by the speed thread on an RTX 3070 at 21:00: Embrace about 0.2 ms a frame (5%), Dance Dance Immolation at most 0.3 ms with every flame on, phone settings about 0.1 ms or less each, 229 MB of graphics memory; the other pieces cost the same as before. Not checked: a real phone.

## Missing or guessed
- Embrace: the inside (stairs, the two heart chandeliers) is not built, only a warm glow through the gaps.
- Dance Dance Immolation: the operator's table, gas tanks and mesh fence are left out; the game on the screen is our own drawing, not the original; where the towers stood is approximate. Photos are from several years and places.

## Sources
- Embrace: mattschultzart.com/embrace, history.burningman.org 2014
- Dance Dance Immolation: interpretivearson.com/projects/ddi (premiered July 2005; Burning Man 2005, 2006, 2007 and 2013)
