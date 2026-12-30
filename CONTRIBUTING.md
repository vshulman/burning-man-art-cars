# Add an art car

Know a car or an art piece that belongs on this playa? Here's how to get it here.

## The easiest way: ask your AI agent

Point your agent at this repository and ask it to add the art car or art piece you have in mind. Some pictures and a description are usually enough. The year, the makers and a link help too, or your agent can look them up. For example:

> Read CONTRIBUTING.md in https://github.com/vshulman/burning-man-art-cars, then add [name]. Here are some pictures and a description. Find the year, the makers and a good link, and open a pull request.

- **Finding pictures:** if your agent needs image search, we recommend Parallel's. It's part of the [Parallel MCP server](https://docs.parallel.ai/integrations/mcp/quickstart), and you can start free without an account.
- **Choosing a model:** Claude Opus 5.6 and GPT-6 Astra seem to do a good job with 3D modeling.
- **Before you send it:** compare the result with the pictures yourself. The [house rules](#house-rules) apply to agents too, so pictures found online get linked, not added to the repository.

## Other ways to help

The first two need no code.

1. **[Suggest a car or an art piece](#suggest-one).** You need links to photos.
2. **[Send a 3D model](#send-a-model).** We put it on the page.
3. **[Add the car yourself](#add-a-car-yourself).** You need Blender, or another 3D program, and one entry in a text file.

Fixes, songs and new features are welcome too. For something big, [open an issue](https://github.com/vshulman/burning-man-art-cars/issues) first, so nobody does the work twice.

If you built the real thing, we'd love your corrections, or your own model. If you'd rather not be here, see [Is this your art?](#is-this-your-art)

## House rules

- **Real cars and real art only.** It has to have been on the playa.
- **Don't make things up.** If no photo shows the back, leave the back plain and tell us it's missing.
- **Credit the makers.** Give their names, the year, and a link to a page that backs up both.
- **Link to photos, don't upload them,** unless you took them. They belong to their photographers.
- **Send only work you may share.** Don't send models you bought or downloaded, unless their license allows it and you include that license.

What you send is shared under this project's licenses: [MIT](LICENSE) for code and music, and [CC BY-NC 4.0](LICENSE-MODELS.txt) for models, textures and pictures.

## Is this your art?

These cars and art pieces are here out of love and respect for the people who made them, and we want to do right by you. If you'd like yours changed or removed, tell us and we'll do it. You don't need to give a reason.

- **Open an issue.** [Start one here](https://github.com/vshulman/burning-man-art-cars/issues/new), name the car or piece, and tell us you made it or speak for its crew. Issues are public.
- **Or send a pull request.** Cars are listed in `site/cars.js` and art pieces in `site/art.js`. Change the text, or take out the entry, and we'll clean up the rest.

Removing a piece takes it off the page and out of the current files. Older versions stay in the repository's history. If that's a problem, say so in your issue.

## Suggest one

[Open an issue](https://github.com/vshulman/burning-man-art-cars/issues/new) with:

- its name, its makers, and the year it first came to the playa
- links to photos of the front, back and both sides, by day and at night
- its length and height, if you can find them
- what it does: fire, sound, moving parts, lights

Night photos are the hardest to find and the most useful.

## Send a model

Export your car or art piece as a `.glb`, zip it, and attach the zip to an issue with the details above. Tell us which parts light up, move or shoot fire. Following [the model rules](#1-build-the-model) saves us work, but it isn't required.

## Add a car yourself

First [run the page on your computer](README.md#run-it). There is no build step.

These steps use `my-car` as the car's id. Use your car's name, in lowercase with dashes.

### 1. Build the model

Work in meters, at real size. The ground is at height 0, with the car centered over the origin. In Blender, the nose points along **+X** and the car's left side is **+Y**. Apply rotation and scale before you export.

The page finds parts by their object names:

| Name | What it is | Needed? |
| --- | --- | --- |
| `wheel_FL`, `wheel_FR`, `wheel_RL`, `wheel_RR` | The wheels: front or rear, left or right. Each one is its own object with its origin at the hub. Extra axles are `wheel_RL2`, `wheel_RR2` and so on. | Yes |
| `steer` | The steering wheel, or an empty where it would be | Yes |
| `head_L`, `head_R` | Empties at the headlights | For headlight beams |
| `fire_0`, `fire_1`, ... | Empties where flames come out | For fire |

A few material names have special behavior:

| Material | What it does |
| --- | --- |
| `glow`, `lamp`, `red` | Lights up at night. Give it an emission color. |
| `glass` | See-through |
| `woof` | Speaker cones that move with the bass |
| `paint`, `steel`, `wood`, `rubber` and others | Ordinary surfaces. The name helps decide how much dust they collect. |

Aim for 25,000 to 200,000 triangles. Most cars here are in that range.

### 2. Put it in the site folder

Export a `.glb` with Blender's default glTF settings. Then run this from the repository's main folder. It wraps the model in the text file the page reads:

```sh
python3 -c "import json,base64;open('site/models/my-car.json','w').write(json.dumps({'glb':base64.b64encode(open('my-car.glb','rb').read()).decode()}))"
```

### 3. Describe it in `site/cars.js`

The list is in order of year. Copy this entry into the right place, then change it to fit:

```js
 {id:'my-car',w:5,song:'snail',b:'One short line for the lineup.',file:'models/my-car.json',size:1e6,y:2009,n:'My Car',by:'Its makers',
  d:'Two or three sentences: what it is, who made it, what makes it special.',
  f:[['Length','13 ft'],['Base','A golf cart']],src:['Builders’ page','https://example.com/'],
  k:1,view:[7,1.1,6],ty:1.2,tall:2.5,wb:2.6,R:.35,hit:1.4,top:15,acc:3,chase:8.6,seat:[.3,1.7,-.3],box:[0,1.2,.8],under:[.1,.1,.1],act:'Fire',
  fire:['fire_0'],fk:1,
  rig:{head:[0xffd9a0,26,[2,1,0],[12,-.3,0]],neck:[0xffa040,20,[0,2.5,0],[0,0,0]],a:[0xffa040,5,[0,1.5,-1.2]],b:[0xffa040,5,[0,1.5,1.2]],c:[0xffa040,2,[.3,1.6,0]],d:[0xff2010,1,[-2,.8,0]]},
  glow:{glow:5},beams:['head_L','head_R'],bl:9},
```

Positions here are `[forward, up, right]` in meters.

| Field | Meaning |
| --- | --- |
| `n`, `y`, `by` | Name, year, makers |
| `b`, `d`, `f`, `src` | Lineup line, story, facts, and the link that backs them up |
| `w`, `tall`, `wb`, `R` | Length, height, distance between axles, wheel radius |
| `hit` | How close other things can get before they bump into it |
| `k` | Overall size. 1 is a small car, 2 to 3 is a bus. |
| `view`, `ty` | Where the camera starts, and how high up the car it looks |
| `chase`, `seat` | How far behind the camera follows, and where the driver's eyes are |
| `top`, `acc` | Top speed in meters per second, and how quickly it speeds up |
| `song` | Its music, a name from `SONGS` in `site/music.js` |
| `act`, `fire` | The action button's label, and the empties that shoot flames. With no fire, use `act:''` and `fire:[]`. |
| `fk` | Flame size. 1 is a small car's. |
| `rig` | Six lamps: color, brightness, position and, for the first two, where they point |
| `glow` | How bright each glowing material is at night |
| `beams`, `bl` | The empties that get headlight beams, and how long the beams are |
| `box`, `under` | The body's middle height and half its width, and the color of its glow on the ground |

When in doubt, copy the numbers from a car of about the same size.

### 4. Drive it

Open `http://localhost:8000/#my-car`. Look at it at noon and at night, then drive it and press its button. Add `?low` before the `#` to see the phone version.

Two things will look wrong, and that's expected. The small pictures of the cars won't match, and your car disappears when you drive far away from it. Both need files that we make when we add your car.

### 5. Send it

Fork the repository, make a branch, and open a pull request with the model file and your `cars.js` entry. Please include:

- a screenshot by day and one at night
- links to the photos you worked from
- what you guessed, and what no photo showed
- your `.blend` file or script, if you're happy to share it

We compress the model, make its small picture and distant version, and may tune the lights.

## Art pieces

Art pieces need a conversion step that isn't easy to run at home yet, so [send the model](#send-a-model) and we'll place it. Add one or two sentences for the text people see as they drive past, like this one for Big Rig Jig:

> Two scrapped tanker trucks, curled into the sky. Visitors climbed through the tanks to a lookout 42 feet up.

## Songs

Every song is written as code in `site/music.js` and played live by the browser. Please don't add recordings or samples. The notes above `SONGS` explain how to read a song. Copy one, change it, give it a new name, and put that name in a car's `song` field.
