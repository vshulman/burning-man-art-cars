# New tracks (2027-01-01)

Three new tracks are in the game: Shade structure, Last light, Trash fence.
- Install: `python3 install.py <site> --morning` on the newest before-size folder.
- Changes music.js and app.js only. No new files. Writes nothing unless every spot matches. Tried on version 35.
- Track row and N key, by the hour: before 11:00 slow sunrise, car's song, Shade structure, Last light; to 17:00 car's song, Shade structure, slow sunrise, heavy bass; to 20:36 car's song, Last light, Shade structure, heavy bass; then deep night, car's song, Trash fence, Last light, heavy bass. Defaults unchanged.
- Check: in the menu press Track until each of the three shows; other cars must stay on the normal music.
- Bike day, Golden hour and 4 AM are out. Everything below is history.


ROUND 2 (same day): more bass and beat in the morning tracks and in Last light.
- Shade structure is now 104 bpm downtempo, Bike day 114 bpm organic house, both with a steady kick and deep bass. Last light: more kicks, fuller bass.
- The bass is also driven warm, so phones and laptops play it. lo.py, simulated phone speaker (rolls off below 450 Hz), level of the bass part: Shade structure -35.7 to -31.1 dB, Bike day -34.4 to -31.4, Last light -36.6 to -32.7, live morning music (Robot Heart) -38.1 to -33.2; night tracks are -29.8 and -33.1.
- `python3 install.py <site> --morning` also makes every car's slow sunrise (the live morning music) heavier.

ROUND 1: six tracks for day, evening and night.

- Day: Shade structure (104 bpm downtempo, flute), Bike day (114 bpm organic house, marimba)
- Evening: Golden hour (120 bpm melodic house), Last light (97 bpm desert groove, oud)
- Night: Trash fence (134 bpm acid techno), 4 AM (132 bpm garage, voice-like chops)

Install: `python3 install.py <site>` on the newest before-size folder. Changes music.js and app.js only, writes nothing unless every spot matches. index.html is not touched. Tried on showcase/site = version 35.

How it works
- All made in the browser, no recordings and no extra files to download (about 20 KB more in music.js).
- pieces.js: the music itself, notes as text. methods.js: the instruments. install.py puts both into music.js.
- A new track plays on the car that leads (your own).
- The piece carries on when you switch cars.
- The Track row in the menu and the N key go through five tracks that suit the hour:
  before 11:00 slow sunrise, car's song, shade, bikes, golden; to 17:00 car's song, shade, bikes, slow sunrise, heavy bass; to 20:36 car's song, golden, last light, bikes, heavy bass; then deep night, car's song, trash fence, 4 AM, heavy bass.
- Defaults are unchanged, and nothing changes by itself. A pick stays when the hour changes.

Checked: every bar adds up; levels within about 2.5 dB of the old tracks, peaks at or under 1.05 before the output (old: 0.95), no bad samples; picking at four times of day in the page, other cars staying on the normal music; menu row at phone and computer size. Load of the sound alone: about twice the old songs at most (13% against 7% of one core here).
Not checked: no real phone or Mac.
