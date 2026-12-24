"""ENTWURF (20.12.2026, Thread „Teamseiten und Wikidata für KI-Suche vorschlagen“): eigene Profilseiten für
Ärztin und Team (Namrata Kafle, Michaela Gusic, Evelyn Gentsch, Bini Göller), für KI-Suchen und Google (E-E-A-T).

NUR VORSCHAU, auch bei Deploys aus anderen Threads (CoCo 20.12.): Die Seiten stehen in seiten.NUR_VORSCHAU,
der Live-Bau erzeugt sie nicht und löscht ihre Ordner (rahmen.main). Die Links von „Über uns“ und den
Team-Kacheln sind nur in der Vorschau aktiv (rahmen.LIVE) und in rahmen.nur_de() eingepackt, die
Sprachfassungen bleiben unverändert. Gelb markiert = Angabe fehlt noch, vor Freigabe vom Team ergänzen.
Freigabe: CoCo; danach Wächter entfernen (seiten.py, seiten_dach.team, bausteine.team_mini).
"""
import config as C
from rahmen import Page, a, book, tel
from bausteine import liste, a_img

UEBER = [("ueber-uns/", "Über uns")]

STIL = ('<style>.luecke{background:#fff3b0;color:#5a4300;border-radius:4px;padding:1px 6px;font-style:normal}'
        '.tm-profil{display:grid;grid-template-columns:minmax(220px,340px) 1fr;gap:48px;align-items:start}'
        '.tm-profil .tm-foto img{width:100%;height:auto;border-radius:var(--radius);border:1px solid var(--flax)}'
        '.tm-profil .tm-foto .zitat{margin:16px 0 0;font-size:15px;line-height:1.55;color:var(--slate-deep)}.tm-profil h2{margin-top:0}.tm-profil .box{margin-top:24px}'
        '@media(max-width:760px){.tm-profil{grid-template-columns:1fr;gap:24px}.tm-profil .tm-foto{max-width:280px}}</style>')

HINWEIS = ('<section class="tight"><div class="wrap"><div class="hint"><p><b>Entwurf in der Vorschau.</b> '
           'Diese Seite ist noch nicht freigegeben und erscheint nicht auf umi-stuttgart.de. '
           '<span class="luecke">Gelb markiert</span> sind Angaben, die noch fehlen oder bestätigt werden müssen.</p></div></div></section>')


def luecke(text):
    # Stil auch inline, damit die Markierung außerhalb der Profilseiten (Über uns, Vorschau) gelb bleibt
    return f'<em class="luecke" style="background:#fff3b0;color:#5a4300;border-radius:4px;padding:1px 6px;font-style:normal">{text}</em>'


