# Two bicycles to ride
The Beater Bike and the E-Bike. Already in `site/` here. Nobody in particular built them, so they have no year and no credit.

- `install.py <site>` adds them to an older version, once, before the size patch. It calls `round3.py` (detailed riders, LEDs button, flag) at its end. After the riding-together installer, run `with-friends.py <site>`, or a friend's bike gets a second figure on top of its rider. The scripts expect `models/` and `tex/` beside them; those files are in `site/`.
- `new/`: `velo.js` is how they ride (rider, dust, tracks, sounds, the view from the saddle), `rider.js` the two detailed riders, `leds.js` the lights (key B changes colors and patterns).
- `source/`: `bike.py` builds both bikes in Blender, `biketex.py` draws their surfaces by numbers, `far.mjs` makes the simple versions for far away. `source/riders/` dresses, poses and packs the riders. Their bodies come from MakeHuman (CC0).
- `knobs/` draws the bell and the string of lights for the buttons.

Beater: about 9 mph on packed crust, walking pace in soft spots, where the rider stands up on the pedals. E-bike: up to about 26 mph, and its big button is the headlight.

On a rented M1 Mac the bikes cost no frame rate that could be measured (26.5 with, 26.4 without), but there were a few more short stutters in the first half minute. That was before the detailed riders. Not measured on a phone.
