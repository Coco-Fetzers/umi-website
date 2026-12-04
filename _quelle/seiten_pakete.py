"""Paketübersicht nach CoCos Tabelle „Pakete Uebersicht“ (Stand 29.11.2026). Ansprache: Sie.
Preise kommen aus config.PREISE (None = Platzhalter „ab … €“)."""
from rahmen import Page, a, book, tel, price
from bausteine import hero, liste, gutschein_hinweis

GKHT = "Ganzkörperhyperthermie"
HRV = "Messung des vegetativen Nervensystems (HRV)"

# (Anker, Überschrift, Einleitung, [(Name, Preis-Schlüssel, Kurzbeschreibung, [Inhalte], Link oder None, Linktext)])
LAB_CHECK_PLUS = ["Großes Blutbild", "Nieren- und Leberwerte", "Natrium, Kalium, Calcium, Magnesium", "Vitamin D",
                  "Cholesterin, HDL, LDL, Triglyceride", "HbA1c (Langzeitzucker)", "hs-CRP", "Ferritin"]
LAB_LONGEVITY = ["Großes Blutbild", "Nieren- und Leberwerte", "Cholesterin, HDL, LDL, Triglyceride", "HbA1c (Langzeitzucker) und HOMA-Index",
                 "hs-CRP und Interleukin-6", "Ferritin", "Mitochondrienfunktion", "Coenzym Q10", "Glutathion (oxidiert und reduziert)",
                 "Nitrotyrosin", "Lipidperoxidation und oxidiertes LDL"]
S = '<sup class="stern">*</sup>'
FUSSNOTE = '<p class="small muted" style="margin-top:8px"><sup>*</sup> verfügbar ab Anfang 2027</p>'
INUS_INF = "Begleitende Infusion mit Vitamin C, Glutathion und Vitamin-B-Komplex" + S

