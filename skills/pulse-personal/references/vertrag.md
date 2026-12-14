# Vertrag: Felder, Technik, Prüfung

## Felder je Schritt

| Schritt | Feld | Hinweis |
|---|---|---|
| 1 Grunddaten | Vertragsbeginn | z. B. Eintritt bzw. Übernahmedatum |
| | Berechnungsbeginn | ab hier rechnet PULSE Soll/Ist. Bei Migration ein einheitlicher Stichtag |
| | Vertragsart | Unbefristet / Befristet |
| | Vergütungsart | nur die Art (Monatsgehalt, Stundenlohn). Das Auswahlfeld hängt am Label der Vergütung und öffnet manchmal erst im 2.–3. Versuch |
| | Arbeitstage | `button.ct-daypill` (`is-on`); alle Tage, die im Standardplan irgendwann belegt sind |
| | Wochenstunden | `type=number`, Punkt (29.75). Leer → Zyklusraster erscheint nicht |
| 2 Startwert | Startwert kum. Stundenkonto | +0:00, Überstunden per Korrekturbuchung. Nach Speichern kontrollieren |
| 3 Feiertage | Feiertagsbewertung | **Sollzeit** (Standard „Keine“ = Minusstunden) |
| 4 Sollzeitmodell | Durchschnitt / Dynamischer Sollzeitzyklus | Zykluslänge über Button „n W“, Tagesstunden `input.cw-stepper__val` mit Komma („4,50“), max. 14 h/Tag, Summe = Wochenstunden × Zykluswochen |
| 5 Urlaub | Kontoart | tagebasiert; „Nur informativ“ z. B. für Inhaber |
| | Urlaubsjahr | Kalenderjahr |
| | Anspruchsberechnung | z. B. Deutsche Regel mit gesetzlichem Minimum |
| | Grundanspruch | `type=number`, Kommastellen möglich (17.5) |
| | Übertrag & Verfall | Hausregel, Standard „Kein automatischer Verfall“ |

## Dynamischer Sollzeitzyklus richtig ausrichten

- Tageswerte = Netto-Stunden aus dem Standardplan (Dienst minus Pause), nicht der Durchschnitt.
- Woche 1 des Zyklus liegt fest (Woche des Berechnungsbeginns bzw. ein fester Anker wie KW 1). Den Plan so drehen, dass die Planwoche, die in diese Kalenderwoche fällt, Woche 1 wird:
  `Index = (Wochen zwischen Plan-Start-Montag und Anker-Montag) mod Zykluslänge`
- Die Rollierung im PEP muss dieselbe Reihenfolge haben. Kontrolle: in der Dienstplanung Plan = Soll je Woche.

## Urlaub im Startjahr

Beginnt die Berechnung unterjährig, rechnet PULSE für das Startjahr nur den anteiligen Anspruch (Grundanspruch / 12 je Monat, 2 Nachkommastellen, z. B. 26 → 2,17 für einen Monat). Resturlaub aus dem Altsystem kommt als Korrekturbuchung dazu: `Korrektur = Rest laut Altsystem − anteiliger Anspruch` (kann negativ sein). Ablauf in `pulse-zeitkonten`.

## Prüfung ohne Screenshots

- Vor „Version veröffentlichen“ den Dialogtext lesen („Ersten Vertrag für … speichern“: Beginn, Berechnungsbeginn, Wochenstunden, Urlaub, Methode).
- Nach dem Speichern: Vertragsübersicht (Startwert, Wochenstunden, Status „Aktiv/Geplant“), Reiter Sollzeitmodell (Tageswerte).
- Kachelliste als Gegenprüfung über viele Personen: Namen nicht über feste Zeilennummern lesen, manche Karten haben keine Initialenzeile.

## Bekannte Fallstricke

| Problem | Lösung |
|---|---|
| Startwert enthält versehentlich die Wochenstunden | sofort prüfen; nachträglich lässt PULSE die Korrektur dieses Feldes nicht zu („Nothing would change“). Ausgleich dann per Minus-Korrekturbuchung im Zeitkonto mit Kommentar |
| Rollierung aktivieren meldet „The employee is not employed on this date“ | Startdatum liegt vor Vertragsbeginn: Startdatum = Vertragsbeginn, Startwoche neu prüfen |
| Personalmodul zeigt nur eine Filiale | Berechtigung des eigenen Benutzers erweitern lassen, neu laden |
| Kopfzeile „2 × 36,00 h“ wirkt falsch | ist nur Durchschnitt, Tabelle im Schritt Sollzeitmodell ansehen |
