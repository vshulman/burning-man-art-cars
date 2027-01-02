# Low, Medium, High and Auto on computers
`python3 install.py <site>` changes app.js, perf.js and flame.js, and `python3 soft.py <site>` after it changes the smooth edges. Each runs once, on version 41. They are already in `site/` here. Phones and tablets are unchanged.
- Low: 60% of the pixels each way, sharpened; simple rain reflections; two cars in detail within 26 m.
- Medium: full resolution and reflections, flames with fewer rays.
- High: everything at its highest.
- Auto: starts on Medium. Above 52 frames a second for a while it goes to High, and leaves it for good once it runs under 24. Under 24 it takes the smallest fire and fewer detailed cars, then simple reflections, then resolution down to 75%. Reflections, glow and shadows go only if it still runs under 20.
- All levels: lamps that don't reach a spot are skipped there. No pixel changes, and an M1 Mac is 4 to 5% faster.
- Smooth edges (soft.py): 2 samples instead of 4 on Auto, Low and Medium; 4 on High and on phones. 9% faster at night on an M1 Mac. When Auto steps up to High on a Mac it keeps 2, so no shaders are built twice.
- `?cheap=0` keeps the full fire and reflections, for comparing.

To check the levels: `node source/hosting/levels.mjs <https address>` picks each one and prints what it sets.
