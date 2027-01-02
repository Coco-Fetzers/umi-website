#!/usr/bin/env python3
"""
UMI Stuttgart – Seitengenerator

Erzeugt aus den Inhalten in seiten.py die fertigen HTML-Dateien im Hauptordner
des Repositorys. Die erzeugten Dateien sind eingecheckt, die Website braucht
also keinen Build, um zu laufen. Dieses Skript ist nur eine Hilfe, damit Kopf,
Fuß, Preise und Links überall gleich bleiben.

Wird über build.py aufgerufen.

Ohne --live entsteht die Vorschau: Jede Seite trägt "noindex", robots.txt sperrt
alle Suchmaschinen, oben steht ein Vorschau-Hinweis.
"""
import json
import re
import os
import posixpath
import sys

sys.path.insert(0, os.path.dirname(__file__))
import config as C  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LIVE = "--live" in sys.argv
NOINDEX = {"gutscheine/danke", "gutscheine/wunschbetrag"}  # nie indexieren, nicht in die Sitemap
PREVIEW = not LIVE

# Cookie-Banner und Tag Manager (config.py, Abschnitt „Cookie-Banner und Statistik“).
# Zum lokalen Testen überschreibt die Umgebungsvariable UMI_GTM_ID die ID aus config.py (nie committen).
GTM_ID = os.environ.get("UMI_GTM_ID") or C.GTM_ID
if GTM_ID is not None and not re.fullmatch(r"GTM-[A-Z0-9]{4,12}", GTM_ID):
    sys.exit(f"Abbruch: „{GTM_ID}“ ist keine gültige Tag-Manager-ID (erwartet z. B. GTM-ABC1234). "
             "Bitte GTM_ID in config.py bzw. die Umgebungsvariable UMI_GTM_ID prüfen.")
if C.CONSENT_MODUS not in ("basic", "advanced"):
    sys.exit(f"Abbruch: CONSENT_MODUS „{C.CONSENT_MODUS}“ in config.py ist ungültig (erlaubt: basic, advanced).")
if GTM_ID and C.CONSENT_MODUS != "basic":
    sys.exit("Abbruch: Datenschutzerklärung Abschnitt 3 passt nur zu CONSENT_MODUS = \"basic\". "
             "Für \"advanced\" zuerst den Text in seiten_dach.py, datenschutz_cookies() anpassen.")
if not (isinstance(C.CONSENT_VERSION, int) and C.CONSENT_VERSION >= 1):
    sys.exit("Abbruch: CONSENT_VERSION in config.py muss eine ganze Zahl ab 1 sein.")


# ---------------------------------------------------------------- Hilfen

class Page:
    def __init__(self, path, title, desc, body, line="dach", h1=None,
                 crumbs=None, jsonld=None, nav=None):
        self.path = path.strip("/")  # "" = Startseite, sonst "medizin/apherese-programm"
        self.title = title
        self.desc = desc
        self.body = body
        self.line = line
        self.crumbs = crumbs or []
        self.jsonld = jsonld or []
        self.nav = nav


_current = {"path": ""}
_ALT = {}  # deutsche Seite -> {Sprache: Pfad}, gefüllt in main()


def _stand(datei):
    """Kurzer Inhalts-Hash als Cache-Breaker, damit Browser geänderte CSS/JS sofort laden."""
    import hashlib, os
    pfad = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), datei)
    return hashlib.md5(open(pfad, "rb").read()).hexdigest()[:8]


def rel(target):
    """Relativer Link vom aktuellen Seitenordner zum Ziel (z. B. "gutscheine/")."""
    if target.startswith(("http", "mailto:", "tel:", "#")):
        return target
    here = _current["path"]
    base = here if here else "."
    anchor = ""
    if "#" in target:
        target, anchor = target.split("#", 1)
        anchor = "#" + anchor
    is_dir = target == "" or target.endswith("/")
    t = target.strip("/") or "."
    r = posixpath.relpath(t, base)
    if is_dir:
        r = "./" if r == "." else r + "/"
    return r + anchor


def a(target, text, cls=None, extra=""):
    c = f' class="{cls}"' if cls else ""
    href = rel(target)
    ext = ' rel="noopener" target="_blank"' if target.startswith("http") else ""
    return f'<a href="{href}"{c}{ext}{extra}>{text}</a>'


# Trennstellen für lange Wörter in Überschriften (CoCo 19.12.2026), nur Deutsch
_TRENNEN = {
    "Nahrungsmittelunverträglichkeiten": "Nahrungs&shy;mittel&shy;unverträglich&shy;keiten",
    "Unverträglichkeiten": "Unverträglich&shy;keiten",
    "Ganzkörperhyperthermie": "Ganzkörper&shy;hyperthermie",
    "Gutscheinbedingungen": "Gutschein&shy;bedingungen",
    "Entzündungsbotenstoffe": "Entzündungs&shy;botenstoffe",
    "Belastungsscreening": "Belastungs&shy;screening",
    "Dunkelfeldmikroskopie": "Dunkelfeld&shy;mikroskopie",
    "Berufshaftpflichtversicherung": "Berufshaftpflicht&shy;versicherung",
    "Verbraucherstreitbeilegung": "Verbraucher&shy;streit&shy;beilegung",
    "Datenschutzerklärung": "Datenschutz&shy;erklärung",
    "Widerrufsformular": "Widerrufs&shy;formular",
}


def _trennen(html):
    """Setzt weiche Trennstriche in langen Wörtern innerhalb von h1–h4."""
    def h(m):
        inner = m.group(2)
        for w, t in _TRENNEN.items():
            inner = re.sub(r"(?<![A-Za-zÄÖÜäöüß&;])" + w, t, inner)
        return m.group(1) + inner + m.group(3)
    return re.sub(r"(<h[1-4][^>]*>)(.*?)(</h[1-4]>)", h, html, flags=re.S)


def _geschuetzte_leerzeichen(html):
    """Betrag und Euro bzw. "ca."/"ab"/"bis" und Zahl nie trennen (CoCo 09.12.2026). Nur im Text, nicht in Tags, Skripten oder Styles."""
    teile = re.split(r'(<script.*?</script>|<style.*?</style>|<[^>]+>)', html, flags=re.S)
    for i in range(0, len(teile), 2):
        t = teile[i]
        t = re.sub(r'(\d) (€|Euro\b)', r'\1&nbsp;\2', t)
        t = re.sub(r'\b(ca\.|ab|bis|je) (\d)', r'\1&nbsp;\2', t)
        teile[i] = t
    return "".join(teile)


def price(key, prefix="ca."):
    """Preis aus config.PREISE. Fehlt er, erscheint ein gut sichtbarer Platzhalter."""
    v = C.PREISE.get(key)
    if v is None:
        return (f'<span class="preis-offen" title="Preis folgt nach Freigabe">'
                f'{prefix + " " if prefix else ""}… €</span>')
    return f"{prefix + '&nbsp;' if prefix else ''}{v.replace(' €', '&nbsp;€')}"


