# Approved for the live game, batch 3: Uchronia (2006)
- For a site that already has approved-1 (approved-2 before or after it, both work; tested after it). Install once: `sh source/install.sh <site folder>`. Stops without writing if something doesn't fit. Changes art.js (one line in PIECES), root.js (shade map to 8x12 places, if approved-2 hasn't done it) and tour.js (the art tour visits it at night). Copies models/ and art-cards/.
- Tested on showcase/site as of 18:31 Pacific plus approved-2: 15 simulated minutes each of traffic and art tour with no touch, day and night pictures right, no page errors.
- Timed on an RTX 4090 filling the view: +0.8 ms a frame on computer settings, up to +2.0 on phone settings. Close-up loads without a frame over 50 ms. No real phone tried.
