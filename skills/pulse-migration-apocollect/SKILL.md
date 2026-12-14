---
name: pulse-migration-apocollect
description: Umstieg von Apocollect auf PULSE planen und durchführen. Apocollect-Daten nur lesend und datensparsam über die Browser-Sitzung abrufen (Mitarbeitende, Wochenstunden, Standardpläne, Urlaubs- und Stundenkonten, Dienstplan, Chatgruppen), Übernahme in Phasen, Abgleich Altsystem gegen PULSE per Prüfsumme. Für „Apocollect nach Pulse übertragen“, „Migration“, „Stundenkonten aus Apocollect“, „Abgleich mit Apocollect“. Baut auf pulse-grundlagen und den Fach-Skills auf.
---

# Migration Apocollect → PULSE

Geprüft: 11–12/2026 an einer Migration mit über 40 Personen und mehreren Filialen. Erst `pulse-grundlagen`.

## Grundsätze

- **Apocollect nur lesen.** Dort wird nichts geändert.
- **Datensparsam:** Daten über die JSON-API der angemeldeten Browser-Sitzung holen und **im Browser auf Whitelist-Felder filtern**, bevor irgendetwas zurückgegeben wird. Nie den Seitentext von Stammdaten-Seiten lesen (SV-Nummer, Steuer-ID, Krankenkasse). Nie `/contracts` (enthält Gehalt), nie `note`-Felder, nie Krankheitsfelder, nie Chatnachrichten. Endpunkte und Whitelists: `references/apocollect-api.md`.
- **Geburtsdaten nur live** übertragen, nie speichern.
- Ein Stichtag je Phase, mit der Leitung festlegen und in ENTSCHEIDUNGEN.md eintragen.
- Zugriff auf Apocollect endet oft kurz nach der Umstellung: Exporte und Abgleiche rechtzeitig einplanen.

## Phasen

Bewährte Reihenfolge, Details in `references/migrationsplan.md`:

| Phase | Inhalt | Skill |
|---|---|---|
| 0 Vorbereitung | Filialen, Bereiche, Qualifikationen, Tätigkeiten, Abwesenheitsarten in PULSE; Konfig ausfüllen; Liste wer übernommen wird | grundlagen, dienstplan |
| 1 Benutzer | Massenimport | personal |
| 2 Verträge + Rollierungen | Wochenstunden, Sollzyklus aus Standardplan, Rollierungen aus `recurring-plans` | personal, dienstplan |
| 3 Konten | Resturlaub und Überstunden als Korrekturbuchung zum Stichtag, geplanter Urlaub ins PEP | zeitkonten, dienstplan |
| 4 Dienstplan | manuelle Abweichungen, Abwesenheiten und Notdienste der nächsten Wochen; Abgleich per Prüfsumme | dienstplan |
| 5 Kommunikation | Chatgruppen (ohne Inhalte) | kommunikation |
| 6 Start Zeiterfassung | Kanäle, Toleranzen, Sammelkorrektur „Ist = Plan“ für die Zeit vor dem Stempelstart, Info ans Team | zeitkonten, kommunikation |
| 7 Nachkontrolle | Stunden- und Urlaubskonten am Monatsende erneut gegen Apocollect, Differenzen in bestehenden Buchungen korrigieren | zeitkonten |

## Dienstplan aus Apocollect richtig auflösen

- IDs mit Präfix `recurring-` = Schicht aus dem Standardplan, UUID = manueller Eintrag.
- **Ein manueller Eintrag an einem Tag (auch Notdienst) ersetzt alle Standardplan-Schichten dieses Tages.** Deshalb ist an Notdienst-Tagen die Tagschicht oft manuell neu angelegt.
- Ganztägige Abwesenheit (00:00–23:59, auch mehrtägig) verdrängt Dienste, Notdienst bleibt.
- Notdienste über Mitternacht sind zwei Einträge (bis 00:00 und ab 00:00), in PULSE ein Balken.
- Feiertage führt Apocollect als Abwesenheit „Feiertag“ je Person, PULSE zentral: beim Abgleich herausnehmen.
- Zeiten in UTC, nach Europe/Berlin umrechnen.

## Typische Zuordnungen (mit der Leitung bestätigen)

| Apocollect | PULSE |
|---|---|
| Standardplan | Rollierung (+ dynamischer Sollzeitzyklus im Vertrag) |
| Wochenstunden `weekly_workinghours` | Vertrag Wochenstunden |
| Urlaubsanspruch `vacations_credit.days` | Vertrag Grundanspruch |
| Rest im Urlaubsjournal | Urlaubskorrektur (Rest − anteiliger PULSE-Anspruch) |
| Stundenkonto `total_month_end` | Stundenkorrektur zum Stichtag |
| Abwesenheit „Frei“ | meist „Überstunden“ (Überstundenabbau ohne Gutschrift), nicht „Sonstige“ (schreibt Planzeit gut) |
| Chatgruppen | Doc-Chat-Gruppen, erste angehakte Person = Mitverwaltung |

## Nach dem Einsatz

Fortschritt in einer Übergabe- oder Anlageliste im Arbeitsstand, Erkenntnisse in die Lernnotizen der Module. Exporte mit Personenbezug nach Abschluss bzw. 30 Tagen löschen.