def price_labor(key, inline=False):
    """Paketpreis "ca. X €" plus darunter "(darin enthalten Labor … ca. Y €)" (CoCo 07./09.12.2026).
    Fuer Pakete mit Laboranteil laut config.PAKET_PREISE_NEU; sonst wie price()."""
    import seiten_pakete as SP
    v = C.PREISE.get(key)
    name = next((n for n, (g, l) in C.PAKET_PREISE_NEU.items() if l and g == v), None)
    if not name:
        return price(key)
    if not inline:
        return SP.preis_html(name, key)
    lab = C.PAKET_PREISE_NEU[name][1]
    prof = SP.PROFIL.get(name, "").split(" · ")[0].replace(", 2×", " 2×")
    lab = lab if lab.startswith("ab") else "ca. " + lab
    return f"{price(key)} (darin enthalten Labor {prof} {lab})".replace("  ", " ").replace(" €", "&nbsp;€")


def doctolib_termin(key):
    """Doctolib-Direktlink zu einer Terminart aus config.DOCTOLIB_TERMINE."""
    if key == "labor" and getattr(C, "DOCTOLIB_LABOR_LINK", None):
        return C.DOCTOLIB_LABOR_LINK
    if key == "help" and getattr(C, "DOCTOLIB_HELP_LINK", None):
        return C.DOCTOLIB_HELP_LINK
    motiv, kennung = C.DOCTOLIB_TERMINE[key]
    return C.DOCTOLIB_DEEPLINK.format(motiv=motiv, kennung=kennung)


def book(label="Termin buchen", cls="btn", url=None):
    u = url or C.DOCTOLIB
    return f'<a class="{cls}" href="{u}" rel="noopener" target="_blank">{label}</a>'


def shop(label="Jetzt kaufen", cls="btn", wert="150", motiv=""):
    """Kaufen-Button für einen Gutscheinwert. Führt zum Stripe Payment Link; das Motiv geht als client_reference_id mit."""
    url = C.GUTSCHEIN_LINKS.get(wert)
    if url and LIVE and "/test_" in url:
        url = None
    if url:
        ref = f"?client_reference_id={motiv}-{wert}" if motiv else ""
        merk = (f' onclick="try{{localStorage.setItem(\'umi_gutschein\',JSON.stringify({{w:\'{wert}\',m:\'{motiv}\',t:Date.now()}}))}}catch(e){{}}"')
        if wert == "500":
            # Wunschbetrag: erst eigene Seite „Betrag wählen“, von dort zu Stripe
            return f'<a class="{cls}" href="{rel("gutscheine/wunschbetrag/")}?motiv={motiv}">{label}</a>'
        return f'<a class="{cls}" href="{url}{ref}" rel="noopener"{merk}>{label}</a>'
    return (f'<a class="{cls}" href="#online-folgt" data-platzhalter="stripe-{wert}" '
            f'title="Der Online-Kauf wird gerade eingerichtet">{label}</a>')


def shop_aktiv():
    return any(u and not (LIVE and "/test_" in u) for u in C.GUTSCHEIN_LINKS.values())


def tel(cls=None, text=None):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="tel:{C.TEL_LINK}">{text or C.TEL}</a>'


def faq(items, heading="Fragen und Antworten"):
    """items = [(frage, antwort_html)]. Gibt HTML und JSON-LD zurück."""
    html = [f'<section class="faq bg-paper"><div class="wrap narrow"><h2>{heading}</h2>']
    for q, ans in items:
        html.append(f"<details><summary>{q}</summary><div>{ans}</div></details>")
    html.append("</div></section>")
    import re
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", ans).replace("&nbsp;", " ")}}
        for q, ans in items]}
    return "".join(html), ld


def mark(variant="dach", size=None):
    """UMI-Bildmarke (nachgezeichnet aus dem Linien-Design)."""
    cols = {
        "dach": ("#A8B5A5", "#F6A15A", "#5F6770"),
        "med": ("#BCC8CF", "#5F6770", "#6F8796"),
        "lon": ("#6F806E", "#F7F3ED", "#3E454D"),
        "light": ("#F7F3ED", "#F7F3ED", "#F7F3ED"),
    }[variant]
    s = f' width="{size}" height="{size}"' if size else ""
    return (f'<svg viewBox="0 0 100 100"{s} aria-hidden="true" focusable="false">'
            f'<path d="M38 13 A39 39 0 0 0 44 89" fill="none" stroke="{cols[0]}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M63 15 A39 39 0 0 1 72 82" fill="none" stroke="{cols[1]}" stroke-width="4" stroke-linecap="round"/>'
            f'<circle cx="52" cy="27" r="10" fill="{cols[2]}"/>'
            f'<path d="M12 33 C30 38 44 44 52 46 C62 42 78 32 94 22 C76 40 60 60 54 97 C46 66 30 46 12 33 Z" fill="{cols[2]}"/></svg>')


# ---------------------------------------------------------------- Einwilligung (Cookie-Banner)
# Alles hier greift nur, wenn GTM_ID gesetzt ist. Ohne ID liefern die Funktionen leere Texte,
# die Seiten bleiben byte-gleich.

# Kopf-Skript: steht als erstes Skript im <head>. Legt dataLayer und gtag an, setzt den Consent-Default
# (alles verweigert), wendet eine gespeicherte, gültige Wahl sofort an und lädt den Tag Manager
# (Modus "basic" nur nach Zustimmung, "advanced" sofort). window.umiConsent ist die Schnittstelle
# für assets/js/einwilligung.js, damit Gültigkeit und Speichern nur hier geregelt sind.
_KOPF_JS = r"""<script>
(function (w, d) {
  var K = __K__;
  var SCHLUESSEL = 'umi_consent', JAHR = 365 * 864e5, geladen = false, aktuell = null;
  w.dataLayer = w.dataLayer || [];
  function gtag() { w.dataLayer.push(arguments); }
  w.gtag = gtag;
  gtag('consent', 'default', {ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied', wait_for_update: 500});
  function lesen() {
    try {
      var s = JSON.parse(w.localStorage.getItem(SCHLUESSEL)), jetzt = new Date().getTime();
      if (s && s.v === K.v && typeof s.t === 'number' && s.t > jetzt - JAHR && s.t < jetzt + 864e5 &&
          typeof s.statistik === 'boolean' && typeof s.marketing === 'boolean') {
        return {statistik: s.statistik, marketing: s.marketing};
      }
    } catch (e) {}
    return null;
  }
  function laden() {
    if (geladen) return;
    geladen = true;
    w.dataLayer.push({'gtm.start': new Date().getTime(), event: 'gtm.js'});
    var s = d.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtm.js?id=' + encodeURIComponent(K.id);
    (d.head || d.documentElement).appendChild(s);
  }
  function anwenden(wahl) {
    aktuell = {statistik: !!wahl.statistik, marketing: !!wahl.marketing};
    gtag('consent', 'update', {
      analytics_storage: aktuell.statistik ? 'granted' : 'denied',
      ad_storage: aktuell.marketing ? 'granted' : 'denied',
      ad_user_data: aktuell.marketing ? 'granted' : 'denied',
      ad_personalization: 'denied'
    });
    if (K.modus === 'advanced' || aktuell.statistik || aktuell.marketing) laden();
    return aktuell;
  }
  function speichern(wahl) {
    var neu = anwenden(wahl);
    try {
      w.localStorage.setItem(SCHLUESSEL, JSON.stringify({v: K.v, t: new Date().getTime(), statistik: neu.statistik, marketing: neu.marketing}));
    } catch (e) {
      try { w.localStorage.removeItem(SCHLUESSEL); } catch (x) {}
    }
    return neu;
  }
  w.umiConsent = {
    lesen: lesen, anwenden: anwenden, speichern: speichern, werte: K.werte,
    aktuell: function () { return aktuell; },
    erlaubt: function () { return !!(aktuell && (aktuell.statistik || aktuell.marketing)); }
  };
  var gespeichert = lesen();
  if (gespeichert) anwenden(gespeichert);
  else if (K.modus === 'advanced') laden();
})(window, document);
</script>
"""


