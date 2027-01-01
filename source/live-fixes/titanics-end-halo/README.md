# White patches on the ground around Titanic's End
Run `python3 halo.py <site>` (one expression in nextcars.js, safe to run twice, no new files, no cost). Base: live-next/28-day-dust; also fits showcase/site and try-out/site.
Cause: the haze between the laser fans (titFx) took pow() of a slightly negative number at its far edge. Apple graphics return NaN, the mip levels of the ground mirror spread it into blocks, and the ground's min(NaN,14.) makes them white.
Checked in software drawing that imitates Apple's pow(): before, bad pixels in the mirror at several angles; after, none. The other laser cars have none.
Not checked on a real iPhone.
