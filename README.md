# Burning Man Art Cars

A web page for exploring famous Burning Man art cars by year and test driving them around the playa. The cars are 3D models made with Blender scripts, and the page draws them with three.js.

## Run it

```sh
cd site
python3 -m http.server 8000
```

Then open http://localhost:8000. There is no build step. three.js and the fonts load from the web, so you need to be online.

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

The models were made by looking at photos taken by other people. Those photos are not in this repository. The art cars themselves are the work of the artists credited on the page.
