# Background loading and starting settings (from the page speed thread)

Base: the site folder as it was with Mister Fusion added. Copy `load.js` into the site, then run `python3 patch.py <site>/` on a copy (it edits app.js, flame.js and perf.js, each replacement must match exactly once). `load.js` is a new file: add it to the publish list.

What changes
- A new car is prepared in small bites between frames, hidden under the ground: decode, textures one per frame, shaders, then shapes. The car joins `rigs` only when all of that is done.
- Shaders are built for the picture the page really draws into. Before, they were built for the screen itself, so they were thrown away and built again in one go when the car first showed.
- `queue()` no longer stops while driving. The nearest car comes first, and it rolls into its place.
- flame.json is decoded and sent to the graphics card in slices too.
- `gauge()` times a few hidden frames before the first picture and picks resolution, cars shown, fire detail and reflections (`setQ`, `lighter`). Anything the visitor clicked in Performance stays as they set it (now stored as `artcars-mine`; the old `artcars-perf` is ignored).
- AutoRes now aims for 30 fps or better instead of 60 (Vlad, 2026-12-29).

If you add a toggle to `PF`, nothing else is needed. `makeRig` no longer fills `r.low`; `ensure` and `boot` do, before the car is used.

## Second patch (after version 1798582633-fa2b)
`python3 patch2.py <site>/` edits app.js and perf.js only. The first measurement came out too careful on a fast card and cars shown / fire detail stayed low. Now they come back by themselves when the page runs smoothly at full resolution, and stop coming back once a step had to be taken back. Automatic resolution also keeps working while cars load.
