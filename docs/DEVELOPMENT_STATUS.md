# Entwicklungsstand

Stand: 24. Dezember 2026

**Das Spiel ist vom Anfang bis zu allen vier Enden durchspielbar**, allein und im Heimnetz zu zweit bis viert. Alle fünf Level, 40 Rätsel, 15 Geheimnisse, Finale und Enden sind eingebaut. Auf echten Geräten hat es noch niemand gespielt.

| Bereich | Stand |
|---|---|
| Regeln und Rätsel | fertig, automatisch geprüft |
| Räume 1 bis 5 | fertig eingerichtet, Feinschliff nach Rückmeldung |
| Musik, Geräusche, Stimmen | eingebaut, von Menschen noch nicht beurteilt |
| Oberfläche, Spielstände, Einstellungen | fertig |
| Mehrspieler im Heimnetz | fertig, mit zwei Browsern und bis zu vier Verbindungen geprüft |
| Mehrspieler im Internet | vorbereitet, nicht erprobt |
| Leistung auf Zielgeräten | nicht gemessen |

Einzelheiten: [ACCEPTANCE_MATRIX](ACCEPTANCE_MATRIX.md), [TEST_REPORT](TEST_REPORT.md), [KNOWN_ISSUES](KNOWN_ISSUES.md), [NEXT_STEPS](NEXT_STEPS.md).

## Weiterarbeiten

1. `npm ci`, `npm test`, `npm run build`, `npm start`.
2. Räume neu rechnen: `tools/blender/levelN.py` mit Blender (`bpy`), danach `node tools/optimize.mjs levelN`.
3. Nach Änderungen an `shared/` immer `npm run docs`.
