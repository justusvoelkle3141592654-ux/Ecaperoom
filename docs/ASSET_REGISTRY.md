# Verzeichnis der Inhalte

Lizenzen stehen in [LIZENZEN](LIZENZEN.md).

| Ort | Inhalt | Entstehung |
|---|---|---|
| `public/assets/level1` bis `level5` | Räume als GLB (voll und leicht), Lichtkarten, Umgebungslicht, `info.json` | `tools/blender/levelN.py`, `tools/optimize.mjs` |
| `public/assets/city` | Stadt am Meeresgrund | `tools/blender/city.py` |
| `public/assets/tex` | Oberflächen | Poly Haven, `tools/fetch_assets.py` |
| `public/assets/tex/marmorboden_*` | Marmorboden | selbst gerechnet, `tools/marmorboden.py` |
| `public/assets/props` | Möbel, Pflanzen, Kleinteile | Poly Haven, `tools/fetch_assets.py`, `tools/optimize.mjs` |
| `public/assets/photos` | zehn Fundfotos | Aufnahmen der eigenen Räume, nachbearbeitet |
| `public/assets/audio/music`, `sfx`, `amb` | Musik, Geräusche, Raumklang | berechnet mit `tools/audio` |
| `public/assets/audio/voice` | Archivstimme, Erzähler, Tonwalzen | Speko; Texte aus `tools/voice-lines.ts` |

Die genauen Namen der übernommenen Poly-Haven-Modelle und -Texturen stehen am Anfang von `tools/fetch_assets.py`.

Fische, Wale, Boote, Pflanzen im Meer, Wasser, Teilchen und alle Tafeln entstehen erst im Programm.
