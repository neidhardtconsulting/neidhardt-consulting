#!/usr/bin/env python3
"""Baut ein Portraitfoto in die Website ein.

Ohne Argument sucht das Programm das zuletzt gespeicherte Bild in Downloads
und auf dem Schreibtisch. Mit Argument nimmt es genau diese Datei.

Es schneidet unten einen Streifen ab, dort sitzt bei KI-erzeugten Bildern das
Sternchen, bringt das Bild auf ein Hochformat von 4 zu 5, verkleinert es auf
1000 Pixel Breite und legt es als assets/felix.jpg ab.

Hat das Foto einen glatten Studiohintergrund, wird dieser gegen einen hellen,
kuehlen Grund getauscht, der sich von der dunklen Website absetzt. Erkennt das
Programm keinen solchen Hintergrund, bleibt das Bild unveraendert.

    python3 werkzeuge/foto-einbauen.py
    python3 werkzeuge/foto-einbauen.py /Pfad/zum/bild.jpg
"""
import os
import sys
import time

import collections

from PIL import Image, ImageEnhance, ImageFilter, ImageOps

ZIEL = "/Users/felixneidhardt/Downloads/10k-websites/neidhardt-consulting/assets/felix.jpg"
SUCHORTE = [
    os.path.expanduser("~/Downloads"),
    os.path.expanduser("~/Desktop"),
    os.path.expanduser("~/Pictures"),
]
ENDUNGEN = (".jpg", ".jpeg", ".png", ".webp", ".heic", ".tif", ".tiff")

UNTEN_WEG = 0.08   # Anteil, der unten abgeschnitten wird

# Heller, kuehler Studiogrund. Die Seite selbst ist dunkel, das Foto soll
# sich davon absetzen statt damit zu verschwimmen.
GRUND_OBEN = (238, 243, 248)
GRUND_UNTEN = (196, 208, 220)
GRUND_LICHT = (250, 252, 254)
SEITEN = 4 / 5     # Breite zu Höhe
BREITE = 1000


def neuestes_bild():
    treffer = []
    gesperrt = []
    for ordner in SUCHORTE:
        if not os.path.isdir(ordner):
            continue
        try:
            namen = os.listdir(ordner)
        except PermissionError:
            # macOS schützt manche Ordner. Überspringen statt abbrechen.
            gesperrt.append(ordner)
            continue
        except OSError:
            continue
        for name in namen:
            if name.startswith("."):
                continue
            if not name.lower().endswith(ENDUNGEN):
                continue
            pfad = os.path.join(ordner, name)
            try:
                st = os.stat(pfad)
            except OSError:
                continue
            if st.st_size < 20_000:
                continue
            treffer.append((st.st_mtime, pfad))
    if gesperrt:
        print("Übersprungen, kein Zugriff: %s" % ", ".join(gesperrt))
    if not treffer:
        return None
    treffer.sort(reverse=True)
    return treffer[0][1]


