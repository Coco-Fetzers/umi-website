"""
Gemeinsamer Rahmen für alle Sprachfassungen (ab 12.12.2026).

Jede Sprache (sprache_xx.py) ruft nur einrichten(globals(), ...) mit ihren Texten auf:
Seitentitel, Menü- und Fußzeilen-Beschriftungen, Hinweis oben und Zahlenformat.
Die Inhalte selbst stehen in _quelle/uebersetzung_xx.txt.

Adressen sind in allen Sprachen gleich aufgebaut: /xx/ + Kürzel aus PFADE.
"""
import config as C
import sprachen

# deutsche Seite -> Adresse unterhalb von /xx/
PFADE = {
    "": "",
    "inuspherese-zentrum-stuttgart": "inuspherese",
    "medizin/help-apherese": "help-apheresis",
    "longevity": "longevity",
    "longevity/check": "longevity/check",
    "internistische-sprechstunde": "internal-medicine",
    "gutscheine": "vouchers",
    "terminvereinbarung": "contact",
    "ihr-besuch": "your-visit",
    "impressum": "legal-notice",
    "datenschutzerklaerung-umi-stuttgart-gmbh": "privacy",
    "medizin": "medicine",
    "medizin/regenerationskuren": "medicine/regeneration-programmes",
    "medizin/kinder": "medicine/children",
    "umweltmedizin": "environmental-medicine",
    "labordiagnostik": "laboratory-diagnostics",
    "kosten": "costs",
    "studien": "studies",
    "longevity/preise": "longevity/prices",
    "darmgesundheit": "gut-health",
    "longevity/infusionen": "longevity/infusions",
    "ganzkoerperhyperthermie": "whole-body-hyperthermia",
    "gutscheinbedingungen": "voucher-terms",
    "longevity/pflanzenwissen": "longevity/herbal-medicine",
    "longevity/nad-infusion": "longevity/nad-infusion",
    "sub-health-syndrom": "sub-health-syndrome",
    "energie-check": "energy-check",
    "ueber-uns": "about-us",
    "long-covid-sprechstunde": "after-infections",
    "longevity/supplement-analyse": "longevity/supplement-analysis",
    "longevity/regenerationskuren": "longevity/regeneration-programmes",
    "ganzheitliche-sprechstunde": "holistic-medicine",
    "karriere-stellenangebote-jobs": "careers",
    "widerruf": "withdrawal",
    "einloesen": "redeem",
    "gutscheine/wunschbetrag": "vouchers/custom-amount",
    "praxis": "practice",
}


def pfad(lang, de):
    rest = PFADE[de]
    return lang + ("/" + rest if rest else "")


def geld_punkt(m):
    """5.340 € (Tausenderpunkt, Komma für Cent), wie im Deutschen"""
    return m.group(1) + (m.group(2) or "") + " €"


def geld_leer(m):
    """5 340 € (schmales geschütztes Leerzeichen), z. B. Französisch, Russisch"""
    return m.group(1).replace(".", " ") + (m.group(2) or "") + " €"


def geld_komma(m):
    """€5,340 (Englisch)"""
    return "€" + m.group(1).replace(".", ",") + (m.group(2) or "").replace(",", ".")


