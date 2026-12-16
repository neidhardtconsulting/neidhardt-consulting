#!/usr/bin/env python3
"""Lokaler Vorschau-Server mit Speicherroute, nur fuer die Vorschaukarte.

Liefert den Projektordner aus wie `python3 -m http.server` und nimmt zusaetzlich
POST /__save?name=og.jpg an. Die Datei landet in assets/. Erlaubt sind nur
Bilddateien, nur ein Dateiname ohne Ordner, hoechstens 8 MB, und der Server
hoert nur auf 127.0.0.1.

    python3 werkzeuge/speicher-server.py        # dann http://127.0.0.1:8779/
"""
import http.server
import os
import urllib.parse

PROJEKT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZIEL = os.path.join(PROJEKT, "assets")
ENDUNGEN = {".jpg", ".jpeg", ".png", ".webp"}
GRENZE = 8 * 1024 * 1024
PORT = 8779


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=PROJEKT, **kw)

    def do_POST(self):
        teil = urllib.parse.urlparse(self.path)
        if teil.path != "/__save":
            return self.send_error(404)
        name = os.path.basename(urllib.parse.parse_qs(teil.query).get("name", [""])[0])
        if os.path.splitext(name)[1].lower() not in ENDUNGEN:
            return self.send_error(400, "nur Bilddateien")
        laenge = int(self.headers.get("Content-Length", "0"))
        if laenge <= 0 or laenge > GRENZE:
            return self.send_error(413, "zu gross oder leer")
        daten = self.rfile.read(laenge)
        with open(os.path.join(ZIEL, name), "wb") as f:
            f.write(daten)
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(("gespeichert: assets/%s (%d Bytes)" % (name, laenge)).encode())


if __name__ == "__main__":
    print("http://127.0.0.1:%d/" % PORT)
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
