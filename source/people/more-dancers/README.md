# More dancers at the same cost
`python3 more.py <site>`, once, after crowd-builds and before the size patch. `variety.py` after it gives every person's clothes a color of their own. Both are already in `site/` here, and change night.js, people.js, kin.js and app.js.

What makes it cheap:
1. Obstacles and other people are looked up by place.
2. Dancers who stand still at their place think every 0.1 to 0.16 s instead of every picture, except within 9 m of the camera or while a car moves near them. They are still drawn and animated every picture.
3. Riders farther than 28 m (60 m if in view) think 20 times a second and roll straight on in between.
4. All person objects have one layout (class `Ag` with every field declared). Before there were 145, which made every field access slow.
5. One block of numbers per body goes to the graphics card instead of seven (`geometry._b`).
6. The crowd follows the picture quality: `life.crowd(m)`, `CROWD=[1,2,3]` in more.py: lighter Auto steps 1, Medium and Auto 2, High 3. Phones stay at 1. `?crowd=1|2|3` fixes it for a test.

People code for one picture, Mayan Warrior at night on High: 2.6 ms with 87 people before, 2.7 ms with three times as many now. On an M1 Mac the frame rate stayed within the spread between runs.

`tools/chk1.js` checks behavior (nobody in a car, little walking on the spot), `m.js` and `mdance.js` measure.
