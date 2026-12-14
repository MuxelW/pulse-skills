---
name: pulse-zeitkonten
description: PULSE Zeitkonten und Urlaubskonten pflegen. Stunden- und Urlaubskorrekturen buchen oder ändern, Konten einzeln oder für alle lesen und gegen eine Quelle abgleichen, Sammelkorrektur „Ist = Plan“ für Zeiträume ohne Stempeln, Stempeltoleranz und Pausenregeln prüfen. Für „Überstunden übertragen“, „Resturlaub buchen“, „Stundenkonto stimmt nicht“, „Minusstunden“. Baut auf pulse-grundlagen auf.
---

# PULSE Zeitkonten

Geprüft: 12/2026. Erst `pulse-grundlagen`. Jede Buchung verändert Konten echter Menschen: Testperson, Freigabe, Namensprüfung, Doppelbuchungs-Sperre, Kontrolllauf.

## Wo ist was

Personal › **Alle Zeitkonten** `/people/all-times/<personId>`, Person über das Suchfeld oben (`input.sb-trigger-search`: erst „a“, dann Nachname setzen). Reiter **Zeitkonto · Urlaubskonto · Abwesenheitskonto**. Zahnrad = Zeitkonto-Einstellungen. Die **Team-Ansicht** zeigt Krankmeldungen: nicht nutzen.

## Grundregeln

- Ein Buchungsdatum je Vorgang mit der Leitung festlegen (z. B. Stichtag der Übernahme) und in ENTSCHEIDUNGEN.md eintragen.
- Jede Buchung mit Kommentar: Anlass und Datum („Übertrag Altsystem Stand TT.MM.“, „Ausgleich Plan = Ist TT.–TT.MM.“).
- Abweichung gefunden: **bestehende Buchung ändern** statt eine zweite daneben zu legen. Historie bleibt nachvollziehbar.
- Personen mit Sonderregeln laut Konfig (z. B. Inhaber ohne Korrekturen, Personen ohne Zeiterfassung) auslassen bzw. fragen.
- Bei frisch angelegtem Vertrag oder neuer Rollierung erscheint das Zeitkonto erst nach einigen Minuten („Keine Zeitkontodaten“). Erst danach buchen, nichts doppelt buchen.

## Stundenkorrektur

**Für einen bestimmten Tag (bevorzugt):** Ansicht „Monat“, in der Tageszeile Stift `button[aria-label="Korrekturbuchung bearbeiten"]` → Dialog „Korrekturbuchung erfassen <Name> · <Datum>“ (bzw. „bearbeiten“, wenn schon eine da ist): +/−, Stunden, Minuten, Kommentar → „Änderung speichern“. Name und Datum stehen im Dialog und sind prüfbar.

**Über die Werkzeugleiste:** Button „Korrektur erstellen“ (Plus) → Art „Korrekturbuchung auf das kumulierte Stundenkonto“ → „+/-“ → „Tag hinzufügen“: Datum **tippen** + Enter (Setter wird hier nicht übernommen) → **den vorbelegten Chip mit dem heutigen Datum entfernen** (sonst wird je Tag gebucht) → Stunden, Minuten, Kommentar → „Anlegen“. Der Dialog schließt erst nach 1–3 s: nie zweimal klicken.

Kontrolle: Spalte Korrekturbuchung am Tag in der Monatstabelle (siehe `references/zeitkonto-lesen.md`). Die Wochenkarte „Korrekturbuchung“ zählt nur bis heute, Buchungen in der Zukunft fehlen dort.

## Urlaubskorrektur

Reiter Urlaubskonto → „Korrekturbuchung“ → Untertitel = Name prüfen → Karte „Nur Urlaubskonto +/−“ → „Richtung“ (+ Zubuchung / − Abbuchung) → Buchungsdatum (Setter + Enter; Feld „Zielzeitraum“ muss das richtige Urlaubsjahr zeigen) → Menge (Punkt als Dezimaltrenner) → Begründung (Pflicht) → „Korrektur buchen“.

Kontrolle: Kachel des Urlaubsjahres anklicken, Rechenweg (`dt`/`dd`-Paare): Übertrag, Anspruch, Genommen, Korrekturen, Aktueller Stand, Noch planbar. „Genommen“ zählt geplanten Urlaub erst nach dem Tag.

Resturlaub aus einem Altsystem bei unterjährigem Start: `Korrektur = Rest Altsystem − von PULSE errechneter anteiliger Anspruch`. Negativ möglich → Abbuchung. Geplanten Urlaub ab dem Stichtag normal im PEP eintragen (`pulse-dienstplan`), nicht in die Korrektur rechnen.

## Abgleich vieler Konten

Lesen und Vergleichen nach `references/zeitkonto-lesen.md`: Person wechseln, warten bis der Name in der Auswahl steht und die Zeilen geladen sind, Wert lesen, Ergebnis als Tabelle `ERGEBNIS.md` + CSV in `03_Arbeitsstand/`. Erst die Abweichungsliste an die Leitung, dann nach Freigabe korrigieren. Tempo: ca. 5–8 s je Person im Vordergrund, bis 20 s im Hintergrund-Chrome.

## Sammelkorrektur „Ist = Plan“

Für einen Zeitraum, in dem noch nicht gestempelt wurde (Systemstart) und PULSE deshalb jeden Arbeitstag als Fehltag mit Minus zeigt:
1. Je Person die Tage des Zeitraums lesen: Spalten Plan (netto) und Ist.
2. Gutschrift = Summe (Plan − Ist). Ganztägige Abwesenheiten und Berufsschule setzt PULSE selbst auf Ist = Plan, Überstundenabbau hat Plan 0: beides deckt die Formel automatisch ab.
3. Von Hand herausnehmen, was laut Konfig nicht ins Stundenkonto gehört (z. B. ausbezahlte Notdienste) und Personen ohne Zeiterfassung.
4. Probestempelungen im Zeitraum mit Ist 0:00 und Status ≠ Fehltag einzeln prüfen (offene Anträge).
5. Eine Buchung je Person auf den letzten Tag des Zeitraums, Kommentar mit Zeitraum. Testperson → Freigabe → Rest → Kontrolllauf (keine Fehltage mehr im Zeitraum).
6. Weicht der Dienstplan wegen Tausch von der Rollierung ab, gilt der Dienstplan (Plan).

Danach Stempelungen im ausgeglichenen Zeitraum nicht mehr ändern (z. B. „Auf Planende gekürzt“), sonst stimmt die Gutschrift nicht mehr; ggf. Gutschrift nachziehen.

## Stempelregeln prüfen

Siehe `references/stempeln.md`: Toleranz rundet nur in Richtung Plan, „Zeiterfassung nutzen“ aus gilt rückwirkend, Widerspruch beim automatischen Pausenabzug, vergessenes Ausstempeln.

## Nach dem Einsatz

Erkenntnisse in `01_Module/Zeitkonten/LERNNOTIZEN.md`. Personenbezogene Abgleichdateien nach 30 Tagen löschen.
