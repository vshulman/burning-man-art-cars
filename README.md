# Burning Man Art Cars

A web page for exploring famous Burning Man art cars by year and test driving them around the playa. The cars are 3D models made with Blender scripts, and the page draws them with three.js.

## Run it

```sh
cd site
python3 -m http.server 8000
```

Then open http://localhost:8000. There is no build step. three.js and the fonts load from the web, so you need to be online.

## Earlier versions

Older looks are kept in the history, one commit each. Click a commit to browse it.

| Version | Published (UTC) | What it looked like |
| --- | --- | --- |
| [`0b9a111`](https://github.com/vshulman/burning-man-art-cars/tree/0b9a111a5411bd75a5bba76465ac37eb0c1a5e23) | 2026-12-29 06:45 | One car, The Golden Mean, with sunrise, sunset and night |
| [`cb911c9`](https://github.com/vshulman/burning-man-art-cars/tree/cb911c919edc785f43e6e5bc1c7ce6671067b11a) | 2026-12-29 07:08 | Four cars picked by year, before the lineup view: simple puff fire, no music or HDR. Night shows black on some Macs |
| [`fc16a03`](https://github.com/vshulman/burning-man-art-cars/tree/fc16a03b397cc3f4e1d93f9ec26300eec874c384) | 2026-12-29 19:07 | Ten cars in the lineup, the first simulated fire, stronger dust and tire tracks, louder car sound |
| [`9048a27`](https://github.com/vshulman/burning-man-art-cars/tree/9048a2751dbe2d9b830bceec5d150fa12c6f53a1) | 2026-12-29 19:32 | Ten cars with the new volumetric fire styles, ground glow, 3D dust and the Performance panel; lighter La Contessa hull, no mud |
| [`9b84baa`](https://github.com/vshulman/burning-man-art-cars/tree/9b84baae67454fe52dab3c4f453d21bd934e0b2c) | 2026-12-29 19:52 | Thirteen cars with the after-rain mud mode, before the dust, frame rate and car switching buttons |
| [`7b02577`](https://github.com/vshulman/burning-man-art-cars/tree/7b02577aaddd1a05bae81e6d20831dd71166014b) | 2026-12-29 20:44 | Thirteen cars with the dust, frame rate and car switching buttons |
| [`09c7476`](https://github.com/vshulman/burning-man-art-cars/tree/09c7476b823a21dbbe9942a19ef563cbecc20390) | 2026-12-29 20:55 | Same look but faster; the last one with the five fire styles |
| [`f723275`](https://github.com/vshulman/burning-man-art-cars/tree/f723275233f04f134f51cb1fcc5a25e810a2cb26) | 2026-12-29 21:01 | First with the new simulated fire, still with the old puff dust |
| [`697cfa7`](https://github.com/vshulman/burning-man-art-cars/tree/697cfa734024801e4d066033629dc86a453b96b8) | 2026-12-29 21:07 | New dust simulation and cloud fix, with thicker chimney smoke on the Neverwas Haul |
| [`703a5e4`](https://github.com/vshulman/burning-man-art-cars/tree/703a5e42133e0f533c1fd8d6ca50e4f3017741dc) | 2026-12-29 21:26 | Thinner chimney smoke on the Neverwas Haul, with the heavier whistle steam |
| [`16ce44e`](https://github.com/vshulman/burning-man-art-cars/tree/16ce44e077a1a23b23be8f62ba4ef38868ad420e) | 2026-12-29 21:34 | Lighter whistle steam on the Neverwas Haul; the last one with the first 3D fire |
| [`e2fe2b6`](https://github.com/vshulman/burning-man-art-cars/tree/e2fe2b65452f1910193cae74836c690cc32f535b) | 2026-12-29 21:41 | Sharper fire, before dust rose where a car's corners scrape the ground |
| [`5a41e58`](https://github.com/vshulman/burning-man-art-cars/tree/5a41e58acb38f5e8fd5537560f783d41ac151d7c) | 2026-12-29 21:45 | Thirteen cars, with dust where corners scrape the ground |
| [`0e71b49`](https://github.com/vshulman/burning-man-art-cars/tree/0e71b490f08214165e115ccaff76997998e1fbb3) | 2026-12-29 21:58 | Fourteen cars with Mister Fusion; metal tubes on older cars still shaded too dark |
| [`a20c63c`](https://github.com/vshulman/burning-man-art-cars/tree/a20c63cb4b7c0d6930a517325648342fcced2891) | 2026-12-29 22:10 | Fifteen cars with BAAAHS and heavier driving dust; cars load only while parked |
| [`d2be936`](https://github.com/vshulman/burning-man-art-cars/tree/d2be93685418d19e83a787fe537f7788ad8ea88d) | 2026-12-29 22:17 | Fifteen cars that load while driving, with lighter dust; before the new Mayan Warrior's center laser |
| [`02618be`](https://github.com/vshulman/burning-man-art-cars/tree/02618be8869d3ffb32b6cfa543887759147b1585) | 2026-12-29 22:22 | New Mayan Warrior's thick center laser, with the older Low, Medium and High fire |
| [`ce03dce`](https://github.com/vshulman/burning-man-art-cars/tree/ce03dcefa5babe3585d1f6134441325c6e51bb47) | 2026-12-29 22:29 | Fire grades 3 to 10 with a speed test; the axolotl before it was matched to a daytime photo |
| [`1ed1251`](https://github.com/vshulman/burning-man-art-cars/tree/1ed1251d64e5b14d5922e6df0c49f06071dac23a) | 2026-12-29 22:32 | Axolotl matched to a daytime photo; the new Mayan Warrior before it was rebuilt at its measured size |
| [`4e3715a`](https://github.com/vshulman/burning-man-art-cars/tree/4e3715a54dabd223703985f681f2f23afe8c9c76) | 2026-12-29 22:44 | New Mayan Warrior at its measured size, before the fire brightness setting |

Versions 2, 3 and 5 to 9 were not saved. From version 10 on, every published version is kept.

The 22:10 version here has brighter metal on eleven cars, but the page then had it on six. The axolotl, The Golden Mean, the new Mayan Warrior, RetroMan and Sepia Lux still looked as they do in the 21:58 version.

To run one next to the current version, use its commit id:

```sh
git worktree add ../old-version fc16a03
cd ../old-version/site && python3 -m http.server 8001
```

## What's here

| Folder | Contents |
| --- | --- |
| `site/` | The page. `cars.js` holds each car's story, size, lights and driving feel. |
| `site/models/` | The finished models. Each `.json` file holds one base64 `.glb` under the key `glb`. |
| `source/` | Blender Python scripts that build the cars and the playa, their textures, and test scripts. |
| `blend/` | Blender files produced by those scripts. |
| `renders/` | Progress images. |

To get a normal `.glb` out of a model file:

```sh
python3 -c "import json,base64;open('robot-heart.glb','wb').write(base64.b64decode(json.load(open('site/models/robot-heart.json'))['glb']))"
```

The scripts in `source/` were written for one working setup and have its folder paths in them (`~/work`, `~/site`, `~/three`, `~/v`), so adjust those before running them elsewhere.

The BAAAHS panel shapes come from the crew's own model, used under the MIT License in `source/data/baaahs-model.LICENSE.txt`. The other models were made by looking at photos taken by other people. Those photos are not in this repository. The art cars themselves are the work of the artists credited on the page.
