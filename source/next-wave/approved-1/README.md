# Approved for the live game: Coyote, The Pier and La Llorona, Homouroboros
- Install once: `sh source/install.sh <site folder>`. Changes art.js (3 pieces, their surfaces and lights), traffic.js, map.js, tour.js; copies models/, hq/ (wood, hemp, weave) and art-cards/. It stops without writing art.js if a place doesn't fit. Fits showcase/site as of 2026-12-30, 17:10 Pacific.
- deep.py also frees self-driving cars wedged between the legs of big art, and guards a rare art tour error already in the live game.
- Tested on a copy with only these three: 15 simulated minutes of traffic and of the art tour, page loads, pictures by day and night. Timing on an RTX 4090 (batch of four): +0.1 to 1.7 ms a frame.
- Later batches: art.js can't be patched twice by art5.py. For batch 2 a separate add-on will come, don't run ../source/install.sh on a site that has this.
