# Sparkle ponies

Five dressed-up people in the crowd: a unicorn in purple sequins, a mirror-tile suit, a silver captain, a rose-gold sequin coat and a rainbow stallion. Manes and tails swing.

- `install.py <site>`, once, adds them to a site that doesn't have them yet. The files it expects are in `site/`: `ponies.js`, `models/ponies.json` and the `pony-*` pictures in `tex/people/`. It checks every line first and writes nothing if one is not as expected.
- Three of them always walk together. One in eight of the other riders, dancers and walkers is a pony, and the same costume is avoided within 30 m. The long coat never rides a bike.
- About 3.5 MB more to load, fetched last.
- Cost: with 21 ponies against the same 21 people in normal clothes, about 0.2 ms a frame on a workstation card, which is within the noise. Not measured on a real phone or a Mac.
- Ponies have 32 numbers a person where the others have 28. Code that reads those numbers must ask the mesh (`mesh._st`). The burn night tour didn't at first; `../live-fixes/after-54/fix.py` repairs that.

`source/kit/` makes them in Blender, with MakeHuman parts through MPFB, and needs `../people/source/`. `source/mini/` is a small page that shows the ponies alone, without the rest of the playa. Both have one working setup's paths in them.

The MakeHuman parts are CC0, except one: the shorts `elvs_crude_bootyshorts`, by Elvaerwyn, are [CC BY](https://static.makehumancommunity.org/assets/assetpacks/underwear02.html) and need a credit.
