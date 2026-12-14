---
name: pulse-grundlagen
description: Basis für jede Arbeit in der PULSE Team-Software (portal.pulse-team.de) in Apotheken. Arbeitsbereich und Konfiguration, Browser und Anmeldung, Navigation, Felder per Skript setzen, Pflicht-Sicherungen bei Massenläufen, Datenschutz. Immer vor jedem anderen pulse-Skill laden, auch wenn nur „Pulse“, „PEP“, „Tasks+“ oder „Zeitkonto“ erwähnt wird.
---

# PULSE-Grundlagen

Geprüft: 12/2026. PULSE ist eine Angular-App, die Oberfläche ändert sich laufend. Weicht etwas ab: erst ansehen, dann anpassen, Abweichung in den Lernnotizen festhalten.

## 1. Zuerst: Arbeitsbereich und Konfiguration

Vor jeder Arbeit den Arbeitsbereich der Apotheke lesen:
1. `CLAUDE.md` im Arbeitsbereich (Spielregeln).
2. `00_Grundlagen/PULSE_KONFIG.md`: Filialen, Bereiche, Tätigkeiten, wer freigibt, erlaubte Abwesenheitsnamen, Hausstandards für Verträge, Zeiterfassung, Rollierungen.
3. `00_Grundlagen/ENTSCHEIDUNGEN.md`: Festlegungen der Leitung. Sie gehen jeder Vermutung und jedem Skill-Standard vor.
4. `01_Module/<Modul>/LERNNOTIZEN.md` und ggf. `LEITFADEN.md` (Hausabläufe).

Den Ort des Arbeitsbereichs nennt der Mensch oder eine `CLAUDE.md`. Gibt es keinen: einmal fragen, dann nach `references/arbeitsbereich-einrichten.md` anlegen. Fehlt in der Konfig ein Wert, der für den Schritt nötig ist: fragen, nicht raten, Antwort in die Konfig bzw. ENTSCHEIDUNGEN.md eintragen.

Im Folgenden heißt die Person, die laut Konfig freigibt, **die Leitung**.

## 2. Welcher Skill wofür

| Thema | Skill |
|---|---|
| Benutzer, Massenimport, Verträge, Sollzeit, Urlaubsanspruch | `pulse-personal` |
| Stunden-/Urlaubskorrekturen, Zeitkonten lesen und abgleichen, Stempelregeln | `pulse-zeitkonten` |
| PEP+: Rollierungen, Schichten, Abwesenheiten, Notdienste, Freigabe, Filialeinstellungen | `pulse-dienstplan` |
| Tasks+ | `pulse-aufgaben` |
| Doc-Chat-Gruppen, Newsfeed | `pulse-kommunikation` |
| Smart Booking: Leistungen, Zeitfenster, Buchungsportal | `pulse-smart-booking` |
| Umstieg von Apocollect | `pulse-migration-apocollect` |
| Kalender+, Mail, Brain/Wissen, Daten | noch kein Skill: Ablauf „Neues Modul“ (Abschnitt 9) |

## 3. Browser und Anmeldung

- Die Anmeldung macht immer der Mensch. Nie Passwörter eingeben, nie Zugriffstoken aus Local Storage, Cookies oder Netzwerkverkehr lesen. PULSE-Daten über die Oberfläche lesen.
- **Lange Läufe** (viele Personen per Skript): eingebauter Browser der Claude-App, wird nicht gedrosselt, der Mensch meldet sich dort einmal an.
- **Kurze Aufgaben**: Claude in Chrome, dort ist der Mensch meist angemeldet. Die Erweiterung arbeitet in dem Chrome, in dem sie verbunden ist (z. B. am Arbeitsplatz-PC), auch wenn die Sitzung woanders läuft.
- Liegt das Chrome-Fenster im Hintergrund oder verdeckt: Screenshots laufen in Timeout, Timer werden stark gedrosselt (bis Faktor 3–5). JS und Textlesen funktionieren weiter. Fenster nebeneinander statt übereinander legen. Während eines Laufs darf niemand in diesem Fenster klicken.
- Nur in eigenen Tabs arbeiten, selbst geöffnete Tabs am Ende schließen.
- Nach dem Login-Callback landet PULSE oft auf dem Dashboard: Zielseite erneut aufrufen. Keine langen `await` über eine Navigation hinweg.
- Beim ersten Öffnen eines Moduls startet oft eine Tour: „Überspringen“ oder bewusst nutzen (Beispieldaten, ändert nichts).

## 4. Navigation

Kernadressen (vollständig in `references/navigation.md`):
`/dashboard` · `/people/personnel` · `/people/all-times` · `/settings/user-admin` · `/settings/master-data` · `/pep/admin` · `/pep/staff-roster` · `/pep/shift-marketplace` · `/tasks` · `/chat` · `/newsfeed` · `/booking/dashboard` · `/calendar-plus`.

Die Personen-ID (UUID in der URL) ist in Personal, Zeitkonten und Dienstplanung dieselbe. Führt ein Direktlink aufs Dashboard, hat PULSE umgebaut: Link in der Seitenleiste per Text suchen und dessen `href` nehmen.

