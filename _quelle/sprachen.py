"""
Weitere Sprachen der Website (ab 11.12.2026, zuerst Englisch).

Prinzip: Die deutsche Seite ist die Quelle. Für jede übersetzte Seite rendert der Generator
zuerst den fertigen deutschen Inhalt und ersetzt dann jeden Textbaustein über die
Übersetzungstabelle der Sprache (z. B. sprache_en.py). Layout, Grafiken, Preise und Links
bleiben dadurch automatisch gleich. Geldbeträge sind Platzhalter ({€}), Preisänderungen in
config.py kommen also ohne neue Übersetzung durch.

Fehlt ein Baustein in der Tabelle (z. B. weil der deutsche Text geändert wurde), bleibt er
deutsch und der Build meldet ihn. Alle fehlenden Bausteine anzeigen:
  python3 _quelle/build.py --fehlend en

Neue Sprache: sprache_xx.py nach dem Muster von sprache_en.py anlegen und in SPRACHEN eintragen.
"""
import html as _html
import importlib
import posixpath
import re
import sys

SPRACHEN = ["en", "fr", "it", "tr", "ru", "ar", "zh"]  # Reihenfolge = Reihenfolge im Sprachumschalter


def aktiv():
    """Sprachen, die in diesem Build erscheinen: Vorschau alle, live nur config.SPRACHEN_LIVE."""
    import config as C
    if "--live" in sys.argv:
        return [l for l in SPRACHEN if l in getattr(C, "SPRACHEN_LIVE", [])]
    return list(SPRACHEN)


def tabelle(lang):
    """Übersetzungstabelle aus _quelle/uebersetzung_<lang>.txt lesen (DE:/EN:-Zeilenpaare)."""
    import os
    pfad = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"uebersetzung_{lang}.txt")
    t, gleich, de = {}, set(), None
    for nr, zeile in enumerate(open(pfad, encoding="utf-8"), 1):
        zeile = zeile.rstrip("\n")
        if not zeile.strip() or zeile.lstrip().startswith("#"):
            continue
        if zeile.startswith("DE:"):
            de = schluessel(zeile[3:])[0]
        elif zeile[:3] == lang.upper() + ":":
            if de is None:
                sys.exit(f"uebersetzung_{lang}.txt Zeile {nr}: {lang.upper()}: ohne DE: davor")
            ue = zeile[3:].strip()
            if ue == "=":
                gleich.add(de)
            else:
                t[de] = ue
            de = None
        else:
            sys.exit(f"uebersetzung_{lang}.txt Zeile {nr}: muss mit DE: oder {lang.upper()}: beginnen")
    return t, gleich


def modul(lang):
    return importlib.import_module("sprache_" + lang)


# deutsche Seite -> {lang: Zielpfad}
def zuordnung():
    z = {}
    for lang in aktiv():
        for de, (ziel, _t, _d) in modul(lang).SEITEN.items():
            z.setdefault(de, {})[lang] = ziel
    return z


FEHLEND = {}  # lang -> {baustein: [seiten]}

_GELD = re.compile(r"(\d{1,3}(?:\.\d{3})+|\d+)(,\d{1,2})?(?:\s|&nbsp;| )*€")
_WEICH = re.compile(r"­|&shy;")


def _geld_en(m):
    ganz = m.group(1).replace(".", ",")
    dez = (m.group(2) or "").replace(",", ".")
    return "€" + ganz + dez


def schluessel(text):
    """Normalisierte Form eines Textbausteins: Leerraum vereinheitlicht, Beträge als {€}."""
    t = _WEICH.sub("", text.replace("&nbsp;", " ").replace(" ", " "))
    t = re.sub(r"\s+", " ", t).strip()
    betraege = []

    def merk(m):
        betraege.append(m)
        return "{€}"
    t = _GELD.sub(merk, t)
    return t, betraege


def _fuellen(vorlage, betraege, lang):
    fmt = modul(lang).GELD if hasattr(modul(lang), "GELD") else _geld_en
    for b in betraege:
        vorlage = vorlage.replace("{€}", fmt(b), 1)
    return vorlage


