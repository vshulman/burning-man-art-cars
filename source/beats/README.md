# A beat for every car (2026-12-29)
All music is written here and synthesized in the browser. No recordings, nothing to license or credit.
Hook up: copy music.js over site/music.js, then `python3 patch.py <site>`. It edits app.js, cars.js and fx.js and stops if a line it needs has changed.
- cars.js: every car gets `song`. A new car needs one too, a key of SONGS in music.js (the notes at the top say how to write one).
- app.js music(): the nearest car plays in full, the next one bleeds in as low bass (computers only; phones hear one car at a time). Each rig has its own uBeat, so lights, speakers and dust follow that car's song, and silent cars pulse at their own tempo.
- Before 11:00 on the time slider every song switches to its morning version at the next bar: 8% slower, soft drum, no claps or build-ups, long chords.
- `punch` in SONGS sets how hard a car shakes and throws dust. Small cars are gentle.
- `forge` is a spare 16th song meant for Valyrian Steel: put song:'forge' in its cars.js entry. It is not in the two samples.
- Other sound sources, such as a camp, can join: push {key, song, d, pan} to the list given to M.mix. Keys must not match a car's index; code after mix reads rigs[M.lead], which is guarded for other keys.
- Listen: beats-evening.mp3 and beats-morning.mp3, 9 s a car, in the order of the car row by year.
Not checked: how it sounds on a real phone or speakers; nobody has listened to it by ear yet, only levels, tempo and notes were checked.
