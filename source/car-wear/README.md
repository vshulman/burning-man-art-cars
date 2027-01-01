# Dust and mud on the cars. Live since 2027-01-01
Install on a copy: `python3 install.py <site>` (checks every spot first, run once). Made and tested on live-next/34-smoother-and-fox. Adds wear.js, edits only app.js. New file name: wear.js.

- Dust builds up with distance driven (faster in wind-blown dust), on top and low down: visible after about 30 s at full speed, near its limit after 2 to 3 minutes. Stops at wear.max (0.7; 1 hides the snail's copper too much).
- After rain: tires caked in about 10 to 30 s, splashes low on the body near the wheels, and the dust washes off in about 20 s. When it dries the mud turns pale and falls off over a couple of minutes of driving.
- Every car keeps its own wear, the self-driving ones too. Lit parts stay almost clean. All cars start as they look today. A reload starts clean.
- How: four numbers per car into the dust code the cars already had. No new pictures, draws or passes. Wheels get their own copy of each material (same shader and pictures).
- Tuning: the numbers at the top of wear.js. `?wear=dust`, `?wear=mud` or `?wear=all` starts worn, `?wear=0` stops it building up.

Second dust pass (2027-01-01): lighter, gathers in seams and on upward faces, metal keeps its shine, broken edge. The pictures show this version.

Cost, NVIDIA RTX PRO 4500, Robot Heart filling the picture, milliseconds a frame (medians):
phone settings: old 5.6 to 6.4, new clean 5.5 to 5.8, dusty 5.2 to 5.8, muddy 5.9 to 6.1. Computer settings: old 9.2 to 10.1, new 9.3 to 9.9. No difference beyond noise (about 0.5). One more computer pair (new 5.5 to 6.1, old 8.5 to 9.2) is left out: that run had fewer shaders loaded.
Phone settings build 3 more shaders (212 to 215). Not measured: a real Mac or iPhone, loading time.
Checked with this version: day, night with lights on, distant cars (about 52 m), the art tour with a dusty snail (only its opening shot, car standing still). Checked with the first dust version, buildup code unchanged since: 4 minutes of driving with all cars around, no page errors. Seen up close: Robot Heart, Golden Mean, Mister Fusion, The Bull, new Mayan Warrior (the last two with the first version). Not seen: the other cars, a moving art tour.
Not built: scratches and worn edges.
