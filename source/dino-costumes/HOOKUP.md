# People in inflatable dinosaur costumes

Three friends walk the playa by day in inflatable costumes: a ride-on T. rex, a horned dinosaur that covers the whole person and a ride-on raptor.

## Install
`python3 install.py <site folder>`, once, on a before-size folder. Tested on 35-before-size and 36-before-size. It stops without writing if a line is not as expected.
With the fire fans (showcase/fire-fans): fans first, then this one.
Adds costumes.js, models/costumes.json (618 KB packed) and 6 pictures tex/people/dino-*.webp (530 KB). Changes night.js and app.js, plus one line of people.js if the fans are in. Fetched after everything else, so Drive is not held up.

## What it does
- The first walking group of the crowd is always these three. They walk, stop and look at art like everyone, stop longer, and dance at three of four stops. No new people: three of the existing walkers put costumes on.
- Legs and back: the game's recorded steps. Head, neck, jaw, tails, arms, false legs and tutu hang on springs, so they lag, overshoot and wobble.
- Day only: on below 0.60 of the night value, off above 0.75, and only while nobody sees them. Gone when the ground is wet, like the other walkers.
- They keep 2.3 m from each other and about 1.5 m from others, and count as 1.05 m wide for cars and art.
- Riders are the game's own generic people. No face or likeness from the photo.

## Cost
- Three costumes: 37,600 triangles near (within 13 m, phones 6 m), 10,300 farther away. One draw each, plus shadow.
- Rented RTX 3070, 2027-01-01, all three dancing 6 m from the camera, against the same three people in normal clothes: about 1 ms more a frame on a computer (1440x900), within noise at phone settings. No Mac or iPhone measured.
- There 18 s after the page was ready in the normal loading order, no errors.

## Checked (software drawing, and a normal start on the rented card, both with the fire fans in)
- 8 minutes of free walking with 12 cars and all art: no car closer than 6 m, never inside art, no visible jumps.
- 2 x 5 minutes started right beside art: closest 0.75 m from the middle of a costume, no one inside anything.
- Day to night and back, start at night, rain and drying, phone size.

## Guessed
The photo shows only the front: backs, both tails' full length and the feet from behind are guesses.

## Source
source/: shapes.py (the three shapes), grow.py (blown up as cloth in Blender), paint.py, skin.py, pack.py, costume by costume: `grow.py <name>`, `skin.py <name>`, then `pack.py`.
