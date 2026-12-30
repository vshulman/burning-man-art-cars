# The game behind iPhone Safari's bars
`python3 install.py <site folder>` patches index.html and app.js (it stops if a line it needs has changed).
- iPhone Safari 26+, upright: the page is taller than the window by 62 px above and the rest below, scrolled 62 px, nothing `position:fixed`, so the canvas shows behind the clock and the address bar. The camera view offset keeps the framing exactly as before. About 22% more pixels.
- Everywhere else on phones: colour strips (.edge), now z-index 10. #dip (art tour) covered them, so Safari kept the loading screen's brown.
- Rules: any new `position:fixed` element must be added to the `.under :is(...)` list, and use fullH() where the canvas height is meant, innerHeight for the window.
- `?bars=0` off, `?bars=160` tries it in another browser.
- probe/: test pages and local servers for the iPhone simulator. game2.py patches the live site on the fly.