def einwilligung_kopf():
    """Inline-Skript für den <head> (Consent-Default, gespeicherte Wahl, Tag Manager)."""
    if not GTM_ID:
        return ""
    # Gutscheinwerte der festen Stripe-Links (Pfad -> Wert) für das Ereignis gutschein_kauf_start.
    # "500" ist der Wunschbetrag: dessen Wert kommt von der Seite „Wunschbetrag“, nicht vom Link.
    werte = {}
    for wert, url in C.GUTSCHEIN_LINKS.items():
        if url and wert != "500" and url.startswith("https://buy.stripe.com/"):
            werte[url[len("https://buy.stripe.com"):]] = int(wert)
    k = json.dumps({"id": GTM_ID, "v": C.CONSENT_VERSION, "modus": C.CONSENT_MODUS, "werte": werte})
    return _KOPF_JS.replace("__K__", k.replace("</", "<\\/"))


def einwilligung_banner():
    """Banner (versteckt; assets/js/einwilligung.js zeigt ihn). Ohne JavaScript bleibt er unsichtbar."""
    if not GTM_ID:
        return ""
    return f"""<div class="einw" id="einwilligung" role="dialog" aria-labelledby="einw-titel" aria-describedby="einw-text" tabindex="-1" hidden>
<h2 class="einw-titel" id="einw-titel">Cookies und Statistik</h2>
<p class="einw-text" id="einw-text">Wir möchten verstehen, wie unsere Seite genutzt wird und welche Anzeigen Patientinnen und Patienten zu uns führen. Dafür nutzen wir mit Ihrer Einwilligung Google Analytics und Google Ads. Ihre Wahl können Sie jederzeit im Seitenfuß unter „Cookie-Einstellungen“ ändern. Mehr in der <a href="{rel('datenschutzerklaerung-umi-stuttgart-gmbh/')}#cookies">Datenschutzerklärung</a>.</p>
<div class="einw-knoepfe">
<button type="button" class="btn small" data-einw="alle">Alle akzeptieren</button>
<button type="button" class="btn small" data-einw="notwendig">Nur notwendige</button>
<button type="button" class="btn ghost small einw-mehr" data-einw="einstellungen" aria-expanded="false" aria-controls="einw-wahl">Einstellungen</button>
</div>
<div class="einw-wahl" id="einw-wahl" hidden>
<p class="einw-zeile"><b>Notwendig:</b> speichert nur Ihre Auswahl auf diesem Gerät. Immer aktiv.</p>
<label class="einw-opt"><input type="checkbox" id="einw-statistik"><span><b>Statistik</b> (Google Analytics)<small>Zeigt uns, welche Seiten besucht werden und wo man sich schwer zurechtfindet.</small></span></label>
<label class="einw-opt"><input type="checkbox" id="einw-marketing"><span><b>Marketing</b> (Google Ads, Messung von Anzeigen, ohne personalisierte Werbung)<small>Zeigt uns, ob Besuche über unsere Google-Anzeigen zu Anrufen, Terminbuchungen oder Gutscheinkäufen führen.</small></span></label>
<button type="button" class="btn ghost small" data-einw="auswahl">Auswahl speichern</button>
</div>
</div>
"""


def einwilligung_fusslink():
    """„Cookie-Einstellungen“ im Seitenfuß direkt hinter „Datenschutz“; versteckt, bis JavaScript ihn zeigt."""
    if not GTM_ID:
        return ""
    return ('<span class="einw-fuss" id="einw-fuss" hidden> · '
            '<button type="button" class="einw-fusslink" id="einw-fusslink">Cookie-Einstellungen</button></span>')


# ---------------------------------------------------------------- Rahmen

NAV = [
    ("medizin/", "UMI Medizin", "med"),
    ("longevity/", "UMI Longevity", "lon"),
    ("diagnostik", "Diagnostik", "dia"),
    ("therapien", "Therapien", "ther"),
    ("pakete", "Behandlungspakete", "pak"),
    ("gutscheine/", "Gutscheine", "gut"),
]
# ENTWURF 20.12.2026, NUR VORSCHAU: Menüpunkt „Wissen“ vor „Gutscheine“ (nur deutsche Seiten, siehe NUR_DE)
# CoCo 29.12.2026: Menüpunkt jetzt auch live, dort nur mit freigegebenen Seiten (config.WISSEN_LIVE)
NAV.insert(5, ("wissen", "Wissen", "wis"))


def wissen_ok(ziel):
    """Darf ein Link in den Wissensbereich im aktuellen Bau erscheinen? Vorschau: immer. Live: nur freigegebene
    Seiten aus config.WISSEN_LIVE und schon länger live stehende Seiten (Studien, Newsletter)."""
    if PREVIEW:
        return True
    pfad = ziel.partition("#")[0].strip("/")
    return pfad in C.WISSEN_LIVE or pfad in ("studien", "newsletter")
# Teile von Kopf/Fuß/Seiten, die nur in der deutschen Vorschau stehen; Sprachfassungen schneiden sie heraus
NUR_DE = ("<!--nur-de-->", "<!--/nur-de-->")


def nur_de(html):
    return NUR_DE[0] + html + NUR_DE[1]

# ENTWURF 20.12.2026, NUR VORSCHAU: Gegenstück zu NUR_DE. Inhalt nur in den Fremdsprachen (alte Fassung einer Seite,
# solange der deutsche Entwurf noch nicht übersetzt ist). Die deutsche Seite entfernt diese Teile in render().
NUR_FREMD = ("<!--nur-fremd-->", "<!--/nur-fremd-->")


def nur_fremd(html):
    return NUR_FREMD[0] + html + NUR_FREMD[1]


def ausland_neu():
    """Neue Texte für Patienten aus dem Ausland (config.AUSLAND, Entwurf 01.01.2027): Vorschau immer, live erst nach Freigabe."""
    return not LIVE or C.AUSLAND.get("live", False)


