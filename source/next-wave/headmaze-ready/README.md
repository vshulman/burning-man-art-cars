# Head Maze (2019), second version, live since 2026-12-31
`sh source/install.sh <site folder>`, once, after paraluna-ready, stone27-ready and sonic-ready. Not before the owner's OK.
- Text (new, for the owner to approve): "A sleeping giant's head, forty feet tall, with a stained glass mind. Doors led into a maze of small rooms inside." Matthew Schultz and The Pier Group, 2019.
- The cloth: about 85 pieces traced by hand from the photos, the rest made up to match (back and crown). Four painted pictures (tex/hm0..3), no photo pixels. The middle and far versions share tex/art_headmaze.webp (123 KB), which loads at the start with the far model (59 KB).
- Sizes: far 6,500 triangles, near 22,700, close-up 82,300 (the first version had up to 170,000).
- Time, RTX A5000, 12 m away: computer settings +0.8 ms (first version +2.7), phone settings +0.3 ms (+0.7). No real phone tried.
- Tested in a copy of the site: 25 minutes of self-driving cars and 150 s of art tour, 0 touches. That run was before the chin and the inner shell were changed; the ground outline and hit circles are the same.
- add.py also repairs a graphics error that is in the live version too: the far Medusa wears the Orb's mirror material and was drawn into the picture that it reads. Now every mesh with that material is hidden while the reflection is drawn.
- Guessed: colours between the extremes of the photos (one is grey-white, one violet, one brown), wrinkles, the cloth at the back and on top, rooms inside. The shape is a little shorter at the nose tip than photo C shows.
- Sources: ../source/headmaze/ (hm2/: tie.py, camC.py, fair.py, mesh.py, patches.py, paint.py, skin.py; then a_headmaze.py).
