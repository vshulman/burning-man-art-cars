# Steering wheels that really turn
Most wheels are modelled leaning under an upright `steer` point, and drive() spun that point around its own upright axis, so the wheel swung like a door.
Run on a site folder, in this order (each stops if its anchor text is missing):
1. `python3 wheel-spin.py <site>`: app.js only. Reads each wheel's own axis from its shape when the car is set up. Fixes 16 cars; Golden Mean and BAAAHS were already right.
2. `python3 wheel-free.py <site>`: app.js and cars.js. Walter's and the rhino's wheels are part of the bodywork and never turned. Cuts them free (new `free` field in cars.js).
No model or texture files change. Applies cleanly to live-next/28-day-dust and to showcase/site (2026-12-31).
Checked in software drawing on the real page: all 20 cars with a wheel. Not checked on a graphics card, phone or Mac.
The race has the same fault; wheel-spin.py also applies to race/site/app.js.
New car: a leaning wheel under `steer`, hub at the point, needs nothing more.
