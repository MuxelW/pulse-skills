# Arbeitsbereich einrichten (erste Sitzung)

Ziel: Die Skills bleiben allgemein, alles Apothekenspezifische steht an einem Ort.

## Ablauf

1. Fragen, wo der Arbeitsbereich liegen soll (z. B. OneDrive-Ordner `Pulse/`). Nur ein Ort, den die Leitung kontrolliert.
2. Struktur anlegen:
   ```
   <Arbeitsbereich>/
     CLAUDE.md
     00_Grundlagen/PULSE_KONFIG.md · ENTSCHEIDUNGEN.md · _Vorlagen/
     01_Module/<Modul>/LERNNOTIZEN.md
     03_Arbeitsstand/README.md
     04_Rohdaten/README.md
   ```
   Vorlagen liegen im Repository unter `vorlagen/arbeitsbereich/`. Sind sie nicht greifbar, die Dateien nach dem Muster dort neu schreiben.
3. `PULSE_KONFIG.md` gemeinsam füllen. Vieles lässt sich in PULSE **nur lesend** nachsehen statt erfragen:
   - Filialen, Bereiche, Qualifikationen, Gruppen: `/settings/master-data`
   - Tätigkeiten, Abwesenheitsarten, Stempeltoleranz: PEP+ › Zahnrad (Einstellungen)
   - Zeiterfassungs-Einstellungen: Stammdaten › Einstellungen und Alle Zeitkonten › Zahnrad
   - Lizenzen: Benutzerverwaltung oben rechts
   Gefundenes vorschlagen, die Leitung bestätigt.
4. Unbedingt klären und eintragen: wer freigibt, welche Abwesenheitsnamen gelesen werden dürfen, ob Notdienste ins Stundenkonto laufen, führendes System für Aufgaben.
5. Erste Entscheidung in ENTSCHEIDUNGEN.md: „Arbeitsbereich angelegt, Freigabe durch …“.

## Wenn der Arbeitsbereich schon existiert, aber anders aufgebaut ist

Nicht umbauen. Die vorhandenen Dateien mit gleicher Bedeutung nutzen (z. B. eine bestehende Kontextdatei statt PULSE_KONFIG.md) und in der `CLAUDE.md` des Arbeitsbereichs vermerken, wo was steht.
