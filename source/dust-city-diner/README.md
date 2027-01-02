# Dust City Diner
A trailer with a counter, stools, lamps and a neon sign, after the 2008 diner by David Cole and Michael Brown. Already in `site/` here.

- It stands somewhere else every day, the same spot for everyone, as far as possible from all other art. New art is avoided by itself. It is a surprise, so it isn't on the map or in Find art.
- `source/diner_art.py <site>` adds it to art.js and world.js. The models are `site/models/art/diner*.json`, the pictures `site/tex/diner.webp` (menu and neon) and `diner_wear.webp` (scratches, stains, grain), painted by script.
- `model-source/` builds the model. Wear differs per stool (stools.json). Close up, on computers, the lamp shades and the pitcher are see-through.
- No bikes park around it. Cost up close on a fast graphics card: about 1 ms a frame.
