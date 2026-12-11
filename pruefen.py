"""Prüft die Tageseinträge. Lokal starten mit: python3 pruefen.py"""
import re
import sys
from pathlib import Path

FRAGEN = ["Was habe ich gelernt?", "Welches Problem gab es?", "Wie habe ich es gelöst?"]

ordner = Path(__file__).resolve().parent
readme = (ordner / "README.md").read_text(encoding="utf-8")
eintraege = {int(m[1]): p for p in ordner.glob("tag*.md") if (m := re.fullmatch(r"tag(\d+)\.md", p.name))}
fehler = []

if not eintraege:
    fehler.append("Es gibt noch keinen Eintrag.")

# Kein Tag darf fehlen
for nr in range(1, max(eintraege, default=0) + 1):
    if nr not in eintraege:
        fehler.append(f"tag{nr}.md fehlt.")

for nr, datei in sorted(eintraege.items()):
    text = datei.read_text(encoding="utf-8")
    if not text.startswith(f"# Tag {nr}: "):
        fehler.append(f"{datei.name}: Die Überschrift muss mit „# Tag {nr}: “ beginnen.")
    # Text zu jeder Überschrift einsammeln
    teile = re.split(r"^## (.+)$", text, flags=re.MULTILINE)
    abschnitte = {titel.strip(): inhalt.strip() for titel, inhalt in zip(teile[1::2], teile[2::2])}
    for frage in FRAGEN:
        if not abschnitte.get(frage):
            fehler.append(f"{datei.name}: „{frage}“ ist nicht beantwortet.")
    if f"({datei.name})" not in readme:
        fehler.append(f"{datei.name}: In der README fehlt der Link.")

for zeile in fehler:
    print("✗", zeile)
if fehler:
    sys.exit(1)
print(f"✓ Alles in Ordnung: {len(eintraege)} von 7 Einträgen geprüft.")
