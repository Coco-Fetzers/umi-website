"""Paketübersicht nach CoCos Tabelle „Pakete Uebersicht“ (Stand 29.11.2026). Ansprache: Sie.
Preise kommen aus config.PREISE (None = Platzhalter „ab … €“)."""
from rahmen import Page, a, book, tel, price
import config as C
import re
from bausteine import hero, liste, gutschein_hinweis

GKHT = "Ganzkörperhyperthermie"
HRV = "Messung des vegetativen Nervensystems (VNS)"

# (Anker, Überschrift, Einleitung, [(Name, Preis-Schlüssel, Kurzbeschreibung, [Inhalte], Link oder None, Linktext)])
LAB_CHECK_PLUS = ["Großes Blutbild", "Nieren- und Leberwerte", "Natrium, Kalium, Calcium, Magnesium", "Vitamin D",
                  "Cholesterin, HDL, LDL, Triglyceride", "HbA1c (Langzeitzucker)", "hs-CRP", "Ferritin"]
LAB_VITAL_DAZU = ["Lipoprotein(a)", "Vitamine B1, B2, B6, B12 und Folsäure", "Omega-3-Index", "Selen, Zink, Kupfer, Mangan",
                  "Malondialdehyd (MDA) und oxidiertes LDL", "Transferrinsättigung"]
LAB_VITAL = ["alle Werte aus dem UMI Kernprofil"] + LAB_VITAL_DAZU
LAB_ZELL_DAZU = ["HOMA-Index (Insulinresistenz)", "Mitochondrienfunktion", "Coenzym Q10", "Glutathion (oxidiert und reduziert)",
                 "Interleukin-6", "Nitrotyrosin", "Lipidperoxidation und oxidiertes LDL"]
LAB_LONGEVITY = ["alle Werte aus dem UMI Kernprofil"] + LAB_ZELL_DAZU
LAB_ZELL_PLUS = ["alle Werte aus dem UMI Zellprofil", "Schwermetalle"]
S = '<sup class="stern">*</sup>'
INDIVIDUELL = ('<div class="hint" style="margin-top:20px"><p><b>Unsere Pakete sind Vorschläge.</b> Uns stehen rund 500 Laborwerte zur Verfügung. '
               'In der Beratung wählen wir gern auch andere Werte, wenn es medizinisch sinnvoll ist oder Sie es wünschen. Den Umfang besprechen wir mit Ihnen vorab.</p></div>')
GOAE = ('<p class="small muted" style="margin-top:16px">Alle Preise sind Circa-Preise: Wir rechnen nach der Gebührenordnung für Ärzte (GOÄ) ab, '
        'der Betrag richtet sich nach dem tatsächlichen Umfang. Auf Wunsch erhalten Sie vorab einen Kostenvoranschlag.</p>')
LABOR_500 = '<p class="small muted" style="margin:10px 0 0">Rund 500 Laborwerte verfügbar. In der Beratung wählen wir gern auch andere Werte.</p>'
# Laborprofil je Paket (Numbers „UMI Laborprofile“, CoCo 07.12.2026)
PROFIL = {
    "UMI Kompass Plus": "UMI Kernprofil · rund 35 Werte", "UMI Kompass Vital": "UMI Vitalprofil · rund 50 Werte",
    "UMI Neustart": "UMI Vitalprofil · rund 50 Werte", "Longevity Kompass": "UMI Zellprofil · rund 45 Werte",
    "Longevity Kompass Plus": "UMI Zellprofil Plus", "Longevity Aufbruch": "UMI Zellprofil Plus", "Longevity 365": "UMI Zellprofil Plus, 2×",
    "Nährstoff-Kompass": "UMI Fokus Mikronährstoffe", "Energie-Kompass": "UMI Fokus Energie", "Stress-Neustart": "UMI Fokus Stress",
    "Darm-Balance": "UMI Fokus Darm", "Umwelt-Kompass": "UMI Fokus Umwelt",
}
# Hinweis private Krankenversicherung (CoCo 19.12.2026), unter den Kompass-Paketen (Medizin Sie, Longevity du)
PKV_SIE = '<div class="hint" style="margin-top:20px"><p style="margin:0"><b>Private Krankenversicherung:</b> Haben Sie Beschwerden oder gibt es einen medizinischen Anlass, erstatten private Krankenversicherungen viele unserer Diagnostik- und Check-up-Leistungen ganz oder teilweise, je nach Tarif. Gern beraten wir Sie dazu im ersten Gespräch.</p></div>'
PKV_DU = '<div class="note" style="margin-top:20px;max-width:860px"><p style="margin:0"><b>Private Krankenversicherung:</b> Hast du Beschwerden oder gibt es einen medizinischen Anlass, erstatten private Krankenversicherungen viele unserer Diagnostik- und Check-up-Leistungen ganz oder teilweise, je nach Tarif. Gern beraten wir dich dazu im ersten Gespräch.</p></div>'
GOAE_PKV = GOAE.replace('Kostenvoranschlag.</p>', 'Kostenvoranschlag. Haben Sie Beschwerden oder gibt es einen medizinischen Anlass, erstatten private Krankenversicherungen viele unserer Diagnostik- und Check-up-Leistungen ganz oder teilweise, je nach Tarif. Gern beraten wir Sie dazu im ersten Gespräch.</p>')  # CoCo 19.12.2026
# Hinweis Arztgespräch für Neupatienten bei reinen Laborleistungen (CoCo 21.12.2026, freigegeben).
# Nur Neupatienten (noch nie bei UMI), ohne Betrag und ohne GOÄ, nicht für VNS/EKG/Ultraschall, nur vor Ort.
NEUPATIENT_TEXT = ("Vor der ersten Laboruntersuchung ist ein kurzes ärztliches Gespräch vor Ort notwendig. "
                   "In unseren Check-ups und Paketen ist es bereits enthalten.")
# Laufzeit Speziallabore (CoCo 21.12.2026: nur die kurze Form, überall)
LABORDAUER_KURZ = "Für diese Bandbreite arbeiten wir mit Speziallaboren zusammen. Die Ergebnisse liegen deshalb meist nach zwei bis drei Wochen vor."
LABORDAUER_TEXT = LABORDAUER_KURZ
NEUPATIENT = (f'<p class="small muted" style="margin-top:12px"><b>Neupatientinnen und Neupatienten:</b> {NEUPATIENT_TEXT}'
              f'<br><b>Ergebnisse:</b> {LABORDAUER_KURZ}</p>')
NEUPATIENT_BOX = (f'<div class="hint" style="margin-top:16px"><p style="margin:0"><b>Neupatientinnen und Neupatienten:</b> {NEUPATIENT_TEXT}</p>'
                  f'<p style="margin:8px 0 0"><b>Ergebnisse:</b> {LABORDAUER_KURZ}</p></div>')
FUSSNOTE = '<p class="small muted" style="margin-top:8px"><sup>*</sup> verfügbar ab Anfang 2027</p>'
INUS_INF = "2 Begleitinfusionen mit Vitamin C, Glutathion und Vitamin-B-Komplex, eine je Behandlung (im Preis enthalten)"
INUS_INF1 = "1 Begleitinfusion mit Vitamin C, Glutathion und Vitamin-B-Komplex (im Preis enthalten)"
INUS_AUFKL = "Aufklärungsgespräch nur vor der ersten Behandlung, ca. 185&nbsp;€ (nicht im Paketpreis enthalten)"
INUS_AUFKL_IN = "Aufklärungsgespräch vorab (185&nbsp;€, im Paketpreis enthalten)"
HELP_INF2 = "2 Begleitinfusionen mit Vitamin C und Glutathion, eine je Sitzung (im Preis enthalten)"
INUS_ELUAT = "Eluat-Analyse optional, ca. 81&nbsp;€ bis 925&nbsp;€ je nach Umfang (nicht im Paketpreis enthalten)"

