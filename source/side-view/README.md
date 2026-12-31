# Default driving view on computers: behind the car and off to one side
Live since 2026-12-31.
Install: `python3 side-view.py <site folder>`. Edits app.js and link.js, checks every spot first. All edits fit live-next/5-larger-playa, live-next/4-phone-sharp, try-out/site and showcase/site (2026-12-31, 16:45 UTC). Page tests ran on live-next/5-larger-playa only.
- New view 4, "Default", 0.55 rad (32 degrees) and .09 rad higher (second version; the first was .7 and 0), aims ahead of the car. The start view on computers. The camera button goes on through Showcase, Cinematic, Behind, Driver. Phones: unchanged (start Behind, same four views).
- Also uses it: leaving the art tour, Find art ("Take me there" puts the piece on the open side) and place links with &drive.
- To change the angle: `q:.55` and `up:.09` in app.js, `.55` in link.js.
- One-word names since 2026-12-31. names.py renames them on a site that already has the earlier side-view.py.
Tested in software rendering, low settings: Golden Mean, BAAAHS, La Contessa, Galaxyer, Abraxas (narrow window), Cupcakes and Serpent Twins (trailing cars swing close past the camera in turns), turning, reversing, all views, leaving the tour, four art pieces, Man and Temple links, phone size. No page errors. Not tried on a real Mac.
