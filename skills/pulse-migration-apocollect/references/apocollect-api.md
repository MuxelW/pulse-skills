# Apocollect: Daten lesen (nur lesen)

Basis: `https://<instanz>.apocollect.de` (Instanzname der eigenen Apotheke). JSON-API unter `/api/v1/…` mit der angemeldeten Browser-Sitzung:

```js
const get=async u=>{const r=await fetch(u,{headers:{Accept:'application/json'}});const j=await r.json();return j.data??j};
```

Immer **im Browser** auf die Whitelist reduzieren und erst dann zurückgeben. Stand 11/2026, ohne Gewähr; Apocollect kann die API ändern.

| Daten | Endpunkt | Whitelist |
|---|---|---|
| Mitarbeitende | `/api/v1/users` | `id, firstname, lastname, email, main_occupation, main_store`; aktiv = `!disabled_at && !deleted_at` |
| Filialen, Berufe | `/api/v1/boot` | `data.stores[].{id,name,short}`, `data.occupations[].{id,name}` |
| Geburtsdatum (nur live) | `/api/v1/personnel-files/{id}` | nur `birthday_at` (UTC-Mitternacht, ohne Versatz) |
| Vertrag, Urlaubsanspruch | `/api/v1/personnel-files/{id}/contracts/widget-stats` | `weekly_workinghours, remaining_vacation_days, vacations_credit.days`. **Nicht** `/contracts` (Gehalt) |
| Sollzeit | `…/{id}/exemplary-weeks` | `start_at, end_at, total_hours, mo…su` (Minuten), `is_draft` |
| Stundenkonto | `…/{id}/working-hours/widget-stats?date=JJJJ-MM-TT` | nur `total_month_start, total_month_end` (Minuten). **Nicht** `days_sick`, `child_sick`. Pfad über `personnel-files`, nicht `users` (404) |
| Standardplan | `…/{id}/recurring-plans` | `start_at, end_at, is_draft, weeks[][].{week_number, store_id, start_at, end_at, pause_duration}`; Rhythmus = max(week_number)+1; UTC → Ortszeit |
| Urlaubsjournal | `…/{id}/vacation-days?date=JJJJ-01-01` | `{entries:[…]}`: `start_at, end_at, is_correction, diff, total`. **Nicht** `note` |
| Dienstplan | `/api/v1/pep/shifts?start_at=JJJJ-MM-TT&end_at=JJJJ-MM-TT` (wochenweise) | `shifts[].{id, user_id, store_id, start_at, end_at, pause_duration, activity_id, absence_id, label_id}`; Namen aus `/api/v1/pep/shifts/meta`. Abwesenheitsnamen nur aus der erlaubten Liste, sonst „abwesend“. `note` nicht übernehmen |
| Chatgruppen | `/api/v1/chat/chatrooms` | nur `name, type, users[].{id,role}`. **Nie** `messages` |

## Werte richtig nehmen

- **Stundenkonto zum Übertrag:** `date=<letzter Tag des Vormonats>` → `total_month_end`. Mit einem Datum im laufenden Monat enthält `total_month_start` schon Buchungen von heute.
- **Resturlaub zum Stichtag:** `total` des letzten Journaleintrags mit `start_at` vor dem Stichtag. Einträge ab dem Stichtag ohne `is_correction` = geplanter Urlaub (ins PEP eintragen; über den Jahreswechsel zählt für das alte Jahr nur der Teil davor).
- **Gültiger Standardplan:** jüngster mit `start_at` ≤ Stichtag und `is_draft = false`.

## Große Mengen

Ergebnisse kompakt kodieren (z. B. eine Zeile je Person, `;`-getrennt), in die Seite schreiben und als Seitentext lesen oder in Stücken abholen; Prüfsumme vergleichen (`tools/pruefsumme.py`). Exporte nach `04_Rohdaten/` mit Löschfrist.
