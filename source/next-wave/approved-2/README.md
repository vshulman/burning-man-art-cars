# Approved for the live game, batch 2: Black Rock Bijou (redone), LOVE, The Flybrary, Naga and the Captainess, Baba Yaga's House, Mechan 9
- For a site that already has approved-1. Install once: `sh source/install.sh <site folder>`. Stops without writing if something doesn't fit. Changes art.js (six lines in PIECES) and root.js (ground shade map from 8x8 to 8x12 places: 59 of 64 were taken, six more would overflow and those things would lose their shade). Copies models/, hq/brick, art-cards/.
- Tested on showcase/site as of 18:18 Pacific: 15 simulated minutes each of traffic and art tour with no touch, 65 shade shapes and no "root: full", day and night pictures, no page errors.
- Timed on an RTX 4090 with the pieces filling the view: +0.1 to 0.8 ms a frame on computer settings, +0.4 to 0.9 on phone settings (Naga, Bijou). Close-up models of Naga and Baba Yaga load without a frame over 50 ms. No real phone tried.
- Gaps and guesses: ../README.md
