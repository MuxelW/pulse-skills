---
name: pulse-aufgaben
description: Aufgaben für das Apothekenteam in PULSE Tasks+ anlegen, zuweisen, wiederholen und nachverfolgen. Für „gib Frau X die Aufgabe …“, „alle PTAs sollen bis Freitag …“, „wöchentliche Kontrolle anlegen“, „was ist überfällig?“. Nicht für private To-dos der Leitung, wenn die Konfig dafür ein anderes System nennt. Baut auf pulse-grundlagen auf.
---

# PULSE Aufgaben (Tasks+)

Geprüft: 11/2026 (Assistent und Tour vollständig erkundet, erste echte Aufgaben). Erst `pulse-grundlagen`.

## Wann welches System

Aufgaben für Mitarbeitende und Filialen → Tasks+. Private Erinnerungen der Leitung → das System aus `PULSE_KONFIG.md` Abschnitt 10. Im Zweifel kurz fragen.

## Vorgehen

1. Aus der Anweisung ableiten: **Was** (Name ≤ 200 Zeichen, Anleitung ≤ 500), **Wer** (Personen oder Kriterium wie „alle PTAs einer Filiale“), **Bis wann**, **Wiederholung**, **Priorität**.
2. Fehlt Fälligkeit oder Person: einmal fragen, nicht raten. Ohne Uhrzeit: ganztägig.
3. **Vor „Aufgabe erstellen“ kurz zusammenfassen** (Name, Erlediger, Beobachter, Fälligkeit, Wiederholung, Benachrichtigung), außer alles wurde schon genau vorgegeben. Mit Benachrichtigung bekommt die Person sofort einen Push.
4. Anlegen: `/tasks` → „Neue Aufgabe“, 5 Schritte:
   1. **Was:** Aufgabenname*, Anleitung, Priorität Niedrig/Normal/Hoch, Markierungen (Tags laut Konfig), „Auf dem Smartboard anzeigen“.
   2. **Wer:** „Personen auswählen“ (Filter Filiale, Bereiche, Gruppen, Qualifikationen, Suche; Häkchen **Erlediger** / **Beobachter**) oder „Nach Kriterien“. Dann „Eine Person genügt“ oder „Alle müssen die Aufgabe erledigen“; optional „Ersteller/Admin schließt final ab“.
   3. **Bis wann:** Startdatum*, Startzeit*, Fälligkeitsdatum*, Endzeit* (vorbelegt jetzt bis +30 Min), Schnellwahl inkl. Ganztägig, „nach Fälligkeit sperren“, Wiederholen (Täglich Mo–Fr, Wöchentlich, Jede zweite Woche, Monatlich, Jährlich, Sonstige). Ab hier „Jetzt speichern“ möglich.
   4. **Extras:** Unteraufgaben (jede Filiale hakt ab), „Personen sofort benachrichtigen“ (**Standard an**), Erinnerungen, Private Aufgabe, Dateien (2 × 15 MB, Office Cloud, Link), „Wo genau?“ (≤ 100 Zeichen).
   5. **Prüfen** (Blöcke WAS/WER/WANN/EXTRAS mit „Bearbeiten“) → „Aufgabe erstellen“.
5. Kontrolle: „Meine erstellten Aufgaben“ zeigt die Aufgabe mit Status „Ausstehend“. Rückmeldung mit Name, Person, Fälligkeit.
6. Abbrechen ohne Speichern: Kreuz → „Änderungen verwerfen“.

Schnelleingabe für die Leitung selbst: Leiste „Aufgabe hinzufügen…“ (Enter speichert, Umschalt+Enter Beschreibung, versteht „… morgen 9 Uhr“).

## Nachverfolgen

Reiter Meine Aufgaben · Favoriten · Beobachtet · Meine erstellten Aufgaben · Adminansicht; Ansichten Liste/Kanban/Tag/Woche/Monat; Filter Filiale, Sortierung Fälligkeit. Status Offen, In Bearbeitung, Heute fällig, Überfällig, Erledigt. Auf Wunsch eine kurze Übersicht „überfällig je Filiale“.

## Regeln

- Keine Patienten-, Gesundheits- oder Bewertungsinhalte in Aufgabentexten.
- Gleiche Nachnamen: Vornamen prüfen.
- Wiederkehrende Pflichten (z. B. Kühlschranktemperatur, Notdienstplan, BtM-Kontrolle) als Wiederholung, nicht als Einzelaufgaben.
- Viele Aufgaben auf einmal: Sicherungen aus `pulse-grundlagen` (Testaufgabe, Namensprüfung, Kontrolllauf).

## Fallstricke

| Problem | Lösung |
|---|---|
| „Weiter“ in Schritt 2 gesperrt | Hinweis „Noch nötig: wer es erledigt“: Häkchen Erlediger setzen |
| Häkchen per JS reagiert nicht | echter Klick per Koordinate auf das Kästchen in der Spalte ERLEDIGER; Suche vorher eingrenzen |
| Tour startet | „Überspringen“ oder nutzen (Beispieldaten) |

## Offen (bitte in Lernnotizen ergänzen)

Erkennt die Schnelleingabe Personen? Smartboards je Filiale? Einheitliche Markierungen? Verhalten von Unteraufgaben bei „Alle müssen erledigen“?