# (Anker, Überschrift, Einleitung, [(Name, Preis-Schlüssel, Kurzbeschreibung, [Inhalte], Link oder None, Linktext, [Laborwerte])])
GRUPPEN = [
    ("checks", "Kennenlernen und Gesundheit prüfen",
     "Analyse und Gespräch: Sie erfahren, wo Sie stehen, und besprechen die Ergebnisse mit unserer Ärztin. Aus rund 500 Laborwerten wählen wir die aus, die für Sie sinnvoll sind.", [
        ("UMI Kompass Start", "paket_gesundheitscheck", "Gesundheitscheck mit Arztgespräch und VNS-Analyse. Ohne Labor.",
         ["Ärztliches Gespräch", HRV, "Blutgasanalyse (BGA)" + S, "Befundbesprechung"], "internistische-sprechstunde/#pakete", "Alle drei Stufen vergleichen", []),
        ("UMI Kompass Plus", "paket_gesundheitscheck_plus", "Gesundheitscheck mit UMI Kernprofil, rund 35 Laborwerte.",
         ["Ärztliches Gespräch", HRV, "Labordiagnostik: UMI Kernprofil", "Blutgasanalyse (BGA)" + S, "Befundbesprechung"], "internistische-sprechstunde/#pakete", "Alle drei Stufen vergleichen", LAB_CHECK_PLUS),
        ("UMI Kompass Vital", "paket_gesundheitscheck_vital", "Gesundheitscheck mit UMI Vitalprofil, rund 50 Laborwerte.",
         ["Ärztliches Gespräch", HRV, "Labordiagnostik: UMI Vitalprofil", "Blutgasanalyse (BGA)" + S, "Befundbesprechung"], "internistische-sprechstunde/#pakete", "Alle drei Stufen vergleichen", LAB_VITAL),
        ("Umwelt-Kompass", "paket_umweltcheck", "Umweltbelastung prüfen: Welchen Stoffen bin ich ausgesetzt?",
         ["Ärztliches Gespräch", "Labordiagnostik auf Umweltbelastungen wie Schwermetalle, Schimmel oder Mikroplastik", "Befundbesprechung",
          "Umfang der Diagnostik und Preis richten sich nach Ihren Beschwerden"],
         "umweltmedizin/", "Mehr zur Umweltmedizin", []),
        ("Energie-Kompass", "energie_check", "Ursachen von Energiemangel finden.",
         ["Erstgespräch im Schwerpunkt Erschöpfung und Energie", "Neurostress-Profil", "Zellenergie (Mitochondrien)", "Mikronährstoffe", "Schilddrüse",
          "Befundgespräch mit Therapieplan", f"auf Wunsch {HRV}"], "energie-check/", "Zum Energie-Kompass",
         ["Vitamine und Mineralstoffe", "Omega-3-Index", "Mitochondrienfunktion", "Coenzym Q10", "Schilddrüsenhormone", "Neurostress-Profil (Speichel und Urin)"]),
    ]),
    ("behandlung", "Analyse und Behandlung",
     "Pakete, die Diagnostik, Gespräch und eine Reihe von Behandlungsterminen in einem festen Ablauf bündeln.", [
        ("UMI Neustart", "paket_gesundheits_reset", "Gesundheitscheck mit UMI Vitalprofil plus Regenerationskur.",
         ["Ärztliches Gespräch", HRV, "Labordiagnostik: UMI Vitalprofil", "Blutgasanalyse (BGA)" + S, "Befundbesprechung",
          f"{GKHT}, 6 Sitzungen", "Oxyvenierung, 12 Sitzungen", "Farblaser, 12 Sitzungen"], "medizin/regenerationskuren/", "Mehr zu den Behandlungen",
         LAB_VITAL),
        ("Darm-Balance", "paket_darm_reset", "Darmflora und Schleimhaut: Analyse und begleitende Behandlungen.",
         ["Ärztliches Gespräch", "Mikrobiom-Analyse", "Histamin im Stuhl", "Befundbesprechung",
          "Empfehlung zu Nahrungsergänzung je nach Befund", "1 Darmgesundheit-Infusion nach ärztlicher Empfehlung"], "darmgesundheit/", "Mehr zu Darm und Verdauung",
         ["Mikrobiom-Analyse mit Sequenzierung (lab4gut NGS advanced)", "Endotoxin-Index", "Calprotectin", "Alpha-1-Antitrypsin", "Histamin im Stuhl"]),
        ("Stress-Neustart", "paket_stress", "Stress und Erschöpfung verstehen.",
         ["Ärztliches Gespräch", "Neurostress-Profil", "Diagnostik der Mikronährstoffe", HRV, "Befundbesprechung", "1 Infusion mit Mitochondrien-Rezeptur"],
         None, None,
         ["Neurostress-Profil (Speichel und Urin)", "Mitochondrienfunktion", "Coenzym Q10", "Schilddrüsenhormone", "Glutathion (oxidiert und reduziert)",
          "hs-CRP und Interleukin-6", "Nitrotyrosin"]),
    ]),
    ("apherese", "Apherese",
     "Im Raum Stuttgart gibt es die INUSpherese® nur bei uns. Jedes Paket beginnt mit einem Beratungsgespräch, in dem wir prüfen, ob die Apherese für Sie passt.", [
        ("INUSpherese", "apherese_programm", "Der Einstieg: eine Behandlung, mit Begleitdiagnostik vorher und nachher.",
         ["1 Behandlung INUSpherese", INUS_INF1, "Dunkelfeldmikroskopie vorher und nachher" + S, "Blutgasanalyse (BGA) vorher und nachher" + S,
          INUS_AUFKL, INUS_ELUAT], "inuspherese-zentrum-stuttgart/", "Mehr zur INUSpherese", []),
        ("INUSpherese +", "paket_inus_plus", "Zwei Behandlungen, vorab eine Ganzkörperhyperthermie.",
         [INUS_AUFKL_IN, f"1 Sitzung {GKHT} vor der ersten INUSpherese", "2 Behandlungen INUSpherese im Abstand von zwei bis drei Tagen", INUS_INF,
          "Dunkelfeldmikroskopie vorher und nachher" + S, "Blutgasanalyse (BGA) vorher und nachher" + S, INUS_ELUAT], "ganzkoerperhyperthermie/", "Mehr zur Hyperthermie", []),
        ("INUSpherese ++", "paket_inus_plus_plus", "Mit einer zweiten Runde nach sechs Wochen.",
         ["Alles aus dem Paket INUSpherese +", f"1 weitere Sitzung {GKHT} (insgesamt 2, jeweils vor einer INUSpherese)",
          f"Nach 6 Wochen: 1 weitere Sitzung INUSpherese, 1 Begleitinfusion und 1 {GKHT}"],
         "inuspherese-zentrum-stuttgart/", "Mehr zur INUSpherese", []),
        ("H.E.L.P.-Apherese", "paket_help", "Die H.E.L.P.-Apherese mit Begleitdiagnostik.",
         ["Aufklärungsgespräch", "2 Sitzungen H.E.L.P.-Apherese", HELP_INF2, "Dunkelfeldmikroskopie vorher und nachher" + S,
          "Blutgasanalyse (BGA) vorher und nachher" + S], "medizin/help-apherese/", "Mehr zur H.E.L.P.-Apherese", []),
    ]),
    ("longevity", "UMI Longevity",
     "Für Gesunde, die wissen möchten, wo sie stehen, und gezielt etwas tun wollen.", [
        ("Longevity Kompass", "longevity_check", "Longevity-Check mit UMI Zellprofil. Der Einstieg in UMI Longevity.",
         ["Ärztliches Gespräch", "Labordiagnostik: UMI Zellprofil", HRV, "Ultraschall des Oberbauchs (Leber, Gallenblase, Bauchspeicheldrüse, Nieren)", "Befundbesprechung"], "longevity/check/", "Zum Longevity Kompass",
         LAB_LONGEVITY),
        ("Longevity Kompass Plus", "longevity_check_plus", "Longevity-Check mit UMI Zellprofil Plus.",
         ["Alles aus dem Longevity Kompass", "Labordiagnostik: UMI Zellprofil Plus, zusätzlich Schwermetalle",
          "auf Wunsch Kontrolle nach 6 Monaten, gegen Aufpreis"], "longevity/check/", "Zum Longevity Kompass",
         LAB_ZELL_PLUS),
        ("Nährstoff-Kompass", "supplement_analyse", "Supplement-Analyse: Mikronährstoffe gezielt statt nach Gefühl.",
         ["Ärztliches Gespräch", "Mikronährstoffstatus im Labor", "Prüfung der bereits eingenommenen Präparate", "Befundbesprechung",
          "Schriftlicher Plan"], "longevity/supplement-analyse/", "Zum Nährstoff-Kompass",
         ["Mineralstoffe", "Vitamine", "Omega-3", "Aminosäureprofil"]),
        ("Longevity Aufbruch", "paket_longevity_package", "Ausführliche Diagnostik plus Infusion und zwei Hyperthermie-Sitzungen.",
         ["Alles aus dem Longevity Kompass Plus", "1 Infusion Mito Plus (Mitochondrien-Rezeptur mit Spermidin)", f"2 Sitzungen {GKHT}"], None, None, []),
        ("Longevity 365", "paket_longevity_jahr", "Ein Jahr ärztliche Begleitung: zweimal ausführliche Diagnostik im Abstand von 6 Monaten, 5 INUSpheresen, 3 H.E.L.P.-Apheresen, 4 Ganzkörperhyperthermien unmittelbar vor oder zwischen den Apheresen und 4 Infusionen Mito Plus.",
         ["Alles aus dem Longevity Kompass Plus", "Labor zweimal im Abstand von 6 Monaten, jeweils mit Befundgespräch", "4 Infusionen Mito Plus (Mitochondrien-Rezeptur mit Spermidin)", f"4 Sitzungen {GKHT}", "5 Sitzungen INUSpherese: 2 im Abstand von zwei bis drei Tagen, einige Wochen später die 3., nach 6 Monaten noch einmal 2 hintereinander", "5 Begleitinfusionen zur INUSpherese, eine je Sitzung", "3 Sitzungen H.E.L.P.-Apherese"],
         None, None, []),
    ]),
]


