# Smart Booking: Feldtechnik (Stand 12/2026)

## Dialog „Dienstleistung hinzufügen/bearbeiten“

- `.field-box` in Reihenfolge: Index 1 Filiale, 2 Kategorie, 3 Skills, 4 Tags (vor dem Lauf an einem Datensatz bestätigen).
- Optionen `.sb-item`. Offene Liste vor dem nächsten Feld mit Escape schließen, sonst trifft der nächste Klick die alte Liste („Alle auswählen“).
- Auswahl wird gelegentlich nicht übernommen: nach jedem Feld prüfen, bis 3× wiederholen, vor dem Speichern alle Felder kontrollieren.
- Zahlenfelder (`type=number`) in Reihenfolge: Dauer, Mitarbeiterverfügbarkeit, Erforderliche Person, Parallele Buchungen.
- Betrag: Textfeld mit Komma (Placeholder „50,00“).
- Farbe: `button.color-circle`, per `rgb(...)` im Style finden.
- „Im Buchungsportal anzeigen“: einzige Checkbox im Dialog.
- Beschreibung = erstes `.fr-element` (Froala), Vorbereitungshinweise = zweites: focus, `innerHTML`, Events `input`/`keyup`/`change`/`blur`.
- Speichern: „Dienstleistung aktualisieren“. Massenlauf mit Namensprüfung und Überspringen schon befüllter Leistungen, ca. 3 s je Leistung.

## Symbol hochladen

- Bild als Base64 in die Seite, `new File([...])` + `DataTransfer` auf das erste `input[type=file]` im Bearbeiten-Dialog, `change` auslösen, dann speichern.
- Serverfehler 500 bei manchen PNGs (Dialog bleibt offen): Datei neu schreiben, z. B. `magick in.png -strip -colors 32 PNG8:out.png`. Ohne Symbol ist die Leistung trotzdem speicherbar.

## Kalender

- Leistungsfilter `.services-group-item`: JS-Klick setzt die Checkbox nicht, nur echter Mausklick.
- Angezeigt wird die hervorgehobene (aktive) Leistung; Wechsel per Klick auf ein anderes Feld.
- Kundenansicht zeigt Slots erst nach E-Mail-Verifizierung; Feiertagsverhalten deshalb per Testbuchung durch einen Menschen prüfen.
