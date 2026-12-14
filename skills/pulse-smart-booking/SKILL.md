---
name: pulse-smart-booking
description: Online-Terminbuchung mit PULSE Smart Booking einrichten und pflegen. Leistungen (z. B. pharmazeutische Dienstleistungen, Bluttests, Impfungen) mit Dauer, Preis, Skills und Symbol anlegen, buchbare Zeitfenster je Filiale erstellen, Feiertage und Einzeltage sperren, Buchungsportal gestalten und veröffentlichen, Buchungslink auf der Website einbinden. Baut auf pulse-grundlagen auf.
---

# PULSE Smart Booking

Geprüft: 12/2026. Erst `pulse-grundlagen`. Veröffentlichen des Portals und „Im Buchungsportal anzeigen“ machen Leistungen für Kundinnen und Kunden buchbar: nur mit Freigabe. Pharmazeutische Inhalte (Vorbereitungshinweise, Beschreibungen) gibt ein Approbierter frei.

## Wo ist was

| Funktion | Weg |
|---|---|
| Übersicht | `/booking/dashboard` |
| Leistungen | Smart Booking › Leistungen, Button „Dienstleistung hinzufügen“; Bearbeiten = erstes Element in der letzten Tabellenspalte |
| Zeitfenster | `/booking/calendar` |
| Buchungsportal | `/booking/website-editor` (Konfiguration „Allgemein“/„Spezifisch“, 11 Schritte) |
| Buchungslink | Smart Booking › Einstellungen › „Generierter Link“ |
| Skills für Zuweisung | Personal › Skills-Management `/people/skills-management` |
| Buchungen im Dienstplan | PEP › Filter › Ansicht › „Buchungen aus Smart Booking anzeigen“ |

## Leistung anlegen

Pflicht: Name, Farbe, Filiale(n), Kategorie, Erforderliche Skills, Dauer (Min.), Mitarbeiterverfügbarkeit (Min.), Währung, Betrag, Parallele Buchungen, Terminart (Präsenz/Video). Optional: Tags, Erforderliche Person, „Im Buchungsportal anzeigen“, Symbol 400 × 400, Detailbild 1000 × 1000, Beschreibung, Stichpunkte, Vorbereitungshinweise, Dateien.
- **Ohne Personen mit dem erforderlichen Skill gibt es keine automatische Zuweisung.** Skill vorher anlegen und Personen zuordnen.
- **Jede Leistung mit Beschreibung füllen.** Leere Beschreibungen zeigt das Portal mit einem unpassenden Platzhaltertext.
- Smart Booking nutzt die PEP-Planung zur Zuweisung: wer nicht im Dienst ist, bekommt keine Termine.
- Feldtechnik und Bild-Upload: `references/feldtechnik.md`.

## Zeitfenster erstellen

Filiale-Tab oben → Leistung über „+“ wählen (Mehrfachauswahl; für das Anlegen genau eine anhaken) → Zeitraum im Kalender **mit der Maus ziehen** (im Dialog nicht editierbar) → Dialog: nicht wiederholt / wiederholen / wöchentlich / benutzerdefiniert, Wochentage, „An Feiertagen“ → „Zeitfenster erstellen“.
- Startpunkt knapp unter der Stundenlinie ansetzen, sonst beginnt der Slot 15 Min früher. Zoom-Schieber (`input[type=range]`) auf Minimum, dann passt ein Vormittag ins Bild.
- Mülleimer am Slot rechts öffnet „Slot löschen“: Vorsicht, Abbrechen.
- **Die Leistungsauswahl bleibt pro Benutzer gespeichert.** Am Ende alle Leistungen wieder anhaken, sonst sieht die Leitung nur eine.
- Kontrolllauf: eine Woche und eine Stichprobe Monate später.

## Feiertage und Einzeltage sperren

„An Feiertagen“ aus hat in der Praxis **nicht** verhindert, dass an Feiertagen Slots angezeigt wurden. Deshalb Tage aktiv sperren: Wochenansicht, Schloss im Spaltenkopf `button.fc-day-header-lock-btn[data-calendar-day-key="JJJJ-MM-TT"]`, aria-label „Tag sperren“/„Tag freigeben“. Klick sperrt sofort, gilt je Filiale für alle Leistungen.
- Skript: Wochen mit `button.nav-arrow[aria-label=Weiter]` blättern, nur bei „Tag sperren“ klicken (keine Doppelsperre).
- Werktags-Feiertage des Bundeslands plus Heiligabend und Silvester, falls geschlossen. **Jährlich für das Folgejahr wiederholen** (Aufgabe in Tasks+ anlegen lassen).

## Buchungsportal

`/booking/website-editor`, 11 Schritte, dann „Veröffentlichen“. Name, Branding-Link (eigene Website), Schrift, Farben, Hintergrund, Kategorien-Filter, Fußzeile (max. 5 Leistungen), Kontakt, Impressum, Datenschutz (nur URL-Feld).
- **Vorlagen-Werbeaussagen ersetzen** (z. B. Gründungsjahr, Prozentangaben): nur wahre Angaben der eigenen Apotheke.
- Logo-Box im Kopf ist klein (ca. 120 × 48 px): mehrere Logos nebeneinander sind nicht lesbar.
- Eigenes Hintergrundbild wird ohne Abdunklung gezeigt, weiße Schrift liegt direkt darauf: Bild selbst dunkel genug machen.
- Datenschutz: eigene Seite zur Terminbuchung verlinken; Inhalt mit der Leitung bzw. dem Datenschutzbeauftragten klären (Gesundheitsdaten).
- Verborgene Leistungen (Portal aus) bleiben intern und über eigenen Link buchbar.

## Website-Einbindung

Buchungslink (`https://patient-booking.pulse-team.de/general-store/<id>`) als Button, Text-Link oder verlinktes Banner einbinden. Baukasten-Websites erlauben oft keine iFrames; dann Link. Bietet der Website-Anbieter eine eigene Terminbuchung, nicht parallel betreiben. Banner für Desktop am besten im Format 16:9.

## Nach dem Einsatz

Erkenntnisse in `01_Module/Smart_Booking/LERNNOTIZEN.md`.
