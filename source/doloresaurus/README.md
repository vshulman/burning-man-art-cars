# Doloresaurus (Trevor Mead's walking dinosaur puppet, built 2023)

- `python3 install.py <site>` once, on top of the current site. Adds doloresaurus.js, a hook in app.js, a dot color in map.js.
- One mesh, about 37,000 triangles (22,000 on phone settings), one draw per view and shadow map, no downloads, no pictures. Not timed on a real card.
- Out when L.night > .25 and the ground is dry. Fetched 2.5 s after the first dark, through prebuild(). Appears out of view, 60 to 115 m ahead.
- walk / look (you stop within about 13 m, slower than 11 mph) / dance (a standing car with music within 17 m). Steps aside for cars; people slide around him.
- Blurb and minimap dot come from `place` in doloresaurus.js (k:'dino').
- Glow: uStr (strips), uIn (inside), .30 in the hook (ground).
- Shape traced from a side-on TV frame; movement from Adafruit, KPIX and Instagram videos.
- Simplified or guessed: the pipe frame inside, the bend of the breast plate, the wearer (plain dark clothes, no face on purpose), footprints as plain ovals. No sound: the real one plays disco and roars.
- source/rec.py steps the real page by hand and saves frames (set `__app.snd.on=false`, otherwise the beat follows the real clock).
