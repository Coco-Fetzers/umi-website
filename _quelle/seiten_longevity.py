"""Linie UMI Longevity (Ansprache: du)."""
from rahmen import Page, a, book, tel, faq, price, price_labor, doctolib_termin as dtermin
from bausteine import hero, liste, schritte, paket, team_mini, gutschein_hinweis, kosten_box
from seiten_medizin import kuren_html
import config as C
from seiten_pakete import LAB_LONGEVITY

LON = [("longevity/", "UMI Longevity")]


def card(t, tag, n, d, p, more="Mehr erfahren →"):
    pr = f'<span class="price">{p}</span>' if p else ""
    return a(t, f'<span class="tag">{tag}</span><h3>{n}</h3><p>{d}</p>{pr}<span class="more">{more}</span>', "card")


def longevity():
    PF_KARTE = f"""{card('longevity/pflanzenwissen/', 'Beratung', 'Pflanzenwissen', 'Heilpflanzen verstehen und sicher anwenden, mit unserer Phytopraktikerin. Auch zu den Wechseljahren.', 'ab ' + price('pflanzen_30', prefix=''))}"""
    AP_BLOCK = f"""<div id="apherese"><span class="eyebrow">Premium</span><h2>Apherese</h2>
{card('longevity/apherese-reset/', 'Premium', 'Apherese Reset', 'Zwei Sitzungen INUSpherese, Labor vorher und nachher und Auswertungsgespräch, Eluat-Analyse optional.', price('apherese_reset'))}</div>"""
    return f"""{hero('UMI Longevity', 'Wissen, wo du stehst. <em>Gezielt etwas tun.</em>',
    'Für Gesunde, die verstehen wollen, wie es um ihre Gesundheit steht, und dranbleiben möchten. Ärztlich begleitet, mit Messwerten statt Versprechen und einem Plan, der zu deinem Alltag passt.',
    book('Longevity-Gespräch buchen') + a('longevity/preise/', 'Alle Preise', 'btn ghost'), 'lon')}
<section class="bg-white" id="messen"><div class="wrap"><span class="eyebrow">Messen</span><h2>Wissen, wo du stehst</h2>
<div class="grid g3" style="margin-top:24px">
{card('longevity/check/', 'Start hier', 'Longevity Kompass', 'Longevity-Gespräch, Labor mit UMI Zellprofil (rund 45 Werte, Zellenergie, Zellschutz, stille Entzündung), VNS-Messung, Ultraschall und Auswertung mit persönlichem Plan.', price_labor('longevity_check'))}
{card('longevity/#pakete', 'Mehr messen', 'Longevity Kompass Plus', 'Der Check mit UMI Zellprofil Plus: zusätzlich Schwermetalle.', price_labor('longevity_check_plus'))}
{card('energie-check/', 'Immer müde?', 'Energie-Kompass', 'Wenn du dich ständig erschöpft fühlst, schauen wir in der Medizin genauer hin.', price_labor('energie_check'), 'Zum Energie-Kompass →')}
</div></div></section>
<section id="auftanken"><div class="wrap"><span class="eyebrow">Auftanken</span><h2>Infusionen und Regeneration</h2>
<div class="grid g3" style="margin-top:24px">
{card('longevity/nad-infusion/', 'Infusion', 'NAD+-Infusion und NAD+-Kur', 'NAD+ 250 mg, einzeln oder als Kur mit 5 oder 10 Infusionen, mit ärztlichem Gespräch vor der ersten Infusion.', price('nad_infusion') + ' je Infusion')}
{card('longevity/infusionen/', 'Menü', 'Infusionsmenü', '17 Infusionen mit klaren Rezepturen, von Winter über Night Out bis NAD+. Ohne Formular vorab, mit kurzem ärztlichem Gespräch.', 'ab ca. ' + price('infusion_ab', ''))}
{card('longevity/regenerationskuren/', 'Kur', 'Regenerationskuren', 'Ganzkörperhyperthermie, Oxyvenierung oder Farblaser: feste Termine, die du dir für Erholung freihältst.', 'ab ca. ' + price('hyperthermie_sitzung', ''))}
</div></div></section>
<section class="bg-white" id="ergaenzen"><div class="wrap"><div class="grid g2 gleich">
<div><span class="eyebrow">Ergänzen</span><h2>Ernährung und Mikronährstoffe</h2>
{card('longevity/supplement-analyse/', 'Analyse', 'Nährstoff-Kompass', 'Was dir fehlt, was du schon nimmst und was davon sinnvoll ist. Mit schriftlichem Plan.', price_labor('supplement_analyse'))}
{('<div style="margin-top:16px">' + PF_KARTE + '</div>') if C.APHERESE_RESET_AKTIV else ''}</div>
{AP_BLOCK if C.APHERESE_RESET_AKTIV else '<div><span class="eyebrow">Beratung</span><h2>Pflanzenwissen</h2>' + PF_KARTE + '</div>'}
</div></div></section>
<section id="ausgleichen"><div class="wrap"><div class="grid g2">
<div class="box"><span class="eyebrow">Ausgleichen · bald</span><h3>Stress, Schlaf, Hormone</h3><p>Stress-Messung mit VNS-Analyse, Entspannungstraining und {a('longevity/pflanzenwissen/', 'Pflanzenwissen')} für die Wechseljahre für Frauen. Bis die eigenen Angebote stehen, frag gern im Longevity-Gespräch danach.</p></div>
<div class="box"><span class="eyebrow">Dranbleiben</span><h3>Check-ins</h3><p>Nach 3 oder 6 Monaten schauen wir gemeinsam, was sich verändert hat. Check-ins buchst du direkt online.</p>{book('Check-in buchen', 'btn small ghost')}</div>
</div></div></section>
<section class="bg-soft"><div class="wrap"><div class="split">
<div><h2>So arbeiten wir</h2>{schritte([
    ('Longevity-Gespräch', ' mit unserer Ärztin: deine Ziele, deine Geschichte, was du schon tust.'),
    ('Messen', ' Labor und Messungen, die über den Routine-Check hinausgehen.'),
    ('Auswertung', ' Wir erklären die Werte und machen einen Plan, der in deinen Alltag passt.'),
    ('Check-in', ' Nach einigen Monaten wird nachgemessen.')])}</div>
<div class="box nicht-tun"><h3>Was wir nicht tun</h3><ul>
<li><span aria-hidden="true">✕</span>keine Verjüngungsversprechen</li>
<li><span aria-hidden="true">✕</span>keine Wundermittel</li>
<li><span aria-hidden="true">✕</span>keine Behandlung ohne ärztliche Aufklärung</li></ul>
<p>Longevity heißt für uns: gesund älter werden, mit Wissen statt Bauchgefühl.</p></div>
</div></div></section>
{gutschein_hinweis(True)}"""


