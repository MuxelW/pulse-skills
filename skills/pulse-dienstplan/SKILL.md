---
name: pulse-dienstplan
description: PULSE PEP+ Dienstplanung bedienen. Personen in Filialen holen, Rollierungen (Standardpläne) anlegen und aktivieren, einzelne Schichten anlegen oder ändern, Urlaub und Abwesenheiten eintragen, Notdienste importieren, Filialfarbe und Öffnungszeiten einstellen, Dienstplan auslesen und abgleichen, Plan exportieren und freigeben. Für „Dienstplan“, „Schicht“, „Rollierung“, „Urlaub eintragen“, „Notdienst“, „PEP“. Baut auf pulse-grundlagen auf.
---

# PULSE Dienstplan (PEP+)

Geprüft: 12/2026. Erst `pulse-grundlagen`. Verträge und Sollzeit: `pulse-personal`. Bereiche, Tätigkeiten, erlaubte Abwesenheitsnamen, Pausenstandard und Namensschema für Rollierungen stehen in `PULSE_KONFIG.md`.

## Wo ist was

| Funktion | Weg |
|---|---|
| Dienstplanung | `/pep/admin`: Tag/Woche/Monat/Jahr, KW-Pfeile, Filialgruppen auf-/zuklappen, Bereiche |
| Zeile einer Person | Plan/Soll der Woche; Avatar öffnet Personendialog (Urlaub, Feiertagsbewertung, Rollierungen) |
| Eintrag in Zelle | Plus → Arbeitszeit › · Stand-By Dienst · Notdienst · Sperrzeit · Abwesenheit › · Einfügen |
| Werkzeugleiste | Hervorheben · Filter · Abwesenheiten (nur Übersicht) · Exportieren (PDF) · Planungssimulator · Auf Planung setzen · **Freigeben** · PEP KI |
| Einstellungen | **Zahnrad ganz rechts** (das Kalender-Symbol daneben öffnet „Auswahl Freigeben“) |
| Mein Dienstplan / Marktplatz | `/pep/staff-roster` · `/pep/shift-marketplace` |

Eingeklappte Filialgruppen fehlen im DOM: vor dem Lesen oder Suchen alle aufklappen.

## Person in Filiale holen

Filialzeile → „Mitarbeiter hinzufügen“ (zweites Personen-Icon) → Nachname suchen (Liste virtualisiert) → Bereich wählen → „Hinzufügen“. Voraussetzung für jede Rollierung. Erscheint die Person zusätzlich blass in einem anderen Bereich: Bereich in der Benutzerverwaltung prüfen.

## Rollierung anlegen

Kurzablauf, Details und Skriptmuster in `references/rollierung.md`:
1. Editor: Avatar → „Neue Rollierung erstellen“ oder Direkt-URL (siehe Navigation).
2. Name nach Konfig-Schema, „+ Weitere Woche einfügen“ je Zykluswoche.
3. Je Schicht: Plus → Arbeitszeit → „Neue Arbeitszeit einfügen“ (per JS-Klick auf den Text) → **Tätigkeit (Pflicht)**, Filiale (filialübergreifend möglich), Start/Ende (Stunde und Minute einzeln), Pause: vorbelegte 12:00–12:30 löschen oder auf den Hausstandard setzen. Liegt die Pause außerhalb der Schicht, bleibt „Speichern“ gesperrt.
4. Gleiche Schichten: Rechtsklick → Kopieren, Plus der Zielzelle → Einfügen (übernimmt die Filiale der **Zielzeile**).
5. Unten muss „Differenz 00:00“ stehen (oder die gewollte Differenz). „Soll Std“ je Woche ist nur ein Durchschnitt.
6. „Rollierung speichern“ → Aktiv ab, „Beginnen mit Woche N“ → Vorschau gegen die Quelle prüfen (Samstage, lange Wochen) → **dynamische Sollzeit aus**, wenn der Vertrag den Zyklus führt → „Rollierung aktivieren“.

Startwoche: `((Montag Startdatum − Montag Plan-Start) / 7) mod Zykluslänge + 1`, ausgerichtet am Zyklus des Vertrags.
Folgeplan: „Folge-Rollierung erstellen“, die alte endet am Vortag. Andere Wochenstunden brauchen zusätzlich eine Vertrags-Folgeänderung.
Berufsschule: als Schicht mit Tätigkeit „Berufsschule“ ohne Pause (Tätigkeit vorher in den Einstellungen anlegen bzw. anlegen lassen).

## Einzelne Schicht

