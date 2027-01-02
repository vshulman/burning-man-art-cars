# Eighteen more art pieces
Already in `site/` here, with LOOKOUT!, which is in [newest-2026](../newest-2026). Shapes were worked out from photographs; no photo is used as a picture on any model.

| Folder | Pieces |
|---|---|
| `eiffela` | Eiffela Broken Dream (2026) |
| `gothic-folly` | The Gothic Folly (2026) |
| `correfoc` | CORREFOC (2026) |
| `titanic` | TITANIC (2026) |
| `zarvan` | ZARVAN (2026) |
| `over-ruled` | NO DANCING (2023) |
| `burden-beast`, `chalice-eleusis`, `elder-mother`, `thousand-and-one` | Burden of the Beast, Chalice to Eleusis, Elder Mother, 1000 & 1 (2023) |
| `homage-dali`, `petaled-portal` | Homage to Dalí, Petaled Portal (2022) |
| `classic-six` | Temple of Gravity (2003), Future's Past (2010), Aurora and Charon (2011), La Victrola (2016), Phoenicopterus Rex (2017) |

In each `source/`: `a_*.py` builds the model in Blender (close-up, middle and far), `tex*.py` paints the surfaces, `pieces.txt` is the line for art.js with the text, place and lamps, `*.patch.py` and `extra.py` add special light, `install.sh <site>` puts it all in, once, before the size patch. The install scripts expect `models/`, `tex/` and `art-cards/` beside `source/`; those files are in `site/models/art`, `site/tex/hq` and `site/art-cards`. `surfaces/` paints the pictures of the six pieces of 2022 and 2023 and works on top of `../source/texnw4.py`. Shared Blender helpers are in `../source` too.

Two repairs came afterwards: [after-52-check](../../live-fixes/after-52-check).

New in art.js: `rays`, white moving beams in one draw for all of them. New file `sitters.js`: people who sit on the steps of TITANIC and CORREFOC.

Up close a piece costs about 0.2 to 1.2 ms a frame on an RTX 3090 at 2572 x 1470, from 200 m about nothing. Not measured on a phone or a Mac.

## Guessed or left out
- Eiffela: no walker on the slackline, no generator, and the base frame under the gallery is a guess.
- ZARVAN: the back was in one small photo only. The viewing windows there are not built, and the crown doesn't react to people. The scripts that measured photos are left out; `paint_*.npz` holds the flat outlines of the painted flowers.
- Petaled Portal: no lit rings at night, they are in no photo.
- Temple of Gravity: how strong the fire is. Aurora: the branches are placed freely and the movement of the colors is made up. Charon: steady light with a stepping crew instead of a real strobe. Future's Past: patterns redrawn by eye. La Victrola: as it stood in 2016.
- Climbing and rope pulling aren't in the game.
