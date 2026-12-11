# Tag 1: Wenn eine Grenze doppelt gilt

Freitag, 11.12.2026

## Was habe ich gelernt?

Erst prüfen, ob die Messung stimmt, dann am System drehen. Eine Anzeige kann sauber aussehen und trotzdem nur die halbe
Wahrheit zeigen.

## Welches Problem gab es?

Eine Datenbank bedient nicht beliebig viele Anfragen auf einmal. Deshalb gibt es in VARAMI eine Obergrenze, so wie ein
Supermarkt nur eine bestimmte Zahl Kassen hat. Beim Messen fiel auf: Es waren mehr Kassen offen, als es geben durfte.

## Wie habe ich es gelöst?

Zusammen mit Claude Code habe ich die Ursache gesucht. Das Programm besteht aus zwei Teilen, und jeder hatte seine eigenen
Kassen aufgemacht. Jeder Teil hielt sich an die Regel, aber keiner wusste vom anderen. Die Anzeige kannte auch nur einen.

Jetzt teilen sich beide dieselben Kassen. Ein automatischer Test schlägt Alarm, falls das wieder auseinanderläuft. Danach
haben wir noch einmal gemessen: Die Grenze hält.

**Das nehme ich mit:** Wenn eine Zahl nicht stimmen kann, stimmt oft die eigene Vorstellung vom System nicht.
