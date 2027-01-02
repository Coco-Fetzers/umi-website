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
# (Ordner, CSS-Dateien in Reihenfolge, Name im Hinweis)
VARIANTEN = [
    ("entwurf-farbe", ["farbe.css"], "Tangerine Dream"),
    ("entwurf-farbe-2", ["farbe.css", "farbe-2.css"], "Tangerine reduziert"),
    ("entwurf-farbe-3", ["farbe.css", "farbe-3.css"], "Tangerine ohne Stone"),
]
_HIER = os.path.dirname(os.path.abspath(__file__))
_HOCH = re.compile(r'(["\'(,\s=])((?:\.\./)*)(assets/|(?:en|fr|it|tr|ru|ar|zh)/)')


def _umschreiben(html, tiefe, css=("farbe.css",), name="Tangerine Dream"):
    html = _HOCH.sub(lambda m: m.group(1) + "../" + m.group(2) + m.group(3), html)
    rel = "../" * tiefe
    html = re.sub(r'(<link rel="stylesheet" href="[^"]*assets/css/umi\.css[^"]*">)',
                  lambda m: m.group(1) + "".join(f'<link rel="stylesheet" href="{rel}{c}">' for c in css), html, count=1)
    hinweis = (f'<div class="farb-entwurf">Farbentwurf <b>{name}</b> · <span class="weg">nur Vorschau · '
               f'<a href="{rel}../">zur normalen Vorschau</a></span></div>')
    return html.replace("</body>", hinweis + "</body>", 1)


def erzeuge(root, pages):
    for ordner, css, name in VARIANTEN:
        _erzeuge(root, pages, ordner, css, name)


def _erzeuge(root, pages, ordner, css, name):
    ziel = os.path.join(root, ordner)
    if os.path.isdir(ziel):
        shutil.rmtree(ziel)
    os.makedirs(ziel)
    for c in css:
        shutil.copy(os.path.join(_HIER, c), os.path.join(ziel, c))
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
            f.write(_umschreiben(html, tiefe, css, name))
        n += 1
    print(f"Farbentwurf {name}: {n} Seiten unter /{ordner}/ (nur Vorschau).")