def einrichten(g, *, lang, name, kurz, locale, ui, titel, geld, richtung="ltr", hinweis):
    """Modul-Variablen einer Sprache setzen, die rahmen.py und sprachen.py erwarten.

    ui:      Beschriftungen (siehe sprache_fr.py als Vorlage)
    titel:   {deutsche Seite: (Titel, Beschreibung)}
    hinweis: Text des Hinweises oben, {mail} wird zur E-Mail-Adresse
    """
    T, GLEICH = sprachen.tabelle(lang)
    g.update(
        T=T, GLEICH=GLEICH, BLOECKE={}, NAME=name, KURZ=kurz, START=lang, LOCALE=locale, RICHTUNG=richtung,
        SKIP=ui["skip"], SPRACHE=ui["sprache"], GELD=geld,
        MUSTER=[(r'(<nav class="crumbs"[^>]*><a [^>]*>)Start(</a>)', r'\g<1>' + ui["home"] + r'\g<2>')],
        SEITEN={de: (pfad(lang, de), t, d) for de, (t, d) in titel.items()},
    )
    if ui["home"] not in GLEICH and ui["home"] not in T:
        GLEICH.add(ui["home"])

    def HINWEIS(rel):
        mail = f'<a href="mailto:{C.MAIL}">{C.MAIL}</a>'
        return f'<div class="sprach-hinweis"><div class="wrap">{hinweis.format(mail=mail)}</div></div>\n'

    nav = [("inuspherese", ui["nav_inus"]), ("help-apheresis", ui["nav_help"]), ("longevity", ui["nav_longevity"]),
           ("internal-medicine", ui["nav_checkups"]), ("vouchers", ui["nav_vouchers"])]

    def kopf(page, rel, preview, mark, tel, book):
        hier = g["SEITEN"][page.path][0] + "/"
        items = []
        for t, label in nav:
            ziel = f"{lang}/{t}/"
            cur = ' aria-current="page"' if ziel == hier else ""
            cls = ' class="hl"' if t == "vouchers" else ""
            items.append(f'<a href="{rel(ziel)}"{cur}{cls}>{label}</a>')
        bar = f'<div class="preview-bar">{ui["preview"]}</div>' if preview else ""
        return f"""{bar}<header class="site-header"><div class="wrap">
<a class="brand" href="{rel(lang + '/')}" aria-label="{ui['brand_aria']}">{mark('dach')}<div><b>UMI</b><span>Stuttgart</span><span class="brand-sub"><em class="m">{ui['medicine']}</em><i></i><em class="l" lang="en">Longevity</em></span></div></a>
<button class="menu-toggle" aria-expanded="false" aria-controls="hauptmenue">{ui['menu']}</button>
<nav class="nav" id="hauptmenue" aria-label="{ui['menu_aria']}">{''.join(items)}<a href="{rel(lang + '/your-visit/')}" class="mob-only">{ui['your_visit']}</a><a href="{rel(lang + '/contact/')}" class="mob-only">{ui['contact']}</a></nav>
<div class="head-actions">{tel('tel', C.TEL_INTL)}{book(ui['book'], 'btn small')}</div>
</div></header>"""

    def fuss(rel, mark, tel, book, cookie_link):
        def a(t, x):
            return f'<a href="{rel(t)}">{x}</a>'
        cookie = cookie_link().replace("Cookie-Einstellungen", ui["cookie"])
        L = lang + "/"
        return f"""<footer class="site-footer"><div class="wrap">
<div class="cols">
<div><a class="brand" href="{rel(L)}" style="color:var(--shell)">{mark('light')}<div><b>UMI</b><span style="color:var(--mist)">Stuttgart</span><span class="brand-sub dunkel"><em class="m">{ui['medicine']}</em><i></i><em class="l" lang="en">Longevity</em></span></div></a>
<p class="small" style="margin-top:16px">{ui['institut']}<br>{C.STRASSE}<br>{C.PLZ} {C.ORT_LANG}, {ui['land']}</p>
<p class="small">{ui['phone']} {tel(text=C.TEL_INTL)}<br>{ui['email']} <a href="mailto:{C.MAIL}">{C.MAIL}</a></p></div>
<div><h4>UMI {ui['medicine_lang']}</h4><ul>
<li>{a(L + 'inuspherese/', ui['nav_inus'])}</li><li>{a(L + 'help-apheresis/', ui['nav_help'])}</li>
<li>{a(L + 'internal-medicine/', ui['internal'])}</li></ul></div>
<div><h4>UMI Longevity</h4><ul>
<li>{a(L + 'longevity/', ui['overview'])}</li><li>{a(L + 'longevity/check/', ui.get('kompass', 'Longevity Kompass'))}</li></ul></div>
<div><h4>{ui['practice']}</h4><ul>
<li>{a(L + 'contact/', ui['contact'])}</li><li>{a(L + 'your-visit/', ui['your_visit'])}</li>
<li>{a(L + 'vouchers/', ui['nav_vouchers'])}</li>
<li><a href="{C.GOOGLE_BEWERTUNGEN.replace('&', '&amp;')}" rel="noopener" target="_blank">{ui['reviews']}</a></li>
<li>{a('', 'Deutsche Website')}</li></ul></div>
</div>
<p class="small" style="margin-top:28px">{ui['hours_label']}: {ui['hours']}</p>
<div class="legal"><span>© {C.JAHR} UMI Stuttgart GmbH</span>
<span>{a(L + 'legal-notice/', ui['legal'])} · {a(L + 'privacy/', ui['privacy'])}{cookie} · {a(L + 'voucher-terms/', ui['voucher_terms'])} · <a href="{rel(L + 'withdrawal/')}" class="widerruf-link">{ui['cancel']}</a> · <a href="{C.INSTAGRAM}" rel="noopener" target="_blank">Instagram</a> · <a href="{C.FACEBOOK}" rel="noopener" target="_blank">Facebook</a></span></div>
</div></footer>
<div class="mobile-bar">{tel('btn ghost', ui['call'])}{book(ui['book'])}</div>"""

    g.update(HINWEIS=HINWEIS, kopf=kopf, fuss=fuss)
