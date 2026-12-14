# PEP-Einstellungen (Einrichtungsassistent)

Zahnrad ganz rechts in der Werkzeugleiste. Der Assistent zählt global und je Filiale (z. B. „3/7“). Der Zähler in der Filialliste kann veraltet sein; im geöffneten Auswahlfeld steht der aktuelle.

## Global

| Abschnitt | Empfehlung aus der Praxis |
|---|---|
| Qualifikationen & Skills | Qualifikationen wie in der Benutzerverwaltung (Apotheker/in, PTA, PKA, Azubi, Aushilfe) |
| Tätigkeiten & Bereiche | Je Bereich mindestens eine Tätigkeit, dazu Notdienst, Botendienst, Berufsschule. **Ohne Tätigkeit lässt sich keine Schicht speichern.** Neu angelegte Tätigkeiten erschienen im Assistenten-Browser teils nicht sofort; im Zweifel die Leitung oder den PULSE-Support anlegen lassen |
| Abwesenheiten | alle Arten „Grund vertraulich“ |
| Zeitbereich begrenzen | z. B. 06:00–21:00, macht die Ansicht kompakter |
| Stempeltoleranz | wie in Stammdaten (siehe `pulse-zeitkonten`) |

## Je Filiale

| Abschnitt | Hinweis |
|---|---|
| Filialfarbe | Hex frei wählbar; färbt Filialzeile und Kalender, Schichtbalken bleiben nach Tätigkeit gefärbt |
| Öffnungszeiten | je Tag Schalter „Geöffnet“, 4 Felder (Std, Min, Std, Min), „+ Zeitraum“ für Mittagspause (8 Felder). Feiertage pflegt PULSE im Kalender |
| Mindestbesetzung | Regeln je Bereich/Zeit; Grundlage für Warnungen und den Planungssimulator |
| Notdienst | ICS-Import der Kammer, Zuordnung der Personen |
| Bereiche & Pflichttätigkeiten, Kundenregeln, Kundenfrequenz-KI | noch wenig Erfahrung (siehe Roadmap) |

Je Abschnitt einzeln speichern, Meldung „Speichern erfolgreich!“ abwarten, vor dem Filialwechsel prüfen.
