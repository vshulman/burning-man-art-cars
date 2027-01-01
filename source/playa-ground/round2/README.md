# Playa ground, second round (2027-01-01): "Trails and trodden ground"
Live since 2027-01-01 (option 3). Install once: `python3 options.py <site> 3`, on live-next/34-before-size (then patch-size, portos) or on 34-smoother-and-fox; both give the same files. Changes world.js and tex/ground.webp only, no new files.
- Speed, rented RTX A4000, whole frame, runs taken in turn: about 4 % more than live (computer, 3840x2160: 15.2 to 16.5 ms looking down, 17.0 to 17.0 from high up, 19.3 to 20.2 at night; phone settings, 1950x3500: 12.7 to 13.1, 11.0 to 11.3, 15.3 to 16.1). No real phone or Mac.
- Standard check on 34 passed in software drawing: start, switching cars there and back twice, art tour, computer and phone size.
Why: from a drone's view the live ground repeats in rows.
- options.py <site> <1..4>: run ONCE on a copy. Changes world.js and replaces tex/ground.webp.
  1 Torn pale crust, 2 Churned dust with tracks, 3 Trails and trodden ground, 4 Hardpan and soft drifts.
- churn.py <out>: makes torn.webp (1, 2, 3) and cracks.webp (4) by code only, no photo in them. Needs ../ground.webp.
- How: two maps of the whole playa drawn once at the start with hash noise, in the spare alpha channels; edges and blown dust from hash noise too; close-up picture shifted per zone. No new texture (limit of 16).
- Checked in software drawing: no page errors; day, low sun, sunset, night, after rain, phone size; less frame-to-frame flicker from above than live. NOT checked: a real phone or Mac.
