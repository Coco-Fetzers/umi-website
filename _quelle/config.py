"""
UMI Stuttgart – zentrale Angaben.

Hier stehen alle Werte, die sich ändern können: Preise, Links, Kontakt.
Nach einer Änderung einmal  python3 _quelle/build.py  ausführen.
"""

JAHR = 2026
DOMAIN = "https://umi-stuttgart.de"
# <base> für die 404-Seite: Vorschau auf GitHub Pages liegt im Unterordner /umi-website/
BASIS_VORSCHAU = "/umi-website/"
BASIS_LIVE = "/"

# ------------------------------------------------------------ Kontakt
NAME_LANG = "UMI Stuttgart – Umweltmedizinisches Institut"
# Google-Unternehmensprofil (Hauptprofil, Place-ID aus dem Bewertungs-Link vom 20.12.2026). Kartenlinks führen direkt dorthin (CoCo 27.12.2026).
GOOGLE_PLACE_ID = "ChIJfUbAUK_dmUcRroMcyS8Qp4Y"
GOOGLE_PROFIL = "https://www.google.com/maps/search/?api=1&query=UMI+Stuttgart+%E2%80%93+Umweltmedizinisches+Institut&query_place_id=" + GOOGLE_PLACE_ID
GOOGLE_BEWERTUNGEN = GOOGLE_PROFIL
# Koordinaten des Gebäudes Schulze-Delitzsch-Straße 38 (OpenStreetMap), für die strukturierten Daten
GEO = (48.7204, 9.1271)
STRASSE = "Schulze-Delitzsch-Str. 38"
PLZ = "70565"
ORT_LANG = "Stuttgart"  # Adresse ohne Stadtteil (CoCo 19.12.2026), „Vaihingen“ nur im Fließtext
TEL = "0711 40 79 50 02"
TEL_LINK = "+4971140795002"
TEL_INTL = "+49 711 40795002"
FAX = "0711 40 18 92 96"
MAIL = "info@umi-stuttgart.de"
MAIL_BEWERBUNG = "verwaltung@umi-stuttgart.de"
MAIL_GUTSCHEIN = "gutschein@umi-stuttgart.de"  # Gutscheinprozess (CoCo 10.12.2026; Adresse gutschein@ seit 13.12.2026)
# Widerrufsfunktion § 356a BGB (CoCo 10.12.2026). Formular /widerruf/ sendet an dieses Skript (PHP-Webspace nötig).
# None = Notlösung: Formular öffnet eine vorausgefüllte E-Mail an MAIL_GUTSCHEIN (keine automatische Eingangsbestätigung).
WIDERRUF_ENDPOINT = None  # nach Go-live auf PHP-Webspace: "widerruf/senden.php"
# PRÜFEN: Die heutige Seite nennt meist Mo–Fr 8:30–16:30, das Impressum Fr nur bis 12:00.
OEFFNUNGSZEITEN = "Montag bis Freitag, 8:30 bis 16:30 Uhr"
OEFFNUNGSZEITEN_LD = "Mo-Fr 08:30-16:30"
OEFFNUNGSZEITEN_SPEZ = (["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "08:30", "16:30")

# Kostenloser Info-Abend INUSpherese (CoCo 27.12.2026: verschoben vom 13.01. auf Dienstag, 26.01.2027, Uhrzeit wie bisher).
# Texte auf der INUSpherese-Seite (seiten_medizin.py) und in uebersetzung_xx.txt bei einer Änderung mit anpassen.
INFOABEND = {"beginn": "2027-01-26T17:00:00+01:00", "ende": "2027-01-26T18:15:00+01:00", "datum_kurz": "26.01.2027",
             "anzeige": "Dienstag, 26. Januar 2027, 17:00 Uhr"}
INSTAGRAM = "https://www.instagram.com/umistuttgart/"
FACEBOOK = "https://www.facebook.com/umistuttgart/"

# ------------------------------------------------------------ Buchung und Shop
# Ein Doctolib-Profil für alle Knöpfe (heute gibt es zwei). PRÜFEN, welches bleibt.
DOCTOLIB = "https://www.doctolib.de/privatpraxis/stuttgart/umi-stuttgart"
# Doctolib-Terminart (Motiv-ID) für Infusionen. None = Button führt aufs Profil.
# Sobald CoCo die Terminart "Infusion" in Doctolib angelegt hat, hier die Motiv-ID eintragen.
DOCTOLIB_INFUSION_MOTIV = "17462551"
# Ziel-Link Kategorie "Infusionen" (615812) in Doctolib. Noch NICHT aktiv (Kategorie öffentlich unsichtbar, Freigabe Doctolib-Thread abwarten).
# Wenn gesetzt, hat er Vorrang vor DOCTOLIB_INFUSION_MOTIV.
DOCTOLIB_INFUSION_LINK_BEREIT = ("https://www.doctolib.de/privatpraxis/stuttgart/umi-stuttgart/booking/new-patient?telehealth=false&specialityId=1286"
                                 "&insurance_sector=private&pid=practice-461093&speciality_ids%5B%5D=1286&visit_motive_category_ids%5B%5D=615812"
                                 "&utm_campaign=website-button&utm_source=umi-stuttgart-website-button&utm_medium=referral&utm_content=infusion&utm_term=umi-stuttgart")
# Kategorie Infusionen (615812), 16 Varianten, privat und gesetzlich getestet (Doctolib-Thread, CoCo 19.12.2026)
DOCTOLIB_INFUSION_LINK = ("https://www.doctolib.de/privatpraxis/stuttgart/umi-stuttgart/booking/motives?specialityId=1286&telehealth=false"
                          "&placeId=practice-461093&visit_motive_category_ids%5B%5D=615812"
                          "&utm_campaign=website-button&utm_source=umi-stuttgart-website-button&utm_medium=referral&utm_content=infusion&utm_term=umi-stuttgart")
# Labor: Knopf führt in die Kategorie "Diagnostik und Labor" (477035), nicht direkt auf "Laboruntersuchungen" (17491181).
# Grund (CoCo 21.12.2026): 17491181 ist per Abfrage nur für Bestandspatient:innen; Neupatient:innen wählen dort
# "Laboruntersuchung – Neupatienten" (17534907, 15 Min. bei der Ärztin). Ein Direktlink endete für sie in einer Sackgasse.
DOCTOLIB_LABOR_LINK = ("https://www.doctolib.de/privatpraxis/stuttgart/umi-stuttgart/booking/motives?specialityId=1286&telehealth=false"
                       "&placeId=practice-461093&visit_motive_category_ids%5B%5D=477035"
                       "&utm_campaign=website-button&utm_source=umi-stuttgart-website-button&utm_medium=referral&utm_content=laboruntersuchungen&utm_term=umi-stuttgart")
# H.E.L.P.-Apherese: Knopf führt in die eigene Kategorie "H.E.L.P.-Apherese" (621026, angelegt 21.12.2026 wie INUSpherese).
# Dort wählen Patient:innen Beratungsgespräch (17539126, telefonisch), Sprechstunde (17539128) oder Aufklärung (17539129).
DOCTOLIB_HELP_LINK = ("https://www.doctolib.de/privatpraxis/stuttgart/umi-stuttgart/booking/motives?specialityId=1286&telehealth=false"
                      "&placeId=practice-461093&visit_motive_category_ids%5B%5D=621026"
                      "&utm_campaign=website-button&utm_source=umi-stuttgart-website-button&utm_medium=referral&utm_content=help-apherese&utm_term=umi-stuttgart")
DOCTOLIB_NAD_MOTIV = None  # Terminart "NAD+-Infusion mit Aufklärungsgespräch"
DOCTOLIB_DEEPLINK = ("https://www.doctolib.de/privatpraxis/stuttgart/umi-stuttgart/booking/availabilities?specialityId=1286"
                     "&telehealth=false&placeId=practice-461093&pid=practice-461093&motiveIds%5B%5D={motiv}&source=profile"
                     "&utm_campaign=website-button&utm_source=umi-stuttgart-website-button&utm_medium=referral&utm_content={kennung}&utm_term=umi-stuttgart")
# Direktlinks je Terminart (CoCo 06.12.2026, aus "09 Website/Doctolib-Deeplinks – Linkliste.md").
# Profilpfad "privatpraxis" (lädt; "gemeinschaftspraxis" aus der Liste lädt nicht). Alle Terminarten Fachgebiet 1286 (Arzt).
DOCTOLIB_TERMINE = {
    "inus_beratung": ("13494310", "inus-beratung"),            # Beratungsgespräch INUSpherese, tel., kostenlos
    "inus_sprechstunde": ("14556240", "sprechstunde-inuspherese"),
    "hyperthermie_beratung": ("15415853", "beratungsgespraech-ganzkoerperhyperthermie"),
    "integrativ": ("15295907", "integrative-sprechstunde-unklare-komplexe-beschwerden"),
    "subhealth": ("14564970", "sub-health-sprechstunde"),
    "longcovid": ("9047689", "longcovid"),
    "internistisch": ("13521000", "internistische-sprechstunde"),
    "hrv": ("15549023", "hrv-messung-vns-analyse"),
    # 10.12.2026: Doctolib-Umbenennung/Freischaltung (IDs geprüft im Doctolib-Buchungsweg, privat, Neupatient)
    "checkups": ("15817047", "check-ups-und-pakete"),        # „Check-ups und Pakete“ (ex Gesundheits-Check-up)
    "labor": ("17491181", "laboruntersuchungen"),            # „Laboruntersuchungen“ (neu)
    "oxy": ("8997982", "oxyvenierung"),                      # Oxyvenierungstherapie, privat online
    "farblaser": ("8997983", "farblaser"),                   # Farblasertherapie, privat online
}
# Link zum Gutschein-Shop, sobald er eingerichtet ist. None = Knopf "in Kürze".
# Gutscheinkauf über Stripe Payment Links (CoCo, 30.11.2026). Ein Link je Wert, "500" = Wunschbetrag, frei wählbar ab 50 € (CoCo 07.12.2026; Schlüssel bleibt "500").
# None = Platzhalter, Button führt zum Hinweis "startet in Kürze". Anleitung: Artefakte/09 Website/Gutscheine – Stripe Payment Links einrichten.md
# Alle vier Links LIVE seit 10.12.2026 (CoCo). Weiterleitung nach Kauf vorerst auf die Vorschau, vor Go-live auf umi-stuttgart.de (Stripe-Thread).
# build.py --live ignoriert Links mit "/test_" (dann Platzhalter statt Testkasse).
GUTSCHEIN_LINKS = {
    "150": "https://buy.stripe.com/9B67sK5OF3Uc4WwfXm6kg02",  # LIVE 10.12.2026
    "300": "https://buy.stripe.com/6oUdR86SJ9ewdt2fXm6kg03",  # LIVE 10.12.2026
    "450": "https://buy.stripe.com/4gM4gy90R2Q89cMaD26kg04",  # LIVE 10.12.2026
    "500": "https://buy.stripe.com/aFa14m2Ct3Uc88I3aA6kg01",  # LIVE seit 10.12.2026 (plink_1UlBZJ…), Wunschbetrag 50–10.000 €, Vorschlag 100 €
}
# CoCo 20.12.2026: Mails bleiben Entwürfe, Team verschickt mehrmals täglich (Vorschlag, Freigabe offen)
GUTSCHEIN_LIEFERZEIT = "meist innerhalb weniger Stunden, spätestens nach 24 Stunden"  # CoCo 21.12.2026 freigegeben

# ------------------------------------------------------------ Cookie-Banner und Statistik (Google Consent Mode v2)
# Container-ID des Google Tag Managers, z. B. "GTM-ABC1234". None = kein Banner, kein Consent-Skript, kein Fußlink
# „Cookie-Einstellungen“; die erzeugten Seiten sind dann genau so wie ohne diese Funktion.
# Mit der ID schaltet die Datenschutzerklärung Abschnitt 3 automatisch auf den Text zu Tag Manager, GA4 und Google Ads
# um (seiten_dach.py, datenschutz_cookies()). Vorher im Tag Manager und in GA4 einstellen, was dort zugesagt wird.
# Zum lokalen Testen nicht hier eintragen, sondern: UMI_GTM_ID=GTM-TEST123 python3 _quelle/build.py
GTM_ID = "GTM-PZ7WZT5S"  # Container der Praxis, weiter genutzt (Patric 10.12.2026)
# Fassung der Einwilligung. Um 1 erhöhen, wenn sich Zwecke oder Dienste ändern: dann fragt der Banner alle neu.
# Unabhängig davon fragt er nach 12 Monaten neu.
CONSENT_VERSION = 1
# "basic": Tag Manager lädt erst nach Zustimmung zu Statistik oder Marketing, vorher keine Anfrage an Google (Empfehlung).
# "advanced": Tag Manager lädt sofort, Google erhält vor der Wahl cookielose Signale. Nur nach Rücksprache Datenschutz.
CONSENT_MODUS = "basic"
# Aufbewahrung der GA4-Daten in Monaten. Steht so in der Datenschutzerklärung (Abschnitt 3.3) und muss
# mit der Einstellung in GA4 übereinstimmen (Verwaltung > Datenerfassung > Datenaufbewahrung: 2 oder 14 Monate).
GA4_AUFBEWAHRUNG_MONATE = 14

# ------------------------------------------------------------ Sprachen
# Übersetzte Seiten (Englisch unter /en/, Texte in _quelle/uebersetzung_en.txt, Technik in sprachen.py).
# In der Vorschau sind alle Sprachen sichtbar. Live (--live) erscheint eine Sprache erst, wenn sie hier steht,
# also nach Freigabe durch CoCo, z. B. SPRACHEN_LIVE = ["en"].
SPRACHEN_LIVE = ["en", "fr", "it", "tr", "ru", "ar", "zh"]

# ------------------------------------------------------------ Preise
# None = Platzhalter "ab … €" auf der Website. Werte als Text eintragen,
# z. B. "449 €" oder "ca. 1.900 €".
# ------------------------------------------------------------ Neues Preismodell (Numbers „Pakete Uebersicht“, CoCo final 07.12.2026)
# Paket -> (Gesamtpreis ca., davon Labor ca.). Anzeige: Gesamtpreis, darunter „(davon Labor ca. …)“ (CoCo 07.12.2026).
# Auf der Vorschau eingeschaltet am 07.12.2026 (CoCo: „Willst du das auf der Website alles anpassen?“).
PREISMODELL_NEU = True
# Gerundete Paketpreise laut Numbers-Spalte „Summe gerundet für Website“ (CoCo 10.12.2026)
PAKET_PREISE_NEU = {
    "UMI Kompass Start": ("280 €", None),
    "UMI Kompass Plus": ("416 €", "136 €"),
    "UMI Kompass Vital": ("835 €", "555 €"),  # Vitalprofil neu kalkuliert mit B-Komplex bioverfügbar 554,97 € (CoCo 28.12.2026, vorher 910/631)
    "UMI Neustart": ("5.065 €", "555 €"),  # Vitalprofil neu (CoCo 28.12.2026, vorher 5.140)
    "INUSpherese": ("2.575 €", None),  # Einstieg mit 1 Behandlung, Aufklärung 185 € kommt bei der Erstbehandlung dazu (CoCo 17.12.2026)
    "INUSpherese +": ("5.710 €", None),
    "INUSpherese ++": ("8.990 €", None),
    "Nährstoff-Kompass": ("560 €", "335 €"),
    "Energie-Kompass": ("913 €", "688 €"),
    "Umwelt-Kompass": ("225 € zzgl. Labor", "ab 63 €, je nach Fragestellung"),
    "Longevity Kompass": ("782 €", "442 €"),
    "Longevity Kompass Plus": ("865 €", "525 €"),  # Zellprofil Plus mit Schwermetallprofil Vollblut 82,47 € = 524,86 € (CoCo 28.12.2026, vorher 906/566)
    "Darm-Balance": ("556 €", "222 €"),
    "Stress-Neustart": ("916 €", "527 €"),
    "Longevity Aufbruch": ("1.840 €", "525 €"),  # Zellprofil Plus neu (CoCo 28.12.2026, vorher 1.880)
    "Longevity 365": ("22.650 €", "1.050 €"),  # 2 × Zellprofil Plus neu je −40,87 € (CoCo 28.12.2026, vorher 22.730/1.131)  # 3 × H.E.L.P. je 200 € günstiger (CoCo 19.12., vorher 23.330)
}

# Zusatz unter dem Paketpreis (CoCo 17.12.2026)
PAKET_PREIS_ZUSATZ = {
    "INUSpherese": "zzgl. Aufklärungsgespräch ca. 185 € nur vor der ersten Behandlung",
}

PREISE = {
    # UMI Medizin
    # INUSpherese (CoCo 07.12.2026): Aufklärungsgespräch 185 €, zwei Behandlungen innerhalb von 3–4 Tagen 5.150 €, Folgebehandlungen je 2.575 €
    "inus_aufklaerung": "185 €",
    # Einstieg seit 17.12.2026 (CoCo): 1 Behandlung 2.575 €, Aufklärungsgespräch 185 € nur bei der Erstbehandlung; Zeile "zwei Behandlungen 5.150 €" entfällt
    "apherese_programm": "2.575 €",
    "apherese_sitzung": "2.575 €",
    # H.E.L.P.-Apherese ab Anfang 2027 (CoCo 09.12.2026): Aufklärungsgespräch 185 €, je Sitzung 2.050 €, zwei Sitzungen inkl. Aufklärung 4.285 €; seit 19.12.2026 (CoCo) je Sitzung 1.850 €, zwei Sitzungen inkl. Aufklärung 3.885 €
    "help_aufklaerung": "185 €",
    "help_programm": "3.885 €",
    "help_sitzung": "1.850 €",
    "energie_check": "913 €",
    "kur_hyperthermie": "350 € je Sitzung",
    "kur_oxyvenierung": "810 €",
    "kur_farblaser": "1.290 €",
    "hyperthermie_sitzung": "350 €",
    "oxyvenierung_sitzung": "65 €",
    "farblaser_sitzung": "105 €",
    "erstgespraech": None,
    # UMI Longevity
    "longevity_check": "782 €",
    "nad_infusion": "349 €",
    "infusion_ab": "55 €",
    "darm_infusion": "109 €",
    "supplement_analyse": "560 €",
    "pflanzen_60": "89 €",
    "pflanzen_45": "69 €",
    "pflanzen_30": "49 €",
    "pflanzen_check": "49 €",
    "apherese_reset": None,
    "longevity_check_plus": "865 €",
    # Pakete laut "Pakete Uebersicht" (CoCo, 29.11.2026), Preise folgen
    "paket_gesundheitscheck": "280 €",
    "paket_gesundheitscheck_plus": "416 €",
    "paket_umweltcheck": "225 € zzgl. Labor je nach Fragestellung",
    # PFAS-Test (Entwurf 15.12.2026, NICHT freigegeben): Labor Ayus 304,50 € (38 PFAS, 2 ml Serum) + GOÄ 1, 250, 3
    "pfas_test": "340 €",
    "pfas_labor": "305 €",
    "pfas_umwelt_kompass": "530 €",
    "paket_gesundheits_reset": "5.065 €",
    "paket_darm_reset": "556 €",
    "paket_stress": "916 €",
    "paket_inus_plus": "5.710 €",
    "paket_inus_plus_plus": "8.990 €",
    "paket_help": "3.885 €",  # 185 Aufklärung + 2 × 1.850 (CoCo 23.12., vorher 3 Sitzungen 5.735 €)
    "paket_longevity_package": "1.840 €",
    "paket_gesundheitscheck_vital": "835 €",
    "paket_longevity_jahr": "22.650 €",
}

# Infusionsmenü (CoCo, 19.11.): ein Preis je Infusion, inkl. kurzem ärztlichem Gespräch.
# None = Platzhalter "… €". Auf der Website mit "ca.".
INFUSIONSPREISE = {
    "winter": "79 €", "winter_plus": "169 €", "myers": "139 €",
    "recharge": "79 €", "recharge_plus": "139 €", "recharge_premium": "169 €",
    "sport": "55 €", "sport_plus": "135 €", "night_out": "60 €",
    "longevity": "139 €", "longevity_plus": "179 €", "longevity_premium": "219 €",
    "glow": "55 €", "glow_plus": "185 €", "mito": "109 €", "mito_plus": "239 €",
    "nad": "349 €",
}

# ------------------------------------------------------------ Weiterleitungen
# (alte Adresse, neue Adresse) – als 301 in .htaccess und als Weiterleitungsseite
# Apherese Reset vorerst ausgeblendet (CoCo 08.12.2026, Wiedervorlage 22.12.2026). True = wieder sichtbar.
APHERESE_RESET_AKTIV = False

WEITERLEITUNGEN = [
    ("leistungen", "medizin/"),
    ("medizin/apherese-programm", "inuspherese-zentrum-stuttgart/#pakete"),
    # Ziele der laufenden Google-Ads-Anzeigen (Stand 2026-12-07)
    ("inuspherese-lp", "inuspherese-zentrum-stuttgart/"),
    ("hyperthermie", "ganzkoerperhyperthermie/"),
    ("alzheimer-demenz_lp", "inuspherese-zentrum-stuttgart/"),  # alte Ads-Landingpage -> INUSpherese (Patric 10.12.2026, ersetzt Startseite)
]

# ------------------------------------------------------------ Fotos (CoCo, Ordner "09 Website/Bilder fuer Website", 29.11.2026)
# Seite -> (Datei in assets/img/fotos, Alternativtext). Ersetzt die Bildmarke rechts im Kopfbereich.
FOTOS = {
    "medizin": ("arztgespraech.jpg", "Ärztliches Gespräch am Schreibtisch"),
    "medizin/kinder": ("kinder.jpg", "Zwei Kinder liegen entspannt im Gras"),
    "ganzheitliche-sprechstunde": ("puls.jpg", "Ärztin fühlt den Puls am Handgelenk"),
    "internistische-sprechstunde": ("ekg.jpg", "EKG-Kurve auf Papier"),
    "umweltmedizin": ("baum.jpg", "Einzelner Baum im Morgenlicht"),
    "darmgesundheit": ("darm.jpg", "Hände formen ein Herz auf dem Bauch"),
    "sub-health-syndrom": ("muede.jpg", "Erschöpfte Frau liegt im Bett"),
    "long-covid-sprechstunde": ("haende.jpg", "Zwei Hände halten sich"),
    "inuspherese-zentrum-stuttgart": ("inuspherese-behandlung.jpg", "Patientin entspannt während einer Apherese-Behandlung"),
    "medizin/help-apherese": ("praxis-apherese-raum-help.jpg", "Behandlungsraum für Apherese bei UMI Stuttgart"),
    "energie-check": ("erschoepft.jpg", "Müder Mann fasst sich an die Stirn"),
    "medizin/regenerationskuren": ("praxis-hyperthermie-liege.jpg", "Hyperthermie-Liege in der Praxis"),
    "ganzkoerperhyperthermie": ("hyperthermie.jpg", "Liege für die Ganzkörperhyperthermie"),
    "labordiagnostik": ("labor-mikroskop.jpg", "Mikroskop im Labor"),
    "longevity": ("longevity-weite.jpg", "Frau steht mit ausgebreiteten Armen in der Natur"),
    "longevity/check": ("entspannt.jpg", "Entspannte Frau auf dem Sofa"),
    "longevity/infusionen": ("infusion.jpg", "Frau im Bademantel entspannt bei einer Infusion"),
    "longevity/nad-infusion": ("wohlfuehlen.jpg", "Frau entspannt sich mit einer Tasse Tee"),
    "longevity/regenerationskuren": ("hyperthermie.jpg", "Liege für die Ganzkörperhyperthermie"),
    "longevity/supplement-analyse": ("aerztin-notizen.jpg", "Ärztin notiert Werte auf einem Klemmbrett"),
    "longevity/apherese-reset": ("inuspherese-filter.jpg", "Filter für die INUSpherese"),
    "ueber-uns": ("praxis-besprechung.jpg", "Patientenwartezimmer in der Praxis"),
    "ihr-besuch": ("praxis-flur.jpg", "Heller Flur mit Bildern in der Praxis"),
    "karriere-stellenangebote-jobs": ("praxis-inuspherese-raum.jpg", "Behandlungsraum für Apherese bei UMI Stuttgart"),
}


# Fotoband über die volle Breite (Redesign): Seite -> (Datei in assets/img/fotos, Alt-Text).
# Wird nach dem ersten Inhaltsabschnitt eingefügt.
BILDBAND = {
    "medizin": ("band-sprechzimmer-1.jpg", "Sprechzimmer der Praxis UMI Stuttgart"),
    "internistische-sprechstunde": ("band-sprechzimmer-2.jpg", "Untersuchungszimmer mit Liege"),
    "ganzheitliche-sprechstunde": ("band-besprechung.jpg", "Besprechungsecke mit Orchidee"),
    "inuspherese-zentrum-stuttgart": ("band-inuspherese-raum.jpg", "Behandlungsraum für die INUSpherese mit Liegesesseln"),
    "ganzkoerperhyperthermie": ("band-hyperthermie.jpg", "Liege für die Ganzkörperhyperthermie"),
    "medizin/regenerationskuren": ("band-hyperthermie.jpg", "Liege für die Ganzkörperhyperthermie"),
    "longevity": ("band-besprechung.jpg", "Besprechungsecke mit Orchidee"),
    "longevity/check": ("band-sprechzimmer-1.jpg", "Sprechzimmer der Praxis UMI Stuttgart"),
    "longevity/regenerationskuren": ("band-hyperthermie.jpg", "Liege für die Ganzkörperhyperthermie"),
    "ueber-uns": ("band-empfang.jpg", "Schild Umweltmedizinisches Institut Stuttgart am Empfang"),
    "ihr-besuch": ("band-flur.jpg", "Heller Flur mit Bildern und Sesseln"),
    "karriere-stellenangebote-jobs": ("band-inuspherese-raum.jpg", "Behandlungsraum für die INUSpherese"),
}

if not APHERESE_RESET_AKTIV:
    WEITERLEITUNGEN.append(("longevity/apherese-reset", "longevity/"))

# Kleiner Gutschein-Hinweis unten rechts (CoCo 12.12.2026): erscheint nach einigen Sekunden oder beim Scrollen,
# einmal pro Besuch, nur deutsche Seiten, nicht auf INUSpherese/H.E.L.P. und Gutschein-/Rechtsseiten.
# Läuft am Tag "bis" automatisch aus (Prüfung im Browser, auch ohne neuen Bau). None = aus.
GUTSCHEIN_HINWEIS = {
    "live": True,  # CoCo Live-Freigabe 12.12.2026
    "bis": "2026-12-24",
    "titel": "Gutscheine zu Weihnachten",
    "text": "Auch last minute: Gutschein direkt nach dem Kauf ausdrucken.",
    "knopf": "Gutschein auswählen",
    "ohne": ("inuspherese-zentrum-stuttgart", "inuspherese-lp", "medizin/help-apherese", "medizin/apherese-programm",
             "longevity/apherese-reset", "gutscheine", "gutscheine/danke", "gutscheine/wunschbetrag", "gutscheinbedingungen",
             "widerruf", "einloesen", "impressum", "datenschutzerklaerung-umi-stuttgart-gmbh", "404"),
}

# Schließzeit-Hinweis (CoCo 19.12.2026): schmale Leiste ganz oben auf jeder Seite, alle Sprachen.
# Verschwindet am Tag "bis" von selbst (Prüfung beim Bau und im Browser). None = aus.
SCHLIESSZEIT_HINWEIS = {
    "live": True,  # CoCo Live-Freigabe 19.12.2026
    "bis": "2027-01-01T18:00:00+01:00",  # CoCo 01.01.2027: Leiste schon am 01.01. ab 18:00 Uhr weg (vorher 2027-01-04)
    "text": {
        "de": "Unsere Praxis ist vom 24. Dezember bis einschließlich 3. Januar geschlossen. Ab 4. Januar sind wir wieder für Sie da. In dringenden Fällen: ärztlicher Bereitschaftsdienst {tel}.",
        "en": "Our clinic is closed from 24 December to 3 January inclusive. We are back for you from 4 January. Urgent cases: medical on-call service {tel}.",
        "fr": "Le cabinet est fermé du 24 décembre au 3 janvier inclus. Nous sommes de nouveau là pour vous à partir du 4 janvier. En cas d’urgence : service médical de garde {tel}.",
        "it": "Lo studio è chiuso dal 24 dicembre al 3 gennaio compreso. Dal 4 gennaio siamo di nuovo a vostra disposizione. Per i casi urgenti: guardia medica {tel}.",
        "tr": "Muayenehanemiz 24 Aralık ile 3 Ocak (dahil) arasında kapalıdır. 4 Ocak’tan itibaren yeniden hizmetinizdeyiz. Acil durumlarda: nöbetçi doktor hizmeti {tel}.",
        "ru": "Наша практика закрыта с 24 декабря по 3 января включительно. С 4 января мы снова к вашим услугам. В срочных случаях: дежурная врачебная служба {tel}.",
        "ar": "العيادة مغلقة من 24 ديسمبر حتى 3 يناير ضمناً. نعود لخدمتكم اعتباراً من 4 يناير. في الحالات العاجلة: خدمة الطبيب المناوب {tel}.",
        "zh": "本诊所12月24日至1月3日（含）休息，1月4日起恢复接诊。紧急情况请拨打医疗值班服务电话 {tel}。",
    },
}

# Info-Abend INUSpherese (CoCo 27.12.2026): Anmeldeformular statt E-Mail-Link, kleines Popup auf der Startseite.
# Formular schickt über /formular/infoabend.php an info@ (Termin dort auch ändern!). Vorschau zeigt alles,
# der Live-Bau nur, was hier auf live steht. Popup: ab "ab" (3 Wochen vorher), endet zum Beginn ("schluss").
# Ergänzt das INFOABEND oben (Datum/Anzeige stehen dort).
INFOABEND.update({
    "schluss": "2027-01-26T17:00",
    "endpoint": "formular/infoabend.php",
    "max_personen": 6,
    "formular_live": True,  # CoCo Live-Freigabe 27.12.2026
    "popup": {
        "live": True,  # CoCo Live-Freigabe 27.12.2026 (zeigt sich erst ab "ab")
        "ab": "2027-01-05",
        "titel": "Kostenloser Info-Abend",
        "text": "INUSpherese® verstehen: Dienstag, 26. Januar, 17 Uhr in unserer Praxis. Vortrag und Zeit für Ihre Fragen. Nur mit Anmeldung.",
        "knopf": "Jetzt anmelden",
    },
})

# Newsletter ohne externes Tool (CoCo 10.12./27.12.2026): Anmeldung mit Bestätigungsklick (Double-Opt-in),
# Nachweis als Mail an newsletter@. Text identisch mit NL_EINWILLIGUNG in formular/_gemeinsam.php halten.
NEWSLETTER = {
    "live": True,  # CoCo Live-Freigabe 27.12.2026
    "endpoint": "formular/newsletter.php",
    "abmelden": "formular/newsletter-abmelden.php",
}
NEWSLETTER_EINWILLIGUNG = ("Ja, ich möchte den Newsletter von UMI Stuttgart per E-Mail erhalten (Neuigkeiten aus der Praxis, "
                           "Veranstaltungen und Gesundheitswissen, höchstens einmal im Monat). Die Einwilligung kann ich jederzeit widerrufen.")

# Wissensbereich: Seiten, die LIVE gehen (CoCo 29.12.2026: PFAS im Blut mit Preis, Brain Fog, Meldung Infoabend 26.1.).
# Alles andere aus seiten_wissen / seiten_entwurf_mecfs bleibt NUR VORSCHAU (Apherese weltweit wartet auf den Anwalt,
# Long COVID/ME/CFS samt Meldungen auf Nam und Anwalt). Menü „Wissen“, Übersicht und Aktuelles zeigen live nur diese Seiten.
WISSEN_LIVE = [
    "umweltmedizin/pfas-im-blut",
    "brain-fog-erschoepfung",
    "apherese-weltweit",  # CoCo 29.12.2026 ausdrücklich live freigegeben (Anwaltsfragen 53 ff./92 bleiben offen)
    "aktuelles/2027-01-infoabend-inuspherese",
    "aktuelles",
    "wissen",
    "me-cfs-sprechstunde",  # CoCo 29.12.2026 live freigegeben (Nam hat noch nicht gelesen), nur Deutsch
    "aktuelles/2026-12-me-cfs-sprechstunde",  # CoCo 29.12.2026 („Alles andere stellen wir dann live“), ohne Ratgeber-Link
    "aktuelles/2026-12-leitlinie-long-post-covid",  # dto.
]

# Patienten aus dem Ausland (Entwurf 01.01.2027, Thread „Englische Seite für Auslandspatienten aufbauen“):
# Seite /internationale-patienten/ und /en/international-patients/, Anfahrt auf /ihr-besuch/, FAQ „Rechnung in
# anderer Sprache“ auf /kosten/, neuer Sprachhinweis (Rechnungen auf Wunsch in anderen Sprachen).
# False = nur Vorschau, der Live-Bau bleibt wie vorher. Erst nach CoCos Ja auf True setzen.
AUSLAND = {"live": True}  # CoCo OK 02.01.2027 („die englische Seite und Anfahrt ist so ok!“)
FOTOS["internationale-patienten"] = ("praxis-empfang-schild.jpg", "Schild Umweltmedizinisches Institut Stuttgart am Empfang")

# Vereinfachung für die Personas (Website-Check 02.01.2027): Start, Medizin, Longevity, Infusionen, Kosten, Klartext zu Paketnamen.
# CoCo 02.01.2027: in der Vorschau umsetzen. Live erst nach ihrer ausdrücklichen Freigabe auf True setzen.
VEREINFACHUNG = {"live": False}
