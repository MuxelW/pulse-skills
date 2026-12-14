---
name: pulse-personal
description: PULSE Personal und Benutzerverwaltung bedienen. Mitarbeitende einzeln oder per Massenimport anlegen, Benutzer bearbeiten (Gruppen, Zeiterfassungs-Zugang, Berechtigungen), Verträge mit Sollzeitmodell, Feiertagsbewertung und Urlaubskonto anlegen und korrigieren. Für „neue Mitarbeiterin in Pulse“, „Vertrag anlegen“, „Wochenstunden ändern“, „Zeiterfassung per App freischalten“. Baut auf pulse-grundlagen auf.
---

# PULSE Personal

Geprüft: 12/2026. Erst `pulse-grundlagen` (Konfig, Sicherungen, Datenschutz). Hausstandards für Verträge stehen in `PULSE_KONFIG.md` Abschnitt 6.

## Wo ist was

| Funktion | Weg |
|---|---|
| Benutzerliste, Anlegen, Massenimport | `/settings/user-admin`: Zugriffsrechte verwalten · Benutzer hinzufügen · Massenimport |
| Benutzer bearbeiten | Zeile → „…“ → „Bearbeiten“ (Reiter 1 Grundinformationen · 2 Gruppen · 3 Zeiterfassung · 4 Berechtigungen) |
| Personalakte, Vertrag | `/people/personnel` → Kachel → Reiter Mitarbeiterdaten · Beschäftigungsdaten · Fähigkeiten · Vertrag · Verwaltung |
| Stammdaten | `/settings/master-data`: Filialen, Bereiche, Qualifikationen, Gruppen, Smartboards, Einstellungen |
| Skills (für Smart Booking) | `/people/skills-management` |

## Benutzer anlegen

**Viele Personen: Massenimport** (bevorzugt, Details `references/massenimport.md`): Vorlage „PULSE Importvorlage“, Spalte „Gruppe“ manuell zuordnen, Prüftabelle korrigieren, Geburtsdaten live eintragen, „X Mitarbeitende erstellen“.

**Einzeln:** Benutzerverwaltung → „Benutzer hinzufügen“.
1. Reiter „Registrierung: Mit E-Mail“ (verschickt **sofort** eine Einladung, nur mit Freigabe) oder „Ohne E-Mail“ (Zugang `vorname.nachname`, Login-Unterlagen-PDF lädt der Mensch selbst).
2. E-Mail, Nachname, Vorname, Geburtstag (TT.MM.JJJJ, Pflicht; nur live aus der Quelle, nie speichern; fehlt es, Hausregel aus der Konfig).
3. Anrede, Qualifikation, **erst Filiale, dann Bereich** (Bereich hängt von der Filiale ab), Escape nach jeder Auswahl. Zuordnung Qualifikation → Bereich laut Konfig.
4. Gruppe: „Mitarbeiter“ ist vorgewählt, Filialleitungen zusätzlich „Filialleiter/-in“ (mit Filiale).
5. „Nutzung Zeiterfassung“ anhaken, dann Kanäle laut Konfig (App, Smartboard, Webportal).
6. „Hinzufügen“ ist gesperrt, solange ein Pflichtfeld fehlt (`.ng-invalid` prüfen). Meldung „Benutzer wurde erfolgreich angelegt“.

Lizenzgrenze beachten (Anzeige oben rechts). Danach die Person in die Dienstplanung holen (`pulse-dienstplan`) und Vertrag anlegen.

## Benutzer bearbeiten (auch als Massenlauf)

Zeile → „…“ (`button.action-trigger`, öffnet per JS nicht immer beim ersten Klick: `aria-expanded` prüfen) → „Bearbeiten“. Zeiterfassungs-Kanäle sind Auswahlkarten (`is-selected`). **„Speichern“ gibt es nur auf Reiter 4**, also erst dorthin wechseln. Personenprüfung über Vor-/Nachname im Dialog. Speichern dauert bis 18 s. Die Liste lädt nur ca. 24 Zeilen und baut sich nach jedem Speichern neu auf. Tempo ca. 6–8 s je Person.

## Vertrag anlegen

