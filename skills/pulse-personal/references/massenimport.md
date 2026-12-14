# Massenimport von Benutzern

Benutzerverwaltung `/settings/user-admin` → **Massenimport** → Assistent in 4 Schritten. In der Praxis: über 40 Personen in unter einer Minute, 0 Fehler.

## Vorbereitung

- Importdatei auf Basis der „PULSE Importvorlage“ (Excel) **ohne Geburtsdaten** vorbereiten: Anrede, Vorname, Nachname, E-Mail (leer = ohne E-Mail), Qualifikation, Filiale, Bereich, Gruppe.
- Gruppe ist einwertig: Filialleitungen bekommen „Filialleiter/-in“. Nach dem Import prüfen, ob zusätzlich „Mitarbeiter“ gesetzt ist, sonst in der Benutzerverwaltung nachtragen.
- Anrede steht oft nicht im Altsystem: aus dem Vornamen ableiten, bei Zweifel fragen.
- Freigabe der Leitung einholen: mit E-Mail heißt **sofortige Einladung** an alle.

## Schritte

1. **Quelle & Datei:** „PULSE Importvorlage“ wählen. Datei auf das `input[type=file]`-Feld laden (Upload-Funktion des Browser-Werkzeugs).
2. **Zuordnung:** Spalte „Gruppe *“ wird nicht automatisch erkannt → manuell auf „Gruppe“ stellen. Übrige Spalten prüfen.
3. **Prüfen & Korrigieren:** Tabelle mit Status Bereit/Prüfen/Fehler. Fehlertext steht im `title` der Zelle, ungültige Zellen haben `.is-cell-invalid`.
   - Geburtsdaten **live** eintragen: Zelle per `dblclick` öffnen, Editor `[data-dtp-date-input]`, nativer Setter + `input`/`change` + `keydown Enter`. Tastatur wird vom Datepicker abgefangen.
   - Danach Prüfsumme der Spalte gegen die Quelle vergleichen (keine Abschrift in Dateien).
   - Spalte „Konto“ zeigt „E-Mail-Einladung“ bzw. „Zugang: vorname.nachname“.
4. **Import:** Zusammenfassung (Anzahl, Einladungen, Gruppen, Filialen) der Leitung zeigen → „X Mitarbeitende erstellen“. PULSE kündigt lange Laufzeiten an, real geht es meist schnell. Fenster offen lassen.
   - Für Personen ohne E-Mail: „Login-Unterlagen herunterladen“ (PDF, Kennwort wird **nur einmal** angezeigt). Den Download macht der Mensch, bevor der Dialog geschlossen wird.

## Danach

- Kontrolllauf: Benutzerliste gegen Importliste (Anzahl, Filiale, Gruppe).
- Personen in die Dienstplanung holen, Verträge anlegen.