# Je Person: Pfad, Name, Rolle, Foto, Einleitung, Schwerpunkte, Werdegang, Qualifikationen, Sprachen,
# Persönliches, Seiten, auf denen man sie trifft, Schema-Daten (nur bestätigte Angaben!)
PERSONEN = {
    "kafle": dict(
        pfad="ueber-uns/namrata-kafle", name="Namrata Kafle", rolle="Ärztliche Leitung, Ärztin, Innere Medizin",
        foto="team-namrata-kafle.jpg",
        titel="Namrata Kafle – Ärztin, Ärztliche Leitung | UMI Stuttgart",
        desc="Namrata Kafle leitet die ärztliche Arbeit bei UMI Stuttgart in Vaihingen: Innere Medizin, Check-ups, Umweltmedizin und ärztliche Begleitung der Apherese. Werdegang und Schwerpunkte.",
        # Rückmeldung Nam 23.12.2026 (über CoCo). Facharztweiterbildung abgeschlossen, Prüfung steht aus:
        # deshalb nirgends „Fachärztin“ oder „Ärztin für Innere Medizin“ (Facharztbezeichnung).
        intro=("Namrata Kafle leitet die ärztliche Arbeit bei UMI Stuttgart. Sie führt die Erstgespräche, Check-ups und Befundgespräche, "
               "entscheidet über Diagnostik und Behandlung und ist bei jeder Apherese im Haus. Ihr Hintergrund ist die Innere Medizin, "
               "mit Erfahrung in der Notaufnahme und auf der Intensivstation. Bei UMI ist sie seit Oktober 2024, seit Februar 2026 als Ärztliche Leitung."),
        schwerpunkte=["Innere Medizin und internistische Check-ups (UMI Kompass)",
                      "Umweltmedizinische Abklärung: Belastungen in Blut, Urin oder Eluat",
                      "Ärztliche Verantwortung für INUSpherese® und H.E.L.P.-Apherese",
                      "Ganzkörperhyperthermie",
                      "Infusionstherapie und ärztliches Gespräch vor jeder Infusion",
                      "Longevity-Sprechstunde und Befundgespräche"],
        werdegang=["2011 MBBS (Medizinstudium), Shahjalal University, Bangladesch",
                   "2017 Berufserlaubnis Sachsen-Anhalt",
                   "2017 bis 2022 Assistenzärztin Innere Medizin, AMEOS Klinikum",
                   "2019 Approbation in Deutschland",
                   "2022 bis 2023 Assistenzärztin Innere Medizin und Endokrinologie, RKH Bietigheim-Bissingen",
                   "2023 Ärztin in der Zentralen Notaufnahme, Innere Medizin, Klinikum Heidenheim",
                   "2023 bis 2024 Assistenzärztin auf der Intensivstation, Filderklinik",
                   "seit Oktober 2024 bei UMI Stuttgart",
                   "seit Februar 2026 Ärztliche Leitung"],
        quali=["Erfahrung in Notfall- und Intensivmedizin",
               "Schulungen INUSpherese® und Ganzkörperhyperthermie, Geräteeinweisung H.E.L.P.-Apherese",
               "Sub-Health-Coach",
               "Botox- und Hyaluron-Unterspritzung: 2025",
               "Mitglied der Landesärztekammer Baden-Württemberg"],
        sprachen="Deutsch, Englisch, Nepali",
        persoenlich=("Mir ist es besonders wichtig, meinen Patientinnen und Patienten mit Empathie, Respekt und Wertschätzung zu begegnen. "
                     "Ich möchte, dass sie sich ernst genommen, verstanden und gut aufgehoben fühlen. Dabei lege ich großen Wert auf eine "
                     "vertrauensvolle Kommunikation, eine individuelle Betreuung und darauf, die bestmögliche Behandlung für jeden einzelnen "
                     "Patienten zu ermöglichen."),
        zitat_unter_foto=True,
        seiten=[("internistische-sprechstunde/", "Internistische Sprechstunde"), ("umweltmedizin/", "Umweltmedizin"),
                ("inuspherese-zentrum-stuttgart/", "INUSpherese®-Zentrum"), ("longevity/", "UMI Longevity")],
        knows=["Innere Medizin", "Notfallmedizin", "Intensivmedizin", "Umweltmedizin", "Apherese", "INUSpherese",
               "H.E.L.P.-Apherese", "Ganzkörperhyperthermie", "Infusionstherapie", "Präventivmedizin"],
        credential=[("MBBS (Bachelor of Medicine, Bachelor of Surgery), Shahjalal University", "2011"),
                    ("Approbation als Ärztin", "2019")],
        sprachen_ld=["de", "en", "ne"],
        arzt=True),
    "gusic": dict(
        pfad="ueber-uns/michaela-gusic", name="Michaela Gusic",
        rolle="Leitung INUSpherese-Zentrum, examinierte Krankenschwester, Fachrichtung Nephrologie",
        foto="team-michaela-gusic.jpg",
        titel="Michaela Gusic – Leitung INUSpherese®-Zentrum | UMI Stuttgart",
        desc="Michaela Gusic leitet das INUSpherese®-Zentrum von UMI Stuttgart: examinierte Krankenschwester mit über 25 Jahren Erfahrung in Dialyse und Nephrologie.",
        intro=("Michaela Gusic leitet unser INUSpherese®-Zentrum. Sie ist seit 1998 examinierte Krankenschwester und hat den größten Teil "
               "ihres Berufslebens in der Dialyse verbracht, zuletzt als Leitung einer Dialysestation am Klinikum Stuttgart. "
               "Bei der Apherese bereitet sie die Behandlung vor, legt den Zugang, überwacht Gerät und Kreislauf und ist die ganze Zeit bei Ihnen."),
        schwerpunkte=["Durchführung und Überwachung von INUSpherese® und H.E.L.P.-Apherese",
                      "Gefäßzugänge und Infusionen",
                      "Betreuung am Behandlungstag, von der Vorbereitung bis zur Heimfahrt",
                      "Abläufe, Medizinprodukte und Notfallplan der Praxis",
                      "Qualitätsmanagement"],
        werdegang=["1998 examinierte Krankenschwester",
                   "1998 Dialyse, Klinikum Stuttgart",
                   "2017 Leitung Dialysestation, Klinikum Stuttgart",
                   "seit 2021 zertifizierte Qualitätsmanagement-Beauftragte",
                   "seit " + luecke("Jahr") + " Leitung INUSpherese®-Zentrum bei UMI Stuttgart"],
        quali=["Zertifizierte Qualitätsmanagement-Beauftragte (seit 2021)",
               luecke("Fachweiterbildung Nephrologie? bitte bestätigen (bisher: Fachrichtung Nephrologie)"),
               luecke("Herstellerschulungen INUSpherese® / H.E.L.P., Jahr?")],
        sprachen=luecke("z. B. Deutsch, Kroatisch, Englisch – bitte bestätigen"),
        persoenlich=luecke("Ein Satz in eigenen Worten, z. B. was Patientinnen und Patienten am Behandlungstag wissen sollten"),
        seiten=[("inuspherese-zentrum-stuttgart/", "INUSpherese®-Zentrum"), ("medizin/help-apherese/", "H.E.L.P.-Apherese"),
                ("longevity/infusionen/", "Infusionsmenü")],
        knows=["Apherese", "INUSpherese", "Dialyse", "Nephrologie", "Qualitätsmanagement"],
        credential=[("Examinierte Krankenschwester", "1998"), ("Qualitätsmanagement-Beauftragte", "2021")],
        arzt=False),
    "gentsch": dict(
        pfad="ueber-uns/evelyn-gentsch", name="Evelyn Gentsch",
        rolle="Examinierte Kinderkrankenschwester, Phytopraktikerin",
        foto="team-evelyn-gentsch.jpg",
        titel="Evelyn Gentsch – Examinierte Kinderkrankenschwester, Phytopraktikerin | UMI Stuttgart",
        desc="Evelyn Gentsch betreut bei UMI Stuttgart Infusionen und Apherese und berät als Phytopraktikerin zu Heilpflanzen. Werdegang mit Kinderdialyse am Universitätsklinikum Tübingen.",
        intro=("Evelyn Gentsch ist seit 1999 examinierte Kinderkrankenschwester, mit Stationen in der Kinderchirurgie und der Kinderdialyse "
               "am Universitätsklinikum Tübingen. Bei UMI Stuttgart betreut sie Patientinnen und Patienten bei Infusionen und Apherese "
               "und ist für die Hygiene der Praxis zuständig. Als Phytopraktikerin berät sie außerdem zu Heilpflanzen im Alltag."),
        schwerpunkte=["Betreuung bei Infusionen und Apherese",
                      "Hygiene der Praxis",
                      "Beratung zu Heilpflanzen und Phytotherapie im Alltag (Pflanzenwissen)",
                      "Blutentnahmen und Vorbereitung der Diagnostik"],
        werdegang=["1999 examinierte Kinderkrankenschwester",
                   "2001 Kinderchirurgie, Schwäbisch Hall",
                   "2004 Kinderdialyse, Universitätsklinikum Tübingen",
                   "2019 Hausarztpraxis Herrenberg",
                   "2025 Ausbildung Heilpflanzenkunde und Phytotherapie " + luecke("Schule/Anbieter ergänzen"),
                   "seit " + luecke("Jahr") + " bei UMI Stuttgart"],
        quali=["Examinierte Kinderkrankenschwester (1999)",
               "Phytopraktikerin (Ausbildung Heilpflanzenkunde und Phytotherapie, 2025)",
               luecke("Weitere Fortbildungen, z. B. Hygiene, Dialyse?")],
        sprachen=luecke("z. B. Deutsch, Englisch – bitte bestätigen"),
        persoenlich=luecke("Ein Satz in eigenen Worten, z. B. welche Heilpflanze sie am liebsten empfiehlt und warum"),
        seiten=[("longevity/pflanzenwissen/", "Pflanzenwissen"), ("longevity/infusionen/", "Infusionsmenü"),
                ("inuspherese-zentrum-stuttgart/", "INUSpherese®-Zentrum")],
        knows=["Pflege", "Kinderkrankenpflege", "Dialyse", "Phytotherapie", "Heilpflanzenkunde", "Hygiene"],
        credential=[("Examinierte Kinderkrankenschwester", "1999")],
        arzt=False),
    "goeller": dict(
        pfad="ueber-uns/bini-goeller", name="Bini Göller", rolle="Praxismanagement, Dipl.-Betriebswirtin (FH)",
        foto="team-bini-goeller.jpg",
        titel="Bini Göller – Praxismanagement | UMI Stuttgart",
        desc="Bini Göller ist bei UMI Stuttgart Ihre Ansprechpartnerin für Termine, Kosten, Rechnungen und Gutscheine.",
        intro=("Bini Göller organisiert die Praxis. Wenn Sie anrufen, einen Termin verschieben, eine Frage zu Kosten oder Erstattung haben "
               "oder einen Gutschein einlösen möchten, landen Sie meist bei ihr. Sie ist Diplom-Betriebswirtin und hat vor UMI im Vertrieb "
               "und Controlling großer Unternehmen gearbeitet."),
        schwerpunkte=["Termine und Organisation", "Auskunft zu Kosten, Kostenvoranschlag und Erstattung",
                      "Rechnungen", "Gutscheine"],
        werdegang=["2003 Dipl.-Betriebswirtin (FH), Reutlingen",
                   "Vertrieb und Controlling bei Bosch und der Daimler AG",
                   "2018 Sekretariatsleitung, Institut für Psychoanalyse der DPG Stuttgart",
                   "seit " + luecke("Jahr") + " Praxismanagement bei UMI Stuttgart"],
        quali=["Diplom-Betriebswirtin (FH)"],
        sprachen=luecke("z. B. Deutsch, Englisch – bitte bestätigen"),
        persoenlich=luecke("Vollständiger Vorname für die Seite? (Bini oder ausgeschrieben) und ein Satz in eigenen Worten"),
        seiten=[("terminvereinbarung/", "Termin und Kontakt"), ("kosten/", "Kosten und Erstattung"), ("gutscheine/", "Gutscheine")],
        knows=["Praxismanagement", "Abrechnung", "Organisation"],
        credential=[("Diplom-Betriebswirtin (FH)", "2003")],
        arzt=False),
}