def text(lang, roh, seite="", tag=""):
    """Einen Textbaustein übersetzen. Gibt None zurück, wenn nichts zu tun ist (nur Zahlen/Zeichen).

    tag: Name des umschließenden Elements (z. B. h1). Steht in der Tabelle ein Eintrag
    „DE: <h1>Text“, gilt er nur für diesen Text in diesem Element (z. B. Überschrift vs. Linktext)."""
    m = modul(lang)
    k, betraege = schluessel(roh)
    if not k or not re.search(r"[A-Za-zÄÖÜäöüß]", k):
        if betraege:
            return _fuellen(k, betraege, lang)
        return None
    if tag and f"<{tag}>{k}" in m.T:
        return _fuellen(m.T[f"<{tag}>{k}"], betraege, lang)
    if k in m.GLEICH:
        return _fuellen(k, betraege, lang) if betraege else None
    if k in m.T:
        return _fuellen(m.T[k], betraege, lang)
    FEHLEND.setdefault(lang, {}).setdefault(k, set()).add(seite)
    return None


_ATTR = re.compile(r'\b(alt|title|aria-label|placeholder)="([^"]*)"')
_LINK = re.compile(r'\b(href|src)="([^"]*)"')


def _ziel(de_seite, href, lang, ziel_seite, zuo, rel):
    """Relativen Link einer deutschen Seite auf die Sprachfassung umbiegen."""
    if not href or href.startswith(("http:", "https:", "mailto:", "tel:", "#", "data:", "javascript:")):
        return href
    anker = query = ""
    if "#" in href:
        href, anker = href.split("#", 1)
        anker = "#" + anker
    if "?" in href:
        href, query = href.split("?", 1)
        query = "?" + query
    ist_ordner = href == "" or href.endswith("/") or href in (".", "..")
    basis = de_seite or "."
    pfad = posixpath.normpath(posixpath.join(basis, href or "."))
    pfad = "" if pfad == "." else pfad
    if ist_ordner:
        if pfad in zuo and lang in zuo[pfad]:
            pfad = zuo[pfad][lang]
        ziel = pfad + "/" if pfad else ""
    else:
        ziel = pfad
    r = rel(ziel)
    if not ist_ordner and href == "":
        r = ""
    return r + query + anker


def uebersetze(html, lang, de_seite, ziel_seite, rel):
    """Fertigen deutschen Seiteninhalt (HTML-Teil) in die Sprache übertragen."""
    html = re.sub(r'<!--nur-de-->.*?<!--/nur-de-->', '', html, flags=re.S)  # Entwurfsteile nur deutsch (20.12.2026)
    m = modul(lang)
    zuo = zuordnung()
    # Teile nur für Sprachen, die eine bestimmte Seite haben (rahmen.mit_seite, 01.01.2027)
    html = re.sub(r'<!--mit-seite:([^>]*?)-->(.*?)<!--/mit-seite-->',
                  lambda mm: mm.group(2) if lang in zuo.get(mm.group(1), {}) else '', html, flags=re.S)
    for de, ue in getattr(m, "BLOECKE", {}).items():  # ganze HTML-Stücke (Sätze mit Links o. Ä.)
        html = html.replace(de, ue)
    for muster, ersatz in getattr(m, "MUSTER", []):
        html = re.sub(muster, ersatz, html)
    teile = re.split(r'(<script.*?</script>|<style.*?</style>|<[^>]+>)', html, flags=re.S)
    for i, t in enumerate(teile):
        if i % 2 == 0:
            if t.strip():
                vor = re.match(r"<([a-zA-Z0-9]+)", teile[i - 1]) if i else None
                neu = text(lang, t, de_seite, vor.group(1).lower() if vor else "")
                if neu is not None:
                    vorne = t[:len(t) - len(t.lstrip())]
                    hinten = t[len(t.rstrip()):]
                    teile[i] = vorne + neu + hinten
            continue
        if t.startswith(("<script", "<style")):
            continue

        def attr(mm):
            neu = text(lang, _html.unescape(mm.group(2)), de_seite) if mm.group(2).strip() else None
            return f'{mm.group(1)}="{_html.escape(neu, quote=True)}"' if neu is not None else mm.group(0)

        def link(mm):
            return f'{mm.group(1)}="{_ziel(de_seite, mm.group(2), lang, ziel_seite, zuo, rel)}"'
        t = _ATTR.sub(attr, t)
        t = _LINK.sub(link, t)
        teile[i] = t
    html = "".join(teile)
    # Kleine Zeile über der Startseiten-Überschrift: in Fremdsprachen länger als deutsch, daher am „·“ in zwei Zeilen
    # (sonst läuft sie auf breiten Bildschirmen in die helle Bildhälfte, CoCo 13.12.2026)
    html = re.sub(r'(<span class="eyebrow nur-desktop">)([^<]*?) · ([^<]*)<',
                  r'\1<span class="eb-teil">\2</span><span class="eb-teil">\3</span><', html)
    for muster, ersatz in getattr(m, "NACH", []):  # Nacharbeit am übersetzten HTML (z. B. Leerzeichen nach 。)
        html = re.sub(muster, ersatz, html)
    return html


