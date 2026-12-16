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

## Sprache

Alle Texte sprechen in der Wir-Form. Im Impressum steht trotzdem der volle Name, das verlangt
das Gesetz. Die drei "ich" im Fragen-Teil sind die Fragen aus Kundensicht und bleiben so.

Was bewusst nicht dasteht: Behauptungen über Handarbeit. Diese Seite ist mit KI gebaut, und
Sätze wie "von Hand gesetzt" wären gelogen. Es gibt auch keine Gedankenstriche, keine Floskeln
und kein wiederholtes Muster aus kurzem Satz plus Verneinung.

## Das Portraitfoto

Liegt als `assets/felix.jpg`. Zum Austauschen gibt es eine Ebene höher
`werkzeuge/foto-einbauen.py`: es nimmt das zuletzt gespeicherte Bild aus Downloads,
schneidet unten einen Streifen ab, bringt es auf Hochformat und legt es an der
richtigen Stelle ab.

Hat das Foto einen glatten Studiohintergrund, tauscht das Programm ihn gegen
einen hellen, kühlen Grund. Dabei wird für jedes Randpixel geschätzt, zu
welchem Anteil es zur Person gehört, und die alte Hintergrundfarbe
herausgerechnet. Ohne diesen Schritt bleibt in halbdurchsichtigen Haarspitzen
das Beige stecken und fällt auf dem neuen Grund als heller Fleck auf.

Drei weitere Fälle sind abgedeckt, weil sie auf dem hellen Grund auffallen:
Die Farbe der Randpixel wird nicht nur zurückgerechnet, sondern von innen nach
außen aus dem Haar übernommen, sonst bleibt bei dünnen Strähnen ein graues
Beige. Ganz schwache Deckung (einzelne Härchen) wird abgeschnitten. Und wo sich
eine Locke zu einer Schlaufe schließt, wird der Hintergrund dahinter als
Hintergrund erkannt statt als beiges Stück im Haar. Die Seite ist dunkel, das Foto soll sich davon
absetzen statt damit zu verschwimmen. Ein Lichtkreis hinter dem Kopf ist
bewusst nicht drin: der zeichnet die Silhouette nach und lässt das Foto
schlecht ausgeschnitten aussehen. Erkennt das Programm keinen glatten
Hintergrund, bleibt das Bild unverändert.

    python3 werkzeuge/foto-einbauen.py
    python3 werkzeuge/foto-einbauen.py /Pfad/zum/bild.jpg

Im Markup gibt es dafür keinen Handgriff: erscheint die Datei, blendet sich das
Foto ein und der Platzhalter verschwindet. Fehlt sie, bleibt der Platzhalter.

## Offene Punkte

Diese Stellen sind im Code mit `PLATZHALTER` markiert und müssen noch gefüllt werden:

- Der Kalenderlink für den Button `Termin buchen` (`id="bookbtn"` in `index.html`,
  und derselbe Link im Menü oben und im statischen Hero).
- Die Telefonnummer, im Abschnitt `.direct` und im Impressum.
- Impressum: Anschrift, Rechtsform, Umsatzsteuer-Angabe.
- Datenschutz: Anschrift, Datum, und der Abschnitt zur Terminbuchung, sobald der Kalender steht.
- Die absolute URL für `og:image` und `og:url` nach dem ersten Deploy eintragen. Die Stelle ist
  mit `<!-- DEPLOY STEP -->` markiert. Das Bild selbst liegt schon als `assets/og.jpg`.
- Die eigene Domain in `canonical`, `og:url`, `robots.txt` und `sitemap.xml`, falls sie von
  `neidhardt-consulting.com` abweicht.

## Die Vorschaukarte

`assets/og.jpg` wird nicht von Hand gezeichnet, sondern aus der laufenden Szene erzeugt: die
Seite malt den Hero in einen zweiten Canvas, legt Schrift darüber und schickt das Ergebnis an
den Vorschau-Server, der es als Datei ablegt. Dafür gibt es im Entwicklungsserver die Route
`POST /__save`. Wenn sich der Hero ändert, sollte die Karte neu erzeugt werden.

## Geprüft

Stand der letzten Messung:

- Textsperre: null Gedankenstriche, null Floskelwörter, kein "nicht nur X, sondern Y".
- Flick-Test: bei Schritten von 120 Pixeln steht jedes der fünf Bänder 7 bis 11 Schritte lang
  voll sichtbar da. Bei hastigen Sprüngen von 360 Pixeln wird keines übersprungen.
- Lesbarkeit, schlechtester Bildpunkt unter jedem Text: am Rechner 11,1 bis 15,2 zu 1,
  auf dem Handy 5,8 bis 9,0 zu 1. Die Grenze liegt bei 3,5 zu 1, für Kleintext bei 4,5.
- Kein seitlicher Überlauf bei 375 und 1440 Pixeln Breite, auch nicht beim Durchscrollen.
- Keine toten Sprungmarken.
- Alle 34 Einblendungen laufen, keine Staffel-Verzögerung bleibt hängen.
- Keine Fehler in der Browser-Konsole außer dem 404 für das noch fehlende `assets/felix.jpg`.
  Den fängt die Seite ab, der Platzhalter bleibt stehen.

Nicht geprüft: das Umschalten auf "Bewegung reduzieren" im laufenden Betrieb. Der Browser hier
kann diese Einstellung nicht simulieren.

## Messen im Browser

Zwei Fallen, die beim Nachmessen zweimal zu falschen Schlüssen geführt haben:

- Die Szene wird weich nachgeführt. Nach einem Sprung im Scrollen braucht sie rund 40 Bilder,
  bis sie steht. Wer nach zwei Bildern misst, misst den alten Zustand.
- Ein Stichprobenraster über den Canvas übersieht die ein Pixel dünnen Linien. Wenn eine Messung
  behauptet, die Szene sei leer, erst einen Screenshot ansehen.