# (Anker, Überschrift, Einleitung, [(Name, Preis-Schlüssel, Kurzbeschreibung, [Inhalte], Link oder None, Linktext, [Laborwerte])])
GRUPPEN = [
    ("checks", "Kennenlernen und Gesundheit prüfen",
     "Analyse und Gespräch: Sie erfahren, wo Sie stehen, und besprechen die Ergebnisse mit unserer Ärztin.", [
        ("Gesundheitscheck", "paket_gesundheitscheck", "Der Einstieg, um UMI kennenzulernen.",
         ["Ärztliches Gespräch", HRV, "Blutgasanalyse (BGA)" + S, "Befundbesprechung"], None, None, []),
        ("Gesundheitscheck +", "paket_gesundheitscheck_plus", "Der Gesundheitscheck, erweitert um Labordiagnostik.",
         ["Ärztliches Gespräch", HRV, "Labordiagnostik", "Blutgasanalyse (BGA)" + S, "Befundbesprechung"], None, None, LAB_CHECK_PLUS),
        ("Umweltbelastungscheck", "paket_umweltcheck", "Welchen Umweltbelastungen bin ich ausgesetzt?",
         ["Ärztliches Gespräch", "Labordiagnostik auf Umweltbelastungen wie Schwermetalle, Schimmel oder Mikroplastik", "Befundbesprechung",
          "Umfang der Diagnostik und Preis richten sich nach Ihren Beschwerden"],
         "umweltmedizin/", "Mehr zur Umweltmedizin", []),
        ("Energie-Check", "energie_check", "Bei anhaltender Erschöpfung.",
         ["Erstgespräch im Schwerpunkt Erschöpfung und Energie", "Neurostress-Profil", "Zellenergie (Mitochondrien)", "Mikronährstoffe", "Schilddrüse",
          "Befundgespräch mit Therapieplan", f"auf Wunsch {HRV}"], "energie-check/", "Zum Energie-Check",
         ["Vitamine und Mineralstoffe", "Omega-3-Index", "Mitochondrienfunktion", "Coenzym Q10", "Schilddrüsenhormone", "Neurostress-Profil (Speichel und Urin)"]),
    ]),
    ("behandlung", "Analyse und Behandlung",
     "Pakete, die Diagnostik, Gespräch und eine Reihe von Behandlungsterminen in einem festen Ablauf bündeln.", [
        ("Gesundheits-Reset ++", "paket_gesundheits_reset", "Analyse, Gespräch und eine Serie von Regenerationsbehandlungen.",
         ["Ärztliches Gespräch", HRV, "Labordiagnostik", "Blutgasanalyse (BGA)" + S, "Befundbesprechung",
          f"{GKHT}, 6 Sitzungen", "Oxyvenierung, 12 Sitzungen", "Farblaser, 12 Sitzungen"], "medizin/regenerationskuren/", "Mehr zu den Behandlungen",
         ["alle Werte aus dem Gesundheitscheck +", "Lipoprotein(a)", "Vitamine B1, B2, B6, B12 und Folsäure", "Omega-3-Index", "Selen, Zink, Kupfer, Mangan",
          "Malondialdehyd (MDA) und oxidiertes LDL", "Transferrinsättigung"]),
        ("Darmgesundheit-Reset", "paket_darm_reset", "Analyse des Darms und begleitende Behandlungen.",
         ["Ärztliches Gespräch", "Mikrobiom-Analyse", "Histamin im Stuhl", "Befundbesprechung",
          "Empfehlung zu Nahrungsergänzung je nach Befund", "1 Darmgesundheit-Infusion nach ärztlicher Empfehlung"], "darmgesundheit/", "Mehr zu Darm und Verdauung", []),
        ("Stress und Erschöpfung", "paket_stress", "Wenn Stress schon lange zum Alltag gehört.",
         ["Ärztliches Gespräch", "Neurostress-Profil", "Diagnostik der Mikronährstoffe", HRV, "Befundbesprechung", "1 Infusion mit Mitochondrien-Rezeptur"],
         None, None,
         ["Neurostress-Profil (Speichel und Urin)", "Mitochondrienfunktion", "Coenzym Q10", "Schilddrüsenhormone", "Glutathion (oxidiert und reduziert)",
          "hs-CRP und Interleukin-6", "Nitrotyrosin"]),
    ]),
    ("apherese", "Apherese",
     "Im Raum Stuttgart gibt es die INUSpherese® nur bei uns. Jedes Paket beginnt mit einem Beratungsgespräch, in dem wir prüfen, ob die Apherese für Sie passt.", [
        ("INUSpherese", "apherese_programm", "Zwei Sitzungen mit Begleitdiagnostik vorher und nachher.",
         ["Beratungsgespräch", "2 Sitzungen INUSpherese", INUS_INF, "Dunkelfeldmikroskopie vorher und nachher" + S, "Blutgasanalyse (BGA) vorher und nachher" + S,
          "Folgekontrolle", "Eluat-Analyse optional, 86,75&nbsp;€ bis 568&nbsp;€ je nach Umfang (nicht im Paketpreis enthalten)"], "medizin/apherese-programm/", "Mehr zum Ablauf", []),
        ("INUSpherese +", "paket_inus_plus", "Das INUSpherese-Paket, ergänzt um Wärme.",
         ["Alles aus dem Paket INUSpherese", f"1 Sitzung {GKHT}"], "ganzkoerperhyperthermie/", "Mehr zur Hyperthermie", []),
        ("INUSpherese ++", "paket_inus_plus_plus", "Mit einer zweiten Runde nach sechs Wochen.",
         ["Alles aus dem Paket INUSpherese, mit 2 Begleitinfusionen" + S, f"2 Sitzungen {GKHT}",
          f"Nach 6 Wochen: 1 weitere Sitzung INUSpherese, 1 Begleitinfusion{S} und 1 {GKHT}"],
         "inuspherese-zentrum-stuttgart/", "Mehr zur INUSpherese", []),
        ("H.E.L.P.-Apherese", "ab2027", "Die H.E.L.P.-Apherese mit Begleitdiagnostik.",
         ["Beratungsgespräch", "3 Sitzungen H.E.L.P.-Apherese", "Begleitende Infusion mit Vitamin C und Glutathion" + S, "Dunkelfeldmikroskopie vorher und nachher" + S,
          "Blutgasanalyse (BGA) vorher und nachher" + S, "Folgekontrolle"], "medizin/help-apherese/", "Mehr zur H.E.L.P.-Apherese", []),
    ]),
    ("longevity", "UMI Longevity",
     "Für Gesunde, die wissen möchten, wo sie stehen, und gezielt etwas tun wollen.", [
        ("Longevity-Check", "longevity_check", "Der Einstieg in UMI Longevity.",
         ["Ärztliches Gespräch", "Labordiagnostik", HRV, "Ultraschall des Oberbauchs (Leber, Gallenblase, Bauchspeicheldrüse, Nieren)", "Befundbesprechung"], "longevity/check/", "Zum Longevity-Check",
         LAB_LONGEVITY),
        ("Longevity-Check +", "longevity_check_plus", "Der Longevity-Check, deutlich erweitert.",
         ["Alles aus dem Longevity-Check", "Mitochondrien", "Q10 und Glutathion", "Voller Mikronährstoffstatus", "Schwermetalle",
          "auf Wunsch Kontrolle nach 6 Monaten, gegen Aufpreis"], "longevity/check/", "Zum Longevity-Check",
         ["alle Werte aus dem Longevity-Check", "Mitochondrien, Q10 und Glutathion", "voller Mikronährstoffstatus", "Schwermetalle"]),
        ("Supplement-Analyse", "supplement_analyse", "Mikronährstoffe gezielt statt nach Gefühl.",
         ["Ärztliches Gespräch", "Mikronährstoffstatus im Labor", "Prüfung der bereits eingenommenen Präparate", "Befundbesprechung",
          "Schriftlicher Plan"], "longevity/supplement-analyse/", "Zur Supplement-Analyse",
         ["Mineralstoffe", "Vitamine", "Omega-3", "Aminosäureprofil"]),
        ("Longevity Package", "paket_longevity_package", "Der Longevity-Check + mit ersten Maßnahmen.",
         ["Alles aus dem Longevity-Check +", "1 Infusion Mito Plus (Mitochondrien-Rezeptur mit Spermidin)", f"2 Sitzungen {GKHT}"], None, None, []),
        ("Longevity-Jahr", "paket_longevity_jahr", "Ein Jahr lang ärztlich begleitet.",
         ["Alles aus dem Longevity-Check +", "Labor zweimal im Abstand von 6 Monaten, jeweils mit Befundgespräch", "4 Infusionen Mito Plus (Mitochondrien-Rezeptur mit Spermidin)", f"4 Sitzungen {GKHT}", "5 Sitzungen INUSpherese: 2 innerhalb von 3 bis 4 Tagen, einige Wochen später die 3., nach 6 Monaten noch einmal 2 hintereinander", "5 Begleitinfusionen zur INUSpherese" + S, "weitere Apherese nach ärztlicher Empfehlung"],
         None, None, []),
    ]),
]


