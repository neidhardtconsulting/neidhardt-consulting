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
schneller die Kamera fährt. Die Vorlagen stehen in `CHROME` und `LAYOUTS` in `index.html`.

Die Kamera ist eine echte 3D-Kamera mit drei Drehachsen: Neigung zur Seite (Rolle), Schwenk
nach links und rechts, Kippen nach oben und unten. Sie folgt den Kurven des Gangs und schaut
dorthin, wo er weitergeht. Die Bewegungen sind über die ganze Reise verteilt (Listen `ROLL`,
`YAW` und `PITCH` in `index.html`), jede Achse in ihrem eigenen Rhythmus. Zwischen den Texten
zieht die Fahrt leicht an.

Grenze für die Drehgeschwindigkeit: höchstens etwa 45 Grad pro Bildschirm Scrollweg
(gemessen: Rolle 43, Schwenk 18, Kippen 10). Eine ganze Rolle um 360 Grad passt deshalb nicht
hinein; sie wäre auf dieser Scrolllänge zwangsläufig zu schnell.

Die Kamera ist träger als der Text: Sie folgt dem Scrollen mit eigener Verzögerung, so dass
auch ruckartiges Scrollen weiche Bewegungen ergibt. Die Abdunklung hinter dem Text folgt dem
Text, nicht der Kamera. Beim Laden fährt die Kamera mit einer leichten Drehung in den Gang.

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
- Lesbarkeit, schlechtester Bildpunkt unter jedem Hero-Text bei 1440 × 900, gemessen mitten im
  Band und am Rand, wo der Text erscheint: Überschriften 9,0 bis 13,5 zu 1, Fließtext 5,7 und
  7,4 zu 1. Auf dem Handy (375 × 812): Überschrift 8,1, Fließtext 5,2 zu 1, gemessen ohne die
  zusätzliche Abdunklung über der Szene.
- Kein seitlicher Überlauf bei 375, 1024 und 1440 Pixeln Breite.
- Keine Fehler in der Browser-Konsole.

Nicht neu gemessen: der Flick-Test. Die Bandgrenzen sind unverändert, der letzte Lauf ergab bei
120-Pixel-Schritten 6 bis 8 Schritte pro Band und bei 360 Pixeln kein übersprungenes Band. Der
Browser hier lief beim Nachmessen gedrosselt und hätte keine brauchbaren Zahlen geliefert.
Ebenfalls nicht geprüft: das Umschalten auf "Bewegung reduzieren" im laufenden Betrieb und ein
echtes Handy.

## Flüssigkeit

Gemessen am 16. Dezember 2026 auf einem MacBook mit 120-Hz-Bildschirm, 1440 × 900: gleichmäßiges
Scrollen durch den ganzen Hero, jeder Bildabstand aufgezeichnet.

| Fassung | Ausgelassene Bilder | Längster Bildabstand |
|---|---|---|
| vorher | 246 von 539 (46 %) | 27 ms |
| jetzt, in 4,5 s durch den Hero | 0 von 539 | 9,4 ms |
| jetzt, in 2 s durch den Hero und weiter in den Inhalt | 0 von 478 | 10,2 ms |

Was das Ruckeln verursacht hat, und was stattdessen gemacht wird:

- Leuchtkanten per Weichzeichner (`shadowBlur`) an den Linien. Jetzt ein breiter, schwacher
  Strich unter dem scharfen.
- Mischmodus "Aufhellen" (`lighter`) für alle Linien. Jetzt normales Zeichnen.
- 240 einzeln gezeichnete Lichtstreifen und 1500 einzeln gesetzte Punkte. Jetzt wenige Pfade,
  gebündelt nach Helligkeit.
- Ein bildschirmgroßer Farbverlauf für das Licht im Gang, in jedem Bild neu berechnet. Jetzt
  eine eigene Ebene (`.glow`), die die Grafikkarte nur skaliert und überblendet.
- Die Abdunklung hinter dem Text als Farbverlauf in jedem Bild. Jetzt einmal vorberechnet und
  nur noch skaliert.
- In jedem Bild neu angelegte Listen und Farbtexte; das Aufräumen des Speichers erzeugt
  einzelne Hänger. Jetzt feste, wiederverwendete Puffer.
- Volle Retina-Auflösung der Zeichenfläche. Jetzt ein Budget von drei Millionen Bildpunkten.
- Eine eigene Grafikebene für jeden Buchstaben (`will-change`). Entfernt.
- Die weichgezeichnete Menüleiste und die Körnung im Mischmodus über der bewegten Szene. Im
  Hero jetzt eine fast deckende Leiste ohne Weichzeichner und keine Körnung.

Beim Nachmessen: `getImageData` auf der Zeichenfläche zwingt den Browser, die Grafikkarte
abzuwarten, und kann die Zeichenfläche dauerhaft auf langsames Rechnen ohne Grafikkarte
umschalten. Für Zeitmessungen deshalb eine frisch geladene Seite nehmen und nur Bildabstände
messen.

## Messen im Browser

Zwei Fallen, die beim Nachmessen zweimal zu falschen Schlüssen geführt haben:

- Die Szene wird weich nachgeführt. Nach einem Sprung im Scrollen braucht sie rund 40 Bilder,
  bis sie steht. Wer nach zwei Bildern misst, misst den alten Zustand.
- Ein Stichprobenraster über den Canvas übersieht die ein Pixel dünnen Linien. Wenn eine Messung
  behauptet, die Szene sei leer, erst einen Screenshot ansehen.
