"""
Englische Fassung der Website (ab 11.12.2026).

SEITEN:  welche deutschen Seiten übersetzt werden, unter welcher Adresse, mit welchem Titel.
T:       Übersetzungstabelle deutscher Textbaustein -> Englisch. Beträge stehen als {€}.
GLEICH:  Bausteine, die auf Englisch gleich bleiben (Namen, Marken).
BLOECKE: ganze HTML-Stücke, wenn ein Satz Links enthält und sonst zerrissen würde.

HWG: Nur bereits freigegebene deutsche Aussagen übersetzen, nichts hinzufügen.
Ansprache: neutrales "you" (Sie und du werden gleich übersetzt).
"""
import config as C
import sprachen

T, GLEICH = sprachen.tabelle("en")  # aus _quelle/uebersetzung_en.txt
BLOECKE = {}
# Muster (regulärer Ausdruck, Ersatz) für Sonderfälle
MUSTER = [(r'(<nav class="crumbs"[^>]*><a [^>]*>)Start(</a>)', r'\1Home\2')]

NAME = "English"
START = "en"
LOCALE = "en_GB"
SKIP = "Skip to content"

SEITEN = {
    "": ("en", "UMI Stuttgart · Environmental Medicine and INUSpherese® Centre",
         "Private practice in Stuttgart-Vaihingen: thorough diagnostics, environmental medicine, INUSpherese® and H.E.L.P. apheresis, longevity with medical supervision."),
    "inuspherese-zentrum-stuttgart": ("en/inuspherese", "INUSpherese® Centre Stuttgart: Blood Plasma Filtration (Apheresis) · UMI",
         "INUSpherese® in Stuttgart: your blood plasma is filtered outside the body and returned. The only INUSpherese® provider in the Stuttgart region. Process, team and prices."),
    "medizin/help-apherese": ("en/help-apheresis", "H.E.L.P. Apheresis in Stuttgart · UMI Medicine",
         "H.E.L.P. apheresis at UMI Stuttgart: off-label use only after medical assessment. How it works, process and expected costs."),
    "longevity": ("en/longevity", "Longevity in Stuttgart with Medical Supervision · UMI Longevity",
         "UMI Longevity in Stuttgart: measure, understand, act. Medical check-ups, lab profiles, infusions and packages, without promises."),
    "longevity/check": ("en/longevity/check", "Longevity Kompass: Longevity Check-up in Stuttgart · UMI Longevity",
         "Longevity Kompass at UMI Stuttgart: medical longevity check-up with lab profile, measurements and a personal plan."),
    "internistische-sprechstunde": ("en/internal-medicine", "Internal Medicine and Check-ups in Stuttgart · UMI Medicine",
         "Thorough internal medicine assessment in Stuttgart-Vaihingen with lab tests, resting ECG and upper abdominal ultrasound. UMI Kompass check-ups Start, Plus and Vital."),
    "gutscheine": ("en/vouchers", "Health Vouchers Stuttgart · UMI",
         "Gift vouchers from UMI Stuttgart from €50, redeemable for all services, valid for three years. Sent as a PDF by e-mail."),
    "terminvereinbarung": ("en/contact", "Appointments and Contact · UMI Stuttgart",
         "Book an appointment at UMI Stuttgart online via Doctolib, by phone or by e-mail."),
    "ihr-besuch": ("en/your-visit", "Your Visit: Directions and What to Expect · UMI Stuttgart",
         "How to find UMI Stuttgart in Stuttgart-Vaihingen and what to expect at your first appointment."),
    "impressum": ("en/legal-notice", "Legal Notice · UMI Stuttgart", "Legal notice (Impressum) of UMI Stuttgart GmbH."),
    "datenschutzerklaerung-umi-stuttgart-gmbh": ("en/privacy", "Privacy Policy · UMI Stuttgart",
         "Privacy policy of UMI Stuttgart GmbH (English translation)."),
}

OEFFNUNGSZEITEN = "Monday to Friday, 8:30 am to 4:30 pm"


def GELD(m):
    """Deutscher Betrag (Match aus sprachen._GELD) -> €5,340 bzw. €887.67"""
    return "€" + m.group(1).replace(".", ",") + (m.group(2) or "").replace(",", ".")


def HINWEIS(rel):
    """Kurzer Hinweis oben auf jeder englischen Seite."""
    return (f'<div class="sprach-hinweis"><div class="wrap">This is an English translation of our German website. '
            f'Online booking via Doctolib, forms and invoices are in German. '
            f'Questions? Write to us at <a href="mailto:{C.MAIL}">{C.MAIL}</a>.</div></div>\n')