# Klartext zu jedem Paketnamen (Website-Check 02.01.2027, CoCo: Namen bleiben, eine Zeile Klartext immer dazu).
# Nur mit config.VEREINFACHUNG (Vorschau), live erst nach Freigabe.
KLARTEXT = {
    "UMI Kompass Start": "Check-up ohne Labor",
    "UMI Kompass Plus": "Check-up mit Basislabor",
    "UMI Kompass Vital": "Check-up mit großem Labor",
    "Longevity Kompass": "Longevity-Check-up",
    "Longevity Kompass Plus": "Longevity-Check-up mit Schwermetallen",
    "Energie-Kompass": "Check-up bei anhaltender Müdigkeit",
    "Nährstoff-Kompass": "Mikronährstoff-Analyse",
    "Umwelt-Kompass": "Umweltbelastung prüfen",
    "Stress-Neustart": "Analyse bei Stress und Erschöpfung",
    "Darm-Balance": "Darm-Analyse mit Behandlung",
    "UMI Neustart": "Check-up plus Regenerationskur",
    "Longevity Aufbruch": "Longevity-Check-up plus erste Behandlungen",
    "Longevity 365": "Ein Jahr ärztliche Begleitung",
    "INUSpherese +": "Zwei Behandlungen",
    "INUSpherese ++": "Drei Behandlungen in zwei Runden",
}


def klar(name, tag="span"):
    """Klartext-Zeile unter einem Paketnamen (leer, wenn nicht freigeschaltet oder kein Eintrag)."""
    import rahmen as _r
    t = KLARTEXT.get(name)
    return f'<{tag} class="pk-klar">{t}</{tag}>' if t and _r.einfach() else ""


def _nb(t):
    return t.replace(" €", "&nbsp;€")


def preis_html(name, key):
    """Preis einer Paketkarte. Neues Modell (nach Freigabe): Leistungen und Labor getrennt, beides ca."""
    if C.PREISMODELL_NEU and name in C.PAKET_PREISE_NEU:
        ges, lab = C.PAKET_PREISE_NEU[name]
        h = f'ca.&nbsp;{_nb(ges)}'
        if lab:
            lab = lab if lab.startswith("ab") else "ca.&nbsp;" + lab
            prof = PROFIL.get(name, "").split(" · ")[0].replace(", 2×", " 2×")
            wort = "Labor" if "zzgl" in ges else "darin enthalten Labor"
            h += f'<span class="preis-davon">({wort} {prof} {_nb(lab)})</span>'
        zusatz = getattr(C, "PAKET_PREIS_ZUSATZ", {}).get(name)
        if zusatz:
            h += f'<span class="preis-davon">({_nb(zusatz)})</span>'
        return h
    return _preis(key)


def _preis(key):
    if key == "ab2027":
        return '<span class="muted">verfügbar ab Anfang 2027</span>'
    if key == "anfrage":
        return "Preis auf Anfrage"
    return price(key) if key else '<span class="muted">folgt</span>'


def _karte(name, key, kurz, inhalte, link, linktext, labor=()):
    li = liste(inhalte) if inhalte else ""
    if labor:
        li += f'<details class="labor"><summary>Diagnostik im Detail</summary>{liste(labor)}{LABOR_500}</details>'
    more = f'<p style="margin-top:auto;padding-top:10px">{a(link, linktext + " →")}</p>' if link else ""
    tag = f'<span class="tag">{PROFIL[name]}</span>' if name in PROFIL else ""
    return f'<div class="card">{tag}<h3>{name}</h3>{klar(name)}<p>{kurz}</p>{li}<p class="price">{preis_html(name, key)}</p>{more}</div>'


def pakete():
    sprung = " · ".join(a(f"pakete/#{k}", t) for k, t, _, _ in GRUPPEN)
    teile = []
    vorne = {"checks": ("@kompass", "UMI Kompass Start, Plus und Vital", "Weitere Checks"),
             "longevity": ("@longevity", "Longevity Kompass bis Longevity 365", "Gezielt für Nährstoffe"),
             "apherese": ("@inus", "INUSpherese, INUSpherese + und ++", "H.E.L.P.-Apherese")}
    for i, (k, t, intro, items) in enumerate(GRUPPEN):
        bg = ' class="bg-white"' if i % 2 == 0 else ""
        oben = ""
        if k in vorne:
            sch, h3, rest = vorne[k]
            if sch in TREPPEN:
                gezeigt = {x[0] for x in TREPPEN[sch]["stufen"]}
                block = treppe(sch)
            else:
                gezeigt = {x[0] for x in STUFEN[sch[1:]]}
                block = stufen(sch[1:])
            items = [x for x in items if x[0] not in gezeigt]
            oben = f'<h3 style="margin-top:24px">{h3}</h3><div style="margin-top:16px">{block}</div>'
            if items:
                oben += f'<h3 style="margin-top:40px">{rest}</h3>'
        karten = "".join(_karte(*x) for x in items)
        grid = f'<div class="grid g3" style="margin-top:24px">{karten}</div>' if karten else ""
        teile.append(f"""<section{bg} id="{k}"><div class="wrap"><h2>{t}</h2><p class="muted" style="max-width:720px">{intro}</p>
{oben}{grid}{FUSSNOTE if S in karten + oben else ""}</div></section>""")
    return f"""{hero('Pakete · UMI Stuttgart', 'Unsere Pakete im Überblick',
    'Von UMI Kompass Start bis Longevity 365: In unseren Paketen sind Gespräch, Diagnostik und Behandlung zu einem festen Ablauf gebündelt. Welches Paket zu Ihnen passt, besprechen wir gern mit Ihnen.',
    book('Termin buchen') + tel('btn ghost', 'Anrufen'))}
<section class="tight"><div class="wrap"><p>{sprung}</p></div></section>
{''.join(teile)}
<section class="tight"><div class="wrap">{INDIVIDUELL}<div class="note" style="margin-top:16px"><b>Zu den Preisen:</b> Alle Preise sind Circa-Preise. Ärztliche Leistungen berechnen wir nach der Gebührenordnung für Ärzte (GOÄ), der Betrag richtet sich nach dem tatsächlichen Umfang. Laborkosten weisen wir immer getrennt aus. Auf Nachfrage geben wir Ihnen vorab transparent Auskunft zu den Kosten, auf Wunsch auch als schriftlichen Kostenvoranschlag. {a('kosten/', 'Mehr zu Kosten und Erstattung')}</div></div></section>
{gutschein_hinweis()}"""


