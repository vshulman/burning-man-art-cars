# Tires sit in the wet ground
`python3 install.py <site>`, once. Already in `site/` here. It needs the new `wear.js` beside it (copy `site/wear.js` here), and patches app.js, mud.js and world.js.
- Only when the playa is wet: wheels sink 8% of their radius (3 to 4 cm), clay climbs unevenly up the tire, and the ground gets a dark damp print with a low lip of clumps and no sky reflection right at the tire. On dry ground nothing sinks.
- Before, the wheels only touched the flat ground and reflections covered the contact shade, so cars seemed to float.
- On dry ground too, the contact shade now sits under the middle of the axles of cars whose axles are off center (`uWh` in world.js: half wheelbase, half track, half tire width, offset).
- Cost on a fast graphics card with a tire filling the picture: 0.1 to 0.2 ms more than the mud alone. Not measured on a Mac or iPhone.
