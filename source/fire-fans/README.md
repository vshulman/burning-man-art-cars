# Dancers with fire fans
Everything runs at about 60% of the first speed (`PACE` and `SPEED` in the last lines of fans.js).
Install: `python3 install.py <site>`, once per copy, before or after patch-size.py. One new file (fans.js, so one more of the 512 an artifact may hold); changes night.js and people.js, stops without writing if a line moved.
Installs on 35-before-size, 35-dust-mud-and-lights and 36-before-size with the same result. Run in the game on 35 and, the slower version, on 36.

What you get: on computers two dancers who mirror each other and one alone, on phones one. The first ones stand 13 to 35 m from where the visit starts. Three wicks a fan, flames that bend along the way the wick took, firelight on the dancer, the wires and the ground. By day they dance with unlit fans; after rain they are gone, like the spinners.
Bodies, faces and clothes are the generic ones already in the game.

The timing below is from before the dance was slowed down; the drawing has not changed since.
Speed, three dancers on against off, rented RTX 5080, 1440x900, two runs of the new version at 3 m: +0.1 and +0.2 ms a whole frame (time on the card itself +0.05 to +0.1). At 10 m and on phone settings (one dancer): within noise, about 0.1 ms. Not measured on a Mac or an iPhone.
The first figure given, 1.4 to 1.7 ms, was a mistake in the test: it moved the dancers 900 m between pictures, and for a moment their flames stretched all that way. The first version costs 0.2 to 0.3 ms when measured properly. Flames now start afresh after such a jump.
Flame steps (`uS` in fans.js): 12 on computers, 18 on the High setting, 9 on phones.

Checked on the card: appear by themselves (computer and phone settings), two cars on and back, day, dusk, night, after rain; no script errors. The graphics warnings seen after a car switch are the same in number without the package.
For the film the dancers were held in place and other cars kept away.
Keeping clear of the head: `clear()` pushes each hand so that the fan goes around the head and body. Over a whole loop, measured from the middle of the head: burning wicks at least 32 cm, wires and hands at least 19 cm. Ruler: source/hd2.py.
Places 6 to 8 of the live poses in people.js; a later package may use 9 and up.
source/: small test stage and m.py (smoothness), card/ (pictures, film, timing on a rented card).