def _alle():
    return {x[0]: x for _, _, _, items in GRUPPEN for x in items}


def abschnitt(namen, titel="Passende Pakete", intro="", hier=""):
    """Abschnitt mit Paketkarten für eine Themenseite."""
    if namen and namen[0] == "@longevity":
        a_ = abschnitt(["@lon_kompass"], "Longevity Kompass: messen, wo du stehst", hier=hier).replace('id="pakete"', 'id="kompass"').replace('<span class="eyebrow">Pakete</span>', '<span class="eyebrow">Check-up · Messen</span>')
        b_ = abschnitt(["@lon_pakete"], "Longevity Behandlungspakete", hier=hier).replace('<section class="bg-white" id="pakete">', '<section class="bg-soft" id="pakete">').replace('<span class="eyebrow">Pakete</span>', '<span class="eyebrow">Behandlungspakete · Messen und behandeln</span>')
        return a_ + b_
    if namen and namen[0] in TREPPEN:
        inhalt = treppe(namen[0])
        i = f'<p class="muted" style="max-width:720px">{intro or TREPPEN[namen[0]]["intro"]}</p>'
        return f"""<section class="bg-white" id="pakete"><div class="wrap"><span class="eyebrow">Pakete</span><h2>{titel}</h2>{i}
<div style="margin-top:24px">{inhalt}</div>
{FUSSNOTE if S in inhalt else ""}{PKV_SIE if namen[0] == "@kompass" else PKV_DU if namen[0] == "@lon_kompass" and hier != "longevity" else ""}{"" if namen[0] == "@lon_kompass" else INDIVIDUELL + (GOAE if namen[0] == "@kompass" or hier.startswith("longevity") else GOAE_PKV)}</div></section>"""
    if namen and namen[0].startswith("@"):
        inhalt = stufen(namen[0][1:])
        i = f'<p class="muted" style="max-width:720px">{intro or "Die Pakete bauen aufeinander auf. Der Preis gilt jeweils für das ganze Paket."}</p>'
        return f"""<section class="bg-white" id="pakete"><div class="wrap"><span class="eyebrow">Pakete</span><h2>{titel}</h2>{i}
<div style="margin-top:24px">{inhalt}</div>
{FUSSNOTE if S in inhalt else ""}{INDIVIDUELL}{GOAE if hier.startswith("longevity") else GOAE_PKV}</div></section>"""
    alle = _alle()
    karten = "".join(_karte(*(alle[n][:4] + ((None, None) if (alle[n][4] or "").split("#")[0].strip("/") == hier else alle[n][4:6]) + (alle[n][6],))) for n in namen)
    g = "g3" if len(namen) >= 3 else "g2"
    i = f'<p class="muted" style="max-width:720px">{intro}</p>' if intro else ""
    return f"""<section class="bg-white" id="pakete"><div class="wrap"><span class="eyebrow">Pakete</span><h2>{titel}</h2>{i}
<div class="grid {g}" style="margin-top:24px">{karten}</div>
{FUSSNOTE if S in karten else ""}{INDIVIDUELL}{GOAE if hier.startswith("longevity") else GOAE_PKV}</div></section>"""


# Seite -> (Paketnamen, Überschrift). Wird in rahmen.render vor den Fragen eingefügt.
AUF_SEITEN = {
    "internistische-sprechstunde": (["@kompass"], "UMI Kompass: Start, Plus und Vital"),
    "longevity/check": (["@longevity"], "Longevity Kompass bis Longevity 365"),
    "umweltmedizin": (["Umwelt-Kompass"], "Paket zur Umweltmedizin"),
    "darmgesundheit": (["Darm-Balance"], "Paket für Darm und Verdauung"),
    "sub-health-syndrom": (["Stress-Neustart"], "Paket bei Stress und Erschöpfung"),
    "inuspherese-zentrum-stuttgart": (["@inus"], "Pakete zur INUSpherese"),
    "medizin/help-apherese": (["H.E.L.P.-Apherese"], "Paket zur H.E.L.P.-Apherese"),
    "medizin/regenerationskuren": (["UMI Neustart"], "Alle drei Kuren in einem Paket"),
    "longevity": (["@longevity"], "Vom Check bis zur Jahresbegleitung"),
}

PAGES = []


# ------------------------------------------------------------ Aufeinander aufbauende Pakete als Stufen
# Je Stufe: (Name, Preis-Schlüssel, Kurzbeschreibung, [Inhalte], [Laborwerte]).
# Stufe 1 listet alles, jede weitere Stufe nur, was hinzukommt.
STUFEN = {
    "inus": [
        ("INUSpherese", "apherese_programm", "Der Einstieg: eine Behandlung, mit Begleitdiagnostik vorher und nachher.",
         ["1 Behandlung INUSpherese", INUS_INF1, "Dunkelfeldmikroskopie vorher und nachher" + S,
          "Blutgasanalyse (BGA) vorher und nachher" + S, INUS_AUFKL, INUS_ELUAT], []),
        ("INUSpherese +", "paket_inus_plus", "Zwei Behandlungen statt einer, vorab eine Ganzkörperhyperthermie.",
         ["1 weitere Behandlung INUSpherese mit Begleitinfusion (insgesamt 2, im Abstand von zwei bis drei Tagen)", f"1 Sitzung {GKHT} vor der ersten INUSpherese",
          "Aufklärungsgespräch im Paketpreis enthalten"], []),
        ("INUSpherese ++", "paket_inus_plus_plus", "Alles aus INUSpherese +, plus eine zweite Runde nach sechs Wochen.",
         [f"1 weitere Sitzung {GKHT} (insgesamt 2)",
          f"Nach 6 Wochen: 1 weitere Sitzung INUSpherese, 1 Begleitinfusion und 1 {GKHT}"], []),
    ],
    "check": [
        ("UMI Kompass Start", "paket_gesundheitscheck", "Der Einstieg, um UMI kennenzulernen.",
         ["Ärztliches Gespräch", HRV, "Blutgasanalyse (BGA)" + S, "Befundbesprechung"], []),
        ("UMI Kompass Plus", "paket_gesundheitscheck_plus", "Alles aus dem UMI Kompass Start, plus Labordiagnostik.",
         ["Labordiagnostik"], LAB_CHECK_PLUS),
    ],
}


def _stufe_kopf(name, key, kurz):
    return (f'<div class="stufe-kopf"><div><h3>{name}</h3>{klar(name)}<p class="small muted" style="margin:0">{kurz}</p></div>'
            f'<p class="stufe-preis">{preis_html(name, key)}</p></div>')


def _stufe_inhalt(items, labor):
    li = liste(items)
    if labor:
        li += f'<details class="labor"><summary>Diagnostik im Detail</summary>{liste(labor)}</details>'
    return li


def stufen(key):
    st = STUFEN[key]
    # Desktop: ineinander geschachtelte Kästen, innen die erste Stufe
    n0, k0, d0, i0, l0 = st[0]
    box = f'<div class="stufe s1">{_stufe_kopf(n0, k0, d0)}{_stufe_inhalt(i0, l0)}</div>'
    for nr, (n, k, d, items, labor) in enumerate(st[1:], 2):
        cls = "s3" if nr == len(st) and len(st) > 2 else "s2"
        dazu = f'<div class="stufe-dazu"><span class="stufe-plus">+ zusätzlich</span>{_stufe_inhalt(items, labor)}</div>'
        box = f'<div class="stufe {cls}">{_stufe_kopf(n, k, d)}<div class="stufe-reihe">{box}{dazu}</div></div>'
    # Handy: Stufen untereinander
    mob = ""
    for nr, (n, k, d, items, labor) in enumerate(st):
        cls = "s1" if nr == 0 else ("s3" if nr == len(st) - 1 and len(st) > 2 else "s2")
        vor = "" if nr == 0 else '<span class="stufe-plus">+ zusätzlich</span>'
        mob += f'<div class="mstufe {cls}">{_stufe_kopf(n, k, d)}{vor}{_stufe_inhalt(items, labor)}</div>'
    return f'<div class="stufen-desktop">{box}</div><div class="stufen-mobil">{mob}</div>'