def _karte(name, key, kurz, inhalte, link, linktext, labor=()):
    pr = ('<span class="muted">verfügbar ab Anfang 2027</span>' if key == "ab2027" else price(key) if key else '<span class="muted">folgt</span>')
    li = liste(inhalte) if inhalte else ""
    if labor:
        li += f'<details class="labor"><summary>Diagnostik im Detail</summary>{liste(labor)}</details>'
    more = f'<p style="margin-top:auto;padding-top:10px">{a(link, linktext + " →")}</p>' if link else ""
    return f'<div class="card"><h3>{name}</h3><p>{kurz}</p>{li}<p class="price">{pr}</p>{more}</div>'


def pakete():
    sprung = " · ".join(a(f"pakete/#{k}", t) for k, t, _, _ in GRUPPEN)
    teile = []
    for i, (k, t, intro, items) in enumerate(GRUPPEN):
        bg = ' class="bg-white"' if i % 2 == 0 else ""
        karten = "".join(_karte(*x) for x in items)
        teile.append(f"""<section{bg} id="{k}"><div class="wrap"><h2>{t}</h2><p class="muted" style="max-width:720px">{intro}</p>
<div class="grid g3" style="margin-top:24px">{karten}</div>{FUSSNOTE if S in karten else ""}</div></section>""")
    return f"""{hero('Pakete · UMI Stuttgart', 'Unsere Pakete im Überblick',
    'Von Gesundheitscheck bis Longevity-Jahr: In unseren Paketen sind Gespräch, Diagnostik und Behandlung zu einem festen Ablauf gebündelt. Welches Paket zu Ihnen passt, besprechen wir gern mit Ihnen.',
    book('Termin buchen') + tel('btn ghost', 'Anrufen'))}
<section class="tight"><div class="wrap"><p>{sprung}</p></div></section>
{''.join(teile)}
<section class="tight"><div class="wrap"><div class="note"><b>Zu den Preisen:</b> Ärztliche Leistungen berechnen wir nach der Gebührenordnung für Ärzte (GOÄ). Die genannten Preise sind voraussichtliche Beträge. Auf Nachfrage geben wir Ihnen vorab transparent Auskunft zu den Kosten, auf Wunsch auch als schriftlichen Kostenvoranschlag. {a('kosten/', 'Mehr zu Kosten und Erstattung')}</div></div></section>
{gutschein_hinweis()}"""


