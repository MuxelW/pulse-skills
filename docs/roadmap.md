# Roadmap: Lücken und nächste Skills

Stand 12/2026. Sortiert nach Nutzen im Apothekenalltag.

## A. Wiederkehrende Abläufe, die noch fehlen (hoher Nutzen)

| Thema | Warum wichtig | Ziel-Skill |
|---|---|---|
| **Urlaubsanträge und Arbeitszeit-Anträge bearbeiten** | Mitarbeitende beantragen in der App Urlaub bzw. „Arbeitszeiten bearbeiten“ (vergessenes Stempeln). Die Leitung prüft wöchentlich. Ablauf genehmigen/ablehnen und Übersicht offener Anträge ist nicht beschrieben | pulse-zeitkonten / pulse-dienstplan |
| **Monatsabschluss und Lohnexport** | Stunden, Zuschläge, Notdienste ans Lohnbüro bzw. Steuerberatung. Exportformate (CSV, DATEV?) unbekannt | neu: pulse-monatsabschluss |
| **Eintritt und Austritt** | Onboarding: Benutzer, Vertrag, PEP, Rollierung, Chatgruppen, Smartboard. Offboarding: Vertrag beenden, Resturlaub/Stunden abrechnen, Benutzer deaktivieren, Lizenz frei, aus Gruppen nehmen | neu: pulse-ein-austritt (Checkliste über die Fach-Skills) |
| **Jahreswechsel** | Urlaubsübertrag und Verfall prüfen, neue Ansprüche, Feiertage im Smart Booking sperren, Notdienst-ICS fürs neue Jahr importieren | pulse-zeitkonten / pulse-dienstplan |
| **Dienstplan monatlich erstellen** | Abweichungen von der Rollierung, Urlaubsvertretung, Mindestbesetzung prüfen, Planungssimulator, Freigabe | pulse-dienstplan |

## B. Module, die noch nicht erkundet sind

| Modul | Bereiche | Stand |
|---|---|---|
| Kalender+ | Termine, Besprechungen, PULSE Meet | nicht erkundet |
| PULSE Mail | Mail innerhalb von PULSE | nicht erkundet |
| Wissen | Brain, Doc-Chat-Dokumente, Office Cloud, QMS / QMS Plus, Motion | nicht erkundet |
| Daten | Exporte, Copilot, Auswertungen | nicht erkundet (Exportformate, API?) |
| Schicht-Marktplatz | Tausch- und Besetzungsanfragen, Limits | nur gesichtet |
| PEP-Einrichtung | Mindestbesetzung, Bereiche & Pflichttätigkeiten, Kundenregeln, Kundenfrequenz-KI, PEP KI Dienstplanung | teilweise |
| Weitere | Smart Delivery+ (Botendienst), Coolcheck (Temperatur), Focus+, PULSE Care, Website Studio, AMK News | nicht erkundet |

## C. Offene Fragen an PULSE (Support oder Produktteam)

1. **Automatischer Pausenabzug:** Schalter in den Stammdaten vs. FAQ („nur Hinweis“). Was gilt?
2. **Stempeltoleranz:** Zeitkonto-Einstellungen und Stammdaten zeigten zeitweise Unterschiedliches.
3. **Smart Booking und Feiertage:** „An Feiertagen“ aus, trotzdem Slots an Feiertagen.
4. **Vertragskorrektur des Startwerts** wird mit „Nothing would change“ abgelehnt.
5. **Neue Tätigkeit** erscheint nicht sofort in der Liste der PEP-Einstellungen.
6. **API oder Import** für Rollierungen, Verträge und Korrekturbuchungen? Würde Massenläufe per Oberfläche ersetzen.
7. Stabile Test-Attribute (`data-test`) für Dialoge: würde die Automatisierung deutlich robuster machen.

## D. Verbesserungen am Repository

- Trigger-Tests (Evals) je Skill: Beispielsätze, die den Skill auslösen sollen bzw. nicht.
- Kleine JS-Bibliothek (`tools/pulse-helfer.js`) mit Setter, Warteschleife, Personenwechsel, Prüfsumme zum Einfügen ins JS-Werkzeug.
- Englische Kurzfassung je Skill, falls PULSE außerhalb Deutschlands genutzt wird.