def check():
    return paket(
        eyebrow="Paket · UMI Longevity", line="lon", du=True,
        h1="Longevity Kompass: dein Longevity-Check in Stuttgart",
        lead="Wissen, wo du stehst. Der Longevity Kompass misst, was für gesundes Älterwerden zählt: Entzündung, Blutzucker, Blutfette, Mikronährstoffe und dein Nervensystem. Danach bekommst du einen persönlichen Plan.",
        preis_html=price_labor("longevity_check"),
        enthalten=["Longevity-Gespräch mit der Ärztin (ca. 45 Minuten)", "Longevity-Labor mit UMI Zellprofil, rund 45 Werte: UMI Kernprofil plus Zellenergie, Zellschutz, stille Entzündung und HOMA-Index",
                   "Nervensystem-Messung (VNS)", "Ultraschall des Oberbauchs (Leber, Gallenblase, Bauchspeicheldrüse, Nieren)", "Auswertung mit persönlichem Plan"],
        ablauf=[("Longevity-Gespräch", " Ziele, Vorgeschichte, Lebensstil."), ("Blutabnahme und VNS-Messung", " am selben Termin, nüchtern."),
                ("Auswertung", " nach etwa zwei bis drei Wochen in der Praxis. Wenn du außerhalb Baden-Württembergs wohnst, ist sie auch per Telefon oder Video möglich."), ("Check-in", " nach 3 oder 6 Monaten, wenn du magst.")],
        passt=["du gesund bist und wissen willst, wo du stehst", "du gezielt etwas tun willst statt zu raten", "du Wert auf eine ärztliche Einordnung legst"],
        passt_nicht=["du akute Beschwerden hast, dann ist der Energie-Kompass oder ein Erstgespräch in der Medizin besser", "du nur einzelne Werte ohne Gespräch willst"],
        team=["kafle"],
        intro_extra=f"""<section class="tight"><div class="wrap"><div class="note"><b>In den Wechseljahren?</b> Viele Frauen zwischen 45 und 55 kommen mit Fragen zu Hormonen, Schlaf und Energie. Sag es uns im Gespräch, dann ergänzen wir den Check passend.</div>
<div class="box" style="margin-top:16px"><h3>Diese Laborwerte gehören zum Longevity Kompass (UMI Zellprofil)</h3>{liste(LAB_LONGEVITY)}<p class="small muted" style="margin:8px 0 0">Rund 500 Laborwerte verfügbar. In der Beratung wählen wir gern auch andere Werte. {a('labordiagnostik/#laborprofile', 'Alle UMI Laborprofile')}</p></div>
<div class="box" style="margin-top:16px"><h3>Longevity Kompass Plus (UMI Zellprofil Plus)</h3><p>Zusätzlich Schwermetalle, auf Wunsch mit Kontrolle nach 6 Monaten gegen Aufpreis. Preis {price_labor('longevity_check_plus', inline=True)}.</p></div>
<div class="box" style="margin-top:16px">{WECHSELJAHRE}<p style="margin:0">{a('longevity/pflanzenwissen/#wechseljahre', 'Zur Beratung Pflanzenwissen')}</p></div></div></section>""",
        faqs=[("Muss ich nüchtern kommen?", "Ja, bitte komm zur Blutabnahme nüchtern. Wasser ist erlaubt."),
              ("Zahlt die Krankenversicherung?", "Vorsorge ohne Beschwerden wird in der Regel nicht erstattet. Was es kostet, sagen wir dir vorher gern, auf Wunsch auch als Kostenvoranschlag."),
              ("Was passiert nach dem Check?", "Du bekommst einen Plan. Je nach Ergebnis kann das Ernährung, Bewegung, Mikronährstoffe, eine Infusion oder einfach ein Check-in in sechs Monaten sein."),
],
        next_step=("Nach dem Check: gezielt auftanken.", "longevity/nad-infusion/", "Zur NAD+-Kur"))


