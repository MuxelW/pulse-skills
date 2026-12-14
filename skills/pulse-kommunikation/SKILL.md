---
name: pulse-kommunikation
description: Interne Kommunikation in PULSE. Doc-Chat-Gruppen (Team-Chat) anlegen, Mitglieder nachtragen und Gruppen aus einem Altsystem übernehmen, Newsfeed-Beiträge für das Team schreiben und veröffentlichen. Für „Chatgruppe für alle PTAs“, „Mitarbeiterin in die Filialgruppe“, „Info an alle im Newsfeed“. Baut auf pulse-grundlagen auf.
---

# PULSE Kommunikation (Doc-Chat, Newsfeed)

Geprüft: 12/2026. Erst `pulse-grundlagen`. Alles hier erreicht echte Menschen: **nur auf ausdrücklichen Wunsch der Leitung**, vorher Text bzw. Mitgliederliste zeigen.

## Begriffe

- **Doc-Chat** `/chat`: interner Team-Chat (Gruppen und Einzelchats).
- **Social Chat** `/social-chat/…`: filialbezogene Kundenkommunikation, **nicht** der Team-Chat.
- **Newsfeed** `/newsfeed`: Beiträge an alle oder Teile des Teams.
- PULSE Mail `/pulse-mail`: noch nicht erkundet.

## Chatgruppe anlegen

„Neuer Chat“ → Reiter „Gruppe“ → Gruppenname (Pflicht, max. 60 Zeichen, optional Bild) → Personen anhaken (Suche „Kontakte suchen“, Filter Filiale/Bereich/Gruppe) → „Gruppe erstellen“. Eine erste Nachricht ist nicht nötig.
- **Die zuerst angehakte Person verwaltet die Gruppe mit.** Reihenfolge bewusst wählen (z. B. Filialleitung zuerst).
- Teilnehmende werden beim Anlegen benachrichtigt.
- Die Personenliste zeigt E-Mail-Adressen: nicht abschreiben, Dialogtext nicht komplett auslesen.
- Skript: Name per nativem Setter; je Person Suchfeld mit Nachnamen füllen, Zeile per exaktem Namen „Nachname Vorname“ finden, Checkbox im Elternelement klicken; oben die Chips kontrollieren.
- Kontrolle: Kopfzeile „N Mitglieder“. Zurück zur Liste über den Pfeil links im Chat-Kopf.
- Tempo im Hintergrund-Chrome: ca. 20–60 s je Gruppe.

## Mitglied nachtragen

Chat öffnen → ⓘ im Kopf → „Mitglied hinzufügen“ → bisherige Mitglieder sind schon angehakt, nur die neue Person zusätzlich anhaken → „Mitglied hinzufügen“ → „N Mitglieder“ prüfen. Gruppendetails zeigen keine Rollen; „Chat löschen“ nur mit Freigabe.

Bei Neueinstellungen gehört das Nachtragen in die passenden Gruppen zum Onboarding (Filialgruppe, Berufsgruppe, Verbundgruppe laut Konfig).

## Gruppen aus einem Altsystem übernehmen

1. Liste der Altgruppen lesen: nur Name, Typ, Mitglieder. **Nie Nachrichteninhalte.** (Apocollect: siehe `pulse-migration-apocollect`.)
2. Mit der Leitung abstimmen: welche Gruppen entfallen oder zusammengelegt werden, wer mitverwaltet, wer nicht übernommen wird (Ausgeschiedene, Inaktive).
3. Testgruppe (z. B. Leitungsteam) anlegen, Leitung prüft, dann der Rest.
4. Kontrolllauf: Mitgliederzahl je Gruppe gegen die Liste.

## Newsfeed-Beitrag

„Beitrag hier schreiben“ → Titel (max. 256 Zeichen) → Text (contenteditable; Zeilenumbrüche durch echtes Tippen werden Absätze) → Sichtbarkeit (z. B. „Für alle sichtbar“) → Optionen Wichtig, Lesebestätigung, Archivdatum, Geplant am, Entwurf → „Veröffentlichen“ → Meldung „Beitrag veröffentlicht“.
- Text vorher der Leitung zeigen. Vor dem Veröffentlichen `[contenteditable]` per `innerText` prüfen.
- „Entwurf“ oder „Geplant am“ nutzen, wenn die Leitung erst selbst drüberschauen will.
- Lesebestätigung bei Pflichtinformationen (z. B. neue Stempelregeln) anbieten.
- Hausregeln zur Mitarbeiterkommunikation aus der Konfig beachten (z. B. keine absoluten Umsatzzahlen).

## Nach dem Einsatz

Erkenntnisse in `01_Module/Kommunikation/LERNNOTIZEN.md`.
