# Art round 4: Mariposa and Dream Slide

## Install
1. `python3 art4.py site/art.js site/art.js` on the shared art.js (after round3/art3.py, already in). It stops if a text isn't found exactly once, or if run twice. `site/art.js` here is the result on the shared file of 23:10 UTC.
2. Copy `site/models/art/*.json` (artifact) and `hosted/*.bin` (driveplaya.com, same as round 3).
root.js needs 2 more ground shade slots: 64 are there, 52 used after this.

## Texts
- Mariposa, Christopher Schardt, 2023: "A porch swing beneath a butterfly of 39,000 lights. Swing, and its wings beat."
- Dream Slide, William Nemitoff, 2024: "A unicorn you climb from the inside, then ride its glowing mane back down."

## How they work
- Mariposa: wings (`_1`, the left one is the same mesh mirrored) and swing (`_3`) are separate meshes turned in `update()`. The swing is calm from afar and gets going within about 30 m. Six light scenes of 19 s in `FLY` (shader), `flyC` is the same for lamps and ground.
- Dream Slide: kind `dic` is coated film. Two passes: `film_()` multiplies what is behind by the colour let through, then `dic` adds the mirrored colour, both from the same thin film formula. Bars traced from the maker's side photo.
- Kind `led`: _pack = along, what (0 wing, .33 white panel, .41 lamps in the fold, .5 stem, .75 globe, .875 leaf, 1 petal), length, brightness.
- Size: mariposa 26,600 triangles, 131 KB, far 25 KB. dream-slide 26,500, 289 KB, far 48 KB. No new pictures.

## Checked
Noon, sunset, 21:00, dust, after rain, phone size (5.5 MB of art geometry), cars kept out of all 23, no invalid pixels, near/far change, no page errors. Not timed on a real card, not seen on a real phone.

## Not exact, or left out
- No people on the swing. No music: the real one plays classical, ours has no piece of our own for it yet. Patterns are our own, modelled on photos.
- Tower measures, the lever between swing and wings, and the flowers' exact colours are read from photos. Dream Slide's right side strands and the inside (ladder, platform, globe) are simplified.
- The purple light under the pieces in test pictures comes from the hidden test car.

## Sources