- **Ändern:** Schicht anklicken bzw. Rechtsklick → Bearbeiten / Kopieren / Ersetzen / Schichtwechsel / Löschen. „Bearbeiten“ öffnet die Detailplanung (nur dieser Tag, Rollierung bleibt) → „Speichern“ (3–5 s).
- **Neu:** Plus → Arbeitszeit › → „Neue Arbeitszeit einfügen“ → Tätigkeit (Layout springt danach ca. 20 px) → Zeiten → Pause → „Speichern“.
- **Achtung zweite Schicht am Tag:** „Neue Arbeitszeit einfügen“ öffnet an einem Tag mit Schicht die bestehende und **überschreibt** sie. Zweite Schicht: bestehende bearbeiten → in einen freien Bereich der Zeitleiste klicken → neue Schicht ausfüllen → Speichern. Kontrolle über Plan/Soll der Zeile.
- **Schichtwechsel** tauscht die Schichten zweier Personen am selben Tag **sofort ohne Rückfrage**.
- „Löschen“ fragt „Ja, löschen“: nur mit Freigabe.
- Warnung „> 6 h ohne Pause“ ist nur ein Hinweis.

## Urlaub und Abwesenheiten

Plus in der Tageszelle → „Abwesenheit ›“ → Art → Dialog: Abwesenheitsart, **Mitarbeiter (Mehrfachauswahl)**, Buchungsart (Planzeit/Sollzeit), Ganztägig, Beginn, Ende (leer = ein Tag), Kommentar.
- „Speichern & Weiter“ leert nur die Daten, die alte Person bleibt ausgewählt: vor der nächsten abwählen (`aria-selected`). Suchfeld `input.sb-search__input` findet alle Filialen.
- Zeiträume über den Jahreswechsel als ein Eintrag.
- Vor dem Speichern Dialogtext (Name, Art, Zeitraum) prüfen, danach warten, bis der Dialog zu ist.
- **Nur Arten aus `abwesenheiten_erlaubt`** eintragen. Krankmeldungen und „Kind krank“ trägt Claude nicht ein.
- Wirkung auf das Stundenkonto beachten: „Überstunden“ = Überstundenabbau, Platzhalter ohne Gutschrift, Buchungsart fest Sollzeit → Konto sinkt. „Sonstige“ mit Planzeit schreibt die geplante Zeit gut. Bei Unsicherheit die PULSE-Hilfe („Wissen“) zur Art befragen.
- Ganztägige Abwesenheiten liegen als Balken über der Rollierungsschicht, die Schicht bleibt darunter im DOM. Normal, nichts löschen.

## Notdienste

Einstellungen → Filiale → „Notdienst“: Notdienstkalender der Kammer als **.ics** importieren, dann „Wer übernimmt welchen Notdienst?“ (nur Personen der Filiale, „Von Filiale kopieren“ möglich). Einzeln: Plus → Notdienst. Notdienste über Mitternacht sind ein Balken (sonntags ggf. zwei). Personen ohne PULSE-Konto nicht eintragen. Ob Notdienste gestempelt werden: Konfig.

## Filialeinstellungen

Einstellungen → Filiale links wählen (Name im Schild „Nur …“ prüfen) → Abschnitt → **je Abschnitt einzeln „Speichern“**; ungespeichertes geht beim Filialwechsel verloren. Filialfarbe (Hex-Feld, Setter + input/change/blur), Öffnungszeiten (Schalter „Geöffnet“, je Block 4 Felder, „+ Zeitraum“ für Mittagspause), Mindestbesetzung, Notdienst, Bereiche & Pflichttätigkeiten, Kundenregeln. Globale Einstellungen: Qualifikationen, Tätigkeiten & Bereiche, Abwesenheitsarten (empfohlen: alle „Grund vertraulich“), Zeitbereich, Stempeltoleranz. Stand des Einrichtungsassistenten (x von 12) im Blick behalten. Details `references/einstellungen.md`.

## Freigeben und Export

„Freigeben“ macht den Plan für alle sichtbar (Mein Dienstplan, App): **nur auf ausdrücklichen Wunsch der Leitung**. „Auf Planung setzen“ nimmt ihn zurück. Export nur als PDF (A3/A4, quer/hoch).

## Dienstplan auslesen und abgleichen

Nach `references/dienstplan-lesen.md`: Scroll-Lesen der virtualisierten Ansicht, Normalisierung je Tag, Prüfsumme je Person, nur Abweichler tageweise aufschlüsseln, Feiertage ausnehmen. Ergebnis als Liste an die Leitung, erst nach Entscheidung ändern, je Änderung Dialogprüfung, am Ende Kontrolllauf.

## Nach dem Einsatz

Erkenntnisse in `01_Module/Dienstplan/LERNNOTIZEN.md`, Festlegungen in ENTSCHEIDUNGEN.md.
