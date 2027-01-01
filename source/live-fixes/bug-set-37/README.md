# Bug fixes for the next version, 2027-01-01 (no new look, words or files)
1. Titanic's End no longer starts in front of toilets: bank inner-1 moved in portos/site/portos.js, so portos/source/install.py brings it by itself. Before: stuck after 14 m. After: drives on.
2. Crowd at Paraluna: sunset-sky/crowd-fix/install.py (lying.js), already in live-next/rebuild-live.sh.
Checked in software drawing: both cars' drives, the crowd at night, clear stretch ahead of all 31 cars by calculation (checks/scripts/row.py, then row2.py). Full check on a rented card comes with the next version.
Run row.py and row2.py again with every new car: it makes the start row longer and moves all the others.