# ------------------------------------------------------------ Pakete als Treppe mit Vergleichstabelle (CoCo 07.12.2026)
# Stufe: (Name, Preis-Schlüssel, Stufenlabel, Laborzeile, Kurztext). Vergleich: (Text, je Stufe 1 = ✓, 0 = –, Zahl = Anzahl)
TREPPEN = {
    "@kompass": {
        "intro": "Drei Stufen, die aufeinander aufbauen: vom Gespräch mit Messung bis zum ausführlichen Laborprofil.",
        "stufen": [
            ("UMI Kompass Start", "paket_gesundheitscheck", "Stufe 1", "ohne Labor", "Gesundheitscheck mit Arztgespräch und VNS-Analyse."),
            ("UMI Kompass Plus", "paket_gesundheitscheck_plus", "Stufe 2", "rund 35 Laborwerte", "Gesundheitscheck mit UMI Kernprofil."),
            ("UMI Kompass Vital", "paket_gesundheitscheck_vital", "Stufe 3", "rund 50 Laborwerte", "Gesundheitscheck mit UMI Vitalprofil."),
        ],
        "vergleich": [
            ("Ärztliches Gespräch (ca. 60 Minuten)", (1, 1, 1)),
            (HRV, (1, 1, 1)),
            ("Blutgasanalyse (BGA)" + S, (1, 1, 1)),
            ("Befundbesprechung (ca. 30 Minuten)", (1, 1, 1)),
            ("UMI Kernprofil: Blutbild, Nieren- und Leberwerte, Mineralstoffe, Vitamin D, Blutfette, HbA1c, hs-CRP, Ferritin", (0, 1, 1)),
            ("UMI Vitalprofil zusätzlich: Lp(a), B-Vitamine und Folsäure, Omega-3-Index, Spurenelemente, oxidativer Stress, Transferrinsättigung", (0, 0, 1)),
        ],
        "details": [("UMI Kernprofil", LAB_CHECK_PLUS), ("UMI Vitalprofil, zusätzlich", LAB_VITAL_DAZU)],
        "kurz": "UMI Kompass ",
    },
    "@longevity": {
        "intro": "Vier Stufen, die aufeinander aufbauen: vom Longevity-Check bis zur Begleitung über ein ganzes Jahr.",
        "stufen": [
            ("Longevity Kompass", "longevity_check", "Stufe 1", "rund 45 Laborwerte", "Longevity-Check mit UMI Zellprofil."),
            ("Longevity Kompass Plus", "longevity_check_plus", "Stufe 2", "rund 45 Laborwerte + Schwermetalle", "Longevity-Check mit UMI Zellprofil Plus."),
            ("Longevity Aufbruch", "paket_longevity_package", "Stufe 3", "wie Kompass Plus", "Ausführliche Diagnostik plus Infusion und zwei Hyperthermie-Sitzungen."),
            ("Longevity 365", "paket_longevity_jahr", "Stufe 4", "Labor 2× im Jahr", "Ein Jahr ärztliche Begleitung: zweimal ausführliche Diagnostik im Abstand von 6 Monaten, 5 INUSpheresen, 3 H.E.L.P.-Apheresen, 4 Ganzkörperhyperthermien unmittelbar vor oder zwischen den Apheresen und 4 Infusionen Mito Plus."),
        ],
        "vergleich": [
            ("Ärztliches Gespräch (ca. 60 Minuten)", (1, 1, 1, 1)),
            (HRV, (1, 1, 1, 1)),
            ("Ultraschall des Oberbauchs (Leber, Gallenblase, Bauchspeicheldrüse, Nieren)", (1, 1, 1, 1)),
            ("Befundbesprechung (ca. 30 Minuten)", (1, 1, 1, 2)),
            ("UMI Zellprofil: Kernprofil plus Zellenergie, Zellschutz, stille Entzündung, HOMA-Index", (1, 1, 1, 2)),
            ("Schwermetalle (UMI Zellprofil Plus)", (0, 1, 1, 2)),
            ("Infusion Mito Plus (Mitochondrien-Rezeptur mit Spermidin)", (0, 0, 1, 4)),
            (GKHT, (0, 0, 2, 4)),
            ("INUSpherese mit Begleitinfusion (Vitamin C, Glutathion, B-Komplex)", (0, 0, 0, 5)),
            ("H.E.L.P.-Apherese", (0, 0, 0, 3)),
        ],
        "details": [("UMI Zellprofil", LAB_LONGEVITY), ("UMI Zellprofil Plus, zusätzlich", ["Schwermetalle"])],
        "kurz": "Longevity ",
        "fuss": "Zahlen in der Tabelle: Anzahl im Paket. Beim Longevity Kompass Plus auf Wunsch Kontrolle nach 6 Monaten, gegen Aufpreis.",
    },
}


# Longevity getrennt (CoCo 10.12.2026): Kompass = messen, Behandlungspakete = gezielt behandeln
TREPPEN["@lon_kompass"] = {
    "intro": "Zwei Stufen zum Messen: Wo stehst du, was braucht dein Körper? Mit Laborprofil, Ultraschall und ausführlicher Befundbesprechung.",
    "stufen": TREPPEN["@longevity"]["stufen"][:2],
    "vergleich": [(t, xs[:2]) for t, xs in TREPPEN["@longevity"]["vergleich"] if any(xs[:2])],
    "details": TREPPEN["@longevity"]["details"],
    "kurz": "Longevity ",
    "fuss": "Beim Longevity Kompass Plus auf Wunsch Kontrolle nach 6 Monaten, gegen Aufpreis.",
    "ohne_laborzeile": True,
}
TREPPEN["@lon_pakete"] = {
    "intro": "Beide Pakete beginnen mit dem Longevity Kompass Plus und verbinden die Messung mit gezielten Behandlungen. Der Preis gilt jeweils für das ganze Paket.",
    "stufen": [("Longevity Aufbruch", "paket_longevity_package", "Behandlungspaket", "", "Ausführliche Diagnostik plus Infusion und zwei Hyperthermie-Sitzungen."),
               ("Longevity 365", "paket_longevity_jahr", "Jahresbegleitung", "", "Ein Jahr ärztliche Begleitung: zweimal ausführliche Diagnostik im Abstand von 6 Monaten, 5 INUSpheresen, 3 H.E.L.P.-Apheresen, 4 Ganzkörperhyperthermien unmittelbar vor oder zwischen den Apheresen und 4 Infusionen Mito Plus.")],
    "vergleich": [("Longevity Kompass Plus (Gespräch, VNS-Analyse, Ultraschall, {{ZPLUS}} mit Schwermetallen, Befundbesprechung)", (1, 2))]
                 + [(t, xs[2:]) for t, xs in TREPPEN["@longevity"]["vergleich"] if not xs[0] and not xs[1]],
    "details": [],
    "kurz": "Longevity ",
    "fuss": "Zahlen in der Tabelle: Anzahl im Paket.",
    "ohne_laborzeile": True,
}


# ------------------------------------------------------------ Longevity 365: Jahresablauf (CoCo 24.12.2026, live freigegeben)
ABLAUF_365 = (
    '<div class="hint" style="margin-top:20px"><p style="margin:0 0 8px"><b>So verläuft dein Jahr mit Longevity 365</b></p>'
    '<ol style="margin:0;padding-left:20px">'
    '<li><b>Zum Start:</b> ärztliches Gespräch, VNS-Analyse, Ultraschall, Labor mit UMI Zellprofil Plus und Befundbesprechung.</li>'
    '<li><b>Danach:</b> 2 INUSpheresen im Abstand von zwei bis drei Tagen, einige Wochen später die dritte.</li>'
    '<li><b>Nach 6 Monaten:</b> zweites Labor mit Befundgespräch und noch einmal 2 INUSpheresen.</li>'
    '<li><b>Rund um die Apheresen:</b> Die 4 Ganzkörperhyperthermien legen wir unmittelbar vor oder zwischen die Apheresen, '
    'damit dein Körper gut auf die Behandlung vorbereitet ist.</li>'
    '<li><b>Übers Jahr verteilt:</b> 4 Infusionen Mito Plus und 3 H.E.L.P.-Apheresen. Die Termine legt unsere Ärztin gemeinsam mit dir fest.</li>'
    '</ol></div>')


