# Navigation PULSE (Stand 12/2026)

Basis: `https://portal.pulse-team.de`. Alte Links unter `/apps/…` leiten seit 11/2026 aufs Dashboard um.

| Bereich | URL |
|---|---|
| Dashboard | `/dashboard` |
| Kalender+ | `/calendar-plus` |
| PULSE Meet | `/pulse-meet/overview` |
| Kontakte | `/contacts` |
| Copilot | `/copilot` |
| Newsfeed | `/newsfeed` |
| PULSE Mail | `/pulse-mail` |
| Office Cloud | `/office-cloud` |
| Doc-Chat (Team-Chat) | `/chat` |
| Social Chat (Kundenkommunikation, filialbezogen) | `/social-chat/…` |
| Mein Dienstplan | `/pep/staff-roster` |
| Dienstplanung (PEP+) | `/pep/admin` |
| Rollierungseditor | `/pep/admin/periodical-assignment/<personId>/create?date=JJJJ-MM-TT&storeIds=["<storeId>"]&divisionIds=["<divisionId>"]` |
| Schicht-Marktplatz | `/pep/shift-marketplace` |
| Mein Zeitkonto | `/people/my-time` |
| Alle Zeitkonten | `/people/all-times` (`/people/all-times/<personId>`) |
| Personal | `/people/personnel` (`/people/personnel/<personId>`) |
| Personalmanagement (Musterdokumente) | `/people/personnel-management` |
| Skills-Management | `/people/skills-management` |
| Brain | `/brain` |
| QMS / QMS Plus | `/qms` · `/qms-plus` |
| Tasks+ | `/tasks` (`/tasks/all`) |
| Smart Booking | `/booking/dashboard` · `/booking/calendar` · Buchungsportal `/booking/website-editor` |
| Benutzerverwaltung | `/settings/user-admin` |
| Stammdaten | `/settings/master-data` (Kontakt, Filialen, Bereiche, Qualifikationen, Gruppen, Smartboards, Logo, Einstellungen inkl. Feiertage) |

Weitere Module im Menü (noch nicht erkundet): Motion, Social Chat, Focus+, Smart Delivery+, PULSE Care, PULSE Rent, PULSE Voice, Secure, Website Studio, ProConnect, Coolcheck, AMK News.

## Hinweise

- Sichtbarkeit: Das Personalmodul zeigt nur Filialen, für die der eigene Benutzer berechtigt ist. Fehlen Personen, Berechtigung durch die Leitung ergänzen lassen, dann Seite neu laden.
- Bei schmalem Fenster klappt die Seitenleiste ein, Links fehlen dann im DOM. `history.back()` oder Direkt-URL nutzen. Menüeinträge der eingeklappten Leiste können beim Auslesen von Namenslisten stören: Suche auf die Personenspalte begrenzen.
- Store- und Division-IDs für Direktlinks: aus einer Editor-URL derselben Filiale und desselben Bereichs übernehmen.
