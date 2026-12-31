# Approved for the live game, batch 5: Medusa Madness (2015)
- For a site that already has approved-1 to 4. Install once: `sh source/install.sh <site folder>`. Stops without writing if something doesn't fit.
- Changes art.js (her line in PIECES, a mirror material, lamp light stored in the model, two surfaces, calmer flames for her alone) and tour.js (the tour shows her at night). Copies models/, hq/ (surfaces snake and sheet) and art-cards/.
- Also fits a site that changed other lines of art.js since; if a line it needs was changed it names it.
- Tested on a copy of showcase/site as of 21:10 Pacific: pictures by day and night right, I'm Fine and Naga unchanged beside it, no page errors, the art tour stops at her and drives on without a touch. 15 simulated minutes of traffic with 24 cars, no touch.
- Timed on an RTX 4090: 2.0 to 2.3 ms a frame, computer and phone settings alike. No frame over 50 ms while driving up to her with phone settings. No real phone tried.
- Switches no light, castShadow or render target samples while running.
- Gaps: 22 of her 25 snakes could be traced in the photos; the bare mirror face at night is a guess (the night photo shows it under white film); the visitor's car is not in the mirror.
