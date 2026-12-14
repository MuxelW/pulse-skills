# Changelog

## 1.0.0 (Dezember 2026)

Erste öffentliche Fassung, aus dem internen Einsatz in einem Apothekenverbund verallgemeinert.

- Alle Namen, Filialen, IDs und Hausregeln entfernt; Apothekenspezifisches liegt jetzt im Arbeitsbereich (`vorlagen/arbeitsbereich/`, `PULSE_KONFIG.md`).
- Skills neu geschnitten, ausführliche Technik in `references/`:
  - `pulse-grundlagen`: Arbeitsbereich, Browser, Navigation, Skriptmuster, Sicherungen, Datenschutz
  - `pulse-personal`: Benutzer, Massenimport, Benutzer bearbeiten, Vertrag und Vertragskorrektur
  - `pulse-zeitkonten` (neu, aus pulse-personal gelöst): Korrekturen, Abgleich, Sammelkorrektur „Ist = Plan“, Stempelregeln
  - `pulse-dienstplan`: Rollierung, Schichten, Abwesenheiten, Notdienste, Einstellungen, Dienstplan lesen
  - `pulse-aufgaben`: Tasks+
  - `pulse-kommunikation` (neu): Doc-Chat-Gruppen, Newsfeed
  - `pulse-smart-booking` (neu): Leistungen, Zeitfenster, Tage sperren, Buchungsportal
  - `pulse-migration-apocollect` (neu): API-Whitelist, Phasenplan, Abgleich
- Plugin-Marktplatz für Claude Code, Paketskript für Einzel-ZIPs, Prüfsummen-Werkzeug.
- Roadmap mit Lücken und offenen Fragen an PULSE.
