# Dienstplan auslesen und abgleichen

## Lesen in `/pep/admin` (Wochenansicht)

1. Alle Filialgruppen aufklappen.
2. Scroll-Container `app-pep-calendar.calendar-container` in 30-%-Schritten scrollen und sammeln (Liste virtualisiert), nach jedem Schritt ca. 1,2 s warten.
3. Einträge: `[data-test=calendar-timeslot]`, Inhalt im `aria-label`: „08:30 - 12:30“, „Urlaub, 00:00 - 23:59“, „Notdienst, 18:30 - 08:30“.
4. Person: `document.elementFromPoint(<x der Mitarbeiterspalte>, y)`; Suche auf die Personenspalte begrenzen (Menüeinträge der Seitenleiste werden sonst als Namen erkannt).
5. Tag: aus den Tageszahlen im Kopf die Spaltengrenzen berechnen. Balkenkanten können in die Folgespalte ragen: Startspalte über die linke Kante bestimmen, mehrtägige Balken über Breite / Spaltenbreite.
6. Notdienst nur am Starttag zählen.
7. Wochenwechsel: `aria-label=Weiter/Zurück`, danach warten bis die erste Tageszahl stimmt (mind. 3,5 s). Jede Woche zweimal lesen und vergleichen.
8. Ganztägige Abwesenheit an einem Tag → Schichten desselben Tages ignorieren (liegen darunter im DOM).

## Normalisieren (sofort beim Lesen)

- Abwesenheitsgründe auf `abwesenheiten_erlaubt` bzw. „abwesend“ abbilden, bevor irgendetwas gespeichert wird. Krankmeldungen nie speichern.
- Je Person und Tag eine Zeichenkette: `A:U` (Urlaub), `A:X` (andere ganztägige Abwesenheit), sonst sortierte Zeiten `08:30-12:30|14:00-18:30`, Notdienst als Flag `N` am Starttag, Teilabwesenheit `TA`.
- Feiertage herausnehmen, wenn die Quelle sie je Person als Abwesenheit führt, PULSE aber zentral.

## Vergleich per Prüfsumme

1. In beiden Quellen gleich normalisieren.
2. Prüfsumme je Person (Funktion in `pulse-grundlagen/references/skript-muster.md`) vergleichen.
3. Nur Abweichler tageweise aufschlüsseln.
4. Einzelne eintägige Balken werden beim Scroll-Lesen gelegentlich übersehen: jede Abweichung „fehlt in PULSE“ vor einer Buchung per Screenshot gegenprüfen.

## Ergebnis

`03_Arbeitsstand/JJJJ-MM-TT_Dienstplanabgleich/ERGEBNIS.md`: Zeitraum, Methode, Personen gleich/abweichend, Abweichungsliste (Person, Tag, Quelle, PULSE), Vorschlag. Erst nach Entscheidung der Leitung ändern.
