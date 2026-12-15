# Neidhardt Consulting

Die eigene Website von Felix Neidhardt. Statische Seite, kein Build-Schritt, kein Framework.
Reines HTML, CSS und Vanilla JavaScript.

## Was drin ist

```
index.html        die ganze Startseite, Stile und Skript inline
impressum.html    Pflichtangaben nach § 5 DDG
datenschutz.html  Datenschutzerklärung nach DSGVO
assets/
  legal.css       Stile für die beiden Rechtstexte
robots.txt
sitemap.xml
```

## Der Hero

Eine 3D-Szene auf Canvas, gezeichnet in Code, kein Video. Beim Scrollen fährt eine Kamera durch
ein Gerüst, das sich aus verstreuten Lichtpunkten selbst zusammensetzt. Weil es kein Video gibt,
gibt es auch kein Nachladen, kein Ruckeln beim Spulen und keine Megabyte.

Auf Handys, Hochkant-Tablets und bei reduzierter Bewegung läuft kein Scroll-Antrieb. Dort wird
dieselbe Szene einmal in einer eigens komponierten Fassung gezeichnet, mit einer leisen
Eigenbewegung. Bei reduzierter Bewegung steht alles still.

## Vorschau auf dem eigenen Rechner

```bash
python3 -m http.server 8777
```

Dann http://127.0.0.1:8777/ im Browser öffnen. Ein Doppelklick auf `index.html` funktioniert
auch, dort greifen aber manche Browser-Regeln anders.

## Deploy

Push auf `main`, Vercel baut und veröffentlicht automatisch. Es gibt nichts zu bauen:
Vercel liefert die Dateien direkt aus.

## Offene Punkte

Diese Stellen sind im Code mit `PLATZHALTER` markiert und müssen noch gefüllt werden:

- `assets/felix.jpg`, das Portraitfoto. Danach den Block `<div class="ph">` in `index.html` löschen.
- Der Kalenderlink für den Button `Termin buchen` (`id="bookbtn"` in `index.html`,
  und derselbe Link im Menü oben und im statischen Hero).
- Die Telefonnummer, im Abschnitt `.direct` und im Impressum.
- Impressum: Anschrift, Rechtsform, Umsatzsteuer-Angabe.
- Datenschutz: Anschrift, Datum, und der Abschnitt zur Terminbuchung, sobald der Kalender steht.
- `og:image`: `assets/og.jpg` anlegen, 1200 x 630, und die absolute URL eintragen. Die Stelle ist
  mit `<!-- DEPLOY STEP -->` markiert.
- Die eigene Domain in `canonical`, `og:url`, `robots.txt` und `sitemap.xml`, falls sie von
  `neidhardt-consulting.com` abweicht.

## Geprüft

- Textsperre: keine Gedankenstriche, keine Floskelwörter.
- Flick-Test: jedes Textband hält bei normalem Scrollen 5 bis 11 Schritte volle Sichtbarkeit,
  bei aggressivem Scrollen wird keines übersprungen.
- Lesbarkeit: schlechtester Bildpunkt unter jedem Text, Kontrast 8,9 bis 15,2 zu 1 am Rechner
  und 5,2 bis 8,9 zu 1 auf dem Handy. Die Grenze liegt bei 3,5 zu 1.
- Kein seitlicher Überlauf bei 375, 768, 1280 und 1440 Pixeln Breite.
- Keine Fehler in der Browser-Konsole.
- Alle 27 Einblendungen laufen, alle Staffel-Verzögerungen werden korrekt zurückgenommen.