NAV = [
    ("en/inuspherese/", "INUSpherese®"),
    ("en/help-apheresis/", "H.E.L.P. Apheresis"),
    ("en/longevity/", "Longevity"),
    ("en/internal-medicine/", "Check-ups"),
    ("en/vouchers/", "Vouchers"),
]


def kopf(page, rel, preview, umschalter, mark, tel, book):
    hier = SEITEN[page.path][0] + "/"
    items = []
    for t, label in NAV:
        cur = ' aria-current="page"' if t == hier else ""
        cls = ' class="hl"' if t == "en/vouchers/" else ""
        items.append(f'<a href="{rel(t)}"{cur}{cls}>{label}</a>')
    bar = ('<div class="preview-bar">Preview of the new website · not public</div>') if preview else ""
    return f"""{bar}<header class="site-header"><div class="wrap">
<a class="brand" href="{rel('en/')}" aria-label="UMI Stuttgart, home page">{mark('dach')}<div><b>UMI</b><span>Stuttgart</span><span class="brand-sub"><em class="m">Medicine</em><i></i><em class="l">Longevity</em></span></div></a>
<button class="menu-toggle" aria-expanded="false" aria-controls="hauptmenue">Menu</button>
<nav class="nav" id="hauptmenue" aria-label="Main menu">{''.join(items)}<a href="{rel('en/your-visit/')}" class="mob-only">Your visit</a><a href="{rel('en/contact/')}" class="mob-only">Appointments and contact</a></nav>
<div class="head-actions">{umschalter}{tel('tel', C.TEL_INTL)}{book('Book appointment', 'btn small')}</div>
</div></header>"""


def fuss(rel, mark, tel, book, cookie_link):
    def a(t, x):
        return f'<a href="{rel(t)}">{x}</a>'
    cookie = cookie_link().replace("Cookie-Einstellungen", "Cookie settings")
    return f"""<footer class="site-footer"><div class="wrap">
<div class="cols">
<div><a class="brand" href="{rel('en/')}" style="color:var(--shell)">{mark('light')}<div><b>UMI</b><span style="color:var(--mist)">Stuttgart</span><span class="brand-sub dunkel"><em class="m">Medicine</em><i></i><em class="l">Longevity</em></span></div></a>
<p class="small" style="margin-top:16px">UMI Stuttgart – Institute for Environmental Medicine<br>{C.STRASSE}<br>{C.PLZ} {C.ORT_LANG}, Germany</p>
<p class="small">Phone {tel(text=C.TEL_INTL)}<br>E-mail <a href="mailto:{C.MAIL}">{C.MAIL}</a></p></div>
<div><h4>UMI Medicine</h4><ul>
<li>{a('en/inuspherese/', 'INUSpherese®')}</li><li>{a('en/help-apheresis/', 'H.E.L.P. apheresis')}</li>
<li>{a('en/internal-medicine/', 'Internal medicine and check-ups')}</li></ul></div>
<div><h4>UMI Longevity</h4><ul>
<li>{a('en/longevity/', 'Overview')}</li><li>{a('en/longevity/check/', 'Longevity Kompass')}</li></ul></div>
<div><h4>Practice</h4><ul>
<li>{a('en/contact/', 'Appointments and contact')}</li><li>{a('en/your-visit/', 'Your visit')}</li>
<li>{a('en/vouchers/', 'Vouchers')}</li>
<li><a href="{C.GOOGLE_BEWERTUNGEN.replace('&', '&amp;')}" rel="noopener" target="_blank">Reviews on Google</a></li>
<li>{a('', 'Deutsche Website')}</li></ul></div>
</div>
<p class="small" style="margin-top:28px">Opening hours: {OEFFNUNGSZEITEN}</p>
<div class="legal"><span>© {C.JAHR} UMI Stuttgart GmbH</span>
<span>{a('en/legal-notice/', 'Legal notice')} · {a('en/privacy/', 'Privacy')}{cookie} · {a('gutscheinbedingungen/', 'Voucher terms (German)')} · <a href="{rel('widerruf/')}" class="widerruf-link">Cancel a contract</a> · <a href="{C.INSTAGRAM}" rel="noopener" target="_blank">Instagram</a> · <a href="{C.FACEBOOK}" rel="noopener" target="_blank">Facebook</a></span></div>
</div></footer>
<div class="mobile-bar">{tel('btn ghost', 'Call')}{book('Book appointment')}</div>"""