def praxis_ld():
    return {"@type": "MedicalClinic", "@id": C.DOMAIN + "/#praxis", "name": "UMI Stuttgart", "alternateName": C.NAME_LANG,
            "url": C.DOMAIN + "/", "telephone": C.TEL_INTL,
            "address": {"@type": "PostalAddress", "streetAddress": C.STRASSE, "postalCode": C.PLZ,
                        "addressLocality": "Stuttgart", "addressRegion": "Baden-Württemberg", "addressCountry": "DE"}}


def person_ld(p):
    url = f"{C.DOMAIN}/{p['pfad']}/"
    person = {"@type": "Person", "@id": url + "#person", "name": p["name"], "url": url, "jobTitle": p["rolle"],
              "image": f"{C.DOMAIN}/assets/img/{p['foto']}", "worksFor": praxis_ld(), "knowsAbout": p["knows"],
              "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": n, "dateCreated": j} for n, j in p["credential"]]}
    if p.get("sprachen_ld"):
        person["knowsLanguage"] = p["sprachen_ld"]
    lds = [{"@context": "https://schema.org", "@type": "ProfilePage", "url": url, "inLanguage": "de",
            "mainEntity": person}]
    if p["arzt"]:
        lds.append({"@context": "https://schema.org", "@type": "IndividualPhysician", "name": p["name"], "url": url,
                    "image": person["image"], "telephone": C.TEL_INTL, "address": praxis_ld()["address"],
                    "practicesAt": {"@id": C.DOMAIN + "/#praxis"}})
    return lds


