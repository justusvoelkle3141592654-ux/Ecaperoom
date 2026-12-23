# ABYSSIA im Internet anbieten

Für das Heimnetz ist das nicht nötig. Diese Schritte wurden in diesem Projekt noch nicht an einem echten Anbieter erprobt.

## Nur Einzelspieler

Der Inhalt von `spiel/` (im Quelltext: `dist/`) ist eine gewöhnliche Webseite. Er kann auf jeden Webspace mit HTTPS geladen werden. Der Mehrspieler-Modus fehlt dann.

## Mit Mehrspieler

Nötig ist ein Rechner oder Anbieter, der Node.js ab Version 20 dauerhaft laufen lässt und WebSockets durchreicht.

1. `npm ci`, dann `npm run build`.
2. Den Ordner `dist` auf den Server kopieren und `node server.mjs` starten. Der Port kommt aus der Umgebungsvariable `PORT` (Vorgabe 8927), der Ordner für Räume aus `ABYSSIA_DATA`.
3. Davor einen Webserver mit HTTPS setzen, zum Beispiel Caddy:

```
spiel.example.org {
    reverse_proxy localhost:8927
}
```

Caddy reicht WebSockets von selbst weiter. Mit HTTPS lässt sich das Spiel auch als App auf dem Handy installieren.

## Vorher bedenken

- Räume sind nur durch den vierstelligen Code geschützt. Es gibt keine Benutzerkonten.
- Der Server speichert Namen und Spielstände der Räume im Datenordner. Wer das Spiel öffentlich anbietet, braucht Impressum und Datenschutzhinweis.
