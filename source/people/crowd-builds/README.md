# Crowds that build up, bikes in piles
`python3 crowd.py <site>`, once, on a version with the livelier dancing and before its size patch. Already in `site/` here. It changes night.js, kin.js, app.js, moves.js, bikes.js and root.js, and runs lamp-shadows.py and bike-levels.py itself. Parts: gather.js (crowds, bikes, fire dancers), odd.js (six odd moves).

## How it works
- People: 62 riders, 10 walkers, 8 dancers on foot, 6 with fire. Phones: 17, 4, 3, 2.
- A crowd (`this.gr` in night.js) belongs to a music car that stands still, or to a fire dancer. Its places are worked out once (`spots`): groups of 1 to 5 friends, close together in front, looser towards the back. Some dance in a ring, some at the back just talk. This follows photos of real crowds.
- It fills up with the time the car is parked: 14% at once, most of it after about two minutes. Up to 42 people at the loudest cars, 28 at the other big ones, 5 to 11 at minor ones, 10 around one fire dancer, 14 around a pair. Phones 11, 9, 3 to 5, 4. At most 64 (phones 14) in all crowds together. When several big music cars stand near, the nearest fills first.
- A rider turns into someone on foot and back. The bike stays behind as an entry of `this.ex` (`r`: its row, -1: empty place), so the number of bikes never changes. Half of the groups park side by side on kickstands, the others lie in heaps, and some stand on saddle and bars.
- When the car drives off, people walk to the nearest free bike and ride away. Some follow the car.
- The strip kept clear in front of the camera only counts within 7.5 m for people walking through. Legs follow the real speed, and whoever gets nowhere for a second stops, so nobody walks in place against a car.
- Lamps of a parked car redraw their shadows with every picture while somebody is in the light (phones every third), or dancers' shadows jump.
- Detailed bikes only within 10 m, a middle shape to 26 m.

## Fire dancers are rare
One act at a time (`life.act`), alone or a pair with fans, only at night and not in rain. It lights up 38 to 75 m away on the side you look to, and ends after 80 to 130 s, later if you stand near. The next comes after 75 to 125 s. For a test: `__app.life.act.k=-1;__app.life.act.t=.1`, then wait a second.

## When you change it
- A leader who stops must raise `a.stand`, or the people walking with them vanish for some seconds. `this.nan` counts people whose place is not a number and must stay 0.
- app.js gives a car a song only when it has a sound system (`c.song`). Minor music cars are known by `c.mus`.
- Speed: 3 to 6% more graphics time with a full crowd in view. On an M1 Mac about the same frame rate as before, up to 4 frames a second less at a bike pile on Auto.
- `tools/`: `stuck.js` counts seconds of walking in place, `spot.js` shows where the crowd stands, `acts.js` counts fire acts, `shadow-check.js` looks at the lamp shadows, `scen.js` has scenes for a film.

Pictures: crowd.jpg and bikes.jpg, both on High.
