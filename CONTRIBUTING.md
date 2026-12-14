# Mitmachen

## Was hilft am meisten

1. **Geänderte Oberfläche melden.** PULSE baut URLs und Dialoge um (im November 2026 z. B. alle `/apps/…`-Links). Issue mit: Modul, alter Weg, neuer Weg, Datum.
2. **Neue Abläufe.** Etwas, das bei euch zweimal sauber funktioniert hat, gehört in den passenden Skill.
3. **Fehlende Module** aus [`docs/roadmap.md`](docs/roadmap.md) erkunden.

## Wie ein Ablauf in einen Skill kommt

Derselbe Weg, den die Skills auch Claude vorschreiben:

1. Erkunden, nur lesen (Touren mit Beispieldaten nutzen, Entwürfe verwerfen). Notizen in die `LERNNOTIZEN.md` des Moduls im eigenen Arbeitsbereich.
2. Ein echter Testfall mit Freigabe.
3. Zweimal sauber gelaufen: in den Skill. Kurz im Hauptteil (`SKILL.md`), Details (Selektoren, Klickwege) in `references/`.
4. Eintrag in `CHANGELOG.md`, Stand-Datum im Skill aktualisieren.

## Schreibregeln für Skills

- Deutsch, Anweisungen an Claude im Imperativ („Person wählen, Namen im Dialog prüfen“).
- Keine echten Namen, Filialen, IDs, Adressen, URLs mit IDs. Apothekenspezifisches gehört in `PULSE_KONFIG.md`, nicht in den Skill.
- `SKILL.md` unter ca. 400 Zeilen halten; Selektoren und lange Klickwege in `references/`.
- Bei Selektoren immer das Erkennungsmerkmal in Worten dazuschreiben (Beschriftung, aria-label), damit man nach einem Umbau weiß, was gemeint war.
- Jede Massenaktion braucht die Sicherungen aus `pulse-grundlagen`.
- Stand-Datum (`Geprüft: MM/JJJJ`) pflegen.

## Versionen

Semantische Versionierung in `.claude-plugin/plugin.json` und `marketplace.json`: neue Skills oder Abläufe = MINOR, Korrekturen an Klickwegen = PATCH.