def einfach():
    """Vereinfachte Seiten für die Personas (config.VEREINFACHUNG, Entwurf 02.01.2027): Vorschau immer, live erst nach Freigabe."""
    return not LIVE or C.VEREINFACHUNG.get("live", False)


# Teil, der nur in Sprachen erscheint, die die genannte Seite haben (z. B. Link auf die nur englische Auslandsseite).
# sprachen.uebersetze schneidet ihn in allen anderen Sprachen heraus; deutsch bleibt er stehen.
def mit_seite(pfad, html):
    return f"<!--mit-seite:{pfad}-->{html}<!--/mit-seite-->"


def nur_de_fassung(html):
    """Deutsche Fassung eines Blocks ohne Marker (für Einfügen in einen nur-de-Bereich, keine Verschachtelung)."""
    html = re.sub(r'<!--nur-fremd-->.*?<!--/nur-fremd-->', '', html, flags=re.S)
    return html.replace(NUR_DE[0], "").replace(NUR_DE[1], "")


def nur_fremd_fassung(html):
    """Fremdsprachige Fassung eines Blocks ohne Marker (für Einfügen in einen nur-fremd-Bereich)."""
    html = re.sub(r'<!--nur-de-->.*?<!--/nur-de-->', '', html, flags=re.S)
    return html.replace(NUR_FREMD[0], "").replace(NUR_FREMD[1], "")

# Ausklappmenüs: (Gruppe oder None, [(Ziel, Text)])
DROPDOWNS = {
    "therapien": [
        ("Apherese", [("inuspherese-zentrum-stuttgart/", "INUSpherese®"), ("medizin/help-apherese/", "H.E.L.P.-Apherese")]),
        ("Wärme, Sauerstoff, Licht", [("ganzkoerperhyperthermie/", "Ganzkörperhyperthermie"),
                                      ("medizin/regenerationskuren/#oxyvenierung", "Oxyvenierung"),
                                      ("medizin/regenerationskuren/#farblaser", "Farblaser")]),
        ("Infusionen", [("longevity/infusionen/", "Infusionsmenü"), ("longevity/nad-infusion/", "NAD+-Infusion")]),
        ("Naturheilkunde", [("medizin/#therapien", "Akupunktur und Neuraltherapie")]),
        ("+Beratung", [("longevity/pflanzenwissen/", "Pflanzenwissen")]),
    ],
    "pakete": [
        ("", [("darmgesundheit/#pakete", "Darm-Balance"), ("sub-health-syndrom/#pakete", "Stress-Neustart"),
                               ("medizin/regenerationskuren/#pakete", "UMI Neustart"), ("longevity/#pakete", "Longevity")]),
    ],
    "diagnostik": [
        ("Check-ups", [("internistische-sprechstunde/#pakete", "UMI Kompass"), ("energie-check/", "Energie-Kompass"),
                       ("longevity/check/", "Longevity Kompass"), ("longevity/supplement-analyse/", "Nährstoff-Kompass")]),
        ("Labor", [("labordiagnostik/", "Alle Laboruntersuchungen"), ("labordiagnostik/#laborprofile", "UMI Laborprofile"), ("labordiagnostik/#basisdiagnostik", "Basisdiagnostik"),
                   ("labordiagnostik/#erweitertediagnostik", "Erweiterte Diagnostik"), ("labordiagnostik/#umwelt", "Umweltdiagnostik")]),
    ],
}


# Menü „Wissen“ (Entwurf 20.12.2026; live seit CoCo 29.12.2026 nur mit freigegebenen Seiten, siehe wissen_ok)
_WISSEN_DD = [
    ("Ratgeber", [("wissen/long-covid-me-cfs/", "Long COVID und ME/CFS"), ("umweltmedizin/pfas-im-blut/", "PFAS im Blut"),
                  ("brain-fog-erschoepfung/", "Brain Fog und Erschöpfung"), ("apherese-weltweit/", "Apherese weltweit")]),
    ("Praxis", [("aktuelles/", "Aktuelles"), ("aktuelles/#newsletter" if PREVIEW else "newsletter/", "Newsletter"), ("studien/", "Studien"), ("wissen/", "Alle Themen")]),
]
DROPDOWNS["wissen"] = [(g, [(t, x) for t, x in links if wissen_ok(t)]) for g, links in _WISSEN_DD]
DROPDOWNS["wissen"] = [(g, l) for g, l in DROPDOWNS["wissen"] if l]


def _dd_aktiv(path):
    """Welches Ausklappmenü die Seite enthält (CoCo 19.12.2026: Hervorhebung im Kopf).
    Links ohne Anker zählen überall, Anker-Links nur im Menü Diagnostik (z. B. UMI Kompass)."""
    p = path.strip("/")
    for ziel, gruppen in DROPDOWNS.items():
        for _, links in gruppen:
            for t, _x in links:
                pfad, _, anker = t.partition("#")
                if pfad.strip("/") == p and (not anker or ziel == "diagnostik"):
                    return ziel
    return None


def header(page):
    items = []
    dd_aktiv = _dd_aktiv(page.path)
    for target, label, key in NAV:
        cur = ' aria-current="page"' if (target == dd_aktiv or (page.nav == key and not dd_aktiv)) else ""
        if target in DROPDOWNS:
            # Gruppen mit "+" am Namensanfang stehen in derselben Spalte wie die vorige Gruppe
            cols = []
            for g, links in DROPDOWNS[target]:
                part = ((f'<span class="dd-h">{g.lstrip("+")}</span>' if g else '') + "".join(f'<a href="{rel(t)}">{x}</a>' for t, x in links))
                if g.startswith("+") and cols:
                    cols[-1] += '<span class="dd-gap"></span>' + part
                else:
                    cols.append(part)
            groups = "".join(f'<div class="dd-group">{c}</div>' for c in cols)
            dd = (f'<div class="dd"><button class="dd-btn"{cur} aria-expanded="false" aria-controls="dd-{target}">{label}</button>'
                  f'<div class="dd-menu" id="dd-{target}">{groups}</div></div>')
            items.append(nur_de(dd) if key == "wis" else dd)
            continue
        cls = ' class="hl"' if key == "gut" else ""
        items.append(f'<a href="{rel(target)}"{cur}{cls}>{label}</a>')
    preview = ('<div class="preview-bar">Vorschau der neuen Website · nicht öffentlich · '
               'einzelne Preise folgen</div>') if PREVIEW else ""
    return f"""{preview}<header class="site-header"><div class="wrap">
<a class="brand" href="{rel('')}" aria-label="UMI Stuttgart, zur Startseite">{mark('dach')}<div><b>UMI</b><span>Stuttgart</span><span class="brand-sub"><em class="m">Medizin</em><i></i><em class="l">Longevity</em></span></div></a>
<button class="menu-toggle" aria-expanded="false" aria-controls="hauptmenue">Menü</button>
<nav class="nav" id="hauptmenue" aria-label="Hauptmenü">{''.join(items)}<a href="{rel('ueber-uns/')}" class="mob-only">Über uns</a><a href="{rel('terminvereinbarung/')}" class="mob-only">Termin und Kontakt</a></nav>
<div class="head-actions">{tel('tel')}{book('Termin buchen', 'btn small')}</div>
</div></header>"""


