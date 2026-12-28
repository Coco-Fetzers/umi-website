"""Farbentwurf als komplette deutsche Vorschau unter /entwurf-farbe/ (CoCo 28.12.2026).

NUR VORSCHAU: wird nur im Vorschau-Bau erzeugt (rahmen.main ruft erzeuge() auf, wenn nicht LIVE)
und steht in seiten.NUR_VORSCHAU, damit ein Live-Deploy aus einem anderen Thread den Ordner löscht.
Kopiert jede fertige deutsche Seite, lenkt Pfade zu assets/ und Sprachordnern eine Ebene nach oben
und hängt farbe.css hinter umi.css. Die normale Vorschau bleibt unverändert.
"""
import os
import re
import shutil

ZIEL = "entwurf-farbe"
_HIER = os.path.dirname(os.path.abspath(__file__))
_HOCH = re.compile(r'(["\'(,\s=])((?:\.\./)*)(assets/|(?:en|fr|it|tr|ru|ar|zh)/)')


def _umschreiben(html, tiefe):
    html = _HOCH.sub(lambda m: m.group(1) + "../" + m.group(2) + m.group(3), html)
    rel = "../" * tiefe
    html = re.sub(r'(<link rel="stylesheet" href="[^"]*assets/css/umi\.css[^"]*">)',
                  lambda m: m.group(1) + f'<link rel="stylesheet" href="{rel}farbe.css">', html, count=1)
    hinweis = (f'<div class="farb-entwurf">Farbentwurf <b>Tangerine Dream</b> · <span class="weg">nur Vorschau · '
               f'<a href="{rel}../">zur normalen Vorschau</a></span></div>')
    return html.replace("</body>", hinweis + "</body>", 1)


def erzeuge(root, pages):
    ziel = os.path.join(root, ZIEL)
    if os.path.isdir(ziel):
        shutil.rmtree(ziel)
    os.makedirs(ziel)
    shutil.copy(os.path.join(_HIER, "farbe.css"), os.path.join(ziel, "farbe.css"))
    n = 0
    for p in pages:
        quelle = os.path.join(root, p.path, "index.html")
        if not os.path.isfile(quelle):
            continue
        tiefe = len([t for t in p.path.split("/") if t])
        with open(quelle, encoding="utf-8") as f:
            html = f.read()
        aus = os.path.join(ziel, p.path, "index.html")
        os.makedirs(os.path.dirname(aus), exist_ok=True)
        with open(aus, "w", encoding="utf-8") as f:
            f.write(_umschreiben(html, tiefe))
        n += 1
    print(f"Farbentwurf: {n} Seiten unter /{ZIEL}/ (nur Vorschau).")
