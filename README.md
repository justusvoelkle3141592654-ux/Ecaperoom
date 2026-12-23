# ABYSSIA – Das Erwachen der Tiefe

Ein gewaltfreies 3D-Escape-Room-Spiel im Browser: fünf Räume einer versunkenen Stadt, 40 Rätsel, 15 Geheimnisse, vier Enden. Allein oder zu zweit bis viert im Heimnetz. Sprache: Deutsch.

## Spielen

Mit dem fertigen Paket (`ABYSSIA.zip`): [docs/ANLEITUNG.md](docs/ANLEITUNG.md).

Aus dem Quelltext (Node.js ab Version 20):

```bash
npm ci
```

```bash
npm run build
```

```bash
npm start
```

Danach http://localhost:8927 öffnen.

## Entwickeln

| Befehl | Zweck |
|---|---|
| `npm run dev` und `npm run server` | Entwicklungsserver und Mehrspieler-Server |
| `npm test` | Logiktests |
| `node e2e/level.cjs 3` | Level 3 mit echten Mausklicks durchspielen (Server muss laufen) |
| `node e2e/finale.cjs` | Entscheidung und alle vier Enden |
| `npm run docs` | Rätselentwurf, Lösungen, Abnahmematrix neu erzeugen |
| `node tools/paket.mjs` | `ABYSSIA.zip` bauen |

## Dokumente

| Datei | Inhalt |
|---|---|
| [ANLEITUNG](docs/ANLEITUNG.md) | Start auf PC und Handy, Steuerung |
| [ONLINE_VEROEFFENTLICHEN](docs/ONLINE_VEROEFFENTLICHEN.md) | Spiel im Internet anbieten |
| [PUZZLE_SOLUTIONS](docs/PUZZLE_SOLUTIONS.md) | Komplettlösung, Geheimnisse (verrät alles) |
| [ENDEN](docs/ENDEN.md) | Die vier Enden (verrät alles) |
| [PUZZLE_DESIGN](docs/PUZZLE_DESIGN.md) | Rätselentwurf mit je 22 Feldern |
| [GAME_DESIGN](docs/GAME_DESIGN.md), [STORY](docs/STORY.md) | Spielregeln, Geschichte |
| [ARCHITECTURE](docs/ARCHITECTURE.md), [MULTIPLAYER](docs/MULTIPLAYER.md) | Aufbau, Netzprotokoll |
| [ASSET_REGISTRY](docs/ASSET_REGISTRY.md), [LIZENZEN](docs/LIZENZEN.md) | Herkunft aller Inhalte |
| [PERFORMANCE](docs/PERFORMANCE.md), [TEST_REPORT](docs/TEST_REPORT.md), [KNOWN_ISSUES](docs/KNOWN_ISSUES.md) | Leistung, Prüfungen, bekannte Mängel |
| [MASTER_PLAN](docs/MASTER_PLAN.md), [DEVELOPMENT_STATUS](docs/DEVELOPMENT_STATUS.md), [NEXT_STEPS](docs/NEXT_STEPS.md), [ACCEPTANCE_MATRIX](docs/ACCEPTANCE_MATRIX.md) | Plan, Stand, nächste Schritte, Abnahme |