def _fuss_entwurf_med():
    # ENTWURF 20.12.2026, NUR VORSCHAU
    # Long-COVID- und ME/CFS-Sprechstunde live (CoCo 29.12.2026), nur in der deutschen Fußzeile
    return nur_de(f"<li>{a('long-covid-sprechstunde/', 'Long-COVID-Sprechstunde')}</li><li>{a('me-cfs-sprechstunde/', 'ME/CFS-Sprechstunde')}</li>")


def _fuss_entwurf_praxis():
    # ENTWURF 20.12.2026, NUR VORSCHAU
    return nur_de(f"<li>{a('aktuelles/', 'Aktuelles')}</li><li>{a('wissen/', 'Wissen')}</li>")  # live seit CoCo 29.12.2026


def _fuss_nl():
    import formulare  # Newsletter-Zeile im Fußbereich (CoCo 27.12.2026), nur deutsche Seiten
    return formulare.fuss_newsletter()


def _ia_hinweis(page, lang):
    import formulare  # Info-Abend-Popup auf der Startseite (CoCo 27.12.2026)
    return formulare.infoabend_hinweis(page, lang)


def footer():
    y = C.JAHR
    return f"""<footer class="site-footer"><div class="wrap">
<div class="cols">
<div><a class="brand" href="{rel('')}" style="color:var(--shell)">{mark('light')}<div><b>UMI</b><span style="color:var(--mist)">Stuttgart</span><span class="brand-sub dunkel"><em class="m">Medizin</em><i></i><em class="l">Longevity</em></span></div></a>
<p class="small" style="margin-top:16px">{C.NAME_LANG}<br>{C.STRASSE}<br>{C.PLZ} {C.ORT_LANG}</p>
<p class="small">Telefon {tel()}<br>E-Mail <a href="mailto:{C.MAIL}">{C.MAIL}</a></p></div>
<div><h4>UMI Medizin</h4><ul>
<li>{a('medizin/', 'Übersicht')}</li><li>{a('medizin/#schwerpunkte', 'Schwerpunkte')}</li>
<li>{a('inuspherese-zentrum-stuttgart/', 'INUSpherese®')}</li><li>{a('medizin/help-apherese/', 'H.E.L.P.-Apherese')}</li><li>{a('umweltmedizin/', 'Umweltmedizin')}</li><li>{a('darmgesundheit/', 'Darm und Verdauung')}</li><li>{a('energie-check/', 'Energie-Kompass')}</li>
<li>{a('ganzkoerperhyperthermie/', 'Ganzkörperhyperthermie')}</li><li>{a('labordiagnostik/', 'Diagnostik')}</li>{_fuss_entwurf_med()}</ul></div>
<div><h4>UMI Longevity</h4><ul>
<li>{a('longevity/', 'Übersicht')}</li><li>{a('longevity/check/', 'Longevity Kompass')}</li>
<li>{a('longevity/nad-infusion/', 'NAD+')}</li><li>{a('longevity/infusionen/', 'Infusionsmenü')}</li>
{("<li>" + a('longevity/apherese-reset/', 'Apherese Reset') + "</li>") if C.APHERESE_RESET_AKTIV else ''}<li>{a('longevity/preise/', 'Preise')}</li></ul></div>
<div><h4>Praxis</h4><ul>
<li>{a('terminvereinbarung/', 'Termin und Kontakt')}</li><li>{a('ihr-besuch/', 'Ihr Besuch bei uns')}</li>
<li>{a('kosten/', 'Kosten und Erstattung')}</li><li>{a('gutscheine/', 'Gutscheine')}</li>
<li><a href="{C.GOOGLE_BEWERTUNGEN.replace('&', '&amp;')}" rel="noopener" target="_blank">Bewertungen auf Google</a></li>{_fuss_entwurf_praxis()}</ul>
<h4 style="margin-top:22px">Über uns</h4><ul>
<li>{a('ueber-uns/', 'Über UMI Stuttgart')}</li><li>{a('ueber-uns/#team', 'Team')}</li><li>{a('praxis/', 'Unsere Räume')}</li>
<li>{a('karriere-stellenangebote-jobs/', 'Karriere')}</li></ul></div>
</div>
{_fuss_nl()}<p class="small" style="margin-top:28px">Öffnungszeiten: {C.OEFFNUNGSZEITEN}</p>
<div class="legal"><span>© {y} UMI Stuttgart GmbH</span>
<span>{a('impressum/', 'Impressum')} · {a('datenschutzerklaerung-umi-stuttgart-gmbh/', 'Datenschutz')}{einwilligung_fusslink()} · {a('gutscheinbedingungen/', 'Gutscheinbedingungen')} · {a('widerruf/', 'Vertrag widerrufen', 'widerruf-link')} · <a href="{C.INSTAGRAM}" rel="noopener" target="_blank">Instagram</a> · <a href="{C.FACEBOOK}" rel="noopener" target="_blank">Facebook</a></span></div>
</div></footer>
<div class="mobile-bar">{tel('btn ghost', 'Anrufen')}{book('Termin buchen')}</div>"""


