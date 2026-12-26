# Dalstigen 17 – 3D-modell v2

Hela huset, möblerna och tomten byggs av kod. Alla bilder, 3D-vyn, solstudien och mängderna kommer från samma modell.

| Fil | Gör |
| --- | --- |
| `tex.py` | ritar materialen (trä, tegel, klinker, textil) till `tex/` |
| `lib.py` | byggstenar för geometri |
| `house.py` | husen: väggar, tak, fönster, trappa, vinterträdgård |
| `furn.py` | kök, möbler, lampor, växter |
| `site_.py` | tomt, gård, träd |
| `mats.py` | färger och material |
| `scene.py`, `r.py` | Blender-scen och stillbilder: `r.py B H SAMPLES prefix vyer` |
| `sun.py` | solstudie för Resarö och mängder ur modellen |
| `prep.py`, `bake.py` | räknar ljuset i varje rum för fem tider på dygnet samt lampor |
| `nav.py`, `navcheck.py` | var man kan gå, trappan och snittade väggar i planvyn |
| `export.py`, `web/build.mjs` | packar modellen för webbsidan |

Kräver Python 3.13 med `bpy`, `numpy`, `pillow`, `scipy`, `pyoidn` och Node med paketen i `web/package.json`.
