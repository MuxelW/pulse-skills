# Rollierung: Details und Skriptmuster

## Editor

- Direkt: `/pep/admin/periodical-assignment/<personId>/create?date=JJJJ-MM-TT&storeIds=["<storeId>"]&divisionIds=["<divisionId>"]`. IDs aus einer Editor-URL derselben Filiale/desselben Bereichs. Die Person muss vorher über „Mitarbeiter hinzufügen“ in Filiale und Bereich stehen.
- Editor bietet zusätzlich: „Von Mitarbeiter übernehmen“, „Wochenarbeitszeiten übernehmen“, „Vergleichs-Mitarbeiter anzeigen“, KI-Assistent.
- Verlassen ohne Speichern: Zurück-Pfeil oben links → „Nein, verlassen ohne zu speichern“. Navigation per URL wird mit „Leave site?“ blockiert.

## Schichten per Skript

- Plus-Buttons: `button[aria-label="Eintrag hinzufügen"]`, Index 0–6 = Woche 1 Mo–So, 7–13 = Woche 2 usw.
- Menü „Arbeitszeit“ → „Neue Arbeitszeit einfügen“ per JS-Klick auf den Text (Untermenü klappt am rechten Rand nach links).
- Aktiver Tag im Dialog: `button.shift-dialog__weekday-pil…` (Tag-Reiter Mo–So, Einzelauswahl).
- Tätigkeit über `.sb-item`. Danach springt das Layout um ca. 20 px.
- Zeiten: nativer Setter auf `input[aria-label="Start hours"]`, `"Start minutes"`, `"End hours"`, `"End minutes"`; erst Schichtzeiten, dann Pause.
- Pause entfernen: `button[aria-label="Pause entfernen"]` (roter Papierkorb). Mehrere Pausen möglich.
- Warnbanner „> 6 h ohne Pause“ verschiebt das Layout: Pause zuletzt entfernen, per Button-Text speichern.
- Tempo: ca. 10 Schichten pro Minute.

## Filialübergreifende Rollierung

Im Schichtdialog Filiale umstellen. PULSE legt dann je Woche eine eigene Zeile pro Filiale an (alphabetisch). „Einfügen“ übernimmt die Filiale der Zielzeile: Schichten einer anderen Filiale in deren Zeile einfügen.

## Aktivieren

- Dialog nach „Rollierung speichern“: Aktiv ab, „Beginnen mit Woche N“, Vorschau mit Datum je Woche, Zyklus-Planzeit „x von y Std.“.
- „Stunden als dynamische Sollzeit in den Vertrag übernehmen“ startet einen neuen Berechnungszeitraum im Vertrag. Nur nutzen, wenn so entschieden; führt der Vertrag den Zyklus, **aus** lassen.
- Später aktivieren oder Start/Ende ändern: Drei-Punkte-Menü der Rollierung.
- Startdatum vor Vertragsbeginn → „The employee is not employed on this date“.
- In der Woche des Vertragsbeginns zählen Tage davor nicht zum Soll.

## Prüfen vor dem Aktivieren

1. Summe „Differenz 00:00“ (bzw. gewollte Differenz).
2. Vorschau: Samstage und lange Wochen fallen auf dieselben Daten wie in der Quelle (Altsystem oder Papierplan). Manuelle Abweichungen der Quelle sind kein Maßstab für den Rhythmus.
3. Vertrag: Sollzeitmodell hat dieselbe Wochenreihenfolge (Plan = Soll je Woche in der Dienstplanung).

## Paralleles Arbeiten (zwei Sitzungen)

Bei sehr vielen Personen können Verträge und Rollierungen in zwei Sitzungen parallel laufen. Abstimmung über eine gemeinsame Übergabedatei im Arbeitsstand: eine Zeile je Person, Spalten Vertrag / Rollierung / Gegenkontrolle; Rollierung erst freigeben, wenn der Vertrag zwei Personen zurückliegt. Vor jedem Schreiben die Datei frisch lesen und nur die eigene Zelle ersetzen. Fenster nebeneinander, nicht übereinander (Drosselung).
