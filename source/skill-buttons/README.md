# Skill buttons as real controls
`python3 install.py <site> [undo]`, last of all. Already in `site/` here. It expects `knobs.js` and a `tex/` folder with the nine `knob-*.webp` beside it; they are in `site/` and `site/tex/`.

- Each action gets its control by its wording (`KIND` in knobs.js): fire is a button with a hazard ring, lights or color a knob with bulbs, face a robot face, pellet an arcade button, horn a bulb horn, whistle a steam whistle with a chain, arms or stand a lever, lasers a switch. The Ghost has its own knob. Anything else gets the lever, so a new car needs nothing.
- Every control shows its name, except fire. On computers the key stands under it on masking tape.
- Until its picture is there, or if that fails, the flat button stays. Only the current car's pictures are loaded.
- The pictures come from Blender: `source/k.py`, then `layers.py` and `strip.py`. Moving parts are still layers moved by CSS, so they never stutter with the game.
