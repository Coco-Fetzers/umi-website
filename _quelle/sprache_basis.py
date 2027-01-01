"""
Gemeinsamer Rahmen für alle Sprachfassungen (ab 12.12.2026).

Jede Sprache (sprache_xx.py) ruft nur einrichten(globals(), ...) mit ihren Texten auf:
Seitentitel, Menü- und Fußzeilen-Beschriftungen, Hinweis oben und Zahlenformat.
Die Inhalte selbst stehen in _quelle/uebersetzung_xx.txt.

Adressen sind in allen Sprachen gleich aufgebaut: /xx/ + Kürzel aus PFADE.
"""
import re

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
    "ueber-uns/namrata-kafle": "about-us/namrata-kafle",  # Profilseite, CoCo 24.12.2026
    "long-covid-sprechstunde": "after-infections",
    "longevity/supplement-analyse": "longevity/supplement-analysis",
    "longevity/regenerationskuren": "longevity/regeneration-programmes",
    "ganzheitliche-sprechstunde": "holistic-medicine",
    "karriere-stellenangebote-jobs": "careers",
    "widerruf": "withdrawal",
    "einloesen": "redeem",
    "gutscheine/wunschbetrag": "vouchers/custom-amount",
    "praxis": "practice",
    "internationale-patienten": "international-patients",  # nur EN, Entwurf 01.01.2027
}


# Menü- und Fußzeilen-Texte, die nur im Kopf/Fuß vorkommen (nicht in uebersetzung_xx.txt), ab 19.12.2026
MENUE = {
    "en": {"Preise": "Prices", "Team": "Team", "UMI Kompass": "UMI Compass", "Alle Laboruntersuchungen": "All laboratory tests",
           "Umweltdiagnostik": "Environmental diagnostics", "Wärme, Sauerstoff, Licht": "Heat, oxygen, light",
           "Akupunktur und Neuraltherapie": "Acupuncture and neural therapy"},
    "fr": {"Preise": "Prix", "Team": "Équipe", "UMI Kompass": "UMI Compass", "Alle Laboruntersuchungen": "Toutes les analyses de laboratoire",
           "Umweltdiagnostik": "Diagnostic environnemental", "Wärme, Sauerstoff, Licht": "Chaleur, oxygène, lumière",
           "Akupunktur und Neuraltherapie": "Acupuncture et thérapie neurale"},
    "it": {"Preise": "Prezzi", "Team": "Team", "UMI Kompass": "UMI Compass", "Alle Laboruntersuchungen": "Tutte le analisi di laboratorio",
           "Umweltdiagnostik": "Diagnostica ambientale", "Wärme, Sauerstoff, Licht": "Calore, ossigeno, luce",
           "Akupunktur und Neuraltherapie": "Agopuntura e terapia neurale"},
    "tr": {"Preise": "Fiyatlar", "Team": "Ekip", "UMI Kompass": "UMI Compass", "Alle Laboruntersuchungen": "Tüm laboratuvar testleri",
           "Umweltdiagnostik": "Çevresel tanı", "Wärme, Sauerstoff, Licht": "Isı, oksijen, ışık",
           "Akupunktur und Neuraltherapie": "Akupunktur ve nöralterapi"},
    "ru": {"Preise": "Цены", "Team": "Команда", "UMI Kompass": "UMI Compass", "Alle Laboruntersuchungen": "Все лабораторные анализы",
           "Umweltdiagnostik": "Экологическая диагностика", "Wärme, Sauerstoff, Licht": "Тепло, кислород, свет",
           "Akupunktur und Neuraltherapie": "Акупунктура и нейротерапия"},
    "ar": {"Preise": "الأسعار", "Team": "الفريق", "UMI Kompass": "UMI Compass", "Alle Laboruntersuchungen": "جميع الفحوصات المخبرية",
           "Umweltdiagnostik": "التشخيص البيئي", "Wärme, Sauerstoff, Licht": "الحرارة والأكسجين والضوء",
           "Akupunktur und Neuraltherapie": "الوخز بالإبر والعلاج العصبي"},
    "zh": {"Preise": "价格", "Team": "团队", "UMI Kompass": "UMI Compass", "Alle Laboruntersuchungen": "全部实验室检查",
           "Umweltdiagnostik": "环境诊断", "Wärme, Sauerstoff, Licht": "热疗、氧疗、光疗",
           "Akupunktur und Neuraltherapie": "针灸和神经疗法"},
}


# Beschriftungen, die im Seitentext klein/gebeugt übersetzt sind, im Menü aber als eigenständige Überschrift stehen,
# und kürzere Menüwörter, damit Kopfzeile und Knopf „Termin buchen“ nebeneinander passen
KOPF = {
    "en": {"Behandlungspakete": "Packages", "Apherese": "Apheresis", "Ganzkörperhyperthermie": "Whole-body hyperthermia", "Infusionen": "Infusions"},
    "fr": {"Behandlungspakete": "Forfaits", "Apherese": "Aphérèse", "Ganzkörperhyperthermie": "Hyperthermie corps entier", "Infusionen": "Perfusions",
           "NAD+-Infusion": "Perfusion de NAD+"},
    "it": {"Behandlungspakete": "Pacchetti", "Apherese": "Aferesi", "Ganzkörperhyperthermie": "Ipertermia total body", "Infusionen": "Infusioni",
           "NAD+-Infusion": "Infusione di NAD+"},
    "tr": {"Apherese": "Aferez", "Ganzkörperhyperthermie": "Tüm vücut hipertermisi", "Infusionen": "İnfüzyonlar",
           "UMI Longevity": "UMI Longevity", "Longevity Kompass": "Longevity Compass"},
    "ru": {"Termin buchen": "Записаться", "Behandlungspakete": "Пакеты", "Gutscheine": "Сертификаты", "Apherese": "Аферез", "Ganzkörperhyperthermie": "Общая гипертермия", "Infusionen": "Инфузии",
           "NAD+-Infusion": "Инфузия NAD+"},
    "ar": {},
    "zh": {},
}