def _infusion_url():
    """Ein Ziel für alle Infusions-Knöpfe: Kategorie-Link, sonst Test-Terminart, sonst Profil."""
    return C.DOCTOLIB_INFUSION_LINK or (C.DOCTOLIB_DEEPLINK.format(motiv=C.DOCTOLIB_INFUSION_MOTIV, kennung="infusion") if C.DOCTOLIB_INFUSION_MOTIV else None)


def nad():
    return paket(
        termin_url=_infusion_url(),
        eyebrow="Infusion · UMI Longevity", line="lon", du=True,
        h1="NAD+-Infusion und NAD+-Kur in Stuttgart",
        lead="NAD+ ist ein Coenzym, das in jeder Zelle am Energiestoffwechsel beteiligt ist. Bei UMI bekommst du NAD+ in 250 mg als Infusion, langsam über etwa 3 Stunden. Vor der ersten Infusion führt die Ärztin ein ausführliches Aufklärungsgespräch mit dir. Einzeln oder als Kur mit 5 oder 10 Infusionen.",
        preis_html="ca. " + price("nad_infusion", "") + ' je Infusion, inklusive ärztlichem Gespräch<sup><a href="../infusionen/#sterne" title="Hinweise zum Preis" style="text-decoration:none">*</a></sup>',
        enthalten=["Ausführliches Aufklärungsgespräch vor der ersten Infusion mit Prüfung, ob NAD+ zu dir passt, kurzes Gespräch vor jeder weiteren", "NAD+ 250 mg in ruhiger Atmosphäre, langsam über etwa 3 Stunden",
                   "Überwachung durch unser Team", "Kur: 5 oder 10 Infusionen, Preis = Summe der Einzelinfusionen"],
        ablauf=[("Gesundheitsbogen und Gespräch", " 10 Minuten früher kommen, Bogen ausfüllen, dann Gespräch mit der Ärztin."), ("Erste Infusion", " langsam, damit du sie gut verträgst."),
                ("Weitere Termine", " bei einer Kur meist ein- bis zweimal pro Woche."), ("Check-in", " Wie ging es dir, wie geht es weiter?")],
        passt=["du gesund bist und deine Regeneration unterstützen willst", "du eine ärztlich begleitete Infusion suchst, keine Drip-Bar"],
        passt_nicht=["du schwanger bist oder stillst", "du unter die Anti-Doping-Regeln fällst (Infusionen über 100 ml sind dort verboten)", "du eine schnelle Wirkung erwartest"],
        team=["kafle", "buergler"],
        faqs=[("Wie lange dauert eine NAD+-Infusion?", "Etwa 3 Stunden für 250 mg. Eine zu schnelle Gabe ist unangenehm, deshalb lassen wir uns Zeit."),
              ("Was ist im Preis enthalten?", "Das ärztliche Gespräch, beim ersten Mal ausführlich, die Infusion selbst und die Überwachung. Erhältst du NAD+ innerhalb von 4 Wochen erneut, wird das Gespräch nicht noch einmal berechnet. Die Infusion kostet dann ca. 30 € weniger. Das ist kein Rabatt, es fällt eine Leistung weg."),
              ("Ist NAD+ sicher?", "Infusionen sind ein medizinischer Eingriff. Häufig sind Druckgefühl, Übelkeit oder Kreislaufreaktionen, wenn NAD+ zu schnell läuft. Deshalb gibt es NAD+ bei uns nur nach ärztlichem Gespräch, langsam und unter Aufsicht."),
              ("Wie viele Infusionen brauche ich?", "Das besprechen wir vor der ersten Infusion. Viele starten mit einer einzelnen Infusion. Eine Kur kostet die Summe der Einzelinfusionen.")],
        next_step=("Noch mehr wissen?", "longevity/infusionen/", "Zum Infusionsmenü"))


