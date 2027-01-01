# Collisions: cars take up their real length and width
Asked by the owner 2026-12-31 as low priority ("weird collisions with objects"). Not OK'd for live yet.
## Install
`python3 install.py <site>` once, on live-next/21-before-size or try-out/site (or later), before or after patch-size.py: same result. It is for versions where the 747 is NOT a car. It stops without writing anything if a line can't be placed. Changes only traffic.js, app.js, doloresaurus.js, night.js. No new files, no downloads, no drawing changes.
## What it does
- traffic.js has HULL: back end, front end and half widths of 29 cars, measured from their models (measure-outlines.js). body(c) turns a line into a row of circles. Used for driving, other cars, people, bikes, parked bikes, Doloresaurus and the RetroMan chase.
- around(world,car) in traffic.js: world.solid, plus the entries of world.roof [x,z,r,free height] that are too low for this car (`tall`). Used for driving and for cars that drive themselves. Without world.roof it is just world.solid. So the parked 747's package must NOT add its own filter in solids() (app.js) and the dodge and push loops (traffic.js) when this is installed.
- Cars that touch each other for 2 s back off and drive away from each other.
- Cars without a line (Cupcake Cars, Serpent Twins) still count as one circle, so their trailing parts can still overlap.
- Cars can pass closer side by side than before. A far car's simple version is hidden only when it really overlaps you.
- A NEW CAR needs a HULL line: run measure-outlines.js and read the numbers.
## Tests (no drawing): SITE=<folder, larger playa> node test.js you|traffic|crowd|tour|chase|parked, CAR=<id> SEED=<n>
On live-next/21 and the try-out:
- Robot Heart driven into cars: 0.0 m, corners 0.2 m (before: up to 2.8). Into art: 0.1 m (before 2.8).
- Traffic, 250 s, 31 cars: overlapping 0 to 1 s in four runs, deepest 0.5 m (before: 13 and 17 s, 2.1 and 2.8 m). Cars drive as much as before.
- Night crowd, 450 s: people, bikes and dinosaur never inside a car.
- parked: with the circles the 747 thread described (not its package): tall cars stay out from under the body to within 0.4 m.
- Art tour, new Mayan Warrior (25 m): stuck once in six runs, at full speed with nothing ahead; the tour skipped on by itself. None in four runs of the old version. Cause not found.
- Time: traffic about 3.3 ms a frame against 2.7 before, in a busy test container; less on a real machine.
- The real parked 747 (next-cars/park-747, installed after this, before patch-size.py), against its model (parked-747-cells.json, made by measure-parked-747.js): node test.js park747drive|park747cars|park747crowd. Robot Heart from 12 sides: 0.3 m at most. Twelve cars sent at it twice: 0.3 m at most, all keep moving. Dinosaur: never in it. People: 0.2% of the time within a step of the main wheels' front edge; six extra small circles bring it to 0.1%.
Not tried on a real phone or Mac. No drawn picture of the dinosaur beside a car.
## Add-on of 2026-12-31: part-cars.py (live since 2026-12-31)
`python3 part-cars.py <site>` once, on a site that already has install.py (live-next/26 or later), before or after patch-size.py: same result. Changes only traffic.js. install.py itself is unchanged.
- Cause of the long contacts: two parked cars that touch were never looked at, and a car backing off kept giving way to the car it was touching, so it crept.
- Now: when both are parked one drives off; a car leaving a touch doesn't stop for the other one; if it is boxed in by a parked car, that one leaves too; and a shove from another car can't push a car into something solid.
- node test.js contact (PAIR=id,id), 240 forced contacts for each pair: with 26, BAAAHS and Titanic's End: 62 lasted over 10 s (all 60 with both parked). With the add-on 0 of 480 over two pairs, longest 9.4 s.
- Traffic, five runs of 250 s: 0 to 1 s of contact. Parked 747: as before, 0.3 m at most. Frame time: no clear difference.
- The 29 s contact itself couldn't be repeated, so this is the likely cause, not a proven one.