def treppe(schluessel):
    t = TREPPEN[schluessel]
    st = t["stufen"]
    karten = ""
    for i, (name, k, stufe, labor, kurz) in enumerate(st):
        karten += (f'<div class="treppe-karte t{i + 1}"><span class="treppe-stufe">{stufe}</span><h3>{name}</h3>{klar(name)}'
                   + (f'<p class="treppe-labor"><b>{labor}</b></p>' if labor else '') + f'<p class="small muted">{kurz}</p><p class="price">{preis_html(name, k)}</p></div>')
    kopf = "".join(f"<th>{name.replace(t['kurz'], '')}</th>" for name, *_ in st)

    def zelle(x):
        if x == 1:
            return '<td class="ja">✓</td>'
        if not x:
            return '<td class="nein">–</td>'
        return f'<td class="ja">{x}×</td>'
    zplus = a("labordiagnostik/#umi-zellprofil-plus", "UMI Zellprofil Plus", extra=' style="text-decoration:underline"')
    zeilen = "".join("<tr><td>" + txt.replace("{{ZPLUS}}", zplus) + "</td>" + "".join(zelle(x) for x in xs) + "</tr>" for txt, xs in t["vergleich"])
    if len(st) < 4 and not t.get("ohne_laborzeile"):
        zeilen += "<tr><td><b>Labor</b></td>" + "".join(f"<td><b>{l}</b></td>" for _, _, _, l, _ in st) + "</tr>"
    det = "".join(f'<p class="small" style="margin:8px 0 4px"><b>{h}</b></p>{liste(w)}' for h, w in t["details"])
    fuss = f'<p class="small muted" style="margin:8px 0 0">{t["fuss"]}</p>' if t.get("fuss") else ""
    tabelle = (f'<div class="treppe-tabelle n{len(st)}"><table><thead><tr><th>Im Paket enthalten</th>{kopf}</tr></thead><tbody>{zeilen}</tbody></table></div>{fuss}'
               + (f'<details class="labor" style="margin-top:12px"><summary>Alle Laborwerte im Detail</summary>{det}{LABOR_500}</details>' if det else ''))
    if schluessel == "@lon_pakete":
        tabelle += ABLAUF_365
    return f'<div class="treppe n{len(st)}">{karten}</div>{tabelle}'


def kompass_treppe():
    return treppe("@kompass")


# ------------------------------------------------------------ UMI Laborprofile (Numbers „UMI Laborprofile“, CoCo 07.12.2026)
LAB_KERN_DETAIL = ["Großes Blutbild", "Nierenwerte: Kreatinin, Harnstoff, Cystatin C, Harnsäure", "Leberwerte: GGT, GOT, GPT, Bilirubin, AP, CHE",
                   "Natrium, Kalium, Calcium, Magnesium", "Vitamin D (25-OH)", "Cholesterin, HDL, LDL, Triglyceride", "HbA1c (Langzeitzucker)",
                   "hs-CRP (stille Entzündung)", "Ferritin (Eisenspeicher)"]
FOKUS = [
    ("UMI Fokus Mikronährstoffe", "Versorgung mit Mineralien, Vitaminen, Omega-3-Index und Aminosäuren als Grundlage für gezieltes Ergänzen.",
     ["Natrium, Kalium, Calcium, Magnesium", "Vitamin D, B1, B2, B6, Folsäure, B12", "Omega-3-Index", "Aminosäureprofil"],
     "Nährstoff-Kompass", "longevity/supplement-analyse/"),
    ("UMI Fokus Energie", "Sucht nach Ursachen für Energiemangel: Nährstoffe, Zellenergie, Schilddrüse, Stresshormone.",
     ["Mineralstoffe, Vitamin D und B-Vitamine", "Omega-3-Index", "Mitochondrienfunktion und Coenzym Q10", "Schilddrüse: TSH, fT3, fT4",
      "Neurostress-Profil (Speichel und Urin)"], "Energie-Kompass", "energie-check/"),
    ("UMI Fokus Stress", "Zeigt, wie sich Dauerstress in Zellenergie, Entzündung und Stresshormonen spiegelt.",
     ["Mitochondrienfunktion und Coenzym Q10", "Schilddrüse: TSH, fT3, fT4", "Glutathion (oxidiert und reduziert)", "hs-CRP, Interleukin-6, Nitrotyrosin",
      "Neurostress-Profil (Speichel und Urin)"], "Stress-Neustart", "sub-health-syndrom/#pakete"),
    ("UMI Fokus Darm", "Bild der Darmflora, der Schleimhautbarriere, von Entzündung und Histaminbelastung.",
     ["Mikrobiom-Analyse mit Sequenzierung", "Endotoxin-Index", "Calprotectin", "Alpha-1-Antitrypsin", "Histamin im Stuhl"], "Darm-Balance", "darmgesundheit/#pakete"),
    ("UMI Fokus Umwelt", "Belastung mit Umweltstoffen, gezielt nach Ihrer Fragestellung.",
     ["Schwermetalle in Vollblut oder Urin", "Schimmel", "Mikroplastik", "Umfang je nach Fragestellung"], "Umwelt-Kompass", "umweltmedizin/#pakete"),
]


def _profil(tag, name, anzahl, nutzen, werte, pakete, cls=""):
    det = f'<details class="labor"><summary>Werte im Detail</summary>{liste(werte)}</details>'
    pk = f'<p class="small" style="margin:auto 0 0;padding-top:10px">Enthalten in: {pakete}</p>' if pakete else ""
    anz = f'<p class="treppe-labor" style="margin:0"><b>{anzahl}</b></p>' if anzahl else ""
    pid = name.lower().replace(" ", "-")
    return f'<div class="profil {cls}" id="{pid}" style="scroll-margin-top:110px"><span class="treppe-stufe">{tag}</span><h3>{name}</h3>{anz}<p class="small">{nutzen}</p>{det}{pk}</div>'


def fokus_karte(name):
    """Einzelnes Fokusprofil als Karte, z. B. auf der Themenseite (CoCo 08.12.2026)."""
    for n, nu, w, pk, l in FOKUS:
        if n == name:
            return _profil("UMI Fokusprofil", n, "", nu, w, a(l, pk), "pf").replace('<details class="labor">', '<details class="labor" open>', 1).replace('</details>', '</details><p class="small muted" style="margin:10px 0 0">Rund 500 Laborwerte verfügbar, in der Beratung gern auch andere Werte.</p>' + NEUPATIENT.replace("margin-top:12px", "margin:6px 0 0"), 1)
    raise KeyError(name)


