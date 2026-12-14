# Datenschutz beim Arbeiten mit Claude in PULSE

Diese Regeln sind in allen Skills fest eingebaut. Sie ersetzen keine eigene Prüfung durch die Apothekenleitung oder den Datenschutzbeauftragten, sind aber ein erprobter, sparsamer Ausgangspunkt.

## Grundsatz

Claude arbeitet als Werkzeug der Leitung und liest nur, was für die konkrete Aufgabe nötig ist. Was nicht gelesen wird, kann auch nicht versehentlich gespeichert oder weitergegeben werden.

## Nie lesen, nie speichern

- Patienten-, Rezept- und Gesundheitsdaten.
- Krankmeldungen, „Kind krank“, Krankheitstage, Abwesenheitsgründe. Sichtbar sind nur die Namen aus der Liste `abwesenheiten_erlaubt` in `PULSE_KONFIG.md`, alles andere heißt „abwesend“.
- Beträge: Gehalt, Stundenlohn, Urlaubs- und Weihnachtsgeld. Im Vertrag wählt Claude nur die Vergütungsart, die Höhe trägt ein Mensch ein.
- Bewertungen, Notizen, Personalakten-Dokumente.
- Kontaktdaten (E-Mail, Telefon, Adresse) über das hinaus, was für eine freigegebene Anlage nötig ist.
- Sozialversicherungsnummer, Steuer-ID, Krankenkasse, Bankdaten.
- Kennwörter, Login-Unterlagen, Zugriffstoken aus dem Browser-Speicher.

## Nur live, nie in Dateien

- Geburtsdaten (Pflichtfeld bei der Anlage): direkt aus der Quelle ins Formular, Prüfsumme statt Abschrift.

## Erlaubt, mit Ablageregel

- Namen, Filiale, Bereich, Qualifikation, Arbeitszeiten, Urlaubs- und Stundenkontenstände für Dienst-, Einsatz- und Kontenpflege.
- Zwischenstände mit Personenbezug nur in `03_Arbeitsstand/JJJJ-MM-TT_Thema/` bzw. `04_Rohdaten/` des Arbeitsbereichs, **Löschung nach 30 Tagen**. Erkenntnisse vorher ohne Personenbezug in die Lernnotizen übernehmen.

## Ansichten, die gemieden werden

- Team-Ansicht in *Alle Zeitkonten* (zeigt Krankmeldungen).
- Personendialoge im PEP und Personenlisten im Doc-Chat (zeigen E-Mail-Adressen): nicht komplett auslesen.
- Chatverläufe: nie Nachrichten lesen, nur Gruppennamen und Mitglieder.

## Empfohlene PULSE-Einstellung

In den PEP-Einstellungen bei allen Abwesenheitsarten „Grund vertraulich“ aktivieren. Kolleginnen und Kollegen sehen dann nur „Abwesend“.

## Für dieses Repository

Im Repository stehen keine Personendaten. Beispiele verwenden erfundene Rollen („Testperson PTA“). Pull Requests mit echten Namen, IDs oder Screenshots mit Personendaten werden nicht angenommen.
