# Room for more art
Both run once on a folder before the size patch. Already in `site/` here. Nothing looks different.
1. `install.py <site>`: 144 places for ground shade instead of 96. Without it, pieces beyond the 96th place silently lose the shade and dust at their feet ("root: full" in the console). About 33 MB more graphics memory on computers, 8 MB on phones.
2. `solids.py <site>`: adds solids.js. People, bikes and cars look only at the obstacles near them instead of at all of them in every frame. Same movements. With 49 pieces 7.1 instead of 9.5 ms of processor time a frame on one computer. On an M1 Mac the graphics chip is the limit, so nothing changes there.
