# Bikes that sit on the ground (2026-12-31)
"either with a tiny bit of dust, or tracks, or marginal amount of bounce". All three are in, each small.

`python3 install.py <site folder>`, once. Checks every spot first, changes nothing if one is missing. Edits night.js and app.js, adds rides.js. Goes in BEFORE playa-size/patch-size.py (after it also works in principle, not tried). Tested on live-next/4-phone-sharp and try-out/site of 2026-12-31, 16:30 UTC, each with patch-size.py after it.

- Tracks: a thin line from each tyre in the page's own track map, patchy, fades with the wind like the cars' tracks. Riders within 95 m (45 on phones).
- Dust: small soft wisps behind the back wheel, more with speed, in turns and over lumps. One draw call; each wisp ends softly at the ground and takes the colour of the lights around it. Within 48 m (22 on phones). None in mud.
- Bounce: usually about 4 mm, up to 24 mm over a lump, nose up or down by up to 1.8 degrees, a slight wobble. The rider moves along.
- Switches: `__app.bikes.jolt`, `.tracks`, `.dust` (0 off, 1 on, dust also in between).
- Parked bikes are unchanged.

Cost, RTX 4090, bikes packed around the car, whole frame off / on: computer Max, 38 bikes: 14.8 / 15.0 ms by day, 17.6 / 18.4 ms at night; phone settings, 14 bikes: 8.7 / 8.5 and 10.8 / 10.8 ms. About the size of the noise. Processor time under 0.1 ms. Dust was somewhat denser during this timing than it is now. No real Mac or iPhone measured. So it is on everywhere, not only on fast machines.
Clip: bikes-now-and-new.mp4 (top now, bottom new). test/: scripts for the rented card.
