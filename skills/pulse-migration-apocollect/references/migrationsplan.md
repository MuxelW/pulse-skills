# Migrationsplan (Vorlage)

Erfahrungswerte aus einer Umstellung mit über 40 Personen: Benutzer an einem Tag, Verträge und Rollierungen an 1–2 Tagen (zwei parallele Sitzungen), Konten an einem Tag, Dienstplanabgleich für zwei Monate an einem Tag.

## Phase 0: Vorbereitung
- [ ] Arbeitsbereich und `PULSE_KONFIG.md` (pulse-grundlagen)
- [ ] Alle Filialen in PULSE vorhanden, eigener Benutzer für alle Filialen berechtigt
- [ ] Bereiche, Qualifikationen, Gruppen (Stammdaten)
- [ ] Tätigkeiten je Bereich + Notdienst, Botendienst, Berufsschule (PEP-Einstellungen). Ohne Tätigkeit keine Schicht
- [ ] Abwesenheitsarten, „Grund vertraulich“
- [ ] Anlageliste: wer wird übernommen, wer nicht (Ausgeschiedene, Personen ohne Konto, Support-Benutzer)
- [ ] Termin mit PULSE: Stichtage, Vertragsschema, offene Fragen (filialübergreifende Rollierungen, Berufsschule, Notdienste)

## Phase 1: Benutzer
- [ ] Importdatei ohne Geburtsdaten, Massenimport, Geburtsdaten live, Prüfsumme
- [ ] Login-Unterlagen (ohne E-Mail) lädt der Mensch
- [ ] Kontrolle Anzahl/Filiale/Gruppe

## Phase 2: Verträge und Rollierungen
- [ ] Vertragsschema mit der Leitung festlegen (Beginn, Berechnungsbeginn, Feiertage = Sollzeit, Sollzeitmodell, Urlaub)
- [ ] Testperson, Freigabe
- [ ] Je Person: Vertrag → Person ins PEP → Rollierung, Startwoche passend zum Vertragszyklus
- [ ] Startwert kum. Stundenkonto bei allen = 0 prüfen
- [ ] Kontrolle Plan = Soll je Woche, Samstage gegen Altsystem
- [ ] Sonderfälle als Liste an die Leitung (Plan ≠ Wochenstunden, mehrere Pläne, Azubis)

## Phase 3: Konten
- [ ] Buchungsdatum festlegen
- [ ] Urlaub: Rest − anteiliger Anspruch, Testperson, Rest, Kontrolle „Aktueller Stand“
- [ ] Stunden: `total_month_end` Vormonat, Testperson, Rest
- [ ] Geplanter Urlaub ab Stichtag ins PEP
- [ ] Sonderregeln (z. B. Inhaber) beachten

## Phase 4: Dienstplan
- [ ] Manuelle Abweichungen, Abwesenheiten, Notdienste der nächsten 4–8 Wochen
- [ ] Abgleich per Prüfsumme je Person, Abweichungsliste an die Leitung
- [ ] Urlaube späterer Monate (Journal des Folgejahres!) gezielt prüfen

## Phase 5: Kommunikation
- [ ] Chatgruppen-Liste abstimmen, Testgruppe, Rest, Kontrolle Mitgliederzahl

## Phase 6: Start Zeiterfassung
- [ ] Checkliste in `pulse-zeitkonten/references/stempeln.md`
- [ ] Newsfeed-Info ans Team (Freigabe)
- [ ] Nach Startwoche: Sammelkorrektur „Ist = Plan“ für die Zeit davor

## Phase 7: Nachkontrolle
- [ ] Monatsende: Stunden- und Urlaubskonten gegen Apocollect, Differenzen in bestehenden Buchungen anpassen
- [ ] Rohdaten löschen, Erkenntnisse in Lernnotizen