INFUSIONEN = [
    # (Name, Inhalt, Preis-Schlüssel in config.INFUSIONSPREISE)
    ("Winter", "Vitamin C 7,5 g, Zink, Lysin", "winter"),
    ("Winter Plus", "Eumetabol Immun: Fertigpräparat mit Vitaminen, Spurenelementen und Aminosäuren", "winter_plus"),
    ("Myers-Infusion", "Vitamin C, B-Vitamine, Folsäure", "myers"),
    ("Recharge", "Mikronährstoff-Rezeptur als Fertigpräparat", "recharge"),
    ("Recharge Plus", "erweiterte Mikronährstoff-Rezeptur nach Protokoll der Praxis", "recharge_plus"),
    ("Recharge Premium", "Eumetabol Fatigue: Fertigpräparat mit Mikronährstoffen", "recharge_premium"),
    ("Sport", "vier Aminosäuren", "sport"),
    ("Sport Plus", "L-Carnitin, Glutathion, Mineralien, Vitamin C, B-Vitamine u. a.", "sport_plus"),
    ("Night Out", "Elektrolyte, Glukose, Magnesium · am besten vor dem Abend", "night_out"),
    ("Longevity", "Eumetabol Detox: Fertigpräparat mit Mikronährstoffen", "longevity"),
    ("Longevity Plus", "mit Spermidin", "longevity_plus"),
    ("Longevity Premium", "mit Polyphenolen aus der Olive (Oliphenolia)", "longevity_premium"),
    ("Glow", "Rezeptur für Haut und Haar", "glow"),
    ("Glow Plus", "Rezeptur für Haut und Haar mit Spermidin", "glow_plus"),
    ("Mito", "Mitochondrien-Rezeptur", "mito"),
    ("Mito Plus", "Mitochondrien-Rezeptur mit Spermidin", "mito_plus"),
    ("NAD+", "NAD+ 250 mg, langsam über etwa 3 Stunden", "nad"),
]

AUSFUEHRLICH = {"nad"}

STERN1 = ("Jeder Preis enthält ein kurzes ärztliches Gespräch vor der Infusion. Erhältst du dieselbe Infusion innerhalb von 4 Wochen erneut, "
          "wird das Gespräch nicht noch einmal berechnet. Die Infusion kostet dann ca. 10 € weniger, bei NAD+ ca. 30 € weniger. "
          "Abgerechnet wird nach der GOÄ, nach der Behandlung.")
STERN2 = "Vor der ersten Infusion führt unsere Ärztin ein ausführliches Aufklärungsgespräch. Es ist im Preis enthalten."


def infusionen():
    url = _infusion_url()
    def one(v):
        return "ca.&nbsp;" + v.replace(" €", "&nbsp;€") if v else '<span class="preis-offen" title="Preis folgt nach Freigabe">…&nbsp;€</span>'

    def name(n, k):
        t = a("longevity/nad-infusion/", n) if n == "NAD+" else n
        return f"<b>{t}</b>" + ('<sup><a href="#sterne" style="text-decoration:none">**</a></sup>' if k in AUSFUEHRLICH else "")

    rows = "".join(f'<tr><td>{name(n, k)}</td><td style="font-weight:400;white-space:normal">{i}</td>'
                   f'<td style="white-space:nowrap">{one(C.INFUSIONSPREISE[k])}</td></tr>' for n, i, k in INFUSIONEN)
    table = (f'<div class="table-wrap"><table class="price-table"><tr><th>Infusion</th><th>Inhalt</th>'
             f'<th>Preis<sup><a href="#sterne" style="text-decoration:none">*</a></sup></th></tr>{rows}</table></div>')
    fh, fld = faq([
        ("Gibt es vor jeder Infusion ein Arztgespräch?", "Ja. Wir sind eine Arztpraxis, deshalb gibt es vor jeder Infusion ein kurzes ärztliches Gespräch. Darauf kann man nicht verzichten. Es ist im Preis enthalten."),
        ("Bei welchen Infusionen ist das Gespräch ausführlicher?", "Bei NAD+. Vor der ersten Infusion führt unsere Ärztin ein ausführliches Aufklärungsgespräch, dafür planen wir beim ersten Termin mehr Zeit ein. Auch das ist im Preis enthalten."),
        ("Muss ich vorher ein Formular ausfüllen?", "Nein. Komm einfach 10 Minuten früher. Den kurzen Gesundheitsbogen füllst du bei uns aus."),
        ("Was bedeutet „Plus“?", "Die Plus- und Premium-Varianten haben eine erweiterte Rezeptur mit aufwendigeren Präparaten."),
        ("Warum kostet dieselbe Infusion innerhalb von 4 Wochen weniger?", "Weil das ärztliche Gespräch nach der GOÄ innerhalb von 4 Wochen nur einmal berechnet werden darf. Das ist kein Rabatt, es fällt einfach eine Leistung weg."),
        ("Was kostet eine Kur?", "Eine Kur kostet die Summe der Einzelinfusionen. Rabatte gibt es bei uns nicht."),
    ])
    body = f"""{hero('Auftanken · UMI Longevity', 'Infusionsmenü in Stuttgart',
    '17 Infusionen mit klaren Inhaltsstoffen. Vor jeder Infusion sprichst du kurz mit unserer Ärztin, das ist im Preis enthalten. Ohne Formular vorab.',
    book('Infusion buchen', url=url) + a('#menue', 'Zum Menü', 'btn ghost'), 'lon',
    f'<p class="price-line"><b>Infusionen ab ca. {price("infusion_ab", "")}<sup><a href="#sterne" style="text-decoration:none">*</a></sup></b> · inklusive ärztlichem Gespräch · nach GOÄ</p>')}
<section class="bg-white" id="menue"><div class="wrap"><div class="split wide">
<div><span class="eyebrow">Das Menü</span><h2>Alle Infusionen</h2>{table}<div class="btns" style="margin-top:20px">{book('Infusion buchen', url=url)}</div></div>
<div class="box"><h3>So läuft es ab</h3>{schritte([
    ('Buchen', ' online oder am Telefon, ohne Formular.'),
    ('10 Minuten früher kommen', ' und den kurzen Gesundheitsbogen ausfüllen.'),
    ('Kurzes ärztliches Gespräch', ' vor jeder Infusion: Wie geht es dir, passt die Infusion heute? Bei NAD+ führt die Ärztin vor der ersten Infusion ein ausführliches Aufklärungsgespräch.**'),
    ('Infusion', ' in Ruhe, unter Aufsicht.')])}</div>
</div></div></section>

<section class="tight" id="sterne"><div class="wrap"><div class="note"><p style="margin:0 0 8px"><b>*</b> {STERN1}</p><p style="margin:0"><b>**</b> {STERN2}</p></div></div></section>

<section class="bg-white"><div class="wrap"><div class="grid g2">
<div class="box"><h3>Warum ärztlich?</h3><p>Das Bundesinstitut für Arzneimittel hat 2026 vor unkontrollierten Infusionen in Drip-Bars gewarnt. Bei uns gibt es jede Infusion nur nach ärztlichem Gespräch, mit Prüfung von Gegenanzeigen und unter Aufsicht. Wir versprechen keine Wirkung.</p></div>
{kosten_box(True, '<p>Jeder Preis enthält das kurze ärztliche Gespräch vor der Infusion. Eine Kur kostet die Summe der Einzelinfusionen.</p>')}
</div></div></section>
{team_mini(['kafle', 'buergler'], True)}{fh}{gutschein_hinweis(True)}"""
    return body, [fld]


