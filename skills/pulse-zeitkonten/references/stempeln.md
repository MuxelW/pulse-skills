# Zeiterfassung: Einstellungen und Verhalten (Stand 12/2026)

## Wo eingestellt

- **Stammdaten › Einstellungen** (`/settings/master-data`): Einstempel-/Ausstempel-Toleranz, Stempelautomatik, automatischer Pausenabzug, „Nach bestimmter Zeit ausstempeln“, Geofencing, IP-Beschränkung, Feiertage (PULSE-Liste je PLZ).
- **Alle Zeitkonten › Zahnrad** (Zeitkonto-Einstellungen): Toleranzen Ein/Aus/Pausen. Kann von den Stammdaten abweichen: beide prüfen.
- **PEP › Einstellungen › Stempeltoleranz**.
- **Benutzer bearbeiten › Reiter Zeiterfassung**: Kanäle Webportal, App, Smartboard je Person.
- **Stammdaten › Smartboards**: welche Module je Filiale auf dem Smartboard aktiv sind.

## Verhalten

- Toleranz rundet nur **in Richtung Plan**: bis X Min zu früh eingestempelt → Schichtbeginn; bis X Min zu spät ausgestempelt → Schichtende. Zu spät ein, zu früh aus oder außerhalb der Toleranz → minutengenau.
- „Zeiterfassung nutzen“ an: Ist kommt nur aus Stempelungen. Abschalten gilt **rückwirkend für die ganze Historie** (Ist = Plan).
- Vergessenes Ausstempeln endet automatisch zur eingestellten Uhrzeit (z. B. 21:00) und erzeugt große Ist-Werte.
- Vergessenes Stempeln: Mitarbeitende beantragen „Arbeitszeiten bearbeiten“ im eigenen Zeitkonto, die Leitung prüft.
- Pausen: Die PULSE-FAQ sagt, Pausen werden **nicht** automatisch abgezogen (Pausenregel nur Hinweis), obwohl in den Stammdaten ein Schalter „Automatischer Pausenabzug“ existiert. In der Praxis wurde ohne gestempelte Pause nichts abgezogen. Wer „Pause ohne Stempeln“ will, muss das mit dem PULSE-Support klären oder Pausen stempeln lassen. Am ersten Stempeltag an einer Person nachrechnen.
- Tagesdetail „Prognose“ heißt: Tag noch nicht verbucht. Am Folgetag erneut prüfen.

## Notdienste

Ob Notdienste gestempelt werden und ins Stundenkonto laufen, ist eine Hausregel (Konfig Abschnitt 7). Werden sie ausbezahlt: nicht stempeln, keine Korrekturbuchungen, bei Sammelkorrekturen herausnehmen.

## Vor dem Start der Zeiterfassung (Checkliste)

1. Kanäle je Person gesetzt (App/Smartboard/Webportal).
2. Toleranzen in Stammdaten **und** Zeitkonto-Einstellungen gleich.
3. Pausenregel geklärt (siehe oben).
4. Startwerte in den Verträgen = 0 bzw. gewollt.
5. Zeitraum vor dem Start: Sammelkorrektur „Ist = Plan“ eingeplant.
6. Team informiert (Newsfeed, nur mit Freigabe): ab wann, wie, was mit Minusstunden vor dem Start passiert.
