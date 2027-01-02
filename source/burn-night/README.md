# Burn night
Four burns in one night, played live in the game: the Trojan Horse, the Temple of Mazu, the Man, and Embrace at sunrise. The **Burn night** sign on the start screen begins the tour. Nothing is a stored film. The code and its data are in `site/burn/`, and none of it loads before the sign is pressed.

![The four burns on an iPhone 14](four-burns-on-an-iphone-14.jpg)

## What is known and what is guessed
- Trojan Horse (2011): the order of the fire follows a video of the real burn, and the last fall a photo.
- Mazu (2015): the start and the burning roof follow two photos. How and when it falls, and the whirls, are guessed.
- The Man: order and rhythm follow videos of real burns. None shows the fall, so that is guessed.
- Embrace (2014) really burned around 7 in the morning. The order of the falls and the speed of the whirls are guessed.
- The times of day shown on the other drives are guesses.

## Code in site/burn/
- `fire.js` gas and flames, `plume.js` smoke by day, `burn.js` wood piece by piece, `mass.js` and `shade.js` mass and light of the smoke, `sky_fx.js` sparks, fireworks and fireballs.
- `show.js` (horse), `mazu.js`, `manshow.js`, `embrace.js`: what happens when.
- `burntour.js` and `shots.js`: the tour, its drives and cameras. `burnnight.js` puts a burn into the game. `burnload.js` is the loading card, `crew.js` the people around the burn, `firesound.js` the sound.
- `<name>.json` and `<name>.bin`: how each piece falls apart, worked out beforehand with the physics program MuJoCo. `build/build_*.py` make them.
- `calm-pieces.js` holds the music of the tour. `burn-switch.py <site>` is the script that put the sign, the music and the tour into version 41. It expects the `burn` folder beside it.
- `tests/`: `tour.cjs` plays the tour and measures it, `gfilm.cjs` films one shot, `jump.py`, `pops.py` and `proof.py` look for jumps in the motion.

## Speed
On an M1 Mac the burns run at 15 to 19 frames a second on Auto, and at 10 to 13 on Medium. On an iPhone 14 they run at 14 to 15, and the first drive starts about 1 minute 45 seconds after the tap. Phones get a lighter fire by themselves.

## Good to know when changing it
- Own materials must go through `F.o.haze(mat,extra)` with `extra.key`, or the page draws them invisible. An own mesh needs `userData.now=1`, or the page hides it until it has prepared it.
- three.js keeps `geometry._maxInstanceCount` from the first draw. After replacing instance attributes with larger ones, delete it.
- After a long cut the tour waits for the graphics card while the screen is still black.
- Smoke that ends at one height may be hitting the ceiling of its own grid.
- The builder needs full file names in the code (`'burn/man.bin'`), exactly one place that reads a `.bin`, and no `import.meta`.