def regeneration_lon():
    body = f"""{hero('Auftanken · UMI Longevity', 'Regenerationskuren: Zeit für Erholung',
    'Feste Termine, die du dir für dich freihältst. Ganzkörperhyperthermie, Oxyvenierung oder Farblaser, jeweils als Kur mit festem Ablauf und nach ärztlichem Vorgespräch.',
    book('Vorgespräch buchen', url=dtermin('hyperthermie_beratung')) + a('ganzkoerperhyperthermie/', 'Mehr zur Hyperthermie', 'btn ghost'), 'lon')}
<section class="bg-white"><div class="wrap"><div class="grid g3">{kuren_html(True)}</div></div></section>
<section><div class="wrap"><div class="split"><div><h2>So läuft eine Kur ab</h2>{schritte([
    ('Vorgespräch', ' Passt die Kur zu dir? Gibt es Gegenanzeigen?'), ('Termine', ' über einige Wochen, ein- bis zweimal pro Woche.'),
    ('Check-in', ' Wie ging es dir, was machst du weiter?')])}</div>{kosten_box(True)}</div></div></section>
{team_mini(['kafle', 'gusic', 'gentsch'], True)}{gutschein_hinweis(True)}"""
    return body


def supplement():
    return paket(
        eyebrow="Ergänzen · UMI Longevity", line="lon", du=True,
        h1="Nährstoff-Kompass: was du wirklich brauchst",
        lead="Viele nehmen Nahrungsergänzung nach Gefühl. Der Nährstoff-Kompass misst deinen Mikronährstoffstatus, prüft deine Präparate und macht daraus einen schriftlichen Plan.",
        preis_html=price_labor("supplement_analyse"),
        enthalten=["Gespräch zu Ernährung und bisherigen Präparaten", "Mikronährstoffstatus im Blut (Vitamine, Mineralstoffe, Spurenelemente)",
                   "Prüfung der Präparate, die du schon nimmst", "Befundbesprechung", "Schriftlicher Plan"],
        ablauf=[("Gespräch", " Bring deine Präparate oder Fotos der Packungen mit."), ("Blutabnahme", " am selben Termin."),
                ("Plan", " Was weg kann, was fehlt, in welcher Dosis.")],
        passt=["du Nahrungsergänzung nimmst oder nehmen willst", "du wissen willst, ob sie sinnvoll ist", "du vegan oder vegetarisch lebst"],
        passt_nicht=["du Beschwerden abklären lassen möchtest, dann ist UMI Medizin der bessere Start"],
        team=["kafle", "buergler"],
        faqs=[("Verkauft ihr Supplemente?", "Nein. Wir empfehlen, was sinnvoll ist, du kaufst, wo du willst."),
              ("Brauche ich vorher den Longevity Kompass?", "Nein, der Nährstoff-Kompass geht auch allein. Beides zusammen ergänzt sich gut.")],
        next_step=("Mehr als Mikronährstoffe messen?", "longevity/check/", "Zum Longevity Kompass"))



WECHSELJAHRE = """<p><b>Die Wechseljahre mit Pflanzenwissen begleiten.</b> Hitzewallungen, unruhige Nächte, wechselnde Stimmung: Viele Frauen möchten in dieser Zeit wissen, was sie selbst tun können. Evelyn Gentsch hat sich in ihrer Ausbildung zur Phytopraktikerin intensiv mit Pflanzen in den Wechseljahren beschäftigt. Sie erklärt dir, welche Pflanzen traditionell verwendet werden, was über sie bekannt ist und worauf du bei Qualität und Wechselwirkungen achten solltest.</p>"""


