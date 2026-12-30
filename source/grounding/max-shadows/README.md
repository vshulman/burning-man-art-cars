# Missing shadows on Max
Install once: `python3 hook.py <site folder>`. Changes app.js, root.js, art.js, night.js, people.js. It finds every line first and writes nothing if one moved. No new files or downloads.
Fits showcase/site as of 18:49 UTC, before or after abraxas/source/install.py (same result either way).

## What cast no shadow, and what changed
| What | Before | Now |
|---|---|---|
| Cars 46 to 78 m away with Max on (computer) | Max shows them in full detail, and only the light versions were in the long shadow | every car is in it |
| Same with Max on a phone, cars past 30 m | no long shadow for cars on phones | they have one with Max on; Auto unchanged |
| Tall art and the sun low | shadow cut off at the edge of the detailed area around your car | runs its full length |
| People and riders past 30 m from the camera (54 on Max, 15 on phones) | none | shadow at any distance inside the detailed area |
| People and riders past 46 m from your car (computer) | none | in the long shadow too; not on phones |
| Detailed shadow with Max on | 46 m, phones 30 m | 69 m, phones 45 m, same sharpness (map 6144x3072, phones 3072x1536) |

## Still none, on purpose
Parked bikes beyond the detailed area (too thin for the wide shadow), lamps of other cars, art lamps, fire and lasers at night (only your car's headlight and neck light cast shadows), the drones, the distant lights and camps' beams, clear glass, light strips. Far cars and art get no shadow from each other on their own surface, only on the ground. In a full dust storm the sun is hidden and shadows fade.

## Cost (RTX 4090, paired medians, enlarged picture, people on screen; noisy)
Computer with Max, frame about 13 ms: -0.5 to -0.1 ms, so within noise. The shadow pass alone took about 0.3 to 0.4 ms more.
Phone settings with Max, frame about 14 to 16 ms: +0.1 to +1.3 ms (up to about 9%). Auto: -0.9 to -0.3 on computer, +0.8 to +1.1 on phone settings.
More graphics memory with Max on: roughly 80 to 160 MB on computers, 20 to 40 on phones (calculated, not measured). Not measured on a real Mac or phone.
