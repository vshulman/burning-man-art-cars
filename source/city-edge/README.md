# The front of the city
Camps shoulder to shoulder along the Esplanade, where there used to be an invisible wall. Already in `site/` here. None of them is a real camp: they are made up, with no names and no logos.

- `install.sh <site>` adds it to an older version (made for the one with the bicycles), once, before or after the size patch.
- `site/edge.js`: cars turn along the front by themselves or brake softly, people stay out, and the camera looks over the tents. Every street ends in a pickup, barricades and cones.
- Add `?edge=streets` to the address to try another version, where the 17 streets are open at 5 mph. `?edge=old` is the playa without the front.
- `blender/`: `ekit.py` holds the parts, `f1.py` puts each front together, `bk.sh` builds one. They also need `campkit.py`, `campbake.py` and `campack.mjs`, which are not in this repository. So you can read how the fronts are made, but not rebuild them from here.

The light versions of all fronts are one draw call; the full ones appear within 80 m, 30 m on phones. On a rented graphics card the city's edge took 6 to 13 % more graphics time than before. On a real iPhone 14 there was no clear difference, 20 to 24 frames a second either way, and about 10 MB more memory.