def pflanzen():
    fh, fld = faq([
        ("Ist das eine Behandlung?", "Nein. Die Beratung ist Gesundheitsbildung. Evelyn Gentsch stellt keine Diagnosen und behandelt keine Krankheiten. Bei Beschwerden sprichst du bitte zuerst mit unserer Ärztin."),
        ("Was bringe ich mit?", "Tees, pflanzliche Präparate oder Nahrungsergänzung, die du schon nimmst, gern auch als Foto der Packung, und eine Liste deiner Medikamente."),
        ("Zahlt die Krankenkasse?", "In der Regel nicht. Die Beratung ist keine ärztliche Leistung. Die Kosten nennen wir dir gern vorab."),
    ])
    themen = "".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in [
        ("Pflanzenwissen für die Wechseljahre", "Welche Pflanzen in dieser Lebensphase traditionell verwendet werden, was die Forschung dazu sagt und wie du sie in deinen Alltag einbaust."),
        ("Gut durch Herbst und Winter", "Tees, Küchenkräuter und Gewohnheiten für die kalte Jahreszeit."),
        ("Frühjahrskur mit Kräutern", "Bitterstoffe, Wildkräuter und eine leichte Frühjahrsküche."),
        ("Ruhig schlafen, gelassen bleiben", "Pflanzen und Rituale für den Abend."),
        ("Familie und Kinder", "Für Eltern: was in die Kräuter-Hausapotheke gehört, welche Tees, Wickel und Auflagen sich im Familienalltag bewährt haben, und woran du erkennst, wann dein Kind zur Kinderärztin oder zum Kinderarzt gehört."),
    ])
    body = f"""{hero('Ergänzen · UMI Longevity', 'Pflanzenwissen für deinen Alltag',
    'Heilpflanzen verstehen, sicher anwenden, selbst zubereiten. Pflanzen begleiten Menschen seit Jahrhunderten. Aber welcher Tee passt zu dir, worauf achtest du bei Qualität und Zubereitung, und was verträgt sich mit Medikamenten oder Nahrungsergänzung? Unsere Phytopraktikerin Evelyn Gentsch nimmt sich Zeit für deine Fragen und gibt dir Wissen mit, das du zu Hause direkt umsetzen kannst.',
    book('Beratung buchen') + tel('btn ghost', 'Anrufen'), 'lon')}
<section class="bg-white" id="themen"><div class="wrap"><span class="eyebrow">Themen</span><h2>Worüber wir sprechen können</h2>
<div class="grid g3" style="margin-top:24px">{themen}</div></div></section>
<section id="wechseljahre"><div class="wrap narrow">{WECHSELJAHRE}</div></section>
<section class="bg-white"><div class="wrap"><div class="split">
<div><h2>So läuft es ab</h2>{schritte([
    ('Fragebogen', ' Du füllst vorab einen kurzen Fragebogen aus.'),
    ('Gespräch', ' 45 oder 60 Minuten über deine Fragen, deinen Alltag und das, was dir schmeckt.'),
    ('Zusammenfassung', ' Du bekommst sie schriftlich, mit Pflanzen, Zubereitung und Bezugsquellen.')])}</div>
<div class="box"><h3>Gut zu wissen</h3><p style="margin:0">Die Beratung ist Gesundheitsbildung und ersetzt keine ärztliche Untersuchung oder Behandlung. Evelyn Gentsch stellt keine Diagnosen und behandelt keine Krankheiten. Wenn du Beschwerden hast, schwanger bist oder regelmäßig Medikamente nimmst, sprich bitte zuerst mit unserer Ärztin oder deiner Hausärztin. Bei Kindern ersetzt die Beratung nicht den Besuch in der Kinderarztpraxis.</p></div>
</div></div></section>
<section><div class="wrap"><div class="grid g2">
<div class="box"><h3>Kosten</h3><table class="price-table">
<tr><td style="white-space:normal;font-weight:400">Pflanzenwissen-Gespräch, 60 Min., mit schriftlicher Zusammenfassung</td><td>{price('pflanzen_60', prefix='')}</td></tr>
<tr><td style="white-space:normal;font-weight:400">Pflanzenwissen-Gespräch, 45 Min.</td><td>{price('pflanzen_45', prefix='')}</td></tr>
<tr><td style="white-space:normal;font-weight:400">Folgegespräch, 30 Min.</td><td>{price('pflanzen_30', prefix='')}</td></tr></table>
<p class="small muted" style="margin:12px 0 0">Preise inkl. 19 % MwSt. Die Beratung ist keine ärztliche Leistung und wird in der Regel nicht von Krankenkassen erstattet. Kosten nennen wir dir gern vorab.</p></div>
<div class="box"><h3>Passt gut dazu</h3><p>Der {a('longevity/supplement-analyse/', 'Nährstoff-Kompass')} zeigt, welche Nährstoffe dir fehlen. Der {a('longevity/check/', 'Longevity Kompass')} zeigt, wo du gesundheitlich stehst.</p></div>
</div></div></section>
{team_mini(['gentsch'], True)}{fh}{gutschein_hinweis(True)}"""
    return body, [fld]


