"""
Englische Fassung der Website (ab 11.12.2026). Texte: _quelle/uebersetzung_en.txt.
Gemeinsamer Rahmen (Menü, Fuß, Adressen): sprache_basis.py.

HWG: Nur bereits freigegebene deutsche Aussagen übersetzen, nichts hinzufügen.
Ansprache: neutrales "you" (Sie und du werden gleich übersetzt).
"""
import sprache_basis as B

TITEL = {
    "": ("UMI Stuttgart · Environmental Medicine and INUSpherese® Centre",
         "Private practice in Stuttgart-Vaihingen: thorough diagnostics, environmental medicine, INUSpherese® and H.E.L.P. apheresis, longevity with medical supervision."),
    "inuspherese-zentrum-stuttgart": ("INUSpherese® Centre Stuttgart: Blood Plasma Filtration (Apheresis) · UMI",
         "INUSpherese® in Stuttgart: your blood plasma is filtered outside the body and returned. The only INUSpherese® provider in the Stuttgart region. Process, team and prices."),
    "medizin/help-apherese": ("H.E.L.P. Apheresis in Stuttgart · UMI Medicine",
         "H.E.L.P. apheresis at UMI Stuttgart: off-label use only after medical assessment. How it works, process and expected costs."),
    "longevity": ("Longevity in Stuttgart with Medical Supervision · UMI Longevity",
         "UMI Longevity in Stuttgart: measure, understand, act. Medical check-ups, lab profiles, infusions and packages, without promises."),
    "longevity/check": ("Longevity Kompass: Longevity Check-up in Stuttgart · UMI Longevity",
         "Longevity Kompass at UMI Stuttgart: medical longevity check-up with lab profile, measurements and a personal plan."),
    "internistische-sprechstunde": ("Internal Medicine and Check-ups in Stuttgart · UMI Medicine",
         "Thorough internal medicine assessment in Stuttgart-Vaihingen with lab tests, resting ECG and upper abdominal ultrasound. UMI Kompass check-ups Start, Plus and Vital."),
    "gutscheine": ("Health Vouchers Stuttgart · UMI",
         "Gift vouchers from UMI Stuttgart from €50, redeemable for all services, valid for three years. Sent as a PDF by e-mail."),
    "terminvereinbarung": ("Appointments and Contact · UMI Stuttgart",
         "Book an appointment at UMI Stuttgart online via Doctolib, by phone or by e-mail."),
    "ihr-besuch": ("Your Visit: Directions and What to Expect · UMI Stuttgart",
         "How to find UMI Stuttgart in Stuttgart-Vaihingen and what to expect at your first appointment."),
    "impressum": ("Legal Notice · UMI Stuttgart", "Legal notice (Impressum) of UMI Stuttgart GmbH."),
    "datenschutzerklaerung-umi-stuttgart-gmbh": ("Privacy Policy · UMI Stuttgart",
         "Privacy policy of UMI Stuttgart GmbH (English translation)."),
}

UI = dict(
    skip="Skip to content", sprache="Language", home="Home", preview="Preview of the new website · not public",
    brand_aria="UMI Stuttgart, home page", medicine="Medicine", medicine_lang="Medicine", menu="Menu", menu_aria="Main menu",
    nav_inus="INUSpherese®", nav_help="H.E.L.P. Apheresis", nav_longevity="Longevity", nav_checkups="Check-ups",
    nav_vouchers="Vouchers", your_visit="Your visit", contact="Appointments and contact", book="Book appointment",
    call="Call", phone="Phone", email="E-mail", institut="UMI Stuttgart – Institute for Environmental Medicine",
    land="Germany", internal="Internal medicine and check-ups", overview="Overview", practice="Practice",
    reviews="Reviews on Google", hours_label="Opening hours", hours="Monday to Friday, 8:30 am to 4:30 pm",
    legal="Legal notice", privacy="Privacy", cookie="Cookie settings", voucher_terms="Voucher terms (German)",
    cancel="Cancel a contract",
)

B.einrichten(
    globals(), lang="en", name="English", kurz="EN", locale="en_GB", ui=UI, titel=TITEL, geld=B.geld_komma,
    hinweis="This is an English translation of our German website. Our practice team is happy to correspond with you "
            "in German or English. Online booking via Doctolib, forms and invoices are in German. Write to us at {mail}.",
)
