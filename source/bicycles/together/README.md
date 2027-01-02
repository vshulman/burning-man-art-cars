# Everyone on the bike they like, and googly eyes

`install.py <site>`, after `../with-friends.py` and before the picture button.

- When friends ride together, each further rider gets a copy of the bike: an entry after the normal list in `CARS`, with `of` naming the original. Use `N0`, the length of the normal list, in lists, arrows and counts. Any entry with `bike:` gets this by itself.
- The three nearest friends' bikes beyond the car limit are shown in full detail (one on phones), the rest with the light model.
- About one e-bike in three wears googly eyes (`looks.js`), but only one e-bike per playa. `?eyes=1` always gives them, `?eyes=0` never.
- `tests/` has riders played by stand-ins and by real browser pages. The ones with real pages need the room server from `source/multiplayer/` running locally on port 8788.
