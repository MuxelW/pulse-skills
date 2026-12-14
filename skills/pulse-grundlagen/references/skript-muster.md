# Bedienung per Skript: bewährte Muster

Gilt für das JS-Werkzeug des Browsers (z. B. `javascript_tool` in Claude in Chrome bzw. im eingebauten Browser). Selektoren Stand 12/2026; in Klammern steht, woran man das Element nach einem Umbau wiedererkennt.

## Elemente

| Element | Erkennen | Bedienen |
|---|---|---|
| Auswahlfeld | `.field-box` bzw. `.sb-trigger` unter einem Label; Optionen `.sb-item` | Box klicken, Option per Text suchen und klicken. Ist die Liste schon offen, nicht nochmal auf den Trigger klicken (schließt sie). Mehrfachauswahl: `aria-selected` prüfen. Offene Liste vor dem nächsten Feld mit Escape schließen |
| Personensuche (Zeitkonten) | `input.sb-trigger-search` | Wert per nativem Setter + `input`. Erst „a“, dann Nachname setzen, sonst öffnet die Liste nicht. Reiner JS-Klick öffnet sie nicht |
| Suche in Auswahllisten | `input.sb-search__input` | wie oben, findet filialübergreifend |
| Datum | `input[data-dtp-date-input]`, `input[placeholder="Datum auswählen"]` | nativer Setter, dann `input`, `change`, `keydown Enter`, ggf. `blur`. Ausnahme Korrekturdialog „Tag hinzufügen“: dort echtes Tippen + Enter |
| Zahl | `input[type=number]` | Punkt als Dezimaltrenner (29.75) |
| Stepper (Vertrag) | `input.cw-stepper__val` | Komma („4,50“) |
| Text | `textarea`, `[contenteditable]`, Froala `.fr-element`, CKEditor | Setter von `HTMLTextAreaElement` + `input`; Editoren: `innerHTML` + `input`/`keyup`/`change`/`blur` |
| Auswahlkarte | `button.selection-card` | per Text finden und klicken, Zustand an `is-selected` |
| Wochentag-Pille | `button.ct-daypill` | Zustand `is-on` |
| Dialog | `[role=dialog]`, Schließen `.modal-close` | Untertitel bzw. Text zeigt Person/Filiale: vor dem Speichern prüfen |
| Uhrzeit (PEP) | `input[aria-label="Start hours"]`, `…minutes`, `End hours` usw. | Stunde und Minute getrennt; 4 Ziffern am Stück setzen nur die Stunde |
| Menüeinträge | Button-Text („Neue Arbeitszeit einfügen“, „Abwesenheit“) | per Text klicken, Position am Bildschirmrand wechselt |
| Tabellenzeilen virtualisiert | Liste lädt nur ca. 24 Zeilen | Scroll-Container schrittweise scrollen, nach jedem Speichern neu aufbauen lassen |

## Nativer Setter

```js
const set=(el,v)=>{const p=el.tagName==='TEXTAREA'?HTMLTextAreaElement.prototype:HTMLInputElement.prototype;
  Object.getOwnPropertyDescriptor(p,'value').set.call(el,v);
  el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}));};
const enter=el=>el.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true}));
```

## Fehlende Pflichtfelder finden

```js
[...document.querySelectorAll('.ng-invalid')].filter(e=>/INPUT|MAT-SELECT|TEXTAREA/.test(e.tagName))
  .map(e=>e.getAttribute('formcontrolname')||e.id||e.getAttribute('aria-label'))
```

## Lange Läufe

```js
window.__log=[];window.__job=(async()=>{for(const p of liste){ /* … */ window.__log.push(p.name+': ok'); }})();
```
Dann regelmäßig `window.__log.slice(-5)` abfragen. Warteschleifen bis ein Element da ist (`await warte(()=>document.querySelector(…))`) statt fester Pausen; im Hintergrund-Chrome dauern Schritte deutlich länger. Neu laden beendet den Lauf und löscht alle `window`-Variablen.

## Große Ausgaben

- Rückgabe ist auf ca. 1.000 Zeichen begrenzt: in `window.__x` puffern, in 980-Zeichen-Stücken abholen.
- Bis ca. 20.000 Zeichen: in die Seite schreiben und mit dem Seitentext-Werkzeug lesen, danach neu laden:
  `document.body.innerHTML='<main><pre id=exp></pre></main>'; exp.textContent=text;`
- Darüber: mit Erlaubnis als Datei-Download (Blob + `a.download`) und die Datei aus dem Download-Ordner holen.
- Ausgaben mit vielen „=“ oder URL-artigem Text werden teils als „BLOCKED: Cookie/query string data“ verworfen: Zeichen ersetzen oder kompakter kodieren.

## Prüfsumme (Abschrift gegen Browser prüfen)

```js
const h=s=>{let x=0n;for(const ch of s){x=(x*31n+BigInt(ch.codePointAt(0)))%1000000007n}return Number(x)};
```
Gegenstück in Python: `tools/pruefsumme.py` im Repository. Jede Abschrift aus dem Browser in eine Datei damit gegenprüfen, danach `window.__x` löschen.

## Koordinaten

- Faktor = Screenshot-Breite / `window.innerWidth`. Position per `getBoundingClientRect()` in CSS-Pixeln holen, mit dem Faktor umrechnen, dann klicken. Fenstergröße kann sich zwischen Sitzungen ändern: Faktor je Sitzung neu bestimmen.
- Manche Checkboxen reagieren nur auf echte Mausklicks (z. B. Leistungsfilter im Smart-Booking-Kalender, Häkchen in Personentabellen).

## Datei-Upload

- Datei-Feld (`input[type=file]`): Datei in die Umgebung des Browser-Werkzeugs bringen und dessen Upload-Funktion nutzen; lokale Windows-Pfade werden oft abgelehnt.
- Alternative im Seitenkontext: Inhalt als Base64 übergeben, `new File(...)` + `DataTransfer` auf das Feld setzen, `change` auslösen.

## Find-Referenzen

Refs aus Such-/Find-Werkzeugen ändern sich bei jedem Laden. Dropdown: Combobox klicken, Option per Find holen, klicken, Escape.
