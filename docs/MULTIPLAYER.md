# Mehrspieler

Zwei bis vier Personen im selben Raum, mit gemeinsamem Inventar, Münzen und Fortschritt.

## Ablauf

Lobby erstellen → vierstelliger Buchstabencode → beitreten → alle bereit → Start. Eigene Einzelspielstände lassen sich gemeinsam fortsetzen. Chat, Hinweispunkte (Ping), Namen und Figuren der anderen sind sichtbar.

## Geteilte Blätter

Unter „Tipps → Geteilte Blätter“ sieht jede Person nur eine Hälfte der Angaben: Zeichentafel oder Zeichen, Felsen oder Start und Ziel, Werte oder Reihenfolge. Gelöst wird durch Beschreiben, Lohn sind 10 Münzen. Allein liegt immer nur ein Blatt offen und man wendet es. Bei drei und vier Personen wechseln sich die Hälften ab.

## Der Server entscheidet

Der Browser schickt nur Absichten. Der Server führt `reduce` aus und verteilt den neuen Zustand. Levelwechsel, Neustart, Änderung der Schwierigkeit und die letzte Entscheidung am Kern verlangen die Zustimmung aller Verbundenen; bei der Entscheidung müssen alle dieselbe Antwort geben.

## Verbindungsabbruch

Der Browser verbindet sich selbst neu und meldet sich mit einem geheimen Schlüssel als dieselbe Person. Räume liegen als Datei im Datenordner und überstehen einen Neustart des Servers; nach 30 Tagen ohne Nutzung werden sie gelöscht.

## Nachrichten

| Vom Browser | Zweck |
|---|---|
| `create`, `join`, `leave` | Raum |
| `ready`, `opts`, `start` | Lobby |
| `act` | Spielaktion |
| `pos`, `ping`, `chat`, `hb` | Figur, Hinweispunkt, Text, Lebenszeichen |

| Vom Server | Zweck |
|---|---|
| `you`, `room`, `state`, `vote` | Kennung, Lobby, Spielstand, Abstimmung |
| `err` | Verständliche Fehlermeldung |

## Grenzen

Kein Benutzerkonto und kein Passwort: Der Code ist der einzige Schutz. Für das Heimnetz gedacht. Sprachchat gibt es nicht.
