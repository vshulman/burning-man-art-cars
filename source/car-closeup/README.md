# Cars up close
Finer models and pictures for eleven cars: Mayan Warrior (old and new), Robot Heart, La Contessa, BAAAHS, Ghost, RetroMan, Don't Panic, Lucy EsCarGo, El Pulpo Mecanico and Sepia Lux. ¡AXOLOTL!, the Rainbow Truck and Rhino Redemption got lighter driver's seats (`up/seatlight.mjs`, only the baked shade near the seat). Already in `site/` here.

- `*.py`: the Blender scripts. They replace the ones of the same cars in `source/`.
- `up/*_tex.py`, `rh_tex2.py`, `tex_dp2.py`: paint the pictures. All of it is drawn, no photo pixels. El Pulpo's poster is our own drawing after the real one.
- `site/upclose.js`: how the new surfaces shine, glow and take dust.
- `up/hook.py <site> <car ids>`: how they were joined to version 49, before the size patch. It expects the finished files in `up/site`.
- `up/mayan_tex.py` and `up/flames.py` draw the painted flames and carved wood of the Mayan Warrior. New lights there: orange, blue and red tubes, blue laser fans, a red glow on the ground.
- `up/far.mjs` makes `models/crowd.json`, the distant versions of all cars. Run it again when a car's model changes.

Speed on an M1 Mac, High, up close: mostly 1 to 3% more time a frame, BAAAHS 5% from very near.

No photo, so left plain: Sepia Lux's dashboard and cab, Robot Heart's closed engine cover, La Contessa's lanterns at night, BAAAHS's right side by day, Don't Panic's left side, back and inside, Lucy straight from the front and back, El Pulpo Mecanico straight from behind, Mayan Warrior's back.
