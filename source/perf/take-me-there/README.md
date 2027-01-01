# "Take me there": a short loading moment
OK for live from the owner, 2026-12-31, 20:57 Pacific, after before-after.mp4. Live since 2026-12-31.

Install: `python3 hold.py <site before the size patch>`, undo: `python3 hold.py <site> undo` (undo gives back every byte). Changes app.js and art.js, writes nothing if a line moved. Built and tested on 30-before-size (holds whole.py for the 747). `?hold=0` in the address: as before.

What it does: after the jump the picture stays dark until the piece, its close-up and the art around it are loaded and everything of them in the picture was drawn once. After half a second the existing caption "Loading playa..." shows; no new words. Limits: 8 s, phones 9 s, 12 s right after Drive while the playa still loads.

## Measured on a rented card (not a Mac, not a phone), new shaders, one run each
| | dark | piece complete after the picture opens |
|---|---|---|
| Mazu, now / new | 0.6 / 5.5 to 6.5 s | 5.8 to 6.0 s / at once |
| Space Whale 3 s after Drive, now / new | 0.5 / 5.2 s | 3.7 s (close-up) / at once |
| parked 747, now / new | 0.6 / 2.1 s | 4.4 s / at once |
| Mariposa, new | 2.7 s | at once |
| Mazu, phone settings, now / new | 0.6 / 5.5 s | 4.1 s (close-up) / at once |
| Mazu, every shader made slow like on a Mac, now / new | 0.6 / 8.7 s (limit) | over 10 s / 2.7 s |
| Space Whale 1 s after Drive, same slow shaders, now / new | 0.5 / 12.8 s (limit) | over 10 s / 7.3 s |

Small freezes in the 10 s after the jump are about the same with and without it.
Also checked: a second jump during the wait, Exit during the wait, art tour started during the wait, driving afterwards: no errors, nothing stuck.
Test: take.js (env NAME, ID, WAIT, Q=hold=0, PHONE, MAC QMS STALL, EDGE, VID).