def ausland_neu():
    """Wie rahmen.ausland_neu(): neue Texte für Patienten aus dem Ausland, live erst nach config.AUSLAND["live"]."""
    import sys
    return "--live" not in sys.argv or C.AUSLAND.get("live", False)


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
    # Kopf und Fuß kommen aus dem deutschen Rahmen (rahmen.header/footer): fehlende Beschriftungen ergänzen
    for de_, ue_ in list(MENUE[lang].items()) + [
            ("UMI Stuttgart, zur Startseite", ui["brand_aria"]), ("Medizin", ui["medicine"]), ("Hauptmenü", ui["menu_aria"]),
            ("Übersicht", ui["overview"]), ("Praxis", ui["practice"]), ("Check-ups", ui["nav_checkups"])]:
        T.setdefault(de_, ue_)
    for x in ["UMI", "Stuttgart", "Instagram", "Facebook", f"{C.PLZ} {C.ORT_LANG}", f"© {C.JAHR} UMI Stuttgart GmbH"]:
        if x not in T:
            GLEICH.add(x)

    def HINWEIS(rel):
        mail = f'<a href="mailto:{C.MAIL}">{C.MAIL}</a>'
        return f'<div class="sprach-hinweis"><div class="wrap">{hinweis.format(mail=mail)}</div></div>\n'

    def deutsch_uebersetzt(page, erzeuge, ziel):
        """Deutschen Kopf/Fuß (rahmen.header/footer) aus Sicht der deutschen Seite erzeugen und dann wie den
        Seiteninhalt übersetzen: Menü, Ausklappmenüs und Fußspalten sind so in allen Sprachen gleich wie im
        Deutschen (CoCo 19.12.2026, vorher eigenes, verkürztes Menü ohne Therapien/Diagnostik/Pakete)."""
        import rahmen
        de = "" if page.path == "404" else page.path
        rahmen._current["path"] = de
        try:
            html = erzeuge()
        finally:
            rahmen._current["path"] = ziel
        html = re.sub(r'<!--nur-de-->.*?<!--/nur-de-->', '', html, flags=re.S)  # Entwurfsteile nur deutsch
        html = re.sub(r'<div class="preview-bar">.*?</div>', lambda m_: f'<div class="preview-bar">{ui["preview"]}</div>', html,
                      count=1, flags=re.S)
        html = html.replace(f'>{C.TEL}</a>', f'>{C.TEL_INTL}</a>')
        html = html.replace('<em class="l">Longevity</em>', '<em class="l" lang="en">Longevity</em>')
        html = html.replace(f'>{C.NAME_LANG}<br>', f'>{ui["institut"]}<br>', 1)
        html = html.replace(f'{C.PLZ} {C.ORT_LANG}</p>', f'{C.PLZ} {C.ORT_LANG}, {ui["land"]}</p>', 1)
        html = re.sub(r'(<p class="small" style="margin-top:28px">)[^<]*(</p>)',
                      lambda m_: f'{m_.group(1)}{ui["hours_label"]}: {ui["hours"]}{m_.group(2)}', html, count=1)
        html = html.replace("Cookie-Einstellungen", ui["cookie"])
        for de_, ue_ in list(KOPF[lang].items()) + [("Gutscheinbedingungen", ui["voucher_terms"])]:
            html = html.replace(f">{de_}<", f">{ue_}<")
            GLEICH.add(ue_)
        # nur die Platzhalter vor der Übersetzung schützen: fertige Fremdtexte gelten als „gleich“
        for x in (ui["preview"], ui["institut"], f"{C.PLZ} {C.ORT_LANG}, {ui['land']}", f'{ui["hours_label"]}: {ui["hours"]}', ui["cookie"], ui["land"]):
            if x not in T:
                GLEICH.add(sprachen.schluessel(x)[0])
        return sprachen.uebersetze(html, lang, de, ziel, rahmen.rel)

    def kopf(page, rel, preview, mark, tel, book):
        import rahmen
        ziel = rahmen._current["path"]
        return deutsch_uebersetzt(page, lambda: rahmen.header(page), ziel)

    def fuss(rel, mark, tel, book, cookie_link, page=None):
        import rahmen
        ziel = rahmen._current["path"]
        html = deutsch_uebersetzt(page, rahmen.footer, ziel)
        # Link zurück zur deutschen Website am Ende der Spalte „Praxis“
        k = html.find("</ul>\n<h4")
        if k >= 0:
            html = html[:k] + f'<li><a href="{rel("")}" lang="de">Deutsche Website</a></li>' + html[k:]
        return html

    g.update(HINWEIS=HINWEIS, kopf=kopf, fuss=fuss)
