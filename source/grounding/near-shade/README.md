# DECIDED: ship the first, softer version
hook.py is that first version. Install: `python3 hook.py <site folder>`, once. Checked on a copy of showcase/site 1798685135-87e5: installs, syntax fine.
A stronger one was made and turned down: hook-stronger.py, picture stronger.jpg (right column). Don't install it.

Below: notes of the first version, how it works still holds.

# Firmer shade under the nearest cars
Install once: `python3 hook.py <site folder>`. Changes app.js, root.js, world.js, and one line in nextcars.js if the cupcakes are already there. Writes nothing if a line moved. Same result for the shared code before or after next-cars/ship-cupcake-cars/source/install.py; if it runs before, the cupcakes keep their own drawn patches (fine to look at).

Measured: wheels or feet of all 24 cars (cupcakes included) and all 23 artworks come within 3 cm of the ground, so nothing hangs in the air. The one exception by design is the balloon.
Cause: the four cars nearest the camera only got a plain box of shade, while far cars got one made from their real shape. Parts that follow a car on their own (cupcakes) got none.
Now: near cars have the real-shape shade too (70%), the contact line is firmer for cars and art, and `r.loose=[objects]` on a rig gives each part its own. Parts with the same `userData.shade` share one picture. Room for 96 shapes instead of 64 (57 used with the cupcakes).

Cost (RTX 4090, enlarged picture, paired medians): 0.2 ms of 6 to 8 ms on computer settings, 0.1 ms of 3.5 to 4.7 on phone settings. About 11 MB more graphics memory on computers, 3 on phones (calculated).
Looked at: cupcakes, Bull, Walter, Rhino, Abraxas, Golden Mean, Robot Heart, Sepia Lux, Don't Panic by day; some at sunset, night and with phone settings; Mariposa, Dream Slide, Embrace, Tree, red hood at noon with a slightly stronger setting. Not looked at: after rain with this change, driving, a real Mac or phone.