def hintergrund_tauschen(bild):
    """Ersetzt einen glatten Studiohintergrund durch einen hellen, kuehlen Grund.

    Die Website ist dunkel. Ein heller Grund setzt das Foto klar davon ab,
    statt damit zu verschwimmen. Gibt das Bild unveraendert zurueck, wenn kein
    glatter Studiohintergrund zu erkennen ist.
    """
    B, H = bild.size
    N = B * H
    px = list(bild.getdata())

    # Hintergrundfarbe aus dem oberen Rand schaetzen, dort steht niemand
    rand = [bild.getpixel((x, y)) for x in range(0, B, 4) for y in range(0, 24, 4)]
    bg = tuple(sorted(c[i] for c in rand)[len(rand) // 2] for i in range(3))
    if max(max(abs(c[i] - bg[i]) for i in range(3)) for c in rand) > 34:
        print("Hintergrund: ungleichmaessig, bleibt unveraendert")
        return bild

    abstand = bytearray(min(255, max(abs(p[0] - bg[0]), abs(p[1] - bg[1]),
                                     abs(p[2] - bg[2]))) for p in px)

    def nachbarn(i):
        x, y = i % B, i // B
        return ((i - 1) if x else -1, (i + 1) if x < B - 1 else -1,
                (i - B) if y else -1, (i + B) if y < H - 1 else -1)

    # Was vom Bildrand aus ueber hintergrundnahe Pixel erreichbar ist, ist
    # Hintergrund. Alles andere ist Koerper. Bewusst ohne zusaetzliche
    # Farbbedingung: Haut liegt dem Beige eines Studiohintergrunds so nah,
    # dass sonst Loecher im Gesicht entstehen.
    GRENZE = 24
    erreicht = bytearray(N)
    q = collections.deque()
    rahmen = ([y * B + x for x in range(B) for y in (0, H - 1)]
              + [y * B + x for y in range(H) for x in (0, B - 1)])
    for i in rahmen:
        if abstand[i] < GRENZE and not erreicht[i]:
            erreicht[i] = 1
            q.append(i)
    while q:
        i = q.popleft()
        for ni in nachbarn(i):
            if ni >= 0 and not erreicht[ni] and abstand[ni] < GRENZE:
                erreicht[ni] = 1
                q.append(ni)

    # Eingeschlossene Luecken: wo sich eine Locke zu einer Schlaufe schliesst,
    # sieht man durch das Haar den Hintergrund. Vom Bildrand aus ist er nicht
    # erreichbar und bliebe als beiges Stueck stehen. Gesucht werden kleine
    # Flaechen in Hintergrundfarbe, die ringsum von dunklem Haar umgeben sind.
    # Haut faellt heraus: sie ist gross und ihr Rand ist hell. Gesucht wird nur
    # im oberen Drittel, dort sitzt das Haar. Die Schwelle ist weit, weil
    # durch ein Haarbuendel scheinender Hintergrund gemischt und dunkler ist.
    schon = bytearray(N)
    luecken = 0
    for s0 in range(N):
        if erreicht[s0] or schon[s0] or abstand[s0] >= 70 or s0 // B > H * 0.34:
            continue
        q = collections.deque([s0])
        schon[s0] = 1
        teil = [s0]
        while q and len(teil) < 4000:
            i = q.popleft()
            for ni in nachbarn(i):
                if (ni >= 0 and not erreicht[ni] and not schon[ni] and abstand[ni] < 70
                        and ni // B <= H * 0.34):
                    schon[ni] = 1
                    q.append(ni)
                    teil.append(ni)
        if q or len(teil) >= 4000:
            continue                      # zu gross, das ist Haut
        menge = set(teil)
        ring = {ni for i in teil for ni in nachbarn(i) if ni >= 0 and ni not in menge}
        if not ring:
            continue
        hell = sum(0.299 * px[i][0] + 0.587 * px[i][1] + 0.114 * px[i][2]
                   for i in ring) / len(ring)
        if hell < 100:
            for i in teil:
                erreicht[i] = 1
            luecken += len(teil)
    if luecken:
        print("Hintergrund: %d Pixel in eingeschlossenen Luecken freigestellt" % luecken)

    anteil = 1.0 - sum(erreicht) / float(N)
    if not 0.22 < anteil < 0.88:
        print("Hintergrund: Koerper waere %.0f %% gross, das ist unplausibel, "
              "bleibt unveraendert" % (anteil * 100))
        return bild

    # Freistehende Inseln verwerfen, es bleibt nur der groesste Koerper
    roh = bytearray(0 if erreicht[i] else 255 for i in range(N))
    besucht = bytearray(N)
    groesster, groesse = None, 0
    for s in range(N):
        if besucht[s] or not roh[s]:
            continue
        q = collections.deque([s])
        besucht[s] = 1
        teil = [s]
        while q:
            i = q.popleft()
            for ni in nachbarn(i):
                if ni >= 0 and not besucht[ni] and roh[ni]:
                    besucht[ni] = 1
                    q.append(ni)
                    teil.append(ni)
        if len(teil) > groesse:
            groesse, groesster = len(teil), teil
    koerper = bytearray(N)
    for i in groesster:
        koerper[i] = 255
    reste = sum(1 for i in range(N) if roh[i] and not koerper[i])

    kb = Image.frombytes("L", (B, H), bytes(koerper))
    innen = bytearray(kb.filter(ImageFilter.MinFilter(7)).tobytes())
    aussen = bytearray(kb.filter(ImageFilter.MaxFilter(13)).tobytes())

    # Wie weit liegt die Person hier ueblicherweise vom Hintergrund weg?
    # Haar rund 130, Haut nur rund 35. Eine feste Zahl kann darum nicht
    # stimmen, der Wert wird aus der Umgebung geschaetzt.
    F = Image.frombytes("L", (B, H),
                        bytes(bytearray(abstand[i] if innen[i] else 0 for i in range(N))))
    W = Image.frombytes("L", (B, H), bytes(innen))
    Fb = bytearray(F.filter(ImageFilter.GaussianBlur(16)).tobytes())
    Wb = bytearray(W.filter(ImageFilter.GaussianBlur(16)).tobytes())

    alpha = bytearray(N)
    for i in range(N):
        if not aussen[i]:
            alpha[i] = 0
        elif innen[i]:
            alpha[i] = 255
        else:
            D = (Fb[i] * 255.0 / Wb[i]) if Wb[i] > 8 else 90.0
            a = (abstand[i] - 8.0) / max(0.80 * D, 26.0)
            alpha[i] = 0 if a <= 0 else 255 if a >= 1 else int(255 * a)
    alpha = bytearray(Image.frombytes("L", (B, H), bytes(alpha))
                      .filter(ImageFilter.GaussianBlur(0.7)).tobytes())

    # Ganz schwache Deckung sind einzelne Haerchen, die auf dem hellen Grund
    # nur als blasse graue Faeden erscheinen. Sie werden abgeschnitten, der
    # Rest streckt sich wieder auf volle Deckung. Das haelt die Silhouette ruhig.
    alpha = bytearray(0 if v <= 51 else int(255 * (v - 51) / 204.0) for v in alpha)

    # Farbe der Person in der Randzone. Zurueckrechnen allein reicht nicht:
    # bei duennen Haarsträhnen ist die geschaetzte Deckung klein und jeder
    # kleine Fehler dort ist ein grosser Farbfehler. Es bleibt ein graues
    # Beige uebrig, das auf dem kuehlen Grund als heller Faden auffaellt.
    # Darum wird die Farbe stattdessen von innen nach aussen ausgebreitet:
    # jedes Randpixel bekommt den Mittelwert seiner schon bekannten Nachbarn,
    # ausgehend vom sicheren Koerper. Haar bleibt so dunkles Haar.
    farbe = [None] * N
    for i in range(N):
        if innen[i]:
            farbe[i] = px[i]
    front = [i for i in range(N) if innen[i]]
    for _ in range(16):
        naechste = []
        fertig = set()
        for i in front:
            for ni in nachbarn(i):
                if ni >= 0 and farbe[ni] is None and aussen[ni] and ni not in fertig:
                    fertig.add(ni)
                    naechste.append(ni)
        for ni in naechste:
            bekannt = [farbe[n] for n in nachbarn(ni) if n >= 0 and farbe[n] is not None]
            farbe[ni] = tuple(sum(c[k] for c in bekannt) // len(bekannt) for k in range(3))
        front = naechste
        if not front:
            break

    # Ab hoher Deckung stimmt das Zurueckrechnen der alten Hintergrundfarbe
    # gut, bei niedriger gilt die ausgebreitete Farbe. Dazwischen blendet es.
    #   gesehen = person * a + hintergrund * (1 - a)
    entgiftet = []
    korrigiert = 0
    for i in range(N):
        a = alpha[i] / 255.0
        p = px[i]
        if 0.01 < a < 0.97 and farbe[i] is not None:
            korrigiert += 1
            w = min(1.0, max(0.0, (0.95 - a) / 0.35))
            neu = []
            for c in range(3):
                v = (p[c] - bg[c] * (1 - a)) / a
                v = 0 if v < 0 else 255 if v > 255 else v
                neu.append(int(w * farbe[i][c] + (1 - w) * v))
            entgiftet.append(tuple(neu))
        else:
            entgiftet.append(p)
    print("Hintergrund: ersetzt, %d Randpixel neu eingefaerbt, %d freistehende verworfen"
          % (korrigiert, reste))
    person = Image.new("RGB", (B, H))
    person.putdata(entgiftet)

    # Neuer Grund: senkrechter Verlauf, dazu breites Licht von links. Bewusst
    # kein Kreis hinter dem Kopf: der zeichnet die Silhouette nach und sieht
    # dann aus wie schlecht ausgeschnitten.
    spalte = Image.new("RGB", (1, H))
    spalte.putdata([tuple(int(GRUND_OBEN[c] + (GRUND_UNTEN[c] - GRUND_OBEN[c])
                              * (y / float(H - 1)) ** 1.15) for c in range(3))
                    for y in range(H)])
    grund = spalte.resize((B, H), Image.BILINEAR)
    zeile = Image.new("L", (1, B))
    zeile.putdata([int(255 * 0.55 * (1 - x / float(B - 1)) ** 1.3) for x in range(B)])
    licht = zeile.resize((H, B)).rotate(90, expand=True).resize((B, H))
    grund = Image.composite(Image.new("RGB", (B, H), GRUND_LICHT), grund, licht)

    person = ImageEnhance.Color(person).enhance(0.95)
    person = ImageEnhance.Contrast(person).enhance(1.03)
    return Image.composite(person, grund, Image.frombytes("L", (B, H), bytes(alpha)))


def main():
    quelle = sys.argv[1] if len(sys.argv) > 1 else neuestes_bild()
    if not quelle:
        sys.exit(
            "Kein Bild gefunden.\n"
            "Speichere das Foto in Downloads oder auf dem Schreibtisch und starte neu,\n"
            "oder gib den Pfad an: python3 foto-einbauen.py /Pfad/zum/bild.jpg"
        )
    if not os.path.isfile(quelle):
        sys.exit("Datei gibt es nicht: %s" % quelle)

    alter = (time.time() - os.stat(quelle).st_mtime) / 60
    print("Quelle:   %s" % quelle)
    print("          gespeichert vor %.0f Minuten" % alter)

    bild = Image.open(quelle)
    bild = ImageOps.exif_transpose(bild)      # Drehung aus den Kameradaten anwenden
    bild = bild.convert("RGB")
    b, h = bild.size
    print("Original: %d x %d" % (b, h))

    # unteren Streifen abschneiden, dort sitzt das Sternchen
    h2 = int(h * (1 - UNTEN_WEG))
    bild = bild.crop((0, 0, b, h2))

    # auf Hochformat bringen, Gesicht bleibt mittig oben
    ziel_b = int(h2 * SEITEN)
    if ziel_b <= b:
        links = (b - ziel_b) // 2
        bild = bild.crop((links, 0, links + ziel_b, h2))
    else:
        ziel_h = int(b / SEITEN)
        bild = bild.crop((0, 0, b, min(ziel_h, h2)))

    b3, h3 = bild.size
    if b3 > BREITE:
        bild = bild.resize((BREITE, round(h3 * BREITE / b3)), Image.LANCZOS)

    print("Zuschnitt: %d x %d" % bild.size)
    bild = hintergrund_tauschen(bild)

    os.makedirs(os.path.dirname(ZIEL), exist_ok=True)
    bild.save(ZIEL, "JPEG", quality=92, optimize=True, progressive=True)
    print("Gespeichert: %s (%.0f KB)" % (ZIEL, os.path.getsize(ZIEL) / 1024))
    print("\nFertig. Lade die Website neu, das Foto ist drin.")


if __name__ == "__main__":
    main()
