# Light show for the new Mayan Warrior (Galaxyer)

Install: `python3 patch.py <site folder>`. It checks every line it changes and stops if one moved. Works before or after the beats patch (tested both). It adds galaxyshow.js, edits app.js and cars.js, copies the new model and sets its PACK size (2472506).
The model and the code belong together: this model has no fixed lamps (the code draws the 17 turning ones). It replaces the one in ../galaxyer-back and includes the rebuilt back.

- galaxyshow.js: LOOK is one line per part of the song. show.at = step number freezes the show for a picture (128 steps per part).
- galaxy.py, galaxy_raw.blend, movers.json: model source and lamp positions.
- renders/: made on the page. overview.jpg, left to right: quiet, all lasers, violet, build, drop, dusk.
- Reduced motion slows it and stops the pulsing and chasing.

From photos and video stills: 17 moving lights, eight lasers and one big one (press release); laser places at the diamonds, towers and stage ends; turquoise, blue and violet lasers; starry, white maze, red hull, gold and blue-orange looks; violet outlines when the lasers cut.
Not known, so chosen: the order of the looks, which part of the song gets which, how the lamps move between poses, exact laser positions on the towers, and the pattern of the climbing bars.