Hilfe: Button „Wissen“ oben, Suchfeld im Dialog. Gut für Fachfragen (z. B. was eine Abwesenheitsart mit dem Stundenkonto macht). PULSE-Begriffe: Standardplan = **Rollierung**, Sollzeitmuster = **Dynamischer Sollzeitzyklus**.

## 5. Felder per Skript

Kurzfassung, Details und Code in `references/skript-muster.md`:
- Werte mit **nativem Setter** setzen, dann `input` und `change` auslösen; Datumsfelder zusätzlich `keydown Enter`. Tippen fängt der Datepicker oft ab.
- Auswahlfelder: `.field-box` unter dem Label klicken, Option `.sb-item` per Text. Mehrfachauswahl über `aria-selected` prüfen.
- Zahlenfelder `type=number`: Punkt als Dezimaltrenner (17.5). Manche Stepper erwarten Komma („4,50“).
- Uhrzeiten im PEP: Stunde und Minute getrennt setzen.
- Pflichtfeld fehlt, wenn ein Button gesperrt ist: `.ng-invalid` auflisten.
- Rückgabe des JS-Werkzeugs ist auf ca. 1.000 Zeichen begrenzt: in `window.__x` puffern, stückweise abholen, Prüfsumme vergleichen. Lange Läufe als `window.__job=(async()=>{…})()` starten und abfragen. Neu laden = Notbremse.
- Screenshot-Koordinaten ≠ CSS-Pixel. Positionen per JS ermitteln, mit Faktor Screenshot-Breite / `innerWidth` umrechnen. Lieber per Button-Text klicken als per Koordinate.

## 6. Sicherungen (Pflicht bei allem, was mehr als eine Person betrifft)

1. **Testfall zuerst.** Eine Person oder ein Datensatz, die Leitung prüft in PULSE, dann der Rest.
2. **Vor jeder Buchung den Namen im Dialog prüfen.** Personenwechsel dauert manchmal über 3 s, dann gehört der Dialog noch zur vorherigen Person.
3. **Doppelbuchungs-Sperre.** Vorher lesen, ob schon gebucht ist, dann überspringen. So lässt sich ein abgebrochener Lauf gefahrlos neu starten.
4. **Nach Fehlern** Escape senden und offene Dialoge mit „Abbrechen“ schließen, sonst findet die Suche niemanden mehr.
5. **Nie zweimal auf Speichern/Anlegen klicken.** Dialoge schließen erst nach 1–6 s, manchmal länger.
6. **Nie zwei Läufe parallel** im selben Konto starten.
7. **Kontrolllauf am Ende** (nur lesen), Ergebnis als Liste an die Leitung. Abweichungen melden, nicht selbst glattziehen.
8. **Protokoll** des Laufs in `03_Arbeitsstand/JJJJ-MM-TT_Thema/ERGEBNIS.md`.

## 7. Nur auf ausdrücklichen Wunsch der Leitung

Dienstplan freigeben, Nachrichten im Chat, Newsfeed-Beiträge, Mails, Aufgaben mit Benachrichtigung, Benutzer mit E-Mail-Einladung anlegen, Chatgruppen anlegen (Teilnehmende werden benachrichtigt), Löschen jeder Art. Diese Aktionen erreichen echte Menschen oder sind nicht umkehrbar. Vor dem Auslösen kurz zusammenfassen, was passiert.

Beträge (Gehalt, Stundenlohn, Sonderzahlungen) nie lesen und nie eintragen. Login-Unterlagen (PDF mit Kennwort) lädt der Mensch selbst herunter.

## 8. Datenschutz

Verbindlich, Details im Repository unter `DATENSCHUTZ.md`:
- Keine Patienten-, Rezept- oder Gesundheitsdaten. Abwesenheitsgründe nur aus der Konfig-Liste `abwesenheiten_erlaubt`, sonst „abwesend“. Krankmeldungen nie lesen oder eintragen.
- Team-Ansicht in *Alle Zeitkonten* meiden (zeigt Krankmeldungen). E-Mail-Adressen in Personendialogen nicht abschreiben.
- Personenbezogene Zwischenstände nur in `03_Arbeitsstand/` oder `04_Rohdaten/`, Löschung nach 30 Tagen.

## 9. Ablauf „Neues Modul“

1. Erkunden, nur lesen: Tour nutzen, Entwürfe mit „Abbrechen“/„Änderungen verwerfen“ schließen. Notizen in `01_Module/<Modul>/LERNNOTIZEN.md`.
2. Führendes System mit der Leitung klären, in ENTSCHEIDUNGEN.md eintragen.
3. Ein echter Testfall mit Freigabe.
4. Läuft ein Ablauf zweimal sauber: als Hausablauf in `LEITFADEN.md` des Moduls, und als Vorschlag für den passenden Skill (bzw. einen neuen) festhalten.

## 10. Nach jedem Einsatz

Erkenntnisse ohne Personenbezug in die LERNNOTIZEN des Moduls, neue Festlegungen in ENTSCHEIDUNGEN.md. Hat sich ein Klickweg geändert: in den Lernnotizen mit Datum vermerken, damit der Skill aktualisiert werden kann.
