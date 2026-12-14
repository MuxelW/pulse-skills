# pulse-skills

Claude-Skills für die **PULSE Team-Software** (`portal.pulse-team.de`), entstanden aus der echten Einführung von PULSE in einem Apothekenverbund mit mehreren Filialen: rund 45 Mitarbeitende, Umstieg von Apocollect, Verträge, Rollierungen, Zeitkonten, Dienstplan, Chatgruppen und Online-Terminbuchung.

Die Skills bringen Claude bei, PULSE im Browser sicher zu bedienen: wo welche Funktion liegt, wie sich die Felder per Skript zuverlässig setzen lassen, welche Fallstricke es gibt und welche Sicherungen bei Massenläufen Pflicht sind.

> **Inoffiziell.** Dieses Projekt steht in keiner Verbindung zur Pulse Innovations GmbH. „PULSE“ ist eine Marke ihres Inhabers. Die Oberfläche von PULSE ändert sich laufend; jeder Skill nennt den Stand, an dem er zuletzt geprüft wurde.

## Was drin ist

| Skill | Wofür | Geprüft |
|---|---|---|
| `pulse-grundlagen` | Basis für alle anderen: Arbeitsbereich und Konfiguration, Browser, Navigation, Felder per Skript, Sicherungen, Datenschutz | 12/2026 |
| `pulse-personal` | Benutzer anlegen, Massenimport, Benutzer bearbeiten (Zeiterfassung), Verträge mit Sollzeitmodell und Urlaubskonto, Vertragskorrektur | 12/2026 |
| `pulse-zeitkonten` | Stunden- und Urlaubskorrekturen, Zeitkonten lesen und abgleichen, Sammelkorrektur „Ist = Plan“, Stempelregeln | 12/2026 |
| `pulse-dienstplan` | PEP+: Personen in Filialen, Rollierungen, Schichten, Abwesenheiten, Notdienste, Filialeinstellungen, Dienstplan auslesen, Freigabe | 12/2026 |
| `pulse-aufgaben` | Tasks+: Aufgaben anlegen, zuweisen, wiederholen, nachverfolgen | 11/2026 (erkundet, erste echte Aufgaben) |
| `pulse-kommunikation` | Doc-Chat-Gruppen anlegen und pflegen, Newsfeed-Beiträge | 12/2026 |
| `pulse-smart-booking` | Leistungen, buchbare Zeitfenster, Tage sperren, Buchungsportal | 12/2026 |
| `pulse-migration-apocollect` | Umstieg von Apocollect: Daten DSGVO-sparsam lesen, Reihenfolge der Übernahme, Abgleich per Prüfsumme | 12/2026 |

Was noch fehlt oder nicht erkundet ist: [`docs/roadmap.md`](docs/roadmap.md).

## Installation

**Claude Code (als Plugin-Marktplatz):**

```
/plugin marketplace add <github-nutzer>/pulse-skills
/plugin install pulse-skills@pulse-skills
```

**Claude (Desktop/Web):** Den Ordner eines Skills (z. B. `skills/pulse-dienstplan/`) als ZIP packen und unter *Einstellungen › Fähigkeiten/Skills* hochladen. Fertige ZIPs je Skill baut `python tools/pakete_bauen.py` nach `dist/`. Immer `pulse-grundlagen` mit installieren.

**Voraussetzungen:** Ein Browser-Werkzeug für Claude (Claude in Chrome oder der eingebaute Browser der Claude-App), ein PULSE-Zugang mit passenden Rechten. Die Anmeldung erledigt immer der Mensch selbst.

## Einrichtung für die eigene Apotheke

Die Skills enthalten keine Namen, Filialen oder Hausregeln. Diese stehen in einem **Arbeitsbereich**, den jede Apotheke einmal anlegt:

1. Ordner [`vorlagen/arbeitsbereich/`](vorlagen/arbeitsbereich/) in den eigenen Ablageort kopieren (z. B. OneDrive), Ordnername frei, z. B. `Pulse/`.
2. `00_Grundlagen/PULSE_KONFIG.md` ausfüllen: Filialen, Bereiche, Tätigkeiten, wer freigibt, erlaubte Abwesenheitsnamen, Stichtage.
3. Claude beim ersten Einsatz sagen, wo der Arbeitsbereich liegt. Fehlt er, legt `pulse-grundlagen` ihn mit Rückfragen an.

Ab dann gilt: Entscheidungen landen in `ENTSCHEIDUNGEN.md`, Erfahrungen in den `LERNNOTIZEN.md` je Modul, Zwischenstände mit Personenbezug in `03_Arbeitsstand/` (mit Löschfrist).

## Grundsätze, die in allen Skills gelten

- **Erst lesen, dann handeln.** Neues immer zuerst ansehen, dann ein Testfall mit Freigabe, dann der Rest.
- **Nichts, was Menschen erreicht, ohne ausdrückliche Freigabe:** Dienstplan freigeben, Nachrichten, Newsfeed, Aufgaben mit Push, E-Mail-Einladungen, Löschen.
- **Keine Passwörter, keine Zugriffstoken.** Anmeldung macht der Mensch.
- **Datensparsam:** keine Gesundheits- oder Patientendaten, keine Gehälter, keine Abwesenheitsgründe außer einer festen Liste. Details: [`DATENSCHUTZ.md`](DATENSCHUTZ.md).
- **Massenläufe nur mit Sicherungen:** Namensprüfung vor jeder Buchung, Doppelbuchungs-Sperre, Kontrolllauf am Ende.

## Mitmachen

Fehler, geänderte Klickwege und neue Abläufe sind sehr willkommen. Wie: [`CONTRIBUTING.md`](CONTRIBUTING.md). Besonders gesucht sind Erfahrungen aus Modulen, die hier noch fehlen (siehe Roadmap).

## English summary

Unofficial Claude skills for the German pharmacy team software PULSE (staff, contracts, time accounts, rostering, tasks, team chat, online booking, migration from Apocollect). Skills are written in German, like the software. Pharmacy-specific settings live in a separate workspace config, not in the skills. Not affiliated with Pulse Innovations GmbH. MIT licensed.