def reset():
    return paket(
        termin_url=dtermin("inus_beratung"),
        eyebrow="Premium · UMI Longevity", line="lon", du=True,
        h1="Apherese Reset in Stuttgart",
        lead="Die Apherese filtert das Blutplasma außerhalb des Körpers. Im Apherese Reset verbinden wir zwei Sitzungen INUSpherese mit Labor vorher und nachher, Eluat-Analyse und einem Auswertungsgespräch. Für Gesunde, ärztlich begleitet. Im Raum Stuttgart gibt es die INUSpherese® nur bei uns.",
        preis_html=price("apherese_reset"),
        enthalten=["Vorgespräch mit der Ärztin", "Labor vorher und nachher (Entzündung, Blutfette, Schadstoffe)", "2 Sitzungen INUSpherese",
                   "Eluat-Analyse optional, ca. 81&nbsp;€ bis 925&nbsp;€ je nach Umfang (nicht im Paketpreis enthalten)", "Auswertungsgespräch"],
        ablauf=[("Vorgespräch", " Passt die Apherese zu dir? Aufklärung über Ablauf und Risiken."), ("Labor", " Ausgangswerte."),
                ("Zwei Sitzungen", " je etwa zwei bis drei Stunden, im Abstand von zwei bis drei Tagen."), ("Auswertung", " Eluat-Analyse und Labor danach, gemeinsam besprochen.")],
        passt=["du gesund bist und dich für die Apherese interessierst", "du Messwerte vorher und nachher sehen willst", "du dir zwei Behandlungstage freihalten kannst"],
        passt_nicht=["du schwanger bist", "Gegenanzeigen dagegen sprechen, das prüfen wir im Vorgespräch"],
        team=["kafle", "gusic", "gentsch"],
        intro_extra=f"""<section class="tight"><div class="wrap"><div class="grid g2">
<div class="box"><h3>INUSpherese einzeln</h3><p>Doppelmembran-Filtration des Plasmas, ca. 2 bis 3 Stunden, mit Vorgespräch. Einziger Anbieter im Raum Stuttgart. Voraussichtlich: Aufklärungsgespräch {price('inus_aufklaerung', '')}, zwei Behandlungen innerhalb von 3 bis 4 Tagen {price('apherese_programm', '')}, Folgebehandlungen je {price('apherese_sitzung', '')}.</p></div>
</div></div></section>""",
        faqs=[("Warum kostet der Reset nicht mehr als das Apherese-Programm?", "Es ist dieselbe Behandlung. Der Unterschied liegt in Begleitdiagnostik und Ziel, nicht in der Apherese selbst."),
              ("Zahlt die Versicherung?", "Bei Anwendung ohne medizinischen Anlass in der Regel nicht."),
              ("Was zeigt die Eluat-Analyse?", "Welche Bestandteile der Filter zurückgehalten hat. Was das für dich bedeutet, besprechen wir in der Auswertung.")],
        next_step=("Erst einmal wissen, wo du stehst?", "longevity/check/", "Zum Longevity Kompass"))


def preise():
    rows = [
        ("longevity/check/", "Longevity Kompass", "Gespräch, Labor, VNS, Auswertung", price_labor("longevity_check")),
        ("longevity/supplement-analyse/", "Nährstoff-Kompass", "Mikronährstoffe, Prüfung deiner Präparate, schriftlicher Plan", price_labor("supplement_analyse")),
        ("longevity/nad-infusion/", "NAD+-Infusion, 250 mg", "je Infusion, mit ärztlichem Gespräch, Kur = Summe der Einzelinfusionen", "ca. " + price("nad_infusion", "")),
        ("longevity/infusionen/", "Infusionsmenü", "17 Infusionen, je nach Infusion, mit kurzem ärztlichem Gespräch", "ab ca. " + price("infusion_ab", "")),
        ("longevity/regenerationskuren/", "Ganzkörperhyperthermie", "je Sitzung", price("hyperthermie_sitzung", "ca.")),
        ("longevity/regenerationskuren/", "Oxyvenierung", "12 Sitzungen", price("kur_oxyvenierung")),
        ("longevity/regenerationskuren/", "Farblaser", "12 Sitzungen", price("kur_farblaser")),
    ] + ([("longevity/apherese-reset/", "Apherese Reset", "2 Sitzungen, Labor, Auswertung, Eluat-Analyse optional", price("apherese_reset"))] if C.APHERESE_RESET_AKTIV else []) + [
        ("inuspherese-zentrum-stuttgart/", "INUSpherese, Aufklärungsgespräch", "einmalig", price("inus_aufklaerung", "ca.")),
        ("inuspherese-zentrum-stuttgart/", "INUSpherese, zwei Behandlungen", "innerhalb von 3 bis 4 Tagen", price("apherese_programm", "ca.")),
        ("inuspherese-zentrum-stuttgart/", "INUSpherese, Folgebehandlung", "je Behandlung", price("apherese_sitzung", "ca.")),
    ]
    tr = "".join(f'<tr><td>{a(t, n)}<br><span class="small muted">{d}</span></td><td>{p}</td></tr>' for t, n, d, p in rows)
    return f"""{hero('UMI Longevity', 'Preise auf einen Blick',
    'Alle Preise sind voraussichtliche Kosten nach der Gebührenordnung für Ärzte (GOÄ). Frag uns gern vorab, wir geben dir transparent Auskunft. Auf Wunsch bekommst du einen schriftlichen Kostenvoranschlag. Rabatte gibt es bei uns nicht, dafür klare Preise.',
    book('Termin buchen') + a('kosten/', 'Kosten und Erstattung', 'btn ghost'), 'lon')}
<section class="bg-white"><div class="wrap narrow"><table class="price-table"><tr><th>Angebot</th><th>Preis</th></tr>{tr}</table>
<p class="small muted" style="margin-top:14px">Vorsorgeleistungen werden von privaten Krankenversicherungen in der Regel nicht erstattet. Ob Umsatzsteuer anfällt, hängt von der Leistung ab.</p></div></section>
{gutschein_hinweis(True)}"""


