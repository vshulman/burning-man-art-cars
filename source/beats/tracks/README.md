# Four tracks, a track button, quieter small cars (2026-12-30)
Hook up: `python3 tracks_patch.py <site>`. It edits music.js, app.js and index.html, and writes nothing if a line it needs has changed. No new files.
- Tracks: own (the car's song), chill (slow sunrise), deep (deep night), bass (heavy bass). Every car plays each one in its own key and tempo.
- Default by the time slider: before 11:00 chill, from 20:36 deep, otherwise own. A pick stays until the visitor steps round to the hour's own track or reloads.
- Button #trk, a note icon left of the time icons: a press plays the next track, shows its name for 2 s, and four dots show which. If music is off, a press turns it on. Key N while driving.
- SIZE in music.js: loudness per car, 1 for the big sound systems, about .5 for the smallest. A new car needs a line there (.68 without one).
- tempo(), punch() and M.mix() now take a track name, not a true/false for morning.
- Tested in software rendering: picking, defaults at sunrise and night, music off and on, no overlap at 1280x720, 390x760 and 844x390. Not tested on a real phone or by ear.
- Samples: track-*.mp3, 12 s each of Robot Heart, El Pulpo Mecanico, Golden Mean, BAAAHS, Axolotl, Mayan Warrior.
