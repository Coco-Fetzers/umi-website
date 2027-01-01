"""
Englische Fassung der Website (ab 11.12.2026). Texte: _quelle/uebersetzung_en.txt.
Gemeinsamer Rahmen (Menü, Fuß, Adressen): sprache_basis.py.

HWG: Nur bereits freigegebene deutsche Aussagen übersetzen, nichts hinzufügen.
Ansprache: neutrales "you" (Sie und du werden gleich übersetzt).
"""
import sprache_basis as B

TITEL = {
    "": ("UMI Stuttgart · Environmental Medicine and INUSpheresis® Center",
         "Private clinic in Stuttgart-Vaihingen: thorough diagnostics, environmental medicine, INUSpheresis® and H.E.L.P. apheresis, longevity with medical supervision."),
    "inuspherese-zentrum-stuttgart": ("INUSpheresis® Blood Detox in Germany · UMI Stuttgart",
         "Filter PFAS (“forever chemicals”), excess blood lipids and inflammatory proteins from your plasma. INUSpheresis® in Stuttgart, Germany, approx. €2,575 per session."),
    "medizin/help-apherese": ("H.E.L.P. Apheresis in Stuttgart, Germany · UMI Medicine",
         "H.E.L.P. apheresis (HELP apheresis; heparin-induced extracorporeal LDL precipitation, also called heparin-assisted apheresis) at UMI Stuttgart, Germany: off-label use only after medical assessment. How it works, process and expected costs."),
    "longevity": ("Longevity in Stuttgart with Medical Supervision · UMI Longevity",
         "UMI Longevity in Stuttgart: measure, understand, act. Medical check-ups, lab profiles, infusions and packages, without promises."),
    "longevity/check": ("Longevity Compass: Longevity Check-up in Stuttgart · UMI Longevity",
         "Longevity Compass at UMI Stuttgart: medical longevity check-up with lab profile, measurements and a personal plan."),
    "internistische-sprechstunde": ("Internal Medicine and Check-ups in Stuttgart · UMI Medicine",
         "Thorough internal medicine assessment in Stuttgart-Vaihingen with lab tests, resting ECG and upper abdominal ultrasound. UMI Compass check-ups Start, Plus and Vital (Vital with Lp(a) and Omega-3 index)."),
    "gutscheine": ("Health Vouchers Stuttgart · UMI",
         "Gift vouchers from UMI Stuttgart from €50, redeemable for all services, valid for three years. Sent as a PDF by e-mail."),
    "terminvereinbarung": ("Appointments and Contact · UMI Stuttgart",
         "Book an appointment at UMI Stuttgart online via Doctolib, by phone or by e-mail."),
    "ihr-besuch": ("Your Visit: Directions and What to Expect · UMI Stuttgart",
         "How to find UMI Stuttgart in Stuttgart-Vaihingen and what to expect at your first appointment."),
    "impressum": ("Legal Notice · UMI Stuttgart", "Legal notice (Impressum) of UMI Stuttgart GmbH."),
    "datenschutzerklaerung-umi-stuttgart-gmbh": ("Privacy Policy · UMI Stuttgart",
         "Privacy policy of UMI Stuttgart GmbH (English translation)."),
    "medizin": ("Environmental and holistic medicine in Stuttgart · UMI Medicine",
        "UMI Medicine in Stuttgart-Vaihingen: finding causes of persistent complaints. Focus areas, apheresis, diagnostics, hyperthermia. Book a first consultation online."),
    "medizin/regenerationskuren": ("Regeneration Programmes: hyperthermia, oxyvenation, colour laser · UMI",
        "Regeneration Programmes in Stuttgart: whole-body hyperthermia, oxyvenation and colour laser as a course with a fixed schedule and an estimated price."),
    "medizin/kinder": ("Naturopathy for children in Stuttgart · UMI Medicine",
        "Naturopathic care for children with naturopath Aurelia Bürgler at UMI Stuttgart-Vaihingen: time to talk, homeopathy, Bach flowers, gut restoration, guided imagery."),
    "umweltmedizin": ("Environmental medicine Stuttgart: testing for heavy metals and pollutants · UMI",
        "Heavy metal testing in Stuttgart-Vaihingen: environmental medical history, measurement of heavy metals, pesticides and PFAS in blood or urine, Focus Environment profile, assessment and plan."),
    "labordiagnostik": ("Private laboratory diagnostics in Stuttgart · UMI Medicine",
        "Laboratory diagnostics at UMI Stuttgart with around 500 lab values: immune status, inflammation, cellular energy, Lp(a), Omega-3 index, micronutrients, heavy metals, ANS analysis. Selected by the doctor after the first consultation."),
    "kosten": ("How Much Does INUSpheresis® Cost? Prices in Germany · UMI",
        "Know the price before you travel: INUSpheresis® approx. €2,575 per session, consultation approx. €185. GOÄ (official German fee schedule for medical services)."),
    "studien": ("What studies on apheresis show · UMI Stuttgart",
        "Studies on INUSpheresis® and related apheresis procedures, sorted by measured values: PFAS, microplastics, inflammation markers, blood lipids, Lp(a). With the limits of each study."),
    "longevity/preise": ("Prices · UMI Longevity Stuttgart",
        "All UMI Longevity prices at a glance: Longevity Compass, NAD+, infusions, programmes and INUSpheresis®. Estimated costs under the GOÄ (official German fee schedule for medical services)."),
    "darmgesundheit": ("Gut health and microbiome in Stuttgart · UMI Medicine",
        "Gut and digestion at UMI Stuttgart: microbiome analysis, food intolerance tests, gut restoration with a plan. Book a first consultation online."),
    "longevity/infusionen": ("Infusion therapy in Stuttgart: Infusion Menu · UMI",
        "Infusion Menu at UMI Stuttgart: 17 infusions from Winter to NAD+, with a short medical consultation, no form in advance. Prices from approx. €55."),
    "ganzkoerperhyperthermie": ("Whole-body hyperthermia in Stuttgart · UMI",
        "Hyperthermia in Stuttgart-Vaihingen: moderate whole-body hyperthermia up to 40.5 °C with wIRA, medically supervised. Procedure, contraindications and cost per session."),
    "gutscheinbedingungen": ("Voucher terms · UMI Stuttgart",
        "Terms for UMI Stuttgart value vouchers: validity, redemption, remaining value, transferability (English courtesy translation)."),
    "longevity/pflanzenwissen": ("Herbal Medicine: advice on medicinal plants in Stuttgart · UMI Longevity",
        "Understanding medicinal plants, using them safely, preparing them yourself: advice from our phytopractitioner Evelyn Gentsch, including on menopause. UMI Stuttgart."),
    "longevity/nad-infusion": ("NAD+ infusion in Stuttgart · UMI Longevity",
        "NAD+ infusion (250 mg) and NAD+ course in Stuttgart, with a medical consultation and under supervision. Procedure, duration and estimated cost approx. €349."),
    "sub-health-syndrom": ("Always tired? Getting exhaustion checked in Stuttgart · UMI",
        "Exhaustion and energy: finding causes when you are always tired and your results are normal. First consultation or Stress Reset at UMI Stuttgart."),
    "energie-check": ("Energy Compass: always tired? · UMI Stuttgart",
        "Energy Compass at UMI Stuttgart: getting exhaustion checked with neurostress, cellular energy, micronutrients, Omega-3 index, ANS analysis and a treatment plan. Book online."),
    "ueber-uns/namrata-kafle": ('Namrata Kafle – Physician, Medical Director | UMI Stuttgart',
        'Namrata Kafle heads the medical work at UMI Stuttgart in Vaihingen: internal medicine, check-ups, environmental medicine and medical supervision of apheresis. Career and areas of focus.'),
    "ueber-uns": ("Team · UMI Stuttgart",
        "Meet the UMI Stuttgart team: doctor, naturopath and registered nurses with dialysis and apheresis experience."),
    "long-covid-sprechstunde": ("Complaints after infections · UMI Medicine Stuttgart",
        "Persistent complaints after an infection or vaccination: thorough assessment and support in Stuttgart-Vaihingen. Preliminary consultation by video for long journeys."),
    "longevity/supplement-analyse": ("Micronutrient analysis in Stuttgart · UMI Longevity",
        "Nutrient Compass (Supplement Analysis) at UMI Stuttgart: measuring your micronutrient status and Omega-3 index, checking your own supplements, and a written plan."),
    "longevity/regenerationskuren": ("Regeneration Programmes · UMI Longevity Stuttgart",
        "Whole-body hyperthermia, oxyvenation or colour laser as a course with fixed appointments at UMI Longevity in Stuttgart. After a preliminary medical consultation."),
    "ganzheitliche-sprechstunde": ("Holistic medicine in Stuttgart · UMI Medicine",
        "Holistic medicine in Stuttgart-Vaihingen: detailed first consultation, conventional medicine and naturopathy combined. Private clinic UMI Stuttgart."),
    "karriere-stellenangebote-jobs": ("Careers and vacancies · UMI Stuttgart",
        "Jobs at UMI Stuttgart: apheresis specialist, doctor, locum. Small team, regular working hours, Stuttgart-Vaihingen."),
    "widerruf": ("Withdraw from a contract · UMI Stuttgart",
        "Withdraw from a voucher bought online from UMI Stuttgart: form with confirmation of receipt, within 14 days without giving reasons."),
    "einloesen": ("Redeem a voucher · UMI Stuttgart",
        "How to redeem your UMI Stuttgart value voucher: book an appointment, bring the voucher, and decide together in the medical consultation what suits you."),
    "gutscheine/wunschbetrag": ("Voucher for an amount of your choice · UMI Stuttgart",
        "UMI Stuttgart value voucher for an amount of your choice from €50."),
    "praxis": ("Our rooms · UMI Stuttgart",
        "Impressions of the UMI Stuttgart clinic in Stuttgart-Vaihingen: reception, consulting rooms, treatment rooms, infusion room, INUSpheresis® room."),
}

