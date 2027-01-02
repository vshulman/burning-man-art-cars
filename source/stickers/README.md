# Sticker album
Seventeen foil stickers to collect. Already in `site/` here.

Spend 5 seconds near a piece or car that has a real sticker, patch or pin, and its sticker slips into the album beside the settings cog. Your own car gives its sticker after about 200 feet of driving. The album is kept in the browser, and "Copy my album link" shares it.

- `install/install.py <site>` adds it to an older version, before the size patch. It expects `stickers.js`, `foil.js` and `stickers/` beside it; those are in `site/`.
- `source/art.js` and `art2.js` draw the stickers, `bake.js` turns them into pictures, `webp.py` packs them. `bake.js` needs these fonts from Google Fonts in `fonts/`: Anton, Bungee Inline, Caveat, Cinzel Decorative, Fascinate Inline, Limelight, Metal Mania, Poiret One, Press Start 2P, Rye.
- Each sticker is two pictures: `_c` is the print, `_d` says where the foil is, where it is embossed and which way it is brushed. `site/foil.js` makes it shimmer.
- New sticker: draw it, add its foil to KIND in foil.js and a line at the end of LIST in stickers.js. Only at the end: the order is the code in shared links.

These are our own drawings after real stickers. The names, marks and designs belong to the crews and artists, and the licenses of this repository don't cover them. If one of them is yours and you want it gone, see [how to have something removed](../../CONTRIBUTING.md).
