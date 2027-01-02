# Driving together
Share a link (`/ride/<code>`) and up to 8 people are on one playa, each in a car of their own or riding along.

What people can do: pick an art piece in Find art ("Guide me") or on the large map, and everyone gets the arrow. The one who has been driving longest picks the music with the turntable beside the cog. Talk (off until pressed, and End call lets go of the microphone), ride along, or leave the group with a press on your own row.

Who opens a ride link stays on the loading screen until they sit beside their friend or choose "Drive your own car". The start screen comes only when nobody is there, the group is full or the connection fails. In a group everyone has the same clock for the cars' light programs, the same clouds and the same moon.

- `worker.js`: a Cloudflare Worker with one Durable Object, "Room", per link. It passes on who is in which car, where the cars are, and voice. Nobody sees another player's address. It also answers `/ride/<code>` with a small page that carries the link preview ("Ride with me on the playa", or the driver's name if they gave one) and sends people on to the game. It keeps only the hour, weather, moon, clouds, track and art pick, and wipes them when the last one leaves.
- `site/together.js`: everything on the page. Connection, gliding (150 ms behind), card and tab, marks over the cars, turntable, the question for those who join, riding along.
- `site/voice.js`: 16 kHz voice through the same connection.
- `install.py <site>`: how it was added to version 43, before the size patch. It expects the two files above beside it, runs last, and stops with a message if a place has changed.
- `tests/`: `join.js` (two browsers), `live.js` (keeps browsers open), `track.mjs` (smoothness, no browser), `music-sync.cjs`, `seat.cjs` (seats after a lost connection), `abuse.js` (refusals and limits), `guest.cjs <port> <early|late|own|gone|empty|dead|full|nocar>` (every way a guest can arrive), `ui.js` (pictures of every screen). Run `npx wrangler dev --port 8788` in a folder with `wrangler.jsonc` first. `card/`: bots, speed runs and filming on a computer with a graphics card.

Without the Worker, as with a plain local copy, the page runs as usual, but friends can't connect.

## How it works
- Music: the Worker stamps a pick with its own time, every page measures how far its clock is from the Worker's, and `music.js` (`sync`) works out which beat belongs to now. Measured with two players: within 6 ms.
- The computer of whoever has been here longest steers the self-driving cars for everybody. The next one takes over when they leave.
- The shared art pick is a list (`{t:'art',l:[ids]}`). The arrow goes to the first and moves on when someone arrives.
- After a lost connection, a rider gets back into the same seat. A driver whose car went to their rider comes back beside them. If both were cut off, the rider waits up to 9 s for the driver, then takes the wheel. A silent line is dropped after up to 108 s, because hidden tabs send only about once a minute.

## Hands on the wheel
The page reads the middle, rim and axis of each car's own steering wheel, bends the driver's back just enough to reach, and puts both hands on it. Nothing to set per car, and only for drivers within 40 m of the camera. 23 cars hold a wheel. The others have no wheel in the model, so the hands are relaxed.

## Put it online
See [RIDE-STEPS.md](../hosting/RIDE-STEPS.md).