def profil(key):
    p = PERSONEN[key]

    def body():
        seiten = " · ".join(a(z, t) for z, t in p["seiten"])
        zitat = f'<p class="zitat"><i>„{p["persoenlich"]}“</i></p>'
        html = f"""{STIL}{'' if key in FREI else HINWEIS}
<section class="hero"><div class="wrap"><div>
{{{{CRUMBS}}}}<span class="eyebrow">Team · UMI Stuttgart</span>
<h1>{p['name']}</h1>
<p class="lead">{p['rolle']}</p></div></div></section>
<section class="bg-white"><div class="wrap"><div class="tm-profil">
<div class="tm-foto"><img src="{a_img(p['foto'])}" alt="{p['name']}, {p['rolle']}" width="480" height="720">{zitat if p.get('zitat_unter_foto') else ''}</div>
<div><h2>Über {p['name'].split()[0]}</h2><p>{p['intro']}</p>
{'' if p.get('zitat_unter_foto') else zitat}
<div class="box"><h3>Schwerpunkte bei UMI</h3>{liste(p['schwerpunkte'])}</div>
<div class="box"><h3>Werdegang</h3>{liste(list(reversed(p['werdegang'])), '')}</div>
<div class="box"><h3>Qualifikationen</h3>{liste(p['quali'], '')}</div>
<div class="box"><h3>Sprachen</h3><p style="margin:0">{p['sprachen']}</p></div>
<p style="margin-top:24px">Hier treffen Sie {p['name'].split()[0]}: {seiten}</p>
<div class="btns" style="margin-top:20px">{book('Termin buchen')}{tel('btn ghost', 'Anrufen: ' + C.TEL)}</div>
<p style="margin-top:24px">{a('ueber-uns/#team', '← Zum ganzen Team')}</p>
</div></div></div></section>"""
        return html, person_ld(p)
    return body


