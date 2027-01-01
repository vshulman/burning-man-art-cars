# Bikes that hit potholes (2027-01-01, third round)
Single potholes (1) is the default and the one in the game. Replaces ../rough (install one or the other, never both).

`python3 install.py <site folder> [1|2|3]`, once, on a folder without ../rough. Edits night.js, people.js, rides.js, tracks.js, app.js, adds bounce.js. Goes in AFTER playa-ground/round3/rough.py if that is used: it looks at world.js and follows its lower dust map by itself. Run on 36-trodden-ground, 37-new-year-batch and 37 with rough.py; installs on 37-before-size.
1 single potholes, calm in between. 2 choppy ground, no holes. 3 both, harder. Switch while running: `__app.bikes.way` 0 to 3 (0 as live), strengths `__app.feel`.

How: each wheel falls into a hole, hits the far edge, is thrown up a little and settles. The front goes first, the rear 0.24 s later at 4.4 m/s, then the rider's body, then the nod; the bar twitches. Holes lie at fixed spots on trodden and dusty ground only, are drawn into the map of tracks just before a near bike gets there, and give a small puff. Packed crust stays smooth.

Measured in a free stock clip of a real bike on a rough dirt road (pexels.com/video/38683324, Pexels license; it is slowed down, 2.5 times assumed): front wheel 10 mm typical, 20 at most, mostly 4 to 6 times a second, rear follows 0.28 s later. Here on rough ground: front wheel 12 / 10 / 16 mm typical (1 / 2 / 3), deepest drop 47 / 21 / 50 mm.
Cost: the sums for 38 bikes 0.07 / 0.06 / 0.09 ms a frame, 0.03 before. Whole frame on a rented RTX 3090, the live motion / single potholes: computer 38 bikes, day 24.1 / 23.8 ms, night 25.9 / 26.7; phone settings 14 bikes, 12.4 / 10.6 and 14.6 / 13.9. Noise, no clear cost. The live motion here means way 0 in the patched game; the untouched game was not timed beside it.
Full check, 2027-01-01, rented RTX 3090: passed 19 of 19, both sizes, on 37-new-year-batch plus this. Afterwards only changed: a few names on the rider, the holes' darker, sharper edge, and the rougher ground; day, dusk, night, computer and phone size looked at again. So the update's own check still has to run.
Not covered: a real phone or Mac.
In phone tests with ?still the near bikes stay invisible, also without this package: use runl.js (the page runs normally).
