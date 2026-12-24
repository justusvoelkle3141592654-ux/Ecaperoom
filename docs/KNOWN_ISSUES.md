# Bekannte Mängel und Lücken

## Nicht geprüft

- **Echte Geräte.** Weder ein PC mit Grafikkarte noch ein Laptop oder Android-Handy stand zur Verfügung. Bildrate, Ladezeit und Bildeindruck dort sind unbekannt.
- **Windows.** Das Startskript wurde nur gelesen, nicht unter Windows ausgeführt.
- **Spielzeit.** Ob ein Level 30 bis 45 Minuten dauert, hat noch niemand gemessen.
- **Klang.** Musik, Mischung und Betonung der Stimmen hat noch kein Mensch beurteilt.
- **Internetbetrieb.** Die Anleitung ist geschrieben, aber nicht durchgespielt.
- **Andere Browser.** Geprüft wurde nur Chromium, nicht Firefox oder Safari.

## Abweichungen vom Auftrag

- **WebGPU fehlt.** Das Spiel nutzt WebGL 2.
- **Fotorealismus** ist angestrebt, aber nicht erreicht. Licht ist vorberechnet, Spiegelungen kommen aus vorberechneten Umgebungsbildern. Echte Lichtbrechung und Echtzeitspiegel gibt es nicht.
- **Kooperation:** Eigens für Teams gebaut sind die „Geteilten Blätter“ (Tipps → Geteilte Blätter). Die 40 Haupträtsel sind für Einzelne und Teams gleich; dort teilt man sich die Arbeit frei auf.
- **Texturen** sind als WebP komprimiert, nicht in einem Format, das die Grafikkarte direkt liest. Das kostet auf Handys Speicher.

## Bekanntes Verhalten

- Über http im Heimnetz lässt sich das Spiel auf dem Handy nicht als App installieren. Das erlauben Browser nur mit https.
- Eine neue Grafikstufe gilt erst, wenn das Level neu geladen wird.
- Der Raumcode ist im Mehrspieler der einzige Schutz.