# Patienten aus dem Ausland (Entwurf 01.01.2027), nur Englisch, live erst mit config.AUSLAND["live"]
if B.ausland_neu():
    TITEL["internationale-patienten"] = (
        "International Patients: Apheresis in Stuttgart, Germany · UMI",
        "INUSpheresis® and H.E.L.P. apheresis in Stuttgart, Germany, for patients from abroad: how it works, costs under the GOÄ, travel from the airport, invoices in English on request.")

UI = dict(
    skip="Skip to content", sprache="Language", home="Home", preview="Preview of the new website · not public",
    brand_aria="UMI Stuttgart, home page", medicine="Medicine", medicine_lang="Medicine", menu="Menu", menu_aria="Main menu",
    nav_inus="INUSpheresis®", nav_help="H.E.L.P. Apheresis", nav_longevity="Longevity", nav_checkups="Check-ups",
    nav_vouchers="Vouchers", your_visit="Your visit", contact="Appointments and contact", book="Book appointment",
    call="Call", phone="Phone", email="E-mail", institut="UMI Stuttgart – Institute for Environmental Medicine",
    land="Germany", internal="Internal medicine and check-ups", overview="Overview", practice="Clinic",
    reviews="Reviews on Google", hours_label="Opening hours", hours="Monday to Friday, 8:30 am to 4:30 pm",
    legal="Legal notice", privacy="Privacy", cookie="Cookie settings", voucher_terms="Voucher terms",
    cancel="Withdraw from contract", kompass="Longevity Compass",
)

B.einrichten(
    globals(), lang="en", name="English", kurz="EN", locale="en_GB", ui=UI, titel=TITEL, geld=B.geld_komma,
    # Rechnungen auf Wunsch in anderen Sprachen (CoCo 01.01.2027), live erst mit config.AUSLAND["live"]
    hinweis=(("This is an English translation of our German website. Our clinic team is happy to correspond with you "
            "in German or English. Online booking via Doctolib and forms are in German. On specific request we can also issue invoices in English or other languages. Write to us at {mail}.") if B.ausland_neu() else
             ("This is an English translation of our German website. Our clinic team is happy to correspond with you "
            "in German or English. Online booking via Doctolib, forms and invoices are in German. Write to us at {mail}.")),
)