def clinic_ld(angebote=True):
    """Praxisdaten (schema.org) auf jeder Seite (CoCo 27.12.2026). Nur Angaben, die auch sichtbar auf der Website stehen:
    Adresse, Zeiten, Kontakt, Google-Profil, Ärztin, Leistungen mit Circa-Preisen (aus derselben Quelle wie die
    Preisübersicht). Keine Krankheiten, keine Wirkversprechen, keine eigenen Bewertungen."""
    tage, von, bis = C.OEFFNUNGSZEITEN_SPEZ
    ld = {
        "@context": "https://schema.org", "@type": "MedicalClinic", "@id": C.DOMAIN + "/#praxis",
        "name": "UMI Stuttgart", "alternateName": [C.NAME_LANG, "Umweltmedizinisches Institut Stuttgart", "UMI Stuttgart GmbH"],
        "url": C.DOMAIN + "/", "telephone": C.TEL_INTL, "email": C.MAIL,
        "logo": C.DOMAIN + "/assets/img/apple-touch-icon.png",
        "image": C.DOMAIN + "/assets/img/fotos/praxis-empfang-schild-gross.jpg",
        "address": {"@type": "PostalAddress", "streetAddress": C.STRASSE,
                    "postalCode": C.PLZ, "addressLocality": "Stuttgart",
                    "addressRegion": "Baden-Württemberg", "addressCountry": "DE"},
        "geo": {"@type": "GeoCoordinates", "latitude": C.GEO[0], "longitude": C.GEO[1]},
        "hasMap": C.GOOGLE_PROFIL,
        "openingHours": C.OEFFNUNGSZEITEN_LD,
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": tage, "opens": von, "closes": bis}],
        "currenciesAccepted": "EUR",
        "medicalSpecialty": ["Umweltmedizin", "Innere Medizin"],
        "employee": [{"@type": "Person", "name": "Namrata Kafle", "jobTitle": "Ärztin, Innere Medizin",
                      "url": C.DOMAIN + "/ueber-uns/namrata-kafle/"}],
        "availableService": [
            {"@type": "MedicalTherapy", "name": "INUSpherese", "alternateName": "Blutwäsche",
             "url": C.DOMAIN + "/inuspherese-zentrum-stuttgart/"},
            {"@type": "MedicalTherapy", "name": "H.E.L.P.-Apherese", "alternateName": "HELP-Apherese",
             "url": C.DOMAIN + "/medizin/help-apherese/"},
            {"@type": "MedicalTherapy", "name": "Ganzkörperhyperthermie",
             "alternateName": ["Fieberbett", "Fiebertherapie"], "url": C.DOMAIN + "/ganzkoerperhyperthermie/"}],
        "potentialAction": {"@type": "ReserveAction", "target": C.DOCTOLIB, "name": "Termin online buchen (Doctolib)"},
        "sameAs": [C.GOOGLE_PROFIL, C.INSTAGRAM, C.FACEBOOK, C.DOCTOLIB],
    }
    if angebote:
        import seiten_pakete
        ld["hasOfferCatalog"] = seiten_pakete.angebote_ld()
    return ld


def crumbs_html(page):
    if not page.crumbs:
        return ""
    parts = [a("", "Start")]
    for target, label in page.crumbs:
        parts.append(a(target, label) if target is not None else label)
    return '<nav class="crumbs" aria-label="Brotkrumen">' + " › ".join(parts) + "</nav>"


def crumbs_ld(page):
    if not page.crumbs:
        return None
    items = [{"@type": "ListItem", "position": 1, "name": "Start", "item": C.DOMAIN + "/"}]
    for i, (target, label) in enumerate(page.crumbs, start=2):
        it = {"@type": "ListItem", "position": i, "name": label}
        t = target if target is not None else page.path + "/"
        it["item"] = C.DOMAIN + "/" + t
        items.append(it)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def render(page):
    _current["path"] = "" if page.path == "404" else page.path
    body = page.body() if callable(page.body) else page.body
    extra_ld = []
    if isinstance(body, tuple):
        body, extra_ld = body
    lds = [clinic_ld()] + page.jsonld + extra_ld
    cl = crumbs_ld(page)
    if cl:
        lds.append(cl)
    title = page.title
    body = body.replace("{{CRUMBS}}", crumbs_html(page))
    if page.path in getattr(C, "FOTOS", {}):
        f, alt = C.FOTOS[page.path]
        img = f'<div class="hero-img"><img src="{rel("assets/img/fotos/" + f)}" alt="{alt}" width="1200" height="800" fetchpriority="high"></div>'
        body = re.sub(r'<div class="hero-mark">.*?</div>', lambda m: img, body, count=0 if NUR_FREMD[0] in body else 1, flags=re.S)
    if page.path in getattr(C, "BILDBAND", {}):
        f, alt = C.BILDBAND[page.path]
        band = f'<section class="bildband"><img src="{rel("assets/img/fotos/" + f)}" alt="{alt}" width="2000" height="800" loading="lazy"></section>'
        if '<!--BILDBAND-->' in body:  # Vorschau-Entwürfe mit deutscher und fremdsprachiger Fassung (20.12.2026)
            body = body.replace('<!--BILDBAND-->', band)
        else:
            k1 = body.find('</section>')
            k2 = body.find('</section>', k1 + 10) if k1 >= 0 else -1
            if k2 >= 0:
                body = body[:k2 + 10] + band + body[k2 + 10:]
    import seiten_pakete
    if page.path in seiten_pakete.AUF_SEITEN:
        namen, titel = seiten_pakete.AUF_SEITEN[page.path]
        blk = seiten_pakete.abschnitt(namen, titel, hier=page.path)
        if page.path.startswith("longevity"):  # Longevity-Ast duzt (CoCo 09.12.2026)
            for a_, b_ in [("oder Sie es wünschen. Den Umfang besprechen wir mit Ihnen vorab.", "oder du es wünschst. Den Umfang besprechen wir vorab mit dir."),
                           ("Auf Wunsch erhalten Sie vorab einen Kostenvoranschlag.", "Auf Wunsch bekommst du vorab einen Kostenvoranschlag.")]:
                blk = blk.replace(a_, b_)
        k = body.find('<!--PAKETE-->')
        if body.count('<!--PAKETE-->') > 1:  # Vorschau-Entwurf: Pakete in deutscher und fremdsprachiger Fassung
            teile = body.split('<!--PAKETE-->')
            body = teile[0]
            for t in teile[1:]:
                im_de = body.count(NUR_DE[0]) > body.count(NUR_DE[1])
                body += (nur_de_fassung(blk) if im_de else nur_fremd_fassung(blk)) + '<!--PAKETE-->' + t
            k = -2
        elif k < 0:
            k = body.find('<section class="faq')
        if k == -1:
            k = body.rfind('<section')
        if k != -2:
            body = body[:k] + blk + body[k:]
    if page.path in _ALT:  # Sprachfassungen dieser Seite (sprachen.py)
        import sprachen
        for lang, ziel in _ALT[page.path].items():
            _current["path"] = ziel
            b = sprachen.uebersetze(body, lang, page.path, ziel, rel)
            ld = [clinic_ld(angebote=False)]  # Preise mit deutschen Namen nur auf den deutschen Seiten
            f = sprachen.faq_ld(b)
            if f:
                ld.append(f)
            _dokument(page, b, ld, lang, ziel)
        _current["path"] = "" if page.path == "404" else page.path
    if NUR_FREMD[0] in body:
        body = re.sub(r'<!--nur-fremd-->.*?<!--/nur-fremd-->', '', body, flags=re.S)
    return _dokument(page, body, lds, "de", page.path)


def _alternativen(de_pfad):
    """hreflang-Links: deutsche Seite und alle Sprachfassungen (x-default = Deutsch)."""
    if de_pfad not in _ALT:
        return ""
    def url(p):
        return C.DOMAIN + "/" + (p + "/" if p else "")
    zeilen = [f'<link rel="alternate" hreflang="de" href="{url(de_pfad)}">']
    zeilen += [f'<link rel="alternate" hreflang="{l}" href="{url(z)}">' for l, z in _ALT[de_pfad].items()]
    zeilen.append(f'<link rel="alternate" hreflang="x-default" href="{url(de_pfad)}">')
    return "\n".join(zeilen) + "\n"


