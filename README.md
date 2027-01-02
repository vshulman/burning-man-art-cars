# Art cars of the playa

Thirty-two Burning Man art cars, rebuilt in 3D and set loose on the playa, with sixty-seven real art pieces to find and two bicycles to ride. Walk the lineup by year, look closer, then test drive them through sunrise, dust storms, rain and the lights of the city at night. It all runs in a web browser.

**[Play it at driveplaya.com](https://driveplaya.com)**

An earlier version, with fifteen cars and no art, is at [driveplaya.com/cars](https://driveplaya.com/cars).

![The Golden Mean, a copper snail car, on the playa at dusk](site/poster.webp)

| | |
| --- | --- |
| ![The axolotl breathing fire at night](renders/axolotl-fire.jpg) | ![Mister Fusion lit up at night](renders/mister-fusion-night.jpg) |
| ![Burnstream Point Lighthouse and the Walking Pod](renders/lighthouse-and-walking-pod.jpg) | ![Nine of the art pieces](renders/art-pieces.jpg) |

## Run it

You need Python and a recent browser. The download is about 345 MB and takes about 750 MB on disk.

```sh
git clone --depth 1 -b main https://github.com/vshulman/burning-man-art-cars.git
cd burning-man-art-cars/site
python3 -m http.server 8000
```

Then open http://localhost:8000. There is no build step. three.js and the fonts load from the web, so you need to be online.

A computer with a real graphics card gives the best picture. The page tests your computer at the start and picks settings to fit, and the **Quality** switch lets you choose Low, Medium or High yourself. `source/perf/levels` lists what each level does.

driveplaya.com collects anonymous notes about frame rate, loading time and crashes. [What is in them](source/telemetry/README.md). A copy you run yourself sends nothing.

Want to add a car? Read [how to contribute](CONTRIBUTING.md).

## Drive

| Key | What it does |
| --- | --- |
| Arrow keys or WASD | Drive |
| Left Shift | Handbrake |
| Space | Fire, or whatever the car does best |
| Tab, Shift+Tab | Next and previous car (`]` and `[` work too) |
| C | Change the camera |
| H, L, M, X | Horn, lights, music, lasers |
| N | Next track |
| R | Put the car back |
| Esc | Back to the lineup |
| P | Take a picture |
| B | On a bike: change its lights |

On a phone, use the buttons on screen. **Art tour** drives a car around the art pieces for you, and **Find art** lists them all. **Burn night** takes you through four burns in one night, ending with Embrace at sunrise. It asks a lot of the graphics card.

Seventeen of the pieces and cars give you a foil sticker when you spend a few seconds near them. They go into an album beside the settings cog.

The city starts at the Esplanade with a row of camps. They are made up, not real ones, and its streets are closed to cars.

Cars go up to 30 mph. Settings has a switch that removes the speed limit, and a film look (Portra 400).

On driveplaya.com you can also ride with friends: the car with the plus makes a link, and up to eight people share one playa, each in their own car or riding along. This needs [a small server](source/multiplayer/README.md), so it does not connect in a copy you run yourself.

## The cars and the people who made them

The real cars are the work of these artists and crews. Each link goes to a page about the car.

| Year | Car | Made by |
| --- | --- | --- |
| 2002 | [La Contessa](https://www.core77.com/reactor/burning_man.html) | Simon Cheffins, Greg Jones and about 55 volunteers |
| 2004 | [Cupcake Cars](https://www.atlasobscura.com/articles/muffin-cars) | Lisa Pongrace, Greg Solberg and the Acme Muffineering crew, Berkeley, California |
| 2006 | [Neverwas Haul](https://www.obtainiumworks.net/neverwas-haul) | Shannon O’Hare and the Neverwas crew |
| 2006 | [Abraxas](https://burningman.org/black-rock-city/black-rock-city-2026/2026-mutant-vehicles) | The Abraxas Dragon Team, San Diego |
| 2008 | [The Golden Mean](https://formandreform.com/golden-mean/) | Kyrsten Mate, Jon Sarriugarte and friends |
| 2008 | [Robot Heart](https://www.billboard.com/music/music-news/burning-man-robot-heart-george-mueller-geo-founder-died-9630680) | George Mueller and the Robot Heart crew |
| 2009 | [Walter the Bus](https://journal.burningman.org/2017/07/black-rock-city/participate-in-brc/walter-tribe-carries-the-torch-in-arizona/) | Kirk Strawn and the Walter Tribe, Phoenix, Arizona |
| 2010 | [Maria del Camino](https://boingboing.net/2013/03/16/maria-del-camino-an-art-car-t.html) | Bruce Tomb, San Francisco |
| 2010 | [Gon KiRin](https://www.kayafoundation.org/single-project) | Ryan C. Doyle and Teddy Lo, Detroit, Michigan |
| 2011 | [El Pulpo Mecanico](https://www.elpulpomecanico.com/about.html) | Duane Flatmo and Jerry Kunkel |
| 2011 | [Serpent Twins](https://formandreform.com/serpent-twins/) | Jon Sarriugarte and Kyrsten Mate, Oakland, California |
| 2011 | [The Nautilus](https://fivetoncrane.org/project-item/the-nautilus/) | Sean Orlando, Christopher Bently and Five Ton Crane, Oakland, California |
| 2012 | [Mayan Warrior](https://www.latimes.com/entertainment-arts/story/2025-10-23/from-ashes-to-dust-how-pablo-gonzalez-vargas-and-mayan-warrior-lived-to-fight-another-burning-man) | Pablo González Vargas and a Mexico City crew |
| 2012 | [Mister Fusion](https://journal.burningman.org/2019/07/burning-man-arts/brc-art/the-machine-in-the-man-henry-chang-and-artgineering/) | Henry Chang, Las Vegas |
| 2012 | [Walking Pod](https://www.core77.com/posts/23398/Unknown-Fields-Division-Does-Burning-Man-Walking-Pod-Mechanical-Beest-Vehicle) | Scott Parenteau |
| 2013 | [BAAAHS](https://www.baaahs.org/) | The BAAAHS crew, built at NIMBY in Oakland |
| 2014 | [The Ghost](https://history.burningman.org/brc-history/event-archives/2026-event-archive/2026-mutant-vehicles/) | Matt Theinert and Ghost Frequencies, Tacoma |
| 2014 | [Rhino Redemption](https://makerfaire.com/maker/entry/50860) | Kevin Clark, T.M. Potter and crew, Reared in Steel, Petaluma, California |
| 2015 | [Valyrian Steel](https://journal.burningman.org/2019/07/burning-man-arts/brc-art/the-machine-in-the-man-henry-chang-and-artgineering/) | Henry Chang and Playaworks, Las Vegas |
| 2016 | [¡AXOLOTL! The Earth Guardian](https://axolotlartcar.com/) | La Calaca Village, designed by Elias Cattan and Ludovic Celle |
| 2016 | [Airpusher](https://airpusher.org/) | Airpusher Collective, Richmond, California |
| 2017 | [Burnstream Point Lighthouse](https://burnstreampointlighthouse.com/) | Bruce Reuser, Brad Zanzi and crew |
| 2017 | [Heavy Meta](https://www.heavymeta.ca/) | Marie Poliak, Kevin Bracken and Matt Von Wilde, Toronto, Canada |
| 2022 | [Sepia Lux](https://makezine.com/article/drones-vehicles/cars/sepia-lux-the-illuminated-cuttlefish/) | Bill Kennedy, Brian Willison, Loren Crotty, Skyler Brand and Marilyn Rodriguez |
| 2022 | [El Pulpo Magnifico](https://www.elpulpomecanico.com/about.html) | Duane Flatmo, Jerry Kunkel, Will Startare and crew, Eureka, California |
| 2022 | [Titanic's End](https://titanicsend.com/) | Big Arts Organization, California |
| 2023 | [Lucy EsCarGo](https://history.burningman.org/brc-history/event-archives/2026-event-archive/2026-mutant-vehicles/) | The Preservation Society |
| 2024 | [Mayan Warrior Galaxyer](https://www.latimes.com/entertainment-arts/story/2025-10-23/from-ashes-to-dust-how-pablo-gonzalez-vargas-and-mayan-warrior-lived-to-fight-another-burning-man) | Pablo González Vargas, Álvaro Manzo, Paolo Montiel and Daniel Coello |
| 2025 | [RetroMan](https://www.retroman.build/gallery/) | Zachary Priddy and Arta Razavi, Walnut Creek |
| 2026 | [Don’t Panic](https://history.burningman.org/brc-history/event-archives/2026-event-archive/2026-mutant-vehicles/) | Sergey Nahodi and Dreamery Crew, San Diego |
| 2026 | [The Bull](https://history.burningman.org/brc-history/event-archives/2026-event-archive/2026-mutant-vehicles/) | The Bull Crew, Kerrville, Texas |
| unknown | Rainbow Truck | Maker unknown. Do you know this truck? [Tell us](https://github.com/vshulman/burning-man-art-cars/issues/new) |

The year is the car's first year on the playa where we could find it, and otherwise the year of the earliest dated photos. If you made one of the cars or art pieces here and something is wrong, or you would rather not be included, see [Is this your art?](CONTRIBUTING.md#is-this-your-art).

## The art and the people who made it

| Year | Piece | Made by |
| --- | --- | --- |
| 2003 | Temple of Gravity | Zachary Coffin |
| 2005 | Dance Dance Immolation | Interpretive Arson |
| 2006 | Serpent Mother | Flaming Lotus Girls |
| 2006 | Uchronia | Arne Quinze and Jan Kriekels |
| 2007 | Big Rig Jig | Mike Ross |
| 2007 | Homouroboros | Peter Hudson |
| 2007 | Steampunk Tree House | Sean Orlando and the Five Ton Crane Arts Group |
| 2009 | Raygun Gothic Rocketship | Sean Orlando, Nathaniel Taylor, David Shulman and crew |
| 2010 | Future's Past | Kate Raudenbush |
| 2011 | Aurora | Charles Gadeken |
| 2011 | Charon | Peter Hudson |
| 2011 | Trojan Horse | Douglas Bevans and team |
| 2012 | The Pier and La Llorona | Matthew Schultz and the Pier Group |
| 2013 | BELIEVE | Laura Kimpton and Jeff Schomberg |
| 2013 | Black Rock Bijou | The Bijou Crew |
| 2013 | Church Trap | Rebekah Waites |
| 2013 | Coyote | Bryan Tedrick |
| 2014 | Embrace | Matthew Schultz and The Pier Group |
| 2014 | HYBYCOZO | Yelena Filipchuk and Serge Beaulieu |
| 2014 | Pulse & Bloom | Shilo Shiv Suleman, Saba Ghole, Rohan Dixit and team |
| 2015 | LOVE | Alexander Milov |
| 2015 | Mazu, Goddess of the Empty Sea | Dream Community and The Department of Public Arts |
| 2015 | Medusa Madness | Kevin Clark |
| 2016 | La Victrola | The La Victrola Society |
| 2016 | Lord Snort | Bryan Tedrick |
| 2016 | Mechan 9 | Tyler Fuqua |
| 2016 | Shrumen Lumen | FoldHaus Art Collective |
| 2016 | Sonic Runway | Rob Jensen, Warren Trezevant and team |
| 2016 | The Black Rock Lighthouse Service | Jonny and Max Poynton |
| 2016 | The Space Whale | The Pier Group with Matthew Schultz, Android Jones and Andy Tibbetts |
| 2017 | Phoenicopterus Rex | Josh Zubkoff |
| 2017 | Tree of Ténéré | Zachary Smith, Alexander Green, Mark Slee and Patrick Deegan, with Studio Drift |
| 2017 | Ursa Mater | Mr. and Mrs. Ferguson |
| 2018 | Baba Yaga’s House | Jessi Sprocket Janusee |
| 2018 | Big Imagination's 747 | Big Imagination |
| 2018 | Paraluna | Christopher Schardt |
| 2018 | The Orb | Bjarke Ingels and Jakob Lange |
| 2019 | Head Maze | Matthew Schultz and The Pier Group |
| 2019 | Stone 27 | Benjamin Langholz |
| 2019 | The Flybrary | Christina Sporrong |
| 2022 | Homage to Dalí | Jack Champion |
| 2022 | Petaled Portal | David Oliver and Michelle Stevens |
| 2023 | 1000 & 1 | Tyler FuQua Creations |
| 2023 | Burden of the Beast | Walker Babington |
| 2023 | Chalice to Eleusis | House of Fabl |
| 2023 | Elder Mother | Charles Gadeken |
| 2023 | Hot air balloon | Looners Camp |
| 2023 | Mariposa | Christopher Schardt |
| 2023 | NO DANCING | Cody Smith and Looking Up Arts |
| 2024 | Dream Slide | William Nemitoff |
| 2024 | I’m Fine | Oleksiy Sai, with Vitaliy Deynega and Anatoliy Tapolskyi |
| 2024 | Naga and the Captainess | Cjay Roughgarden, Stephanie Shipman and Jacquelyn Scott |
| 2025 | Apotheneum | Anthony Fieldman, Mark Slee and team |
| 2025 | Moth | Vitalii Kusaiko |
| 2025 | Rose Wonders | Thomas Dambo |
| 2025 | VERTICA | Clayton Blake |
| 2026 | Above and Below | Sean Orlando and team |
| 2026 | Behind Closed Eyes | Spencer Hansen and team |
| 2026 | CORREFOC | Daniel Nebot and Miguel Arraiz |
| 2026 | Eiffela Broken Dream | Philippe Maindron |
| 2026 | LOOKOUT! | Franzi Ponzi and the Homo Erectors |
| 2026 | Mebuyan Pulse | Leeroy New, Luca Parolari and Sherif Koyes |
| 2026 | Mona Moon | Miao He, Ricardo Solar and Bowei Wang |
| 2026 | Playa Penguins | Paula Aranda |
| 2026 | The Gothic Folly | Alex Noerpel and Hunter Keene |
| 2026 | TITANIC | Titanic's End |
| 2026 | ZARVAN | Gazelle Dasti |

One more piece isn't real: The Sleeping Fox, which stands where the Temple would be, was dreamed up for this game.

Look out for the sparkle ponies in the crowd, five people in sequins, mirrors and manes. On dry nights you may also meet Doloresaurus, Trevor Mead's walking dinosaur puppet from 2023. And somewhere in the deep playa, in a new spot every day, is the Dust City Diner (2008), after the one by David Cole and Michael Brown. By day a dust devil may cross your path.

There is also a red hooded figure whose maker we couldn't find. If you know who made it, please open an issue.

## How it works

The cars and art are modeled by Python scripts that run in Blender, so nearly every shape, dent and light is code. The page draws them with [three.js](https://threejs.org). The textures are generated by scripts, the fire comes from a 3D gas simulation, and most of the music is written in code and played live by the browser. Four recorded songs play only on driveplaya.com and are left out here; if you pick one of them in your own copy, the music before it simply goes on.

The whole thing was made with [Claude](https://claude.com/claude-code), from the Blender scripts to the page.

| Folder | Contents |
| --- | --- |
| `site/` | The page. `cars.js` holds each car's story, size, lights and driving feel. |
| `site/models/` | The finished models. Each car's `.json` file holds one compressed `.glb` as text under the key `glb`. |
| `source/` | Blender scripts, one per car, with their textures. Subfolders hold the art, people, night life, music and tests, with their working notes. The short-named scripts are quick tests kept as they were. |
| `blend/` | Blender files made by those scripts. |
| `renders/` | Pictures of the page and the models. |
| `docs/` | [Earlier versions](docs/VERSIONS.md) of the page, and how to run them. |

To get a `.glb` out of a model file (it uses meshopt compression and WebP textures, so open it in a viewer that supports both):

```sh
python3 -c "import json,base64,gzip;open('robot-heart.glb','wb').write(gzip.decompress(base64.b64decode(json.load(open('site/models/robot-heart.json'))['glb'])))"
```

The scripts in `source/` have one working setup's folder paths in them (`~/work`, `~/site`, `~/three`, `~/v`), so adjust those before running them elsewhere.

## License

- **Code:** [MIT](LICENSE). That covers the page, the Blender scripts and the music that is written as code. The four recorded songs on driveplaya.com are not part of it.
- **Models, textures and pictures:** [CC BY-NC 4.0](LICENSE-MODELS.txt). That covers `site/models/`, `site/tex/`, `site/poster.webp`, `site/garage.webp`, `site/art-cards/`, `blend/`, `renders/`, and the images in `source/`. You can share and change them with credit to this project, but not for commercial use.
- **Titanic's End:** the model `site/models/titanics-end.json`, its far copy inside `site/models/crowd.json`, and `source/next-cars/source/titanic.py` are an exception: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), as the crew's data asks. The [notice](site/models/titanics-end.LICENSE.txt) sits beside the model.
- **Stickers:** `site/stickers/` and `source/stickers/source/art*.js` are our drawings after real stickers, patches and pins. Those designs, names and marks belong to their makers, so neither license covers them.
- **People:** `site/models/people.json`, the bodies in `site/models/rider-*.json` and `site/models/ponies.json`, and `site/tex/people/` are made from CC0 assets and freely usable recordings, so nothing extra is claimed on those parts. One exception: the silver captain's shorts in `ponies.json` and `site/tex/people/pony-capt_*.webp` are CC BY, credited below.
- **BAAAHS panel shapes:** the crew's own [MIT License](source/data/baaahs-model.LICENSE.txt).

These licenses cover the work in this repository. The designs of the real cars belong to the people who made them.

## Credits

- The BAAAHS panel shapes come from [the crew's own model](https://github.com/baaahs/sparklemotion), used under the [MIT License](source/data/baaahs-model.LICENSE.txt).
- The frame, panel, speaker and laser positions of Titanic's End are adapted from [LXStudio-TE](https://github.com/titanicsend/LXStudio-TE) by the Titanic's End crew, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). They were turned into a 3D model, with the stage, booth, stairs and trailer added from photos.
- Some surfaces on the art, up close, are based on CC0 materials from [ambientCG](https://ambientcg.com).
- The people are built from [MakeHuman](https://static.makehumancommunity.org/)'s CC0 asset packs. The shorts of the silver captain, one of the sparkle ponies, are "crude bootyshorts" by Elvaerwyn, from MakeHuman's [underwear02 pack](https://static.makehumancommunity.org/assets/assetpacks/underwear02.html), used under CC BY and recolored. The data for most of their movement was obtained from [mocap.cs.cmu.edu](https://mocap.cs.cmu.edu/), a database created with funding from NSF EIA-0196217.
- [three.js](https://github.com/mrdoob/three.js) is used under the MIT License. It loads from jsDelivr and isn't copied here.
- The [meshoptimizer](https://github.com/zeux/meshoptimizer) decoder, by Arseny Kapoulkine, is used under the MIT License and also loads from jsDelivr.
- The sharpened picture on phones is based on AMD's FidelityFX Super Resolution 1, under the MIT License. The notice is at the top of [site/sharp.js](site/sharp.js).
- The Barlow and Barlow Condensed fonts, by Jeremy Tribby, are under the SIL Open Font License and load from Google Fonts.
- The other cars and the art were modeled by looking at photos. The photos belong to their photographers and aren't in this repository.

This is a fan project. It isn't affiliated with or endorsed by Burning Man Project or the makers of the cars and art.