PAGES = [
    Page("longevity", "Longevity Stuttgart: ärztlich begleitet · UMI Longevity",
         "UMI Longevity in Stuttgart: Longevity Kompass, NAD+-Infusion, Infusionsmenü und Nährstoff-Kompass. Ärztlich, mit Messwerten statt Versprechen.",
         longevity, line="lon", nav="lon", crumbs=[(None, "UMI Longevity")]),
    Page("longevity/check", "Longevity Kompass: Longevity-Check Stuttgart · UMI Longevity",
         "Longevity Kompass in Stuttgart: Longevity-Gespräch, Labor mit ApoB, Lp(a), HbA1c, Omega-3-Index, VNS-Analyse und persönlichem Plan. Jetzt online buchen.",
         check, line="lon", nav="lon", crumbs=LON + [(None, "Longevity Kompass")]),
    Page("longevity/nad-infusion", "NAD+ Infusion Stuttgart · UMI Longevity",
         "NAD+-Infusion (250 mg) und NAD+-Kur in Stuttgart, mit ärztlichem Gespräch und unter Aufsicht. Ablauf, Dauer und voraussichtliche Kosten ca. 349 €.",
         nad, line="lon", nav="lon", crumbs=LON + [(None, "NAD+")]),
    Page("longevity/infusionen", "Infusionstherapie Stuttgart: Infusionsmenü · UMI",
         "Infusionsmenü bei UMI Stuttgart: 17 Infusionen von Winter bis NAD+, mit kurzem ärztlichem Gespräch, ohne Formular vorab. Preise ab ca. 55 €.",
         infusionen, line="lon", nav="lon", crumbs=LON + [(None, "Infusionsmenü")]),
    Page("longevity/regenerationskuren", "Regenerationskuren · UMI Longevity Stuttgart",
         "Ganzkörperhyperthermie, Oxyvenierung oder Farblaser als Kur mit festen Terminen bei UMI Longevity in Stuttgart. Nach ärztlichem Vorgespräch.",
         regeneration_lon, line="lon", nav="lon", crumbs=LON + [(None, "Regenerationskuren")]),
    Page("longevity/supplement-analyse", "Mikronährstoffanalyse Stuttgart · UMI Longevity",
         "Nährstoff-Kompass (Supplement-Analyse) bei UMI Stuttgart: Mikronährstoffstatus messen, eigene Präparate prüfen, und schriftlicher Plan.",
         supplement, line="lon", nav="lon", crumbs=LON + [(None, "Nährstoff-Kompass")]),
    Page("longevity/pflanzenwissen", "Pflanzenwissen: Beratung zu Heilpflanzen in Stuttgart · UMI Longevity",
         "Heilpflanzen verstehen, sicher anwenden, selbst zubereiten: Beratung mit unserer Phytopraktikerin Evelyn Gentsch, auch zu den Wechseljahren. UMI Stuttgart.",
         pflanzen, line="lon", nav="lon", crumbs=LON + [(None, "Pflanzenwissen")]),

    Page("longevity/preise", "Preise UMI Longevity Stuttgart",
         "Alle Preise von UMI Longevity auf einen Blick: Longevity Kompass, NAD+, Infusionen, Kuren und INUSpherese. Voraussichtliche Kosten nach GOÄ.",
         preise, line="lon", nav="lon", crumbs=LON + [(None, "Preise")]),
]

if C.APHERESE_RESET_AKTIV:
    PAGES.append(
    Page("longevity/apherese-reset", "Apherese Reset: Blutwäsche für Gesunde · UMI",
         "Apherese Reset in Stuttgart: zwei Sitzungen INUSpherese, Labor vorher und nachher, Eluat-Analyse, Auswertung. Ärztlich begleitet.",
         reset, line="lon", nav="lon", crumbs=LON + [(None, "Apherese Reset")]))
