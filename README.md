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

Die Scroll-Reise hat fünf Bänder. Im Hintergrund zeichnet sich dabei eine einzige Website über
den ganzen Bildschirm: Browserrahmen, Navigation, Überschrift, Bild mit Bergen und Sonne,
Buttons, darunter Karten. Zuerst schweben verstreute Punkte an ihre Plätze, dann werden von
dort aus Linien gezogen, mehrere gleichzeitig, jede mit einer leuchtenden Stiftspitze. Je
weiter man scrollt, desto vollständiger ist das Bild; fertig ist es, wenn das letzte Band kommt.
Die Skizze steht in `layoutDesktop` und `layoutPhone` in `index.html`. Auf Bildschirmen, die
höher als breit sind, wird eine Handy-Website gezeichnet und etwas gedämpft.

Mit dem letzten Band kommt das Portrait rechts dazu, gesteuert vom selben Scrollwert wie der
Text. Auf Handys und bei "Bewegung reduzieren" gibt es keine Scroll-Reise; dort steht die
fertige Zeichnung im Hintergrund und das Portrait klein neben dem Firmennamen.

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
- Lesbarkeit, schlechtester Bildpunkt unter jeder Hero-Zeile bei 1440 × 900: 12,8 bis 15,4 zu 1
  für die ersten vier Bänder, 8,5 zu 1 für die Schlusszeile und 7,9 zu 1 für den Text darunter.
  Auf dem Handy (375 × 812): Überschrift 11,8, Fließtext 6,6 zu 1.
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