_LRM = "\u200e"
_BIDI = re.compile(r"(®|H\.E\.L\.P\.|(?<=[A-Za-z0-9])\+{1,2}|(?<= )\+{1,2}(?=\s|$))(?!\u200e)")


def bidi(html):
    """Rechts-nach-links-Seiten: nach lateinischen Namen mit Schlusszeichen (INUSpherese®, H.E.L.P., NAD+,
    INUSpherese ++) eine unsichtbare Richtungsmarke setzen, sonst springt das Zeichen an den Wortanfang."""
    teile = re.split(r'(<script.*?</script>|<style.*?</style>|<[^>]+>)', html, flags=re.S)
    for i in range(0, len(teile), 2):
        teile[i] = _BIDI.sub(lambda m: m.group(1) + _LRM, teile[i])
    return "".join(teile)


_MARKEN_I = re.compile(r"(?<![\w>])(Regeneration Programmes|Environmental Compass|A Little Health Break|Time for Your Health|Focus Micronutrients|Supplement Analysis|Health as You Wish|Focus Environment|Phytopraktikerin|Nutrient Compass|Mikronährstoffe|Heilpraktikerin|Herbal Medicine|Health in Focus|Energy Compass|Fokus Energie|Vital Profile|Infusion Menu|Compass Vital|INUSpheresis|Cell Profile|Core Profile|Focus Energy|Focus Stress|Stress Reset|Vitalprofil|UMI Restart|Gut Balance|Zellprofil|Kernprofil|Longevity|Night Out|Kickstart|Focus Gut|Recharge|Breather|Insight|Energie|Winter|Vital|Mito)(?![\w<])")


def marken_lateinisch(html):
    """Türkisch: lateinische Markennamen als lang="en" auszeichnen, sonst macht die Großschreibung
    (Überschriften, Logo) aus i ein İ (LONGEVİTY)."""
    teile = re.split(r'(<script.*?</script>|<style.*?</style>|<title>.*?</title>|<[^>]+>)', html, flags=re.S)
    for i in range(0, len(teile), 2):
        teile[i] = _MARKEN_I.sub(r'<span lang="en">\1</span>', teile[i])
    return "".join(teile)


def faq_ld(html):
    """FAQ-Daten (schema.org) aus dem übersetzten HTML neu erzeugen."""
    items = re.findall(r"<details><summary>(.*?)</summary><div>(.*?)</div></details>", html, flags=re.S)
    if not items:
        return None

    def rein(x):
        return _html.unescape(re.sub("<[^>]+>", "", x)).replace(" ", " ").strip()
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": rein(q), "acceptedAnswer": {"@type": "Answer", "text": rein(a)}}
        for q, a in items]}


def bericht():
    """Fehlende Bausteine kurz melden (stderr), mit --fehlend <lang> vollständig."""
    for lang, fehl in FEHLEND.items():
        if not fehl:
            continue
        print(f"Hinweis: {len(fehl)} Textbausteine ohne Übersetzung ({lang}), bleiben deutsch. "
              f"Liste: python3 _quelle/build.py --fehlend {lang}", file=sys.stderr)
    if "--fehlend" in sys.argv:
        i = sys.argv.index("--fehlend")
        lang = sys.argv[i + 1] if len(sys.argv) > i + 1 else "en"
        for k, seiten in FEHLEND.get(lang, {}).items():
            print(f"{sorted(seiten)[0] or 'start'}\t{k}")