def _alle():
    return {x[0]: x for _, _, _, items in GRUPPEN for x in items}


def abschnitt(namen, titel="Passende Pakete", intro="", hier=""):
    """Abschnitt mit Paketkarten für eine Themenseite."""
    alle = _alle()
    karten = "".join(_karte(*(alle[n][:4] + ((None, None) if (alle[n][4] or "").split("#")[0].strip("/") == hier else alle[n][4:6]) + (alle[n][6],))) for n in namen)
    g = "g3" if len(namen) >= 3 else "g2"
    i = f'<p class="muted" style="max-width:720px">{intro}</p>' if intro else ""
    return f"""<section class="bg-white" id="pakete"><div class="wrap"><span class="eyebrow">Pakete</span><h2>{titel}</h2>{i}
<div class="grid {g}" style="margin-top:24px">{karten}</div>
{FUSSNOTE if S in karten else ""}<p class="small muted" style="margin-top:16px">Voraussichtliche Kosten nach GOÄ. Auf Wunsch erhalten Sie vorab einen Kostenvoranschlag.</p></div></section>"""


# Seite -> (Paketnamen, Überschrift). Wird in rahmen.render vor den Fragen eingefügt.
AUF_SEITEN = {
    "internistische-sprechstunde": (["Gesundheitscheck", "Gesundheitscheck +"], "Zum Kennenlernen: unsere Gesundheitschecks"),
    "umweltmedizin": (["Umweltbelastungscheck"], "Paket zur Umweltmedizin"),
    "darmgesundheit": (["Darmgesundheit-Reset"], "Paket für Darm und Verdauung"),
    "sub-health-syndrom": (["Stress und Erschöpfung", "Energie-Check"], "Pakete bei Stress und Erschöpfung"),
    "inuspherese-zentrum-stuttgart": (["INUSpherese", "INUSpherese +", "INUSpherese ++"], "Pakete zur INUSpherese"),
    "medizin/help-apherese": (["H.E.L.P.-Apherese"], "Paket zur H.E.L.P.-Apherese"),
    "medizin/regenerationskuren": (["Gesundheits-Reset ++"], "Alle drei Kuren in einem Paket"),
    "longevity": (["Longevity-Check +", "Longevity Package", "Longevity-Jahr"], "Mehr als ein Check"),
}

PAGES = []


