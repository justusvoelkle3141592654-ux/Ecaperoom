# Testbericht

Stand: 24. Dezember 2026. Hier steht nur, was wirklich ausgeführt wurde.

**Umgebung:** Linux ohne Grafikkarte, Chromium mit Software-Grafik, WebGL 2, meist niedrigste Grafikstufe. Aussagen über Bildrate und Bildeindruck auf echten Geräten sind damit nicht möglich.

## Automatische Prüfungen der Regeln

`npm test`: 145 von 145 bestanden. Geprüft werden Lösbarkeit aller Rätsel in allen Graden und Spielweisen, Tipps, Münzen, Geheimnisse, Entscheidungen, 15 ganze Durchgänge und der Server mit zwei und vier Verbindungen.

## Prüfungen im Browser

| Prüfung | Befehl | Ergebnis |
|---|---|---|
| 40 Rätsel in fünf Graden, gelöst mit Mausklicks auf die 3D-Objekte | `GRAD=0` bis `4`, `node e2e/level1.cjs`, `node e2e/level.cjs 2` bis `5` | 200 von 200 gelöst, Einzelheiten in der [ACCEPTANCE_MATRIX](ACCEPTANCE_MATRIX.md) |
| Alle Fundstücke, Schriftstücke und Geheimnisse sichtbar und erreichbar | `node e2e/fund.cjs` | bestanden, 90 Dinge |
| Kamera steht in allen Nahansichten still | `node e2e/ruhe.cjs` | bestanden, 130 Ansichten |
| Ganze Reise in einem Spielstand | `node e2e/reise.cjs` | bestanden |
| Finale und vier Enden | `node e2e/finale.cjs` | bestanden |
| Verwandlung und Ausgang der Level 2 bis 4 | `node e2e/ende.cjs 2` bis `4` | bestanden |
| Menüs, Abschluss, Handy (simuliert), Mehrspieler, geteilte Blätter, Tagebuch, Spielstände | `node e2e/flow.cjs menue`, `ende`, `handy`, `online`, `team`, `extras`, `speicher` | bestanden |

In den Klicktests werden Gegenstände per Befehl eingesammelt, nicht zu Fuß geholt. Ob man sie zu Fuß erreicht, prüft `fund.cjs` durch Abtasten des begehbaren Bodens. Dabei gelten alle Rätsel als gelöst.

## Dabei gefundene und behobene Fehler

- Bei Blick genau quer zum Raum wanderte die Kamera in Nahansichten jedes Bild um einen Millimeter.
- Level 1: Stationsprotokoll, zwei Fahrkarten, Antons Brief und Walplakette steckten in Möbeln oder Wand.
- Level 2: Linsenglas lag unter einem Hochbeet, zwei Schriftstücke unter der Banksitzfläche.
- Level 5: Kalender und Chroniknotiz hingen hinter Bücherregalen.
- Level 4 war in einer durchgehenden Reise nicht lösbar, weil ein Gegenstand denselben Namen trug wie einer aus Level 2.
- Nach einem Ende blieb das erneute Laden hängen.
- Einige Knöpfe hatten zu kleine Trefferflächen.

Beobachtung: Lief neben den Klicktests weitere Rechenlast, ging vereinzelt ein Klick daneben (Glasblume, einmal). Ohne Nebenlast trat das bei drei Wiederholungen nicht auf.

## Nicht geprüft

Echte Geräte, Windows, Firefox und Safari, Spielzeit mit Menschen, Klang nach Gehör, Betrieb im Internet. Siehe [KNOWN_ISSUES](KNOWN_ISSUES.md).
