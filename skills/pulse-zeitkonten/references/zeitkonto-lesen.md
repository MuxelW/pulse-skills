# Zeitkonto und Urlaubskonto per Skript lesen

## Person wechseln

- Auswahlfeld oben `.field-box--select` klicken (bis zu 4 Versuche, bis `.sb-item` erscheint), Eintrag per exaktem Namen klicken.
- Warten, bis die Auswahl den Namen zeigt, dann noch ca. 3,5 s. Danach warten, bis `app-table-day-row` da ist oder „Keine Zeitkontodaten“ erscheint.
- Gleiche Nachnamen: Vornamen prüfen.
- Der gewählte Reiter bleibt beim Personenwechsel erhalten, der gewählte Zeitraum **nicht sicher**: je Person den Kopf prüfen (z. B. „Mo., 30. Nov.“) und mit „Vorheriger/Nächster Zeitraum“ nachziehen.
- Nie zwei Läufe parallel, sonst landen Werte bei der falschen Person.

## Monatstabelle Zeitkonto

Zeilen `app-table-day-row`; Zellen unter `row.firstElementChild.firstElementChild.children[1].children`, Tag in `children[0]`. Spalten (Stand 12/2026):

| Index | Spalte |
|---|---|
| 0 | Stempelzeiten |
| 1 | Geplante Schicht |
| 2 | Pausen |
| 3 | Ist |
| 4 | Soll |
| 5 | Plan (netto) |
| 6 | Korrekturbuchung |
| 7 | Buchungssumme |
| 8 | kumuliert |
| 11 | Status (z. B. Fehltag) |

Spaltenreihenfolge vor jedem Lauf an einer Person per Screenshot bestätigen, PULSE ändert Tabellen gelegentlich.

## Urlaubskonto

Reiter Urlaubskonto, Kachel des Jahres anklicken. Karte besteht aus `dt`/`dd`-Paaren: Übertrag, Anspruch, Genommen, Korrekturen, Aktueller Stand. Vergleichswert gegen eine Quelle ist „Aktueller Stand“ vor dem Stichtag.

## Doppelbuchungs-Sperre

- Urlaub: „Korrekturen“ im Rechenweg ≠ 0 → überspringen.
- Stunden: Spalte Korrekturbuchung am Buchungstag ≠ ±0:00 → überspringen (oder bewusst ändern).

## Ergebnisformat

`03_Arbeitsstand/JJJJ-MM-TT_Abgleich_Zeitkonten/`:
- `abgleich.csv`: Person; Quelle; PULSE; Differenz; Status
- `ERGEBNIS.md`: Stichtag, Methode, Anzahl gleich/abweichend, Abweichungsliste, offene Entscheidungen, nach Freigabe: was geändert wurde.

## Plausibilitätsprüfung nach Vertragsanlage

Kumulierter Stand am ersten Tag = Buchungssumme des Tages. Weicht er ab, steht im Vertrag ein Startwert (häufiger Fehler: Wochenstunden im Startwert-Feld).

## Gelöschte Buchungen erkennen

Korrekturbuchungen können versehentlich (auch von anderen) gelöscht werden. Beim Kontrolllauf auch prüfen, ob erwartete Buchungen noch da sind. Wiederherstellen als neue Buchung mit Kommentar „Wiederhergestellt TT.MM.JJJJ“.
