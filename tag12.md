# Tag 12: Der Nachbar hat mich abgemeldet

Dienstag, 22.12.2026

## Was habe ich gelernt?

Ein Browser trennt Anmeldungen nach dem Namen einer Adresse, nicht nach ihrer Nummer dahinter. Zwei Testserver auf demselben
Rechner teilen sich deshalb eine Anmeldung, auch wenn sie auf verschiedenen Ports laufen. Wenn ein Fehler nur manchmal kommt,
lohnt sich die Frage, was zur selben Zeit noch passiert ist.

## Welches Problem gab es?

Ich habe am Abend die neue Abrechnung von Auslagen ausprobiert, also das Geld, das jemand für den Verein vorgestreckt hat.
Mitten im Test war ich plötzlich abgemeldet. Ich hatte einen Verdacht: Im Hintergrund war eine öffentliche Seite offen, und
die hat vielleicht meine Sitzung beendet. Claude Code hat das im Browser nachgestellt, aber der Fehler kam nicht wieder. Die
Spur schien kalt.

## Wie habe ich es gelöst?

Claude Code hat danach nicht weiter geraten, sondern in den Verläufen der Sitzungen nach der Sekunde gesucht, in der ich abgemeldet wurde.
Genau in dieser Sekunde hat sich auf einem anderen Testserver eine andere Sitzung angemeldet. Beide Server liefen unter
„localhost“, nur mit verschiedener Nummer. Für den Browser war das dieselbe Adresse, und die neue Anmeldung hat meine
überschrieben. Die öffentliche Seite war unschuldig. Jetzt bekommt jeder Testserver beim Anmelden einen eigenen Namen,
etwa `p3321.localhost`. Damit hat jeder seine eigene Anmeldung. Claude Code hat das im Browser geprüft, und die Regel steht
jetzt in seinem Gedächtnis.

**Das nehme ich mit:** Wie zwei Wohnungen mit demselben Briefkasten: Wer nur auf die Hausnummer schaut, bekommt auch die Post
des Nachbarn. Erst als jede Wohnung ihren eigenen Namen am Kasten hatte, lag nur noch die eigene Post darin.
