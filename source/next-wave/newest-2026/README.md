# Six pieces of 2026
LOOKOUT!, Above and Below, Behind Closed Eyes, Mebuyan Pulse, Mona Moon and Playa Penguins. Already in `site/` here.

`source/install.sh <site> [ids]` adds them to an older version, after [room-for-more](../room-for-more). It expects `models/`, `art-cards/` and `tex/` beside `source/`; those files are in `site/models/art`, `site/art-cards` and `site/tex/hq`.

- `h_*.py` build the models in Blender, `tex6.py` paints the surfaces (no photo pixels), `hpack.mjs` packs them.
- New in art.js: `nb`, lamp light with shadows and bounces, worked out beforehand in Blender and stored per corner (`_night`), so it costs almost nothing. 1: true colors, 2: three groups that change color, 3: true colors that slowly drift. `pd`: how high the wind piles dust against a piece.
- Phones get a lighter close-up of Mebuyan Pulse (`lite:1`, 145k triangles instead of 215k).

## Not in any photo, so guessed or left out
- LOOKOUT!: sizes solved from three photos.
- Above and Below: both homes are empty inside. The order of the beds in the fence is partly free.
- Behind Closed Eyes: the back, and the room inside, are simplified. Night from one dusk photo.
- Mebuyan Pulse: the spheres are empty inside, and the order of the night colors is a guess. No sound.
- Mona Moon: the back, and the strength and color of the floodlights.
- Playa Penguins: the backs of some birds and where exactly the ones at the rim stand. They stay dark at night.