def gutschein_hinweis(page):
    """Kleiner Gutschein-Hinweis (versteckt; umi.js blendet ihn ein). Nur deutsche Seiten."""
    g = getattr(C, "GUTSCHEIN_HINWEIS", None)
    if not g or page.path in g["ohne"] or (LIVE and not g.get("live")):
        return ""
    import datetime
    if datetime.date.today().isoformat() >= g["bis"]:
        return ""
    return (f'<aside class="gs-hinweis" id="gs-hinweis" data-bis="{g["bis"]}" aria-label="{g["titel"]}" hidden>'
            f'<button type="button" class="gs-zu" aria-label="Hinweis schließen">&times;</button>'
            f'<p class="gs-titel">{g["titel"]}</p><p class="gs-text">{g["text"]}</p>'
            f'<a class="btn small" href="{rel("gutscheine/")}">{g["knopf"]}</a></aside>\n')


def schliesszeit_hinweis(lang, page=""):
    """Schmale Leiste ganz oben: Praxis geschlossen (CoCo 19.12.2026). umi.js entfernt sie am "bis"-Tag."""
    g = getattr(C, "SCHLIESSZEIT_HINWEIS", None)
    if not g or (LIVE and not g.get("live")):
        return ""
    import datetime
    if datetime.date.today().isoformat() >= g["bis"]:
        return ""
    if page.strip("/") in ("gutscheine", "gutscheine/wunschbetrag", "gutscheine/danke"):  # CoCo 21.12.2026 freigegeben
        return ""  # Vorschlag 20.12.2026: Gutscheinseiten ohne „geschlossen“-Leiste
    tel = '<a href="tel:116117" dir="ltr">116&nbsp;117</a>'
    text = g["text"].get(lang, g["text"]["de"]).replace("{tel}", tel)
    return f'<div class="schliesszeit" id="schliesszeit" data-bis="{g["bis"]}" role="note"><div class="wrap">{text}</div></div>\n'


def sprachleiste(page, lang):
    """Schmale Leiste ganz oben auf jeder Seite (CoCo 12.12.2026): Deutsch | English | … Läuft beim Scrollen mit weg.
    Auf schmalen Bildschirmen nur die Kürzel (DE EN FR …)."""
    import sprachen
    aktiv = sprachen.aktiv()
    if not aktiv:
        return ""
    eintraege = [("de", "Deutsch", "DE", page.path if lang != "de" else None)]
    for l in aktiv:
        m = sprachen.modul(l)
        ziel = _ALT.get(page.path, {}).get(l, m.START)
        eintraege.append((l, m.NAME, m.KURZ, ziel if l != lang else None))
    teile = []
    for l, name, kurz, ziel in eintraege:
        innen = f'<span class="sl-lang">{name}</span><span class="sl-kurz" aria-hidden="true">{kurz}</span>'
        if ziel is None:
            teile.append(f'<b aria-current="true" lang="{l}">{innen}</b>')
        else:
            teile.append(f'<a href="{rel(ziel + "/" if ziel else "")}" hreflang="{l}" lang="{l}" title="{name}">{innen}</a>')
    label = "Sprache" if lang == "de" else sprachen.modul(lang).SPRACHE
    return f'<nav class="sprachleiste" aria-label="{label}"><div class="wrap">{"".join(teile)}</div></nav>\n'


_GS_KAUFEN = {"de": "Gutschein kaufen", "en": "Buy a voucher", "fr": "Acheter un bon", "it": "Acquista un buono",
               "tr": "Hediye çeki satın al", "ru": "Купить сертификат", "ar": "شراء قسيمة", "zh": "购买礼券"}


def _gutschein_leiste(html, ziel, lang):
    """Handy-Leiste unten auf den Gutscheinseiten: „Gutschein kaufen“ statt „Termin buchen“ (CoCo 16.12.2026)."""
    teile = ziel.split("/")
    if lang != "de" and teile and teile[0] == lang:
        teile = teile[1:]
    rest = "/".join(teile)
    if rest in ("gutscheine", "vouchers"):
        ziel_anker = "#werte"
    elif rest in ("gutscheine/wunschbetrag", "vouchers/custom-amount"):
        ziel_anker = "#wb-form"
    else:
        return html
    i = html.find('<div class="mobile-bar">')
    if i < 0:
        return html
    j = html.find("</div>", i)
    k = html.rfind("<a ", i, j)  # zweiter Knopf (Termin buchen) wird ersetzt
    if k < 0:
        return html
    return html[:k] + f'<a class="btn no-arrow" href="{ziel_anker}">{_GS_KAUFEN.get(lang, _GS_KAUFEN["de"])}</a>' + html[j:]