def laborprofile_html():
    kern = _profil("Stufe 1 · Grundlage für beide Linien", "UMI Kernprofil", "rund 35 Laborwerte",
                   "Solider Überblick über Blutbildung, Organe, Stoffwechsel, Eisen, Vitamin D und stille Entzündung.",
                   LAB_KERN_DETAIL, a("internistische-sprechstunde/#pakete", "UMI Kompass Plus"), "p1")
    vital = _profil("Stufe 2 · UMI Medizin", "UMI Vitalprofil", "rund 50 Laborwerte",
                    "Kernprofil plus Versorgung mit B-Vitaminen, Omega-3-Index und Spurenelementen sowie Hinweise auf Gefäßrisiko und oxidativen Stress.",
                    ["alle Werte aus dem UMI Kernprofil"] + LAB_VITAL_DAZU,
                    a("internistische-sprechstunde/#pakete", "UMI Kompass Vital") + ", " + a("medizin/regenerationskuren/#pakete", "UMI Neustart"), "p2")
    zell = _profil("Stufe 2 · UMI Longevity", "UMI Zellprofil", "rund 45 Laborwerte",
                   "Kernprofil plus Zellebene: Zellenergie, Zellschutz, stille Entzündung und beginnende Insulinresistenz.",
                   LAB_LONGEVITY, a("longevity/check/", "Longevity Kompass"), "p2")
    zplus = _profil("Stufe 3 · UMI Longevity", "UMI Zellprofil Plus", "rund 45 Laborwerte + Schwermetalle",
                    "Ergänzt die Zellebene um die Belastung mit Schwermetallen.", LAB_ZELL_PLUS,
                    a("longevity/check/#pakete", "Longevity Kompass Plus, Aufbruch und 365"), "p3")
    fokus = "".join(_profil("Fokusprofil", n, "", nu, w, a(l, pk), "pf") for n, nu, w, pk, l in FOKUS)
    return f"""<section class="bg-white" id="laborprofile"><div class="wrap"><span class="eyebrow">UMI Laborprofile</span><h2>Unsere Laborprofile: bewährte Zusammenstellungen</h2>
<p class="muted" style="max-width:760px">Die Profile bauen aufeinander auf. Grundlage ist das UMI Kernprofil, darauf setzen das Vitalprofil in der Medizin und das Zellprofil bei UMI Longevity auf. Für bestimmte Fragen gibt es Fokusprofile.</p>
<div class="hint" style="margin-top:16px"><p><b>Rund 500 Laborwerte verfügbar.</b> Unsere Profile sind Vorschläge. In der Beratung wählen wir gern auch andere oder zusätzliche Werte, wenn es medizinisch sinnvoll ist oder Sie es wünschen.</p></div>
<div class="profil-baum" style="margin-top:24px">{kern}
<div class="profil-aeste"><div class="profil-ast"><span class="profil-linie">UMI Medizin</span>{vital}</div>
<div class="profil-ast"><span class="profil-linie">UMI Longevity</span>{zell}<span class="profil-pfeil">↓ zusätzlich Schwermetalle</span>{zplus}</div></div></div>
<h3 style="margin-top:40px">Fokusprofile</h3>
<div class="grid g3" style="margin-top:16px">{fokus}</div>
<p class="small muted" style="margin-top:16px">Laborkosten weisen wir immer getrennt von den ärztlichen Leistungen aus. Alle Preise sind Circa-Preise nach GOÄ.</p>
{NEUPATIENT_BOX}
</div></section>"""


# ------------------------------------------------------------ Laborprofil in „Was enthalten ist“ (CoCo 10.12.2026)
def profil_aufklapp(name, themen, du=False):
    """Listenpunkt „Laborprofil X: Themen“, aufklappbar mit den einzelnen Werten und Link zu allen Profilen."""
    if name == "UMI Zellprofil":
        werte = LAB_KERN_DETAIL + LAB_ZELL_DAZU
    else:
        werte = next(w for n, _, w, _, _ in FOKUS if n == name)
    hinweis = ("Rund 500 Laborwerte verfügbar, in der Beratung gern auch andere Werte.")
    return (f'<details class="profil-auf"><summary>Laborprofil <b>{name}</b>: {themen}</summary>'
            f'{liste(werte, "punkte")}<p class="small muted" style="margin:6px 0 0">{hinweis} '
            f'{a("labordiagnostik/#laborprofile", "Alle UMI Laborprofile →")}</p></details>')


# ------------------------------------------------------------ Preisübersicht (CoCo 10.12.2026)
# Vier Abschnitte untereinander: UMI Laborprofile, UMI Check-ups, Therapien, Behandlungspakete.
def _key(name):
    for _, _, _, pakete in GRUPPEN:
        for p in pakete:
            if p[0] == name:
                return p[1]
    return None


def _lab(paket):
    """Laborpreis eines Profils aus dem Paket, in dem es steckt (config.PAKET_PREISE_NEU)."""
    lab = C.PAKET_PREISE_NEU[paket][1]
    return _nb(lab if lab.startswith("ab") else "ca. " + lab)


def _listen():
    """Zeilen der Preisübersicht (/kosten/, /longevity/preise/). Auch Quelle für die strukturierten Daten und llms.txt,
    damit dort nur steht, was sichtbar auf der Website steht (CoCo 27.12.2026)."""
    L = "labordiagnostik/#"
    labor = [
        (L + "umi-kernprofil", "UMI Kernprofil", "rund 35 Laborwerte, Grundlage für beide Linien", _lab("UMI Kompass Plus")),
        (L + "umi-vitalprofil", "UMI Vitalprofil", "rund 50 Laborwerte, UMI Medizin", _lab("UMI Kompass Vital")),
        (L + "umi-zellprofil", "UMI Zellprofil", "rund 45 Laborwerte, UMI Longevity", _lab("Longevity Kompass")),
        (L + "umi-zellprofil-plus", "UMI Zellprofil Plus", "UMI Zellprofil plus Schwermetalle", _lab("Longevity Kompass Plus")),
        (L + "umi-fokus-mikronährstoffe", "UMI Fokus Mikronährstoffe", "Fokusprofil", _lab("Nährstoff-Kompass")),
        (L + "umi-fokus-energie", "UMI Fokus Energie", "Fokusprofil", _lab("Energie-Kompass")),
        (L + "umi-fokus-stress", "UMI Fokus Stress", "Fokusprofil", _lab("Stress-Neustart")),
        (L + "umi-fokus-darm", "UMI Fokus Darm", "Fokusprofil", _lab("Darm-Balance")),
        (L + "umi-fokus-umwelt", "UMI Fokus Umwelt", "Fokusprofil", _lab("Umwelt-Kompass")),
    ]
    checks = [
        ("internistische-sprechstunde/#pakete", "UMI Kompass Start", "Arztgespräch, VNS-Analyse und Befundbesprechung, ohne Labor"),
        ("internistische-sprechstunde/#pakete", "UMI Kompass Plus", "wie Start, mit UMI Kernprofil"),
        ("internistische-sprechstunde/#pakete", "UMI Kompass Vital", "wie Start, mit UMI Vitalprofil"),
        ("longevity/check/", "Longevity Kompass", "Gespräch, UMI Zellprofil, VNS-Analyse, Ultraschall, Befundbesprechung"),
        ("longevity/check/#pakete", "Longevity Kompass Plus", "wie Longevity Kompass, mit UMI Zellprofil Plus"),
        ("longevity/supplement-analyse/", "Nährstoff-Kompass", "Mikronährstoffe im Labor, Prüfung der eingenommenen Präparate, schriftlicher Plan"),
        ("energie-check/", "Energie-Kompass", "Ursachen von Energiemangel finden"),
        ("umweltmedizin/#pakete", "Umwelt-Kompass", "Umweltbelastung prüfen, Labor je nach Fragestellung"),
    ]
    therapien = [
        ("inuspherese-zentrum-stuttgart/", "INUSpherese, Aufklärungsgespräch", "einmalig", price("inus_aufklaerung", "ca.")),
        ("inuspherese-zentrum-stuttgart/", "INUSpherese, Behandlung", "je Behandlung, mit Begleitinfusion", price("apherese_sitzung", "ca.")),
        ("medizin/help-apherese/", "H.E.L.P.-Apherese, Aufklärungsgespräch", "", price("help_aufklaerung", "ca.")),
        ("medizin/help-apherese/", "H.E.L.P.-Apherese, Sitzung", "je Sitzung", price("help_sitzung", "ca.")),
        ("ganzkoerperhyperthermie/", "Ganzkörperhyperthermie", "je Sitzung", price("hyperthermie_sitzung", "ca.")),
        ("medizin/regenerationskuren/", "Oxyvenierung", "Kur mit 12 Sitzungen", price("kur_oxyvenierung")),
        ("medizin/regenerationskuren/", "Farblaser", "Kur mit 12 Sitzungen", price("kur_farblaser")),
        ("medizin/#heilpraktikerin", "Akupunktur", "bei unserer Heilpraktikerin, je Sitzung", "90&nbsp;€"),
        ("longevity/pflanzenwissen/", "Pflanzenwissen", "Beratung bei unserer Phytopraktikerin, 30, 45 oder 60 Minuten",
         " / ".join(_nb(C.PREISE[k]) for k in ("pflanzen_30", "pflanzen_45", "pflanzen_60"))),
    ]
    pakete = [
        ("darmgesundheit/#pakete", "Darm-Balance"), ("sub-health-syndrom/#pakete", "Stress-Neustart"),
        ("medizin/regenerationskuren/#pakete", "UMI Neustart"),
        ("inuspherese-zentrum-stuttgart/#pakete", "INUSpherese"), ("inuspherese-zentrum-stuttgart/#pakete", "INUSpherese +"),
        ("inuspherese-zentrum-stuttgart/#pakete", "INUSpherese ++"), ("medizin/help-apherese/#pakete", "H.E.L.P.-Apherese"),
        ("longevity/#pakete", "Longevity Aufbruch"), ("longevity/#pakete", "Longevity 365"),
    ]
    kurz = {p[0]: p[2] for _, _, _, ps in GRUPPEN for p in ps}
    import seiten_longevity as SL
    infusionen = [("longevity/nad-infusion/" if k == "nad" else "longevity/infusionen/", n, i,
                   "ca.&nbsp;" + _nb(C.INFUSIONSPREISE[k])) for n, i, k in SL.INFUSIONEN]

    return labor, checks, therapien, pakete, kurz, infusionen


