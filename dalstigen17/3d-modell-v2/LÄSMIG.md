# Dalstigen 17 – 3D-modell v2

Hela huset, möblerna och tomten byggs av kod. Alla bilder, 3D-vyn, solstudien och mängderna kommer från samma modell.

| Fil | Gör |
| --- | --- |
| `tex.py` | ritar materialen (trä, tegel, klinker, textil) till `tex/` |
| `lib.py` | byggstenar för geometri |
| `house.py` | husen: väggar, tak, fönster, trappa, vinterträdgård |
| `furn.py` | kök, möbler, lampor, växter |
| `site_.py` | tomt, gård, träd och stödmurar. `mark_so.npz` är markens höjder sydost om nya huset |
| `mats.py` | färger och material |
| `scene.py`, `r.py` | Blender-scen och stillbilder: `r.py B H SAMPLES prefix vyer` |
| `sun.py` | solstudie för Resarö och mängder ur modellen |
| `prep.py`, `bake.py` | räknar ljuset i varje rum för fem tider på dygnet samt lampor |
| `lmfix.py S0,S1,…` | jämnar ut ljuset över hela väggar efter `bake.py` |
| `marklag.py` | ger markpunkter som ligger dolda under sten eller mur samma ljus som marken bredvid. Körs efter `lmfix.py` |
| `kvist.py`, `sky.py` | kvistar till träden och himlen i webbvyn |
| `nav.py`, `navcheck.py` | var man kan gå, trappan och snittade väggar i planvyn |
| `export.py`, `web/build.mjs` | packar modellen för webbsidan |
| `stills.py`, `web/stills.mjs` | stillbilder med samma kamera och ljus som kapitlen på sidan |
| `foto.py`, `film.py` | fotorealistiska bilder: `foto.py` räknar ljuset, `film.py` framkallar som en kamera |
| `lapp.py` | lägger in en omräknad del av ett foto, så att hela bilden inte behöver räknas om |
| `svart.py` | letar efter svarta fläckar i fotona |
| `bakedel.py`, `delkarta.py`, `delmatch.py` | räknar om ljuset bara där modellen har ändrats |
| `web/prov.mjs`, `web/klick.mjs`, `web/vagtest.mjs` | testar sidan: bilder av varje kapitel, klick och gång |

Själva sidan ligger i `../visning/`.

Kräver Python 3.13 med `bpy`, `numpy`, `pillow`, `scipy`, `pyoidn` och Node med paketen i `web/package.json`.