# ------------------------------------------------------------ Vorschlag: INUSpherese-Pakete als Stufen
def inus_stufen():
    alle = _alle()
    basis = alle["INUSpherese"]
    plus_dazu = [f"1 Sitzung {GKHT}"]
    pp_dazu = [f"1 weitere Sitzung {GKHT} (insgesamt 2)",
               f"Nach 6 Wochen: 1 weitere Sitzung INUSpherese, 1 Begleitinfusion{S} und 1 {GKHT}"]

    def kopf(name, key, kurz):
        return (f'<div class="stufe-kopf"><div><h3>{name}</h3><p class="small muted" style="margin:0">{kurz}</p></div>'
                f'<p class="price" style="margin:0">{price(key)}</p></div>')

    def dazu(items, wort):
        return f'<div class="stufe-dazu"><span class="stufe-plus">{wort}</span>{liste(items)}</div>'

    innen = f'<div class="stufe s1">{kopf("INUSpherese", basis[1], "Der Einstieg: zwei Sitzungen mit Begleitdiagnostik.")}{liste(basis[3])}</div>'
    mitte = (f'<div class="stufe s2">{kopf("INUSpherese +", "paket_inus_plus", "Alles aus INUSpherese, plus Wärme.")}'
             f'<div class="stufe-reihe">{innen}{dazu(plus_dazu, "+ zusätzlich")}</div></div>')
    aussen = (f'<div class="stufe s3">{kopf("INUSpherese ++", "paket_inus_plus_plus", "Alles aus INUSpherese +, plus eine zweite Runde nach sechs Wochen.")}'
              f'<div class="stufe-reihe">{mitte}{dazu(pp_dazu, "+ zusätzlich")}</div></div>')
    css = """<style>
.stufe{border-radius:var(--radius);padding:20px;display:flex;flex-direction:column;gap:14px}
.stufe.s3{background:#E3E9E2;border:2px solid var(--euca-deep)}
.stufe.s2{background:var(--flax);border:2px solid var(--stone)}
.stufe.s1{background:var(--white);border:2px solid var(--slate)}
.stufe-kopf{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;flex-wrap:wrap}
.stufe-kopf h3{margin:0}
.stufe-reihe{display:grid;grid-template-columns:minmax(0,1fr) 240px;gap:20px;align-items:start}
.stufe.s3>.stufe-reihe{grid-template-columns:minmax(0,1fr) 260px}
.stufe-dazu{padding-top:4px}
.stufe-plus{display:inline-block;font-weight:700;font-size:14px;letter-spacing:.04em;text-transform:uppercase;color:var(--euca-deep);margin-bottom:6px}
.stufe.s2 .stufe-plus{color:#7A6A5F}
@media (max-width:900px){.stufe-reihe,.stufe.s3>.stufe-reihe{grid-template-columns:1fr}.stufe{padding:14px}}
</style>"""
    return css + aussen


def _vorschlag():
    body = f"""{hero('Vorschlag · nicht veröffentlicht', 'INUSpherese-Pakete als Stufen',
    'Entwurf für die Paketdarstellung auf der INUSpherese-Seite: Jedes Paket umschließt das vorherige. Innen steht das Basispaket, jeder größere Kasten zeigt, was hinzukommt, mit dem jeweiligen Gesamtpreis.', '')}
<section class="bg-white" id="pakete"><div class="wrap"><span class="eyebrow">Pakete</span><h2>Pakete zur INUSpherese</h2>
<p class="muted" style="max-width:720px">Die Pakete bauen aufeinander auf. Der Preis oben rechts gilt jeweils für das ganze Paket.</p>
<div style="margin-top:24px">{inus_stufen()}</div>{FUSSNOTE}
<p class="small muted" style="margin-top:16px">Voraussichtliche Kosten nach GOÄ. Auf Wunsch erhalten Sie vorab einen Kostenvoranschlag.</p></div></section>"""
    return body


PAGES.append(Page("vorschlag/inuspherese-pakete", "Vorschlag INUSpherese-Pakete · UMI Stuttgart",
                  "Entwurf, nicht veröffentlicht.", _vorschlag(), line="med"))
