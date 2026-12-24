# Aufbau

```
shared/        Regeln und Inhalte, ohne Grafik. Läuft im Browser, im Server und im Test.
  core.ts      Zustand, Aktionen, reduce(zustand, aktion) → neuer Zustand + Ereignisse
  levelN.ts    Rätsel eines Levels: Start, Prüfung, Lösung, Bedienung als Liste
  contentN.ts  Schriftstücke, Tonwalzen, Geheimnisse, Texte
src/
  main.ts      Start, Hauptmenü, Lobby, Zwischenfilme
  game.ts      Verbindet Regeln, Raum, Oberfläche und Netz
  engine/      Welt, Spielfigur, Material, Licht, Meer, Eingabe, Grafikstufen
  levels/      Darstellung je Level; base.ts enthält das Gemeinsame
  draw*.ts     Gezeichnete Tafeln, Karten und Schriftstücke
  ui/          Fenster, Tagebuch, Inventar, Einstellungen
  audio.ts     Musik, Geräusche mit Raumklang, Stimmen, Untertitel
  saves.ts     IndexedDB, Sicherung, Ausgabe, Einlesen, Umstellung alter Stände
  net.ts       Verbindung zum Server
server/        Raumverwaltung, WebSocket, Auslieferung der Dateien
tools/         Blender-Räume, Klang, Stimmen, Dokumente, Paket
tests/, e2e/   Logiktests; Klicktests im echten Browser
```

## Grundsätze

- **Eine Regelquelle.** Jede Handlung ist eine Aktion, die `reduce` prüft. Einzelspieler und Server nutzen denselben Code; der Browser kann im Mehrspieler nichts eigenmächtig lösen.
- **Darstellung folgt dem Zustand.** `stand()` zeichnet jeden Raum allein aus dem Spielstand. Laden, Wiederverbinden und Levelwechsel brauchen keinen Sonderweg.
- **Räume aus Blender.** `tools/blender/levelN.py` baut Geometrie, rechnet zwei Lichtzustände (Meer und Lampen) und schreibt `info.json` mit Kollision, Blickpunkten und Ankern. `tools/optimize.mjs` verdichtet und erzeugt eine leichtere Fassung.
- **Bedienflächen über Namen.** `cv_` Tafel, `bt_` Taste, `doc_` Schriftstück, `it_` Fund, `sec_` Geheimnis, `door_` Tür, `dyn_` bewegliches Ding.

## Technik

Babylon.js 9 mit WebGL 2, Havok-Physik, strenges TypeScript, Vite, Service Worker für die Zwischenspeicherung, Node.js mit `ws`.

WebGPU wird nicht verwendet. Ein Versuch am 23.12.2026 lief in der Testumgebung nicht stabil (das Grafikgerät ging beim Start verloren), daher wurde er nicht ausgeliefert.

## Neues Rätsel oder Level

1. Rätsel in `shared/levelN.ts` mit allen 22 Entwurfsfeldern anlegen und über `register` anmelden.
2. Texte in `contentN.ts`, Raum in `tools/blender/levelN.py`, Darstellung in `src/levels/levelN.ts`, Eintrag in `src/levels/index.ts`.
3. `npm test`, `node e2e/level.cjs N`, `npm run docs`.

## Fassung als Webseite ohne Server (Artefakt)

`npm run artefakt` baut nach `dist-artefakt/`. Unterschiede zur normalen Fassung (`src/umgebung.ts`, `src/pakete.ts`, `tools/artefakt.mjs`): kein Mehrspieler, kein Service Worker, Sichern über die Download-Funktion der Plattform, nur benutzte Oberflächen unter kurzen Namen in `t/`, Stimmen und Geräusche zusammengefügt in `assets/ton/`.