Personal → Kachel → Reiter **Vertrag** → „Neuen Vertrag erstellen“. Schritte und Feldtechnik in `references/vertrag.md`. Kurz:
1. **Grunddaten:** Vertragsbeginn, Berechnungsbeginn, Vertragsart, Vergütungsart (nur die Art, **nie Beträge**), Arbeitstage anklicken (erst dann erscheint „Wochenstunden“), Wochenstunden mit Dezimalpunkt.
2. **Startwert kum. Stundenkonto:** in der Regel **+0:00**. Überstunden kommen per Korrekturbuchung (`pulse-zeitkonten`). Nach dem Speichern prüfen: in der Praxis stand hier mehrfach versehentlich der Wert der Wochenstunden, und eine spätere Vertragskorrektur dieses Feldes lehnt PULSE ab.
3. **Feiertagsbewertung:** bewusst **„Sollzeit“**. Der Standard „Keine“ erzeugt an Feiertagen Minusstunden.
4. **Sollzeitmodell:** „Durchschnittliche Sollzeit“ oder „Dynamischer Sollzeitzyklus“ (1–12 Wochen, Tageswerte, Summe muss Wochenstunden × Zykluswochen ergeben). Woche 1 = Woche des Berechnungsbeginns bzw. Zyklus-Anker. Muss zur Rollierung passen.
5. **Urlaubskonto:** Kontoart (tagebasiert / nur informativ), Urlaubsjahr, Anspruchsberechnung (z. B. „Deutsche Regel mit gesetzlichem Minimum“: hebt zu niedrige Ansprüche auf 20 × Arbeitstage/5 an), Grundanspruch, Übertrag & Verfall.
6. „Vertrag speichern“ → Zusammenfassung prüfen (Dialogtext „Ersten Vertrag für … speichern“) → „Version veröffentlichen“ → Dialog Urlaubskonto (optional Korrekturbuchung) → „Speichern“.

Kontrolle: Vertragsübersicht (Startwert, Wochenstunden, Status). Die Kopfzeile „2 × 36,00 h“ ist nur ein Durchschnitt; maßgeblich ist die Tabelle im Schritt „Sollzeitmodell“ mit den Tageswerten je Woche.

Hinweise:
- Meldung „x abgeschlossene Wochen benötigen Korrekturbuchungen“ erscheint, wenn der Vertragsbeginn in der Vergangenheit liegt. Kein Handlungsbedarf, wenn der Berechnungsbeginn später liegt.
- Eine Version lässt sich 24 h lang über das Audit-Protokoll zurücksetzen.
- Bewusst abweichende Sollzeit (z. B. Plan liegt dauerhaft 15 Min unter Vertrag): dynamischen Zyklus mit den Plan-Tageswerten anlegen und die Differenz auf einen Tag legen; Rollierung mit echten Zeiten, beim Aktivieren dynamische Sollzeit aus.

## Vertrag ändern

- **Korrektur** (Fehler in V1, keine neue Version): „Vertrag bearbeiten“ → Warnung bestätigen → Reiter **Korrektur** → Balken „V1 …“ anklicken → „Übernehmen“ → ändern → „Vertrag speichern“ → Änderungsgrund (Pflicht), Checkbox „Zeitkonten neu berechnen“ → „Korrektur speichern“.
- **Folgeänderung** (z. B. neue Wochenstunden ab Datum): erzeugt eine neue Version ab Datum. Passt dazu eine Folge-Rollierung (`pulse-dienstplan`).

## Regeln

- Verträge, Benutzeranlage und Massenänderungen nur nach Freigabe, immer erst eine Testperson.
- Reiter „Arbeitszeitplan › Abrechnungsrelevante Felder“ (Stundenlohn, Gehalt, Sonderzahlungen) nicht öffnen, nicht lesen, nicht füllen.
- Nur ansehen = Entwürfe mit „Abbrechen“ bzw. „Änderungen verwerfen“ schließen.

## Nach dem Einsatz

Erkenntnisse in `01_Module/Personal/LERNNOTIZEN.md`, Festlegungen in ENTSCHEIDUNGEN.md.
