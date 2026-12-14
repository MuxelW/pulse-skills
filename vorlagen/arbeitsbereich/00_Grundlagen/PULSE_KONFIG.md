# PULSE-Konfiguration dieser Apotheke

> Einmal ausfüllen. Die pulse-Skills lesen diese Datei vor jeder Arbeit. Keine Gehälter, keine Gesundheitsdaten, keine Kennwörter hier eintragen.

Stand: TT.MM.JJJJ

## 1. Apotheke und Zugang
- Name (Verbund/Apotheke):
- PULSE-Portal: https://portal.pulse-team.de
- Anmeldung: macht immer der Mensch selbst.
- Bevorzugter Browser für lange Läufe (viele Personen): eingebauter Claude-Browser / Claude in Chrome
- Bevorzugter Browser für kurze Aufgaben:
- Lizenzen (aktive Benutzer laut Benutzerverwaltung):

## 2. Freigaben und Rollen
| Rolle | Person | Darf freigeben |
|---|---|---|
| Inhaber/in | | alles |
| Filialleitung | | Dienstplan der eigenen Filiale |
| QMB / Personalverantwortung | | |

- Wer gibt Massenläufe frei (Testfall prüfen):
- Wer darf den Dienstplan freigeben lassen:
- Wer darf Nachrichten/Newsfeed/Aufgaben mit Push auslösen lassen:

## 3. Filialen
| Kürzel | Name in PULSE | Filialleitung | Farbe (Hex) | Öffnungszeiten |
|---|---|---|---|---|
| F1 | | | | |

## 4. Bereiche, Tätigkeiten, Qualifikationen
- Bereiche (PEP): z. B. HV, Backoffice, Labor
- Zuordnung Qualifikation → Bereich: z. B. Approbierte/PTA → HV, PKA → Backoffice
- Tätigkeiten (Pflicht je Schicht): z. B. HV, Backoffice, Botendienst, Notdienst, Berufsschule
- Qualifikationen: z. B. Apotheker/in, PTA, PKA, Azubi, Aushilfe
- Gruppen: Mitarbeiter/-in, Filialleiter/-in

## 5. Abwesenheiten
- Namen, die gelesen und geschrieben werden dürfen (`abwesenheiten_erlaubt`): Urlaub, Feiertag, Frei, Überstundenausgleich, Fortbildung, Ausbildung
- Alles andere: nur „abwesend“. Krankmeldungen trägt Claude nicht ein.
- Zuordnung Altsystem → PULSE (falls Migration): z. B. „Frei“ → Abwesenheit „Überstunden“ (Abbau ohne Gutschrift)

## 6. Verträge (Hausstandard)
- Vertragsbeginn / Berechnungsbeginn:
- Vergütungsart (nur Art, keine Beträge):
- Feiertagsbewertung: Sollzeit (Standard „Keine“ erzeugt Minusstunden)
- Sollzeitmodell: Durchschnitt / Dynamischer Sollzeitzyklus, Zyklus-Anker:
- Urlaubskonto: Tagebasiert, Kalenderjahr, Deutsche Regel (mit/ohne gesetzliches Minimum)
- Sonderfälle (z. B. Inhaber „Urlaub nur informativ“):

## 7. Zeiterfassung
- Kanäle: App / Smartboard / Webportal
- Stempeltoleranz:
- Pausenregel:
- Notdienste: gestempelt ja/nein, im Stundenkonto ja/nein (Auszahlung?)
- Personen ohne Zeiterfassung (Ist = Plan):

## 8. Rollierungen
- Namensschema: z. B. „Standardplan ab TT.MM.JJJJ“
- Pausen-Standard bei ganzen Tagen:
- Dynamische Sollzeit beim Aktivieren: aus (Vertrag führt den Zyklus) / an

## 9. Notdienste
- Quelle: ICS der Kammer / Notdienstplan
- Personen ohne PULSE-Konto, die Notdienst machen (nicht übertragen):

## 10. Aufgaben und Kommunikation
- Führendes Aufgabensystem für die Apotheke:
- Private To-dos der Leitung (nicht in PULSE):
- Einheitliche Markierungen (Tags) in Tasks+:
- Chatgruppen-Schema:

## 11. Führende Systeme
| Bereich | Führend | Bemerkung |
|---|---|---|
| Personal, Dienstplan, Zeitkonten | PULSE | |
| Aufgaben | | |
| QM-Dokumente | | |
| Kalender, Kommunikation, Wissen | | |

## 12. Ablage
- Arbeitsbereich liegt unter:
- HR-Unterlagen (Verträge, Zeugnisse) liegen unter: (Claude liest dort nur nach Aufforderung)
- Löschfrist Arbeitsstand: 30 Tage