def preisuebersicht():
    labor, checks, therapien, pakete, kurz, infusionen = _listen()

    def tab(rows):
        tr = "".join(f'<tr><td>{a(t, n)}{klar(n)}<span class="small muted">{d}</span></td><td>{p}</td></tr>' if klar(n) else
                     f'<tr><td>{a(t, n)}<br><span class="small muted">{d}</span></td><td>{p}</td></tr>' for t, n, d, p in rows)
        return f'<table class="price-table" style="margin-top:16px"><tr><th>Angebot</th><th>Preis</th></tr>{tr}</table>'

    def abschnitt(anker, eyebrow, h2, intro, rows, bg="", nach=""):
        return (f'<section{bg} id="{anker}"><div class="wrap narrow"><span class="eyebrow">{eyebrow}</span><h2>{h2}</h2>'
                f'<p class="muted">{intro}</p>{tab(rows)}{nach}</div></section>')

    return "\n".join([
        abschnitt("laborprofile", "1 · Labor", "UMI Laborprofile",
                  "Rund 500 Laborwerte verfügbar, in der Beratung gern auch andere Werte. Laborkosten nach GOÄ, abgerechnet direkt durch das Labor oder über UMI.",
                  labor, ' class="bg-white"', NEUPATIENT_BOX),
        abschnitt("checkups", "2 · Check-ups", "UMI Check-ups",
                  "Unsere Kompass-Pakete: Gespräch, Messungen und Labor in einem Ablauf. Der Laboranteil steht jeweils darunter.",
                  [(t, n, d, preis_html(n, _key(n))) for t, n, d in checks]),
        abschnitt("infusionen", "3 · Infusionen", "Infusionen",
                  "Jeder Preis enthält ein kurzes ärztliches Gespräch vor der Infusion. Dieselbe Infusion innerhalb von 4 Wochen erneut kostet ca. 10&nbsp;€ weniger, "
                  "NAD+ ca. 30&nbsp;€ weniger, weil das Gespräch dann nicht noch einmal berechnet wird. Vor der ersten NAD+-Infusion gibt es ein ausführliches Aufklärungsgespräch, im Preis enthalten. "
                  "Eine Kur kostet die Summe der Einzelinfusionen.",
                  infusionen, ' class="bg-white"'),
        abschnitt("therapien", "4 · Therapien", "Therapien",
                  "Einzelne Behandlungen und Kuren. Begleitinfusionen sind bei der INUSpherese im Preis enthalten.",
                  therapien),
        abschnitt("behandlungspakete", "5 · Behandlungspakete", "Behandlungspakete",
                  "Diagnostik und Behandlungen in einem Paket. Der Preis gilt für das ganze Paket.",
                  [(t, n, kurz.get(n, ""), preis_html(n, _key(n)) if n in C.PAKET_PREISE_NEU else price(_key(n), "ca.")) for t, n in pakete], ' class="bg-white"'),
        '<section class="tight"><div class="wrap narrow"><p class="small muted">Alle Preise sind Circa-Preise nach der Gebührenordnung für Ärzte (GOÄ), '
        'der Betrag richtet sich nach dem tatsächlichen Umfang. Beratung Pflanzenwissen inkl. MwSt., keine GOÄ-Leistung.</p></div></section>',
    ])


# ------------------------------------------------------------ Preise für strukturierte Daten und llms.txt (CoCo 27.12.2026)
# Quelle sind dieselben Zeilen wie die sichtbare Preisübersicht (_listen), Preise bleiben „ca.“ und „nach GOÄ“.
GOAE_HINWEIS = "Circa-Preis, Abrechnung nach GOÄ"


def _zahlen(text):
    import html as _h
    t = _h.unescape(re.sub(r"<[^>]+>", "", text)).replace("\xa0", " ")
    return [int(z.replace(".", "")) for z in re.findall(r"(\d[\d.]*)\s*€", t)], t


def angebote():
    """[(Gruppe, Name, Pfad, min, max, Hinweis)] für alles, was die Preisübersicht mit Preis zeigt."""
    labor, checks, therapien, pakete, kurz, infusionen = _listen()
    out = []

    def dazu(gruppe, name, pfad, anzeige, hinweis=GOAE_HINWEIS):
        z, t = _zahlen(anzeige)
        if not z:
            return
        if "zzgl" in t:
            hinweis += ", zzgl. Labor je nach Fragestellung"
        out.append((gruppe, name, pfad, min(z), max(z), hinweis))

    for t, n, d in checks:
        dazu("Check-ups", n, t, C.PAKET_PREISE_NEU[n][0])
    for t, n, d, p in infusionen:
        dazu("Infusionen", "NAD+-Infusion" if n.startswith("NAD") else (n if "Infusion" in n else f"Infusion {n}"), t, p,
             GOAE_HINWEIS + ", inkl. kurzem ärztlichem Gespräch")
    for t, n, d, p in therapien:
        if "Heilpraktikerin" in d:  # Akupunktur: nur telefonisch, Heilpraktikerin verlässt UMI Ende 2026
            continue
        dazu("Therapien", n + (f" ({d})" if d and "Kur" in d else ""), t, p,
             "inkl. MwSt., keine GOÄ-Leistung" if n == "Pflanzenwissen" else GOAE_HINWEIS)
    for t, n in pakete:
        v = C.PAKET_PREISE_NEU[n][0] if n in C.PAKET_PREISE_NEU else (C.PREISE.get(_key(n)) or "")
        zusatz = getattr(C, "PAKET_PREIS_ZUSATZ", {}).get(n)
        dazu("Behandlungspakete", f"Behandlungspaket {n}", t, v, GOAE_HINWEIS + (f", {zusatz}" if zusatz else ""))
    return out


def angebote_ld():
    """OfferCatalog für schema.org (nur deutsche Seiten)."""
    gruppen = {}
    for g, n, pfad, lo, hi, hinweis in angebote():
        url = C.DOMAIN + "/" + pfad
        if lo == hi:
            ps = {"@type": "PriceSpecification", "price": lo, "priceCurrency": "EUR", "description": "ca. " + f"{lo:,}".replace(",", ".") + " € · " + hinweis}
        else:
            ps = {"@type": "PriceSpecification", "minPrice": lo, "maxPrice": hi, "priceCurrency": "EUR", "description": hinweis}
        if "zzgl. Labor" in hinweis and lo == hi:
            ps = {"@type": "PriceSpecification", "minPrice": lo, "priceCurrency": "EUR", "description": "ab ca. " + f"{lo:,}".replace(",", ".") + " € · " + hinweis}
        gruppen.setdefault(g, []).append({"@type": "Offer", "url": url, "priceCurrency": "EUR", "priceSpecification": ps,
                                          "itemOffered": {"@type": "Service", "name": n}})
    return {"@type": "OfferCatalog", "name": "Leistungen und Circa-Preise (Abrechnung nach GOÄ)",
            "url": C.DOMAIN + "/kosten/",
            "itemListElement": [{"@type": "OfferCatalog", "name": g, "itemListElement": o} for g, o in gruppen.items()]}
