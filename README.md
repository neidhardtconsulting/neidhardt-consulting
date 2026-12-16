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
  felix.jpg       Portrait für "Über uns"
  og.jpg          Vorschaubild für geteilte Links
  fonts/          die drei Schriften als Dateien (nur Latein), mit Lizenz (OFL.txt).
                  Sie liegen auf der eigenen Seite, damit beim Besuch keine Daten an
                  Google gehen. Neue Schnitte also nicht über Google Fonts einbinden,
                  sondern hier ablegen und in fonts.css eintragen.
robots.txt
sitemap.xml
```

## Suchmaschinen und KI-Antworten

- Seitentitel, Beschreibung, Canonical, `robots.txt` (alle Crawler erlaubt, auch KI-Crawler) und
  `sitemap.xml` mit Datum.
- Strukturierte Daten im `<head>`: Firma (ProfessionalService), Person, Website und die FAQ.
  Standort bewusst nur als Rhein-Main-Gebiet und Hessen, ohne Ort und Straße.
- Die FAQ steht zweimal im Code: sichtbar im Abschnitt "Fragen" und als strukturierte Daten
  im `<head>`. Wer eine Frage oder Antwort ändert, muss beide Stellen ändern.
- Nach dem Livegang: Google Search Console und Bing Webmaster Tools, jeweils mit Sitemap;
  ein Google-Unternehmensprofil.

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

Gemessen am 16. Dezember 2026 in Google Chrome auf dem MacBook (M1 Pro, 120 Hz), 1440 × 820:
automatisches Scrollen durch den ganzen Hero und 1400 px weiter in den Inhalt, einmal mit
1200 px/s und einmal mit 3000 px/s. Aufgezeichnet wurde jeder Bildabstand und, über die
Leistungsaufzeichnung von Chrome, jedes vom Compositor verworfene Bild. Werkzeug: Chrome mit
`--enable-gpu-benchmarking`, `chrome.gpuBenchmarking.smoothScrollBy`.

| Fassung | Verspätete Bilder (über 12,5 ms) | Längster Bildabstand | Verworfen (Compositor) |
|---|---|---|---|
| Stand 9370576 | 100 von 973 | 225 ms | 344 |
| jetzt, drei Läufe | 1 bis 4 von rund 1250 | 17 ms (einmal 25 ms) | 2 bis 3 |

Die verbleibenden einzelnen Bilder liegen beim allerersten Bild des Losscrollens und beim
Eintritt in "Über uns", jeweils ein Bild von 16,7 ms statt 8,3 ms.

Was den Grafikchip überlastet hat:

- Der dreifache weiche Textschatten (bis 44 px Weichzeichnung) auf jedem einzelnen Buchstaben.
  Weil die Buchstaben beim Scrollen einfliegen, musste der Chip ihn in jedem Bild neu
  weichzeichnen. Das war die Hauptursache. Jetzt nur noch ein scharfer 2-px-Schatten; die
  Lesbarkeit kommt von der Abdunklung hinter dem Text (gemessen, siehe "Geprüft").
- Die Körnung über der ganzen Seite im Mischmodus "Overlay". Entfernt.
- Die weichgezeichnete Menüleiste. Jetzt fast deckend, ohne Weichzeichner.
- "Klar auf jedem Bildschirm" erschien aus einer echten Unschärfe (`filter: blur`). Das kostete
  beim Erscheinen jedes Mal ein Bild. Jetzt ein unscharfes Doppelbild aus harten, versetzten
  Kopien, das gleich aussieht und nichts kostet.

Davor bereits ersetzt: Weichzeichner und Aufhellen-Mischmodus an den Linien, Einzelstriche,
bildschirmgroße Farbverläufe pro Bild, neue Listen pro Bild, volle Retina-Auflösung der
Zeichenfläche, eine Grafikebene je Buchstabe.

Menüsprünge ("Über uns", "Leistungen" usw.) springen ohne Fahrt durch den Hero direkt an die
Stelle und zeigen den Abschnitt fertig, ohne Einblenden. Das Foto lädt mit der Seite und wird
vorab entschlüsselt.

Beim Nachmessen: Der Vorschaubereich in der Claude-App rechnet ohne Grafikkarte und gedrosselt;
für Flüssigkeit taugt nur echtes Chrome. `getImageData` auf der Zeichenfläche kann sie dauerhaft
auf langsames Rechnen umschalten, also für Zeitmessungen eine frisch geladene Seite nehmen.

## Messen im Browser

Zwei Fallen, die beim Nachmessen zweimal zu falschen Schlüssen geführt haben:

- Die Szene wird weich nachgeführt. Nach einem Sprung im Scrollen braucht sie rund 40 Bilder,
  bis sie steht. Wer nach zwei Bildern misst, misst den alten Zustand.
- Ein Stichprobenraster über den Canvas übersieht die ein Pixel dünnen Linien. Wenn eine Messung
  behauptet, die Szene sei leer, erst einen Screenshot ansehen.