def _dokument(page, body, lds, lang, ziel):
    """Fertiges HTML-Dokument schreiben (lang = "de" oder eine Sprache aus sprachen.py)."""
    import sprachen
    m = sprachen.modul(lang) if lang != "de" else None
    _current["path"] = "" if page.path == "404" else ziel
    if m:
        title, desc = m.SEITEN[page.path][1], m.SEITEN[page.path][2]
        if hasattr(m, "HINWEIS"):  # Hinweis direkt unter dem ersten Abschnitt (Hero)
            k = body.find("</section>")
            k = k + len("</section>") if k >= 0 else 0
            body = body[:k] + m.HINWEIS(rel) + body[k:]
    else:
        title, desc = page.title, page.desc
    robots = '<meta name="robots" content="noindex, nofollow">' if (PREVIEW or page.path in NOINDEX) else '<meta name="robots" content="index, follow">'
    canonical = C.DOMAIN + "/" + (ziel + "/" if ziel else "")
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    base = ""
    if page.path == "404":
        base = f'<base href="{C.BASIS_LIVE if LIVE else C.BASIS_VORSCHAU}">\n'
    einw_css = einw_js = einw_seite = ""
    if GTM_ID:  # nur mit Tag-Manager-ID: Banner-Stile, Banner-Skript, Seitenkennung (für die Danke-Seite)
        einw_css = f'\n<link rel="stylesheet" href="{rel("assets/css/einwilligung.css")}?v={_stand("assets/css/einwilligung.css")}">'
        einw_js = f'\n<script src="{rel("assets/js/einwilligung.js")}?v={_stand("assets/js/einwilligung.js")}" defer></script>'
        einw_seite = f' data-seite="{ziel}"'
    banner = einwilligung_banner()
    if m:
        banner = sprachen.uebersetze(banner, lang, ziel, ziel, rel) if banner else ""
        kopf, fuss = m.kopf(page, rel, PREVIEW, mark, tel, book), m.fuss(rel, mark, tel, book, einwilligung_fusslink, page)
        skip, richtung = m.SKIP, f' dir="{m.RICHTUNG}"' if getattr(m, "RICHTUNG", "ltr") != "ltr" else ""
        locale = m.LOCALE
    else:
        kopf, fuss = header(page), footer()
        skip, richtung, locale = "Zum Inhalt springen", "", "de_DE"
    html = f"""<!DOCTYPE html>
<html lang="{lang}"{richtung}>
<head>
<meta charset="utf-8">
{base}{einwilligung_kopf()}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<link rel="canonical" href="{canonical}">
{_alternativen(page.path)}<meta property="og:type" content="website">
<meta property="og:locale" content="{locale}">
<meta property="og:site_name" content="UMI Stuttgart">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="icon" href="{rel('assets/img/favicon.svg')}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{rel('assets/img/apple-touch-icon.png')}">
<link rel="preload" href="{rel('assets/fonts/noto-sans-vf.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{rel('assets/css/umi.css')}?v={_stand('assets/css/umi.css')}">{einw_css}
<meta name="theme-color" content="#F7F3ED">
{ld_html}
</head>
<body class="{page.line}{' home' if page.path == '' else ''}"{einw_seite}>
<a class="skip" href="#inhalt">{skip}</a>
{banner}{kopf.replace('<header class="site-header">', schliesszeit_hinweis(lang, page.path) + sprachleiste(page, lang) + '<header class="site-header">', 1)}
<main id="inhalt">
{body}
</main>
{fuss}
{"" if m else gutschein_hinweis(page)}{"" if m else _ia_hinweis(page, lang)}<script src="{rel('assets/js/umi.js')}?v={_stand('assets/js/umi.js')}" defer></script>{einw_js}
</body>
</html>
"""
    html = _gutschein_leiste(html, ziel, lang)
    html = _geschuetzte_leerzeichen(html)
    if lang == "de":
        html = _trennen(html)
    if richtung:
        html = sprachen.bidi(html)
    if lang == "tr":
        html = sprachen.marken_lateinisch(html)
    out = os.path.join(ROOT, ziel, "index.html") if page.path != "404" else os.path.join(ROOT, "404.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    return out


def redirect(old, new):
    """Weiterleitung für Server ohne .htaccess (z. B. GitHub Pages)."""
    _current["path"] = old
    target = rel(new)
    html = f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">
<title>Weiterleitung</title><meta name="robots" content="noindex">
<link rel="canonical" href="{C.DOMAIN}/{new}">
<meta http-equiv="refresh" content="0; url={target}"></head>
<body><p>Diese Seite ist umgezogen: <a href="{target}">weiter</a>.</p></body></html>
"""
    out = os.path.join(ROOT, old, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)


def extras(pages):
    # robots.txt
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        if PREVIEW:
            f.write("# Vorschau: nicht indexieren\nUser-agent: *\nDisallow: /\n")
        else:
            f.write(f"User-agent: *\nAllow: /\n\nSitemap: {C.DOMAIN}/sitemap.xml\n")
    # llms.txt für KI-Suchen (CoCo 27.12.2026), Preise aus derselben Quelle wie die Preisübersicht
    import llms
    with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(llms.text())
    # sitemap.xml
    urls = "".join(f"<url><loc>{C.DOMAIN}/{p.path + '/' if p.path else ''}</loc></url>\n"
                   for p in pages if p.path != "404" and p.path not in NOINDEX)
    urls += "".join(f"<url><loc>{C.DOMAIN}/{z}/</loc></url>\n"
                    for p in pages if p.path not in NOINDEX for z in _ALT.get(p.path, {}).values())
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    # .htaccess für Host Europe (Apache)
    # mod_rewrite mit NE, damit Anker (#) nicht kodiert werden; Query (z. B. gclid) bleibt erhalten
    rules = "\n".join(f"RewriteRule ^{o}/?$ https://umi-stuttgart.de/{n} [R=301,L,NE]" for o, n in C.WEITERLEITUNGEN)
    with open(os.path.join(ROOT, ".htaccess"), "w") as f:
        f.write("# UMI Stuttgart – Apache-Einstellungen für Host Europe\n"
                "ErrorDocument 404 /404.html\n\n"
                "RewriteEngine On\n\n"
                "# Dauerhafte Weiterleitungen alter Adressen (u. a. Ziele der Google-Ads-Anzeigen)\n" + rules + "\n\n"
                "# Alte WordPress-Sitemaps (Google kennt sie noch)\n"
                "RewriteRule ^(sitemap_index|wp-sitemap|page-sitemap|post-sitemap)\\.xml$ https://umi-stuttgart.de/sitemap.xml [R=301,L]\n\n"
                "# Alles auf https und ohne www\n"
                "RewriteCond %{HTTPS} off [OR]\n"
                "RewriteCond %{HTTP_HOST} ^www\\. [NC]\n"
                "RewriteRule ^ https://umi-stuttgart.de%{REQUEST_URI} [L,R=301]\n\n"
                + ("# Vorschau: nicht indexieren\nHeader set X-Robots-Tag \"noindex, nofollow\"\n" if PREVIEW else "")
                + "<IfModule mod_expires.c>\nExpiresActive On\n"
                "ExpiresByType text/css \"access plus 1 month\"\n"
                "ExpiresByType application/javascript \"access plus 1 month\"\n"
                "ExpiresByType font/woff2 \"access plus 1 year\"\n"
                "ExpiresByType image/jpeg \"access plus 1 month\"\n"
                "ExpiresByType image/svg+xml \"access plus 1 month\"\n</IfModule>\n")


def main():
    import seiten
    import sprachen
    pages = seiten.PAGES
    _ALT.update(sprachen.zuordnung())
    # Sprachordner, die (noch) nicht live sind, gehören nicht in den Live-Bau (sonst stoppt die
    # noindex-Prüfung in _deploy/deploy.sh); im Vorschau-Bau werden sie neu erzeugt.
    import shutil
    for lang in sprachen.SPRACHEN:
        if lang not in sprachen.aktiv() and os.path.isdir(os.path.join(ROOT, lang)):
            shutil.rmtree(os.path.join(ROOT, lang))
    if LIVE:
        import sprache_basis
        for pfad in getattr(seiten, "NUR_VORSCHAU", []):
            ziele = [pfad]
            # auch Sprachfassungen einer Vorschau-Seite (z. B. en/international-patients/, 01.01.2027)
            if pfad.strip("/") in sprache_basis.PFADE:
                ziele += [sprache_basis.pfad(l, pfad.strip("/")) for l in sprachen.SPRACHEN]
            for z in ziele:
                if z and os.path.isdir(os.path.join(ROOT, z)):
                    shutil.rmtree(os.path.join(ROOT, z))
    for p in pages:
        render(p)
    for o, n in C.WEITERLEITUNGEN:
        redirect(o, n)
    extras(pages)
    with open(os.path.join(ROOT, "assets/img/favicon.svg"), "w") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="22" fill="#F7F3ED"/>'
                '<circle cx="52" cy="27" r="11" fill="#3E454D"/><path d="M12 33 C30 38 44 44 52 46 C62 42 78 32 94 22 C76 40 60 60 54 97 C46 66 30 46 12 33 Z" fill="#3E454D"/></svg>')
    sprachen.bericht()
    print(f"{len(pages)} Seiten erzeugt ({'LIVE' if LIVE else 'Vorschau, noindex'}).")


if False:
    main()