# Freigegeben für live (nur Deutsch): CoCo 24.12.2026 für Namrata Kafle. Die übrigen bleiben NUR VORSCHAU.
FREI = {"kafle"}

_ALLE = {k: Page(p["pfad"], p["titel"], p["desc"], profil(k), nav="ueber", crumbs=UEBER + [(None, p["name"])])
         for k, p in PERSONEN.items()}
LIVE_PAGES = [pg for k, pg in _ALLE.items() if k in FREI]
PAGES = [pg for k, pg in _ALLE.items() if k not in FREI]  # Entwürfe, NUR VORSCHAU

# Name -> Profil-Pfad, für die Vorschau-Links auf „Über uns“ und in den Team-Kacheln
PROFIL = {p["name"]: p["pfad"] + "/" for p in PERSONEN.values()}


def profil_link(name):
    """Vorschau-Link „Zum Profil“ (nur deutsche Vorschau; live und in Sprachfassungen leer)."""
    import rahmen as _r
    if name not in PROFIL:
        return ""
    frei = any(PERSONEN[k]["name"] == name for k in FREI)
    if _r.LIVE and not frei:
        return ""
    if frei:  # freigegeben: Link auch in den Sprachfassungen (CoCo 24.12.2026)
        return f'<p style="margin-top:8px">{a(PROFIL[name], "Zum Profil →")}</p>'
    return _r.nur_de(f'<p style="margin-top:8px">{a(PROFIL[name], "Zum Profil →")}</p>')


def umi_eintrag(name):
    """Vorschau: „seit … bei UMI“ als neuester Werdegang-Eintrag für Über uns (CoCo 23.12.), aus dem Profil übernommen."""
    for p in PERSONEN.values():
        if p["name"] == name:
            neu = [z for z in p["werdegang"] if z.startswith("seit ") and "UMI" in z]
            return neu[-1:] if neu else []
    return []
