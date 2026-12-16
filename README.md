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

Der erste Bildschirm sagt sofort, worum es geht: Firmenname, "Websites, die man ernst
nimmt.", ein Satz dazu und beide Buttons. Danach folgen drei kurze Gedanken, am Ende die
Einladung zum Erstgespräch.

Im Hintergrund fliegt die Kamera durch einen gewundenen Gang aus 22 Website-Entwürfen
(Browserleiste, Navigation, Textzeilen, Bildflächen, Buttons). Ferne Seiten sind noch
verstreute Punkte und setzen sich zusammen, während sie näher kommen. Kurz bevor man
hindurchfliegt, leuchtet jede Seite auf. Lichtstreifen ziehen vorbei und werden länger, je
schneller man scrollt, und die Kamera neigt sich in die Kurven. Beim Laden fliegt die Kamera
einmal in den Gang hinein. Die Vorlagen stehen in `CHROME` und `LAYOUTS` in `index.html`.

Die dunkle Zone hinter dem Text folgt dem jeweils sichtbaren Band, damit der Text auch vor
der hellen Szene lesbar bleibt. Auf Handys und bei "Bewegung reduzieren" gibt es keine
Scroll-Reise; dort steht ein ruhiges Standbild.

Das Portrait steht im Abschnitt "Über uns" (`#ueber-uns`), erreichbar über das Menü.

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
- Lesbarkeit, schlechtester Bildpunkt unter jedem Hero-Text bei 1440 × 900: Überschriften
  9,0 bis 13,9 zu 1, Fließtext 6,9 und 7,3 zu 1. Auf dem Handy (375 × 812): Überschrift 8,2,
  Fließtext 4,8 zu 1, gemessen ohne die zusätzliche Abdunklung über der Szene.
- Kein seitlicher Überlauf bei 375, 1024 und 1440 Pixeln Breite.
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
