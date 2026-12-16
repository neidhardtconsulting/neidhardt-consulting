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

- Der Kalenderlink für den Button `Erstgespräch sichern` (`id="bookbtn"` in `index.html`,
  und derselbe Link im Menü oben und im statischen Hero). Sobald der Anbieter feststeht,
  braucht die Datenschutzerklärung einen Abschnitt dazu.
- Die Telefonnummer: steht noch nicht auf der Seite, weder im Abschnitt `.direct` noch im
  Impressum. Gesetzlich nicht zwingend, Entscheidung offen.
- Die absolute URL für `og:image` und `og:url` nach dem ersten Deploy eintragen. Die Stelle ist
  mit `<!-- DEPLOY STEP -->` markiert.
- Die eigene Domain in `canonical`, `og:url`, `robots.txt` und `sitemap.xml`, falls sie von
  `neidhardt-consulting.com` abweicht.

## Der Hero

Die Scroll-Reise hat fünf Bänder. Im Hintergrund fliegt die Kamera durch vierzehn
Website-Entwürfe: Browserleiste, Navigation, Textzeilen, Bildflächen, Buttons in der
Akzentfarbe. Jede Seite setzt sich beim Scrollen aus verstreuten Punkten zusammen, Element
für Element. Die Vorlagen stehen in `CHROME` und `LAYOUTS` in `index.html`.

Mit dem letzten Band kommt das Portrait rechts dazu, gesteuert vom selben Scrollwert wie der
Text. Auf Handys und bei "Bewegung reduzieren" gibt es keine Scroll-Reise; dort steht das
Portrait klein neben dem Firmennamen über der Überschrift.

## Die Vorschaukarte

`assets/og.jpg` (2400 × 1260) ist das Bild, das bei geteilten Links erscheint. Es wird aus der
laufenden Szene erzeugt: die Seite malt den Schlusszustand des Heros in einen zweiten Canvas,
legt Schrift und Portrait darüber und schickt das Ergebnis an einen kleinen lokalen Server,
der es ablegt:

    python3 werkzeuge/speicher-server.py

Er liefert den Projektordner auf `http://127.0.0.1:8779/` aus und nimmt `POST /__save?name=og.jpg`
an, nur Bilddateien, nur nach `assets/`. Wenn sich der Hero ändert, sollte die Karte neu
erzeugt werden.

## Geprüft

Stand 16. Dezember 2026, nach der Umstellung auf reine Websites:

- Textsperre: null Gedankenstriche, kein Hinweis mehr auf Software, Apps oder Automatisierung.
- Lesbarkeit, schlechtester Bildpunkt unter jeder Hero-Zeile bei 1440 × 900: 13,4 bis 15,0 zu 1
  für die ersten drei Bänder, 4,9 zu 1 für die Schlusszeile (große Schrift, Grenze 3 zu 1).
- Foto und Text überlappen nicht: bei 1024 × 700 bleiben 90 Pixel Abstand.
- Kein seitlicher Überlauf bei 375 und 1440 Pixeln Breite.
- Keine Fehler in der Browser-Konsole.

Nicht neu gemessen: der Flick-Test. Die Bandgrenzen sind unverändert, der letzte Lauf ergab bei
120-Pixel-Schritten 6 bis 8 Schritte pro Band und bei 360 Pixeln kein übersprungenes Band. Der
Browser hier lief beim Nachmessen gedrosselt und hätte keine brauchbaren Zahlen geliefert.
Ebenfalls nicht geprüft: das Umschalten auf "Bewegung reduzieren" im laufenden Betrieb und ein
echtes Handy.

## Messen im Browser

Zwei Fallen, die beim Nachmessen zweimal zu falschen Schlüssen geführt haben:

- Die Szene wird weich nachgeführt. Nach einem Sprung im Scrollen braucht sie rund 40 Bilder,
  bis sie steht. Wer nach zwei Bildern misst, misst den alten Zustand.
- Ein Stichprobenraster über den Canvas übersieht die ein Pixel dünnen Linien. Wenn eine Messung
  behauptet, die Szene sei leer, erst einen Screenshot ansehen.
