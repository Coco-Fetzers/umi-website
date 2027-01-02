"""Linie UMI Medizin (Ansprache: Sie) und die gemeinsame Apherese-Seite."""
from rahmen import Page, a, book, tel, faq, price, price_labor, doctolib_termin as dtermin
from bausteine import hero, liste, schritte, paket, team_mini, gutschein_hinweis, kosten_box, a_img
from seiten_dach import schema_svg
from grafiken import filterprinzip
from seiten_pakete import laborprofile_html, fokus_karte, profil_aufklapp, NEUPATIENT, LABORDAUER_TEXT
import config as C

MED = [("medizin/", "UMI Medizin")]


# ------------------------------------------------------------ Einstieg

SCHWERPUNKTE = [
    ("ganzheitliche-sprechstunde/", "Ganzheitliche Medizin", "Für alle, die nicht wissen, wo sie hinsollen. Wir nehmen Ihre ganze Geschichte auf und suchen nach Zusammenhängen."),
    ("internistische-sprechstunde/", "Innere Medizin", "Abklärung mit Labor, EKG und Ultraschall. Auch als Vorsorge-Untersuchung."),
    ("sub-health-syndrom/", "Erschöpfung und Energie", "Immer müde, aber die Werte sind normal? Wir schauen genauer hin."),
    ("long-covid-sprechstunde/", "Beschwerden nach Infektionen", "Wenn Beschwerden nach einer Infektion oder Impfung bleiben. Gründliche Abklärung und Begleitung."),
    ("umweltmedizin/", "Umweltmedizin", "Schwermetalle, Lösungsmittel, PFAS: Wir fragen nach Ihrer Umgebung und messen gezielt."),
    ("darmgesundheit/", "Darm und Verdauung", "Blähungen, Unverträglichkeiten, ein Bauch, der nicht zur Ruhe kommt? Mit Mikrobiom-Analyse und Plan."),
]


HP_SCHMERZ = '<p style="margin:8px 0 0">Wer lange mit Schmerzen lebt, nimmt oft über Jahre Schmerzmittel. Aurelia Bürgler setzt begleitend Ohrakupunktur mit sehr feinen Nadeln ein, je nach Beschwerden kombiniert mit einer Pulsationsmassage. Gleichzeitig lohnt sich der Blick auf die Ursache, denn Schmerz ist ein Signal. Bei Nervenschmerzen oder Migräne kann zum Beispiel ein Mangel an Mikronährstoffen eine Rolle spielen, den eine @LAB@ zeigt. Ihre Medikamente verändern Sie bitte nur in Absprache mit Ihrer Ärztin oder Ihrem Arzt.</p><p style="margin:8px 0 0">Akupunktur: 90&nbsp;€ je Sitzung.</p>'
HP_NEURAL = '<p style="margin:8px 0 0">Bei der Neuraltherapie nach Huneke wird ein örtliches Betäubungsmittel gezielt in den betroffenen Bereich gespritzt. Ziel ist, über das vegetative Nervensystem gereizte Strukturen zu beruhigen. Das Verfahren verbindet naturheilkundliches Denken mit einer schulmedizinischen Technik und ist meist wenig schmerzhaft.</p><p style="margin:8px 0 0"><b>Segmenttherapie:</b> kleine Injektionen oder Infiltrationen in dem Körperabschnitt, in dem die Beschwerden liegen.<br><b>Störfeldtherapie:</b> kommt infrage, wenn die Segmenttherapie nicht anspricht, zum Beispiel an Narben.</p><p style="margin:8px 0 0">Häufige Einsatzbereiche sind schmerzhafte Muskelverhärtungen, gereizte Bänder, Sehnen und Muskelansätze, Rücken- und Gelenkschmerzen sowie Narben. Ob die Neuraltherapie für Sie infrage kommt, klären wir im Gespräch.</p>'


def _medizin_alt():
    import rahmen as _r
    # ME/CFS-Sprechstunde live (CoCo 29.12.2026), nur Deutsch
    sp_entwurf = _r.nur_de(a("me-cfs-sprechstunde/", '<span class="tag">Schwerpunkt</span><h3>ME/CFS-Sprechstunde</h3><p>Anlaufstelle für Menschen mit ME/CFS und anhaltender Erschöpfung: Begleitung und Behandlung einzelner Beschwerden, auch per Video.</p><span class="more">Mehr erfahren →</span>', "card"))
    kachel = lambda t, n, d: a(t, f'<span class="tag">Schwerpunkt</span><h3>{n}</h3><p>{d}</p><span class="more">Mehr erfahren →</span>', "card")
    sp = sp_entwurf + "".join(kachel(t, n, d) if t != "long-covid-sprechstunde/" else
                              _r.nur_de(kachel(t, "Long-COVID-Sprechstunde", "Anlaufstelle für Menschen mit Long COVID oder Post COVID und Beschwerden nach Infektionen. Begleitung mit Plan, auch per Video.")) + _r.nur_fremd(kachel(t, n, d))
                              for t, n, d in SCHWERPUNKTE)
    hp = liste([f'<details class="aufklapp"><summary>Akupunktur und Schmerzbegleitung</summary>{HP_SCHMERZ.replace('@LAB@', a('labordiagnostik/', 'Blutuntersuchung'))}</details>', f'<details class="aufklapp"><summary>Neuraltherapie</summary>{HP_NEURAL}</details>', "Stress und Entspannung", "Frauengesundheit", f"{a('medizin/kinder/', 'Kindergesundheit')}", "Naturheilkunde und ganzheitliche Begleitung",
                "Begleitung bei anhaltender Erschöpfung"])
    th = "".join((a(t, f'<span class="tag">{tag}</span><h3>{n}</h3><p>{d}</p><span class="more">Mehr erfahren →</span>', "card") if t else
                  f'<div class="card"><span class="tag">{tag}</span><h3>{n}</h3><p>{d}</p></div>') for t, tag, n, d in [
        ("inuspherese-zentrum-stuttgart/", "Apherese", "INUSpherese®", "Blutplasma außerhalb des Körpers filtern, mit Eluat-Analyse. Einziger Anbieter im Raum Stuttgart."),
        ("medizin/help-apherese/", "Apherese", "H.E.L.P.-Apherese", "Off-Label-Anwendung, nur nach ärztlicher Prüfung."),
        ("ganzkoerperhyperthermie/", "Hyperthermie", "Ganzkörperhyperthermie", "Kontrollierte Erwärmung des Körpers, ärztlich überwacht."),
        (None, "Infusionen", "Infusionstherapie", "Nach ärztlicher Verordnung, abgestimmt auf Ihre Befunde."),
        ("medizin/regenerationskuren/", "Kur", "Oxyvenierung nach Regelsberger", "Kleine Mengen Sauerstoff über die Vene, als Kur."),
        ("medizin/regenerationskuren/", "Kur", "Intravasale Farblasertherapie", "Licht über eine feine Faser in der Vene, als Kur."),
        ("medizin/#heilpraktikerin", "Naturheilkunde", "Akupunktur", "Ohrakupunktur mit sehr feinen Nadeln, zum Beispiel begleitend bei Schmerzen. Meist kaum zu spüren, auch für Menschen mit Angst vor Nadeln. 90&nbsp;€ je Sitzung, bei unserer Heilpraktikerin."),
        ("medizin/#heilpraktikerin", "Naturheilkunde", "Neuraltherapie", "Gezielte Injektionen mit einem örtlichen Betäubungsmittel, bei unserer Heilpraktikerin."),
        ("labordiagnostik/", "Diagnostik", "Labordiagnostik", "Rund 500 Laborwerte: Immunstatus, Entzündung, Mikrobiom, Mikronährstoffe, Umweltstoffe und mehr."),
    ])
    pk = "".join(a(t, f'<span class="tag">Paket</span><h3>{n}</h3><p>{d}</p><span class="price">{p}</span><span class="more">Zum Paket →</span>', "card") for t, n, d, p in [
        ("inuspherese-zentrum-stuttgart/#pakete", "INUSpherese-Pakete", "Der Einstieg: eine Behandlung mit Messungen vorher und nachher und Begleitinfusion. Dazu nur vor der ersten Behandlung das Aufklärungsgespräch für ca. 185 €.", price("apherese_programm", "ca.")),
        ("energie-check/", "Energie-Kompass", "Gründliche Abklärung bei anhaltender Erschöpfung, mit Befundgespräch und Therapieplan.", price_labor("energie_check")),
        ("medizin/regenerationskuren/", "Regenerationskuren", "Ganzkörperhyperthermie, Oxyvenierung oder Farblaser als Kur mit festem Ablauf.", "ab ca. " + price("hyperthermie_sitzung", "")),
    ])
    return f"""{hero('UMI Medizin', 'Ursachen finden.',
    'Für Menschen mit anhaltenden Beschwerden, die eine gründliche Abklärung suchen und eine Therapie, die es in Stuttgart sonst kaum gibt. Wir verbinden schulmedizinische Diagnostik mit Umweltmedizin, Apherese und Naturheilkunde.',
    book('Erstgespräch buchen', url=dtermin('integrativ')) + tel('btn ghost', 'Anrufen: ' + C.TEL), 'med')}
<section class="bg-white" id="schwerpunkte"><div class="wrap">
<span class="eyebrow">Schwerpunkte</span><h2>Wo fangen wir an?</h2>
<p class="lead">In jedem Schwerpunkt beginnt die Behandlung mit einem ausführlichen Erstgespräch. Danach folgen Diagnostik und ein Plan. Zu den Kosten geben wir Ihnen jederzeit Auskunft, auf Wunsch als Kostenvoranschlag.</p>
<div class="grid g3" style="margin-top:28px">{sp}</div></div></section>
<section><div class="wrap"><span class="eyebrow">Pakete</span><h2>Klare Abläufe, voraussichtliche Kosten vorab</h2>
<p class="lead">Zur besseren Übersicht bieten wir unsere Diagnostik und unsere Therapien auch in Paketen an. Selbstverständlich können Sie in Abstimmung mit unserer Ärztin alle Untersuchungen und Therapien jederzeit auch einzeln bekommen. Haben Sie Beschwerden oder gibt es einen medizinischen Anlass, erstatten private Krankenversicherungen viele unserer Diagnostik- und Check-up-Leistungen ganz oder teilweise, je nach Tarif.</p>
<div class="grid g3" style="margin-top:28px">{pk}</div>
<p class="small muted" style="margin-top:16px">Alle Preise sind Circa-Preise nach GOÄ, der Betrag richtet sich nach dem tatsächlichen Umfang. Laborkosten weisen wir getrennt aus.</p></div></section>
<section class="bg-white" id="therapien"><div class="wrap">
<span class="eyebrow">Therapien</span><h2>Was wir in der Praxis anbieten</h2>
<p class="lead">Welche Therapie für Sie infrage kommt, entscheiden wir gemeinsam nach dem Erstgespräch und der Diagnostik.</p>
<div class="grid g3" style="margin-top:28px">{th}</div>
<div class="split" style="margin-top:48px">
<div class="box" id="heilpraktikerin"><h3>Bei unserer Heilpraktikerin</h3><p>Aurelia Bürgler begleitet Sie naturheilkundlich, auch ergänzend zur ärztlichen Behandlung. Themen:</p>{hp}<p style="margin:12px 0 0"><b>Bei Interesse melden Sie sich bitte telefonisch.</b></p><div class="box-cta">{tel('btn small ghost', 'Anrufen: ' + C.TEL)}</div></div>
<div class="stapel">
<div class="box"><h3>Umweltmedizin</h3><p>Das „U“ in UMI: Wir fragen nach Wohnung, Beruf und Alltag und messen im Körper, wo es sinnvoll ist, Umweltstoffe wie Schwermetalle, Pestizide oder ausgewählte PFAS.</p><p style="margin:0">{a('umweltmedizin/', 'Mehr zur Umweltmedizin')}</p></div>
<div class="box"><h3>Für Angehörige</h3><p>Sie suchen Hilfe für Ihre Mutter, Ihren Vater oder Ihren Partner? Im <b>Angehörigengespräch</b> klären wir Ihre Fragen, auch zu Belastung, Ablauf und Anreise. Termine können Sie auch für eine andere Person buchen.</p><div class="box-cta">{tel('btn small ghost', 'Anrufen')}</div></div>
</div>
</div></div></section>
<section><div class="wrap"><div class="hint"><p><b>Noch unsicher?</b> Im Vorgespräch klären wir, ob wir Ihnen weiterhelfen können. Wer außerhalb Baden-Württembergs wohnt, kann es auch am Telefon oder per Video führen.</p>{book('Vorgespräch buchen', url=dtermin('integrativ'), cls='btn small')}</div></div></section>"""


def medizin():
    import rahmen as _r
    body = _medizin_alt()
    if not _r.einfach():
        return body
    # Website-Check 02.01.2027: Schwerpunkte kompakter, Angehörige und Vorgespräch direkt danach, Pakete mit Klartext
    angeh_alt = body[body.index('<div class="box"><h3>Für Angehörige</h3>'):]
    angeh_alt = angeh_alt[:angeh_alt.index('</div></div>') + len('</div></div>')]
    body = body.replace(angeh_alt, "", 1)
    hint_alt = body[body.rindex('<section><div class="wrap"><div class="hint">'):]
    body = body.replace(hint_alt, "", 1)
    neu = f"""<section class="tight"><div class="wrap"><div class="grid g2">
<div class="box"><h3>Noch unsicher?</h3><p>Im Vorgespräch klären wir, ob und wie wir Ihnen weiterhelfen können. Wer außerhalb Baden-Württembergs wohnt, kann es auch am Telefon führen.</p><div class="box-cta">{book('Vorgespräch buchen', url=dtermin('integrativ'), cls='btn small')}</div></div>
<div class="box"><h3>Für Angehörige</h3><p>Sie suchen Hilfe für Ihre Mutter, Ihren Vater oder Ihren Partner? Im <b>Angehörigengespräch</b> klären wir Ihre Fragen, auch zu Belastung, Ablauf und Anreise. Termine können Sie auch für eine andere Person buchen.</p><div class="box-cta">{tel('btn small ghost', 'Anrufen')}</div></div>
</div></div></section>
"""
    k = body.index('</section>', body.index('id="schwerpunkte"')) + len('</section>')
    body = body[:k] + "\n" + neu + body[k:]
    body = body.replace('<div class="grid g3" style="margin-top:28px">', '<div class="grid g3 kompakt" style="margin-top:28px">', 1)
    from seiten_pakete import klar
    body = body.replace('<h3>Energie-Kompass</h3>', '<h3>Energie-Kompass</h3>' + klar('Energie-Kompass'), 1)
    return body


def kinder():
    fh, fld = faq([
        ("Ersetzt das den Besuch beim Kinderarzt?", "Nein. Bei akuten, starken oder unklaren Beschwerden gehört Ihr Kind zuerst zur Kinderärztin oder zum Kinderarzt. Die naturheilkundliche Begleitung ist ein ergänzendes Angebot, in Absprache mit der ärztlichen Behandlung."),
        ("Ab welchem Alter kann ich mein Kind bringen?", "Wir begleiten Kinder jeden Alters. Bei jüngeren Kindern ist ein Elternteil immer dabei, bei Jugendlichen besprechen wir gemeinsam, wie es für alle passt."),
        ("Wie läuft der erste Termin ab?", "Wir nehmen uns Zeit für das Gespräch mit Ihnen und Ihrem Kind: Was beschäftigt es, wie schläft und isst es, was ist in letzter Zeit passiert? Danach besprechen wir, welche Begleitung infrage kommt."),
        ("Wer bezahlt das?", "Leistungen der Heilpraktikerin werden nach dem Gebührenverzeichnis für Heilpraktiker (GebüH) abgerechnet und sind Selbstzahlerleistungen. Manche private Zusatzversicherungen erstatten einen Teil. Sie erfahren die Kosten vorab."),
    ])
    return f"""{hero('UMI Medizin · bei unserer Heilpraktikerin', 'Kinder sind keine kleinen Erwachsenen.',
    'Höher, schneller, weiter: Schon Kinder stecken heute zwischen Bildschirm, Leistungsdruck und vollem Terminkalender. Für die Kinderseele bleibt oft zu wenig Zeit, in ihrem eigenen Tempo zu wachsen. Unsere Heilpraktikerin Aurelia Bürgler begleitet Kinder und ihre Eltern naturheilkundlich, sanft und mit viel Zeit.',
    tel('btn', 'Anrufen: ' + C.TEL), 'med')}
<section class="tight"><div class="wrap"><div class="note"><b>Bei Interesse melden Sie sich bitte telefonisch.</b> Wir besprechen mit Ihnen, wie wir Ihr Kind begleiten können.</div></div></section>
<section class="bg-white"><div class="wrap"><div class="split">
<div><h2>Wann Eltern zu uns kommen</h2>
<p>Elektronische Medien, Druck in der Schule, Veränderungen in der Familie, zu wenig Bewegung oder unausgewogenes Essen: Vieles davon spüren Kinder, auch wenn sie es nicht sagen können. Eltern kommen zu uns, wenn ihr Kind zum Beispiel</p>
{liste(["schlecht ein- oder durchschläft", "ängstlich oder unruhig ist", "sich schwer konzentrieren kann", "oft Bauchweh oder Verdauungsprobleme hat", "zu Hautausschlägen neigt", "sich häufig Infekte einfängt", "über Kopfschmerzen klagt"])}
<p class="small">Bitte lassen Sie solche Beschwerden zuerst kinderärztlich abklären. Wir begleiten ergänzend.</p></div>
<div><h2>Wie wir begleiten</h2>
{schritte([("Gespräch", " mit Ihnen und Ihrem Kind, in Ruhe und auf Augenhöhe."), ("Gemeinsamer Plan", " passend zum Alter, zum Alltag und zu dem, was Ihr Kind mag."), ("Begleitung", " mit sanften naturheilkundlichen Methoden und Übungen, die Ihr Kind auch zu Hause machen kann.")])}
</div></div></div></section>
<section id="methoden"><div class="wrap">
<span class="eyebrow">Naturheilkunde für Kinder</span><h2>Womit wir arbeiten</h2>
<div class="grid g4" style="margin-top:24px">
<div class="card"><span class="tag">Naturheilkunde</span><h3>Homöopathie</h3><p>Ausgewählt nach einem ausführlichen Gespräch über Ihr Kind.</p></div>
<div class="card"><span class="tag">Naturheilkunde</span><h3>Bachblüten</h3><p>Als sanfte Begleitung in Phasen, die für Ihr Kind gerade schwer sind.</p></div>
<div class="card"><span class="tag">Darm</span><h3>Darmaufbau</h3><p>Zum Beispiel nach einer Antibiotikatherapie, mit Ernährungstipps für den Familienalltag.</p></div>
<div class="card"><span class="tag">Mitmachen</span><h3>Fingerübungen und Fantasiereisen</h3><p>Bei Kindern sehr beliebt: So machen sie bei ihrer Begleitung selbst aktiv mit.</p></div>
</div>
<p class="small" style="margin-top:20px">Für Homöopathie und Bachblüten gibt es keinen wissenschaftlichen Wirksamkeitsnachweis im Sinne der Schulmedizin. Wir setzen sie ergänzend ein und sagen Ihnen offen, was sie leisten können und was nicht.</p>
</div></section>
<section class="bg-white"><div class="wrap narrow"><div class="claim"><p>„Als Therapeutin und Mutter erlebe ich, wie gern Kinder bei sanften Methoden mitmachen. Kinder sind empfindsame Wesen. Sie sollten alle Zeit und alle Liebe bekommen, gerade in dieser schnellen Welt.“</p><p class="small">Aurelia Bürgler, Heilpraktikerin</p></div></div></section>
{team_mini(['buergler'])}
{fh}{gutschein_hinweis()}""", [fld]


# ------------------------------------------------------------ Schwerpunkte

def schwerpunkt(eyebrow, h1, lead, wer, ablauf, faqs, weiter, extra="", hinweis="", termin_key=None, team=("kafle", "buergler"),
                kosten_ohne_preis=False, team_rollen=None):
    fh, fld = faq(faqs)
    hw = f'<section style="padding-top:0"><div class="wrap"><div class="hint"><p>{hinweis}</p></div></div></section>' if hinweis else ""
    knopf = (book('Erstgespräch buchen', url=dtermin(termin_key)) + tel('btn ghost', 'Anrufen')) if termin_key else tel('btn', 'Anrufen: ' + C.TEL)
    body = f"""{hero(eyebrow, h1, lead, knopf, 'med')}
{hw}
<section class="bg-white"><div class="wrap"><div class="split">
<div><h2>Für wen dieser Schwerpunkt da ist</h2>{liste(wer)}</div>
<div><h2>So gehen wir vor</h2>{schritte(ablauf)}</div></div></div></section>
{extra}
<section><div class="wrap"><div class="grid g2">{weiter}{kosten_box(ohne_preis=kosten_ohne_preis)}</div></div></section>
{team_mini(list(team), rollen=team_rollen)}
{fh}{gutschein_hinweis()}"""
    return body, [fld]


ABLAUF_STD = [
    ("Erstgespräch", " Ausführliche Anamnese und körperliche Untersuchung, etwa 45 bis 60 Minuten."),
    ("Diagnostik", " Gezielte Laboruntersuchungen und Messungen, je nach Fragestellung."),
    ("Befundgespräch", " Wir erklären die Ergebnisse und schlagen einen Plan vor, auf Wunsch mit Kostenvoranschlag."),
    ("Begleitung", " Therapie und Folgetermine, mit festen Ansprechpartnerinnen."),
]


def _sp(key, *args, **kw):
    return schwerpunkt(*args, termin_key=key, **kw)


def ganzheitlich():
    return schwerpunkt("Schwerpunkt · UMI Medizin", "Ganzheitliche Medizin in Stuttgart",
        "Viele Beschwerden passen in keine Schublade. Im Schwerpunkt Ganzheitliche Medizin nehmen wir uns Zeit für Ihre ganze Geschichte und verbinden schulmedizinische Diagnostik mit naturheilkundlichen Verfahren.",
        ["Sie haben mehrere Beschwerden und bisher keine Erklärung gefunden", "Sie wünschen sich eine Ärztin, die zuhört und Zusammenhänge sucht",
         "Sie möchten Schulmedizin und Naturheilkunde verbinden", "Sie wissen nicht, welcher Schwerpunkt der richtige ist"],
        ABLAUF_STD,
        [("Was ist der Unterschied zur Inneren Medizin?", "Die Innere Medizin klärt gezielt Organe und Stoffwechsel ab. Die Ganzheitliche Medizin ist der breitere Einstieg und bezieht Lebensumstände, Umwelt und Naturheilkunde mit ein."),
         ("Bringe ich Vorbefunde mit?", "Ja, bitte. Arztbriefe, Laborwerte und eine Liste Ihrer Medikamente helfen uns, nichts doppelt zu machen."),
         ("Wie lange dauert das Erstgespräch?", "In der Regel 45 bis 60 Minuten.")],
        a("labordiagnostik/", '<span class="tag">Weiter</span><h3>Diagnostik</h3><p>Welche Laborbausteine wir einsetzen und wofür.</p><span class="more">Zur Diagnostik →</span>', "card"))


def internistisch():
    return _sp("internistisch", "Schwerpunkt · UMI Medizin", "Innere Medizin in Stuttgart-Vaihingen",
        "Gründliche internistische Abklärung mit Labor, Ruhe-EKG und Ultraschall des Oberbauchs. Für die Klärung von Beschwerden und als ausführliche Vorsorge-Untersuchung.",
        ["Sie möchten Beschwerden internistisch abklären lassen", "Sie wünschen eine ausführliche Vorsorge-Untersuchung als Privatpatient oder Selbstzahler",
         "Sie suchen eine zweite Meinung zu Befunden"],
        [("Erstgespräch und Untersuchung", " Anamnese, körperliche Untersuchung, Blutdruck, Puls und Sauerstoffsättigung."),
         ("Technische Untersuchungen", " Ruhe-EKG, Ultraschall des Oberbauchs (Leber, Gallenblase, Bauchspeicheldrüse, Nieren), Lungenfunktion nach Bedarf."),
         ("Labor", " Organscreening von Leber, Niere und Schilddrüse, erweitert je nach Fragestellung."),
         ("Befundgespräch", " Ergebnisse, Empfehlungen und, wenn nötig, ein Therapieplan.")],
        [("Ersetzt das den Hausarzt?", "Nein. Wir arbeiten gern mit Ihrer Hausärztin oder Ihrem Hausarzt zusammen und schicken auf Wunsch einen Befundbericht."),
         ("Wird die Untersuchung erstattet?", "Das hängt von Ihrem Tarif und vom Anlass ab. Mehr dazu finden Sie unter Kosten und Erstattung.")],
        a("energie-check/", '<span class="tag">Passend dazu</span><h3>Energie-Kompass</h3><p>Bei anhaltender Erschöpfung ohne klaren Befund.</p><span class="more">Zum Energie-Kompass →</span>', "card"), team=("kafle",))


def subhealth():
    return _sp("subhealth", "Schwerpunkt · UMI Medizin", "Erschöpfung und Energie: wenn Sie ständig müde sind",
        "Ständig müde, obwohl die Blutwerte normal sind? In unserer Privatpraxis in Stuttgart-Vaihingen klären wir das ärztlich ab. Diese Beschwerden zwischen den Befunden nehmen wir ernst und suchen gezielt nach Ursachen, etwa in Zellenergie, Mikronährstoffen, Hormonen und Stressregulation.",
        ["Sie sind seit Monaten müde und erschöpft", "Die Werte beim Hausarzt sind „normal“", "Schlaf und Urlaub bringen keine Erholung mehr",
         "Sie möchten verstehen, woran es liegt, bevor Sie etwas einnehmen"],
        ABLAUF_STD,
        [         ("Früher hieß das Sub-Health-Sprechstunde?", "Ja. Inhaltlich ist es dasselbe, der neue Name sagt besser, worum es geht.")],
        a("sub-health-syndrom/#pakete", '<span class="tag">Paket</span><h3>Stress-Neustart</h3><p>Stress und Erschöpfung verstehen: Gespräch, Neurostress-Profil, Mikronährstoffe, HRV-Messung, Befundbesprechung und eine Infusion.</p><span class="more">Zum Paket →</span>', "card"), team=("kafle",))


def infektionen():
    # CoCo 29.12.2026: deutsch „Long-COVID-Sprechstunde“, keine Diagnosen durch UMI, KEIN Bezug zur Apherese
    # (ersetzt Entscheidung 20.12.). Fremdsprachen: bisherige übersetzte Fassung, ebenfalls ohne Apherese.
    import rahmen as _r
    neu, lds = _infektionen_neu()
    fremd, _ = _infektionen_alt()
    return _r.nur_de(_r.nur_de_fassung(neu)) + _r.nur_fremd(_r.nur_fremd_fassung(fremd)), lds


def _vorschau():
    # ENTWURF 29.12.2026: Kosten-Kasten ohne Satz „Der genannte Preis …“ und Rollen ohne Titel erst nur Vorschau
    import rahmen as _r
    return not _r.LIVE


_KARTE_ERSCHOEPFUNG = ('<span class="tag">Schwerpunkt</span><h3>Erschöpfung und Energie</h3>'
                       '<p>Immer müde, aber die Werte sind normal? Wir schauen genauer hin.</p><span class="more">Mehr erfahren →</span>')


def _infektionen_alt():
    return _sp("longcovid", "Schwerpunkt · UMI Medizin", "Beschwerden nach Infektionen",
        "Manche Beschwerden bleiben nach einer Infektion oder Impfung über Wochen und Monate bestehen, etwa Erschöpfung, Konzentrationsprobleme oder Belastungsintoleranz. Wir klären gründlich ab und begleiten Sie mit einem Plan, der zu Ihrer Belastbarkeit passt.",
        ["Ihre Beschwerden bestehen seit einer Infektion oder Impfung", "Sie haben schon viele Untersuchungen hinter sich, ohne Erklärung",
         "Sie suchen eine Praxis, die sich mit anhaltender Erschöpfung auskennt"],
        [("Vorgespräch", " In der Praxis, bei Wohnort außerhalb Baden-Württembergs auch am Telefon oder per Video."),
         ("Erstgespräch", " Ausführliche Anamnese, Untersuchung, Sichtung Ihrer Vorbefunde."),
         ("Diagnostik", " Je nach Bild Immunstatus, Entzündungswerte, Zellenergie, Nervensystem-Messung."),
         ("Plan", " Schonend und schrittweise, auf Wunsch mit Kostenvoranschlag.")],
        [("Behandeln Sie Long-COVID und Post-Vac?", "Wir betreuen Menschen mit anhaltenden Beschwerden nach Infektionen und Impfungen. Welche Diagnostik und Behandlung in Ihrem Fall sinnvoll ist, klären wir im Erstgespräch. Eine Heilung können wir nicht versprechen."),
         ("Kann ich das Gespräch per Video führen?", "Ja, für Patientinnen und Patienten, die außerhalb Baden-Württembergs wohnen, ist das Vorgespräch per Telefon oder Video möglich.")],
        a("sub-health-syndrom/", _KARTE_ERSCHOEPFUNG, "card"), team=("kafle",), kosten_ohne_preis=_vorschau())


def _infektionen_neu():
    # CoCo 29.12.2026, LIVE freigegeben: „Long-COVID-Sprechstunde“ sichtbar, keine Diagnosen, ohne Apherese.
    return _sp("longcovid", "Schwerpunkt · UMI Medizin", "Long-COVID-Sprechstunde",
        "Manche Beschwerden bleiben nach einer Infektion über Wochen und Monate bestehen, etwa Erschöpfung, Konzentrationsprobleme oder Belastungsintoleranz. In unserer Long-COVID-Sprechstunde sind wir Anlaufstelle für Menschen, bei denen Long COVID oder Post COVID festgestellt wurde. Wir nehmen uns Zeit und begleiten Sie mit einem Plan, der zu Ihrer Belastbarkeit passt. Offizielle Diagnosen stellen wir nicht.",
        ["Bei Ihnen wurde Long COVID oder Post COVID festgestellt, und Sie suchen ärztliche Begleitung", "Ihre Beschwerden bestehen seit einer Infektion oder Impfung",
         "Sie suchen eine Praxis, die sich mit anhaltender Erschöpfung auskennt", "Sie wünschen sich Zeit, Verständnis und Rücksicht auf Ihre Kräfte"],
        [("Vorgespräch", " In der Praxis, bei Wohnort außerhalb Baden-Württembergs auch am Telefon oder per Video."),
         ("Erstgespräch", " Ausführliche Anamnese, Untersuchung, Sichtung Ihrer Vorbefunde und Arztbriefe."),
         ("Untersuchungen", " Je nach Bild Immunstatus, Entzündungswerte, Zellenergie, Nervensystem-Messung."),
         ("Plan", " Schonend und schrittweise, abgestimmt auf Ihre Belastbarkeit, auf Wunsch mit Kostenvoranschlag.")],
        [("Stellen Sie die Diagnose Long COVID?", "Nein. Offizielle Diagnosen für Long COVID, Post COVID oder ME/CFS stellen wir nicht. Wir sind Anlaufstelle für Menschen, die diese Diagnose bereits haben, und begleiten sie in unserer Sprechstunde."),
         ("Behandeln Sie Long-COVID und Post-Vac?", "Wir betreuen Menschen mit anhaltenden Beschwerden nach Infektionen und Impfungen. Welche Untersuchungen und Behandlungen in Ihrem Fall sinnvoll sind, besprechen wir im Erstgespräch. Eine Heilung können wir nicht versprechen."),
         ("Kann ich das Gespräch per Video führen?", "Ja, für Patientinnen und Patienten, die außerhalb Baden-Württembergs wohnen, ist das Vorgespräch per Telefon oder Video möglich.")],
        a("sub-health-syndrom/", _KARTE_ERSCHOEPFUNG, "card"), team=("kafle",), kosten_ohne_preis=_vorschau(),
        extra=_infektionen_entwurf())


def _infektionen_entwurf():
    # Verweis auf die ME/CFS-Sprechstunde (live seit CoCo-OK 29.12.2026); Wissensseite Long COVID/ME/CFS nur Vorschau
    import rahmen as _r
    k = lambda z, t, h, p, m: a(z, f'<span class="tag">{t}</span><h3>{h}</h3><p>{p}</p><span class="more">{m}</span>', "card")
    mecfs = k("me-cfs-sprechstunde/", "Schwerpunkt", "ME/CFS-Sprechstunde", "Anlaufstelle für Menschen mit ME/CFS und anhaltender Erschöpfung, auch per Video.", "Zur Sprechstunde →")
    wissen = "" if _r.LIVE else k("wissen/long-covid-me-cfs/", "Wissen", "Long COVID und ME/CFS: was man heute weiß", "Begriffe, Belastungsintoleranz, Leitlinien und Anlaufstellen.", "Zur Wissensseite →")
    return _r.nur_de(f"""<section style="padding-top:0"><div class="wrap"><div class="grid g2">
{mecfs}
{wissen}
</div></div></section>""")


def darm():
    return _sp("integrativ", "Schwerpunkt · UMI Medizin", "Darm und Verdauung: Mikrobiom verstehen",
        "Blähungen, wechselnder Stuhlgang, ein Bauch, der nicht zur Ruhe kommt, oder Lebensmittel, die Sie plötzlich nicht mehr vertragen: Der Darm meldet sich oft leise, aber hartnäckig. Wir klären gründlich ab, sehen uns Ihr Mikrobiom an und machen daraus einen Plan.",
        ["Sie haben seit Längerem Verdauungsbeschwerden ohne klare Erklärung", "Sie vermuten, dass Sie bestimmte Lebensmittel nicht vertragen",
         "Sie möchten wissen, wie es um Ihre Darmflora steht", "Sie haben schon einiges ausprobiert und suchen einen Plan, der zu Ihren Werten passt"],
        [("Erstgespräch", " Beschwerden, Ernährung, Medikamente, Vorbefunde, körperliche Untersuchung."),
         ("Diagnostik", " Mikrobiom-Analyse aus dem Stuhl, Tests auf Nahrungsmittelunverträglichkeiten, Labor nach Bedarf, Ultraschall des Bauches."),
         ("Befundgespräch", " Wir erklären die Ergebnisse verständlich und schlagen einen Plan vor, auf Wunsch mit Kostenvoranschlag."),
         ("Begleitung", " Darmaufbau und Mikrobiom-Management, Ernährung und Nährstoffe, mit Kontrolle nach einigen Monaten.")],
        [("Was zeigt eine Mikrobiom-Analyse?", "Welche Bakterien in Ihrem Darm leben und in welchem Verhältnis, dazu Hinweise auf Entzündung und die Barrierefunktion der Darmschleimhaut. Was das für Sie bedeutet, besprechen wir im Befundgespräch."),
         ("Muss ich dafür zur Darmspiegelung?", "Nein. Die Mikrobiom-Analyse wird aus einer Stuhlprobe gemacht, die Sie zu Hause nehmen. Ob zusätzlich eine Darmspiegelung sinnvoll ist, klären wir mit Ihnen und Ihrer Hausärztin oder Ihrem Hausarzt."),
         ("Verkaufen Sie Präparate?", "Nein. Wenn Präparate sinnvoll sind, sagen wir Ihnen, welche und in welcher Dosis. Kaufen können Sie sie, wo Sie möchten.")],
        a("labordiagnostik/#erweitertediagnostik", '<span class="tag">Diagnostik</span><h3>Mikrobiom und mehr</h3><p>Alle Laborbausteine im Überblick.</p><span class="more">Zur Diagnostik →</span>', "card"),
        extra=f"""<section id="begleitung"><div class="wrap"><div class="grid g3">
<div class="card"><span class="tag">Messen</span><h3>Mikrobiom-Analyse</h3><p>Darmflora, Gleichgewicht der Bakterien, Entzündung und Barrierefunktion, aus einer Stuhlprobe.</p></div>
<div class="card"><span class="tag">Klären</span><h3>Unverträglichkeiten</h3><p>Gezielte Tests auf Nahrungsmittelunverträglichkeiten, dazu bei Bedarf Histamin und Mastzellen.</p></div>
<div class="card"><span class="tag">Begleiten</span><h3>Darmaufbau</h3><p>Mikrobiom-Management, Ernährung und funktionelle Nährstofftherapie, abgestimmt auf Ihre Befunde.</p></div>
</div>
<div class="note" style="margin-top:24px"><p style="margin:0 0 8px"><b>Infusion Darmgesundheit:</b> eine Nährstoff-Infusion als Teil des Darmaufbaus, nach Diagnostik und ärztlicher Empfehlung. Ca. {price("darm_infusion", "")}<sup>*</sup> je Infusion, inklusive ärztlichem Gespräch.</p>
<p class="small" style="margin:0">* Vor der ersten Infusion führt unsere Ärztin ein ausführliches Aufklärungsgespräch, es ist im Preis enthalten. Erhalten Sie die Infusion innerhalb von 4 Wochen erneut, wird das Gespräch nicht noch einmal berechnet und die Infusion kostet ca. 10 € weniger. Abgerechnet wird nach der GOÄ, nach der Behandlung.</p></div>
<p style="margin-top:20px">Ergänzend zur ärztlichen Betreuung bietet unsere Phytopraktikerin Evelyn Gentsch eine Beratung zu Heilpflanzen im Alltag an, zum Beispiel zur Zubereitung oder zu Wechselwirkungen. Sie ersetzt keine Behandlung. {a('longevity/pflanzenwissen/', 'Mehr zum Pflanzenwissen')}</p>
</div></section>""", team=("kafle",))


def umwelt():
    return _sp("integrativ", "Schwerpunkt · UMI Medizin", "Umweltmedizin in Stuttgart",
        "Stoffe aus der Umwelt, zum Beispiel Metalle, Pestizide oder Weichmacher, können den Körper belasten. Bei UMI gehört diese Frage fest zu unserer Ursachensuche: Wir schauen, ob solche Belastungen bei Ihren Beschwerden eine Rolle spielen könnten, und untersuchen das gezielt in Blut, Urin oder Eluat. Das „U“ in UMI steht genau dafür.",
        ["Sie haben anhaltende Beschwerden und fragen sich, ob Ihre Umgebung damit zu tun haben könnte",
         "Sie waren beruflich oder privat Metallen, Lösungsmitteln oder Pestiziden ausgesetzt",
         "Sie reagieren auf Duftstoffe, Chemikalien oder Ausdünstungen empfindlicher als andere",
         "Sie möchten wissen, ob und welche Umweltstoffe sich in Blut, Urin oder Eluat messen lassen"],
        [("Erstgespräch", " Ausführliche umweltmedizinische Anamnese: Wohnung, Arbeitsplatz, Hobbys, Ernährung, Zahnmaterialien, frühere Belastungen."),
         ("Diagnostik", " Gezielte Messungen, zum Beispiel Schwermetalle, Pestizide und ausgewählte PFAS in Blut, Urin oder Eluat, außerdem oxidativer Stress und Zellenergie."),
         ("Befundgespräch", " Wir ordnen die Werte ein und sagen Ihnen offen, was sie bedeuten und was nicht."),
         ("Plan", " Belastungen im Alltag erkennen und verringern, begleitende Nährstofftherapie und, wenn es passt, weitere Verfahren. Auf Wunsch mit Kostenvoranschlag.")],
        [("Was ist Umweltmedizin?", "Die Umweltmedizin beschäftigt sich damit, wie Stoffe aus der Umwelt auf den Körper wirken können. Bei UMI ist sie Teil der ärztlichen Ursachensuche: Wir erfragen mögliche Belastungen, messen ausgewählte Stoffe im Körper und ordnen die Werte gemeinsam mit Ihren Beschwerden ein."),
         ("Messen Sie auch Schadstoffe in meiner Wohnung?", "Nein. Wir untersuchen, ob sich Stoffe im Körper nachweisen lassen. Für Messungen in Innenräumen sind Baubiologinnen und Baubiologen oder Sachverständige die richtigen Ansprechpartner."),
         ("Kann man Umweltstoffe im Körper messen?", "Viele ja, zum Beispiel Schwermetalle, bestimmte Pestizide und ausgewählte PFAS, je nach Stoff in Blut, Urin oder Eluat. Das Eluat sind die Rückstände, die bei einer INUSpherese® im Filter bleiben. Welche Messungen in Ihrem Fall sinnvoll sind, legen wir nach dem Erstgespräch fest, damit nur gemacht wird, was weiterhilft."),
         ("Wie lässt sich eine Schwermetallbelastung testen?", "Über eine Laboruntersuchung von Vollblut oder Urin, je nach Metall und Fragestellung. Welche Metalle sinnvoll sind, legen wir im Erstgespräch fest. Unser Profil UMI Fokus Umwelt (unten auf dieser Seite) fasst die häufigsten Werte zusammen, ergänzt um Schimmel und Mikroplastik. Die Werte besprechen wir anschließend mit Ihnen."),
         ("Was ist, wenn erhöhte Werte gefunden werden?", "Dann besprechen wir zuerst, woher die Belastung kommen könnte und wie Sie sie im Alltag verringern. Welche weiteren Schritte sinnvoll sind, entscheiden wir gemeinsam."),
         ("Gehört die INUSpherese® dazu?", "Sie ist eine von mehreren Möglichkeiten. Ob sie für Sie infrage kommt, klären wir in einem eigenen Arztgespräch."),
         ("Wer bezahlt das?", "Umweltmedizinische Diagnostik ist meist eine Selbstzahlerleistung. Private Versicherungen erstatten je nach Tarif und Anlass. Zu den Kosten geben wir Ihnen vorab gern Auskunft, auf Wunsch als Kostenvoranschlag.")],
        fokus_karte("UMI Fokus Umwelt"),
        extra=f"""<section id="quellen"><div class="wrap">
<span class="eyebrow">Woher Belastungen kommen können</span><h2>Was wir im Gespräch erfragen</h2>
<p>Im Erstgespräch fragen wir, mit welchen Stoffen Sie in Kontakt gekommen sein könnten. Das hilft uns zu entscheiden, welche Laborwerte sinnvoll sind.</p>
<div class="grid g4" style="margin-top:24px">
<div class="card"><span class="tag">Wohnung</span><h3>Zuhause</h3><p>Hinweise auf mögliche Quellen, etwa Renovierungen, Holzschutzmittel oder Feuchtigkeit. Diese Angaben fließen in die Auswahl der Laborwerte ein.</p></div>
<div class="card"><span class="tag">Beruf</span><h3>Arbeitsplatz</h3><p>Metalle, Lösungsmittel, Pestizide oder Stäube, auch aus früheren Jobs.</p></div>
<div class="card"><span class="tag">Alltag</span><h3>Produkte</h3><p>Beschichtete Pfannen, Verpackungen, Textilien und Kosmetik, zum Beispiel mit PFAS.</p></div>
<div class="card"><span class="tag">Ernährung</span><h3>Wasser und Nahrung</h3><p>Rückstände in Lebensmitteln, Fisch, Trinkwasser und alten Leitungen.</p></div>
</div></div></section>
<section class="bg-white" id="messen"><div class="wrap"><div class="split">
<div><h2>Was wir messen können</h2><p class="small muted">Je nach Fragestellung in Blut, Urin oder Eluat.</p>{liste(["Schwermetalle, z. B. Aluminium, Blei, Cadmium, Quecksilber, Arsen", "Pestizide und ausgewählte PFAS", "Oxidativer Stress, Glutathion, Q10", "Zellenergie und Mitochondrienfunktion", "Entzündungs- und Immunstatus", "Mikronährstoffe, die der Körper für den Umgang mit Belastungen braucht"])}</div>
<div><h2>Wie wir begleiten</h2>{liste(["Belastungsquellen im Alltag erkennen und verringern", "Orthomolekulare und funktionelle Nährstofftherapie", "Ernährung, Darm und Lebensstil", "Wenn es passt: Ganzkörperhyperthermie oder " + a("inuspherese-zentrum-stuttgart/", "INUSpherese®") + ", jeweils nach ärztlicher Prüfung"])}
<p class="small muted">Wir versprechen keine „Entgiftung“. Wir messen, ordnen ein und planen gemeinsam, was sinnvoll ist.</p></div>
</div></div></section>""",
        hinweis="<b>Wichtig:</b> Wir untersuchen den Menschen, nicht die Wohnung. Messungen von Raumluft, Schimmel oder Baustoffen vor Ort gehören zur Baubiologie und sind nicht unser Angebot. Wenn das sinnvoll erscheint, sagen wir es Ihnen.", team=("kafle",))


# ------------------------------------------------------------ Apherese (Dach)

STOFFE = [
    # (Name, Unterzeile, Woher, Was man weiß, Was gemessen wurde)
    ("Blutfette", "Fette im Blut",
     "Teils aus der Ernährung, teils erblich bedingt.",
     "Erhöhte Werte gelten als anerkannter Risikofaktor für Gefäßverengungen und Herz-Kreislauf-Erkrankungen.",
     "Die Blutfette waren nach der Behandlung deutlich niedriger."),
    ("Fibrinogen", "Gerinnungseiweiß",
     "Ein körpereigenes Eiweiß, wichtig für die Blutgerinnung.",
     "Hohe Werte machen das Blut zähflüssiger und werden mit Durchblutungs&shy;störungen und einem höheren Herz-Kreislauf-Risiko in Verbindung gebracht.",
     "Fibrinogen war nach der Behandlung deutlich niedriger."),
    ("Entzündungs­botenstoffe", "z. B. Interleukine, CRP",
     "Der Körper bildet sie selbst, wenn das Immunsystem aktiv ist.",
     "Bleiben sie dauerhaft leicht erhöht, spricht die Forschung von einer stillen Entzündung. Sie wird mit anhaltender Erschöpfung, Gelenk- und Muskelbeschwerden in Verbindung gebracht.",
     "Interleukin-6 und CRP waren nach der Behandlung deutlich niedriger."),
    ("Autoantikörper", "fehlgeleitete Antikörper",
     "Das Immunsystem bildet Antikörper, die sich gegen körpereigene Strukturen richten.",
     "Autoantikörper spielen bei Autoimmun&shy;erkrankungen eine Rolle. Einige werden mit Beschwerden des Nervensystems, des Kreislaufs und mit Erschöpfung in Verbindung gebracht.",
     "Bestimmte Autoantikörper waren nach der Behandlung niedriger."),
    ("Umweltstoffe", "PFAS, Mikroplastik, Schwermetalle",
     "Aus Verpackungen, beschichteten Pfannen, Kleidung, Wasser, Luft und Nahrung. Viele baut der Körper nur sehr langsam ab.",
     "Jeder Mensch trägt heute Spuren davon im Blut. Welche in welcher Menge eine Rolle für die Gesundheit spielen, wird intensiv erforscht.",
     "PFAS im Plasma waren in ersten kleinen Studien niedriger. Im Filtrat fanden sich Hinweise auf Mikroplastik."),
]
# Reihenfolge (CoCo 04.12.2026): Blutfette und Fibrinogen ans Ende
STOFFE = STOFFE[2:] + STOFFE[:2]

FRAGEN = [
    "Ihre Entzündungswerte sind immer wieder leicht erhöht, ohne dass ein klarer Grund gefunden wurde?",
    "Sie fühlen sich seit Langem erschöpft, und die üblichen Untersuchungen haben keine Erklärung gebracht?",
    "Sie leben mit einer Autoimmunerkrankung und suchen eine Ergänzung zu Ihrer bisherigen Behandlung?",
    "Sie waren beruflich oder privat Umweltstoffen ausgesetzt, zum Beispiel Lösungsmitteln, Metallen oder PFAS?",
    "Sie reagieren auf Duftstoffe, Chemikalien oder Ausdünstungen empfindlicher als andere?",
    "Sie haben anhaltende Gelenk- oder Muskelbeschwerden, die mit Entzündungen zusammenhängen könnten?",
    "Sie haben Missempfindungen wie Kribbeln oder Taubheit in Händen und Füßen, bei denen Antikörper oder Umweltstoffe eine Rolle spielen könnten?",
]

VERFAHREN = [
    ("INUSpherese®", "Doppelfiltration des Plasmas hält protein- und lipidgebundene Stoffe zurück, wie z. B. PFAS und Schwermetalle", "ja"),
    ("H.E.L.P.-Apherese", "Filtert Blutfette und Gerinnungseiweiße aus, die an der Bildung kleinster Blutgerinnsel (Microclots) beteiligt sein können", "Off-Label-Anwendung, nur nach ärztlicher Prüfung · {HELP_LINK}"),
    ("Lipidapherese", "Sammelbegriff für Verfahren, die vor allem Blutfette senken", "nein"),
    ("Immunadsorption", "bindet gezielt Antikörper an eine Säule", "nein"),
    ("Plasmaaustausch", "Plasma wird verworfen und durch eine Lösung ersetzt", "nein"),
    ("Dialyse", "ersetzt die Nierenfunktion, filtert kleine, harnpflichtige Substanzen aus dem Blut", "nein"),
]


def apherese():
    fh, fld = faq([
        ("Ist das eine Dialyse?", "Nein. Die Dialyse ersetzt die Nierenfunktion und filtert kleine Stoffe aus Vollblut. Die INUSpherese® filtert gezielt große Moleküle aus dem Plasma."),
        ("Ist die INUSpherese® eine Blutwäsche?", "Umgangssprachlich wird sie oft so genannt. Genau genommen wird nicht das ganze Blut gewaschen: Ihr Plasma wird von den Blutzellen getrennt, durch einen feinen Spezialfilter geleitet und zusammen mit den Blutzellen wieder zurückgeführt. Fachlich heißt das Verfahren Doppelfiltrationsapherese."),
        ("Bekomme ich fremdes Plasma?", "Nein. Ihr eigenes Plasma wird gefiltert und zurückgeführt, eine Ersatzlösung ist nicht nötig."),
        ("Tut das weh und ist es gut verträglich?", "Spürbar ist vor allem der Einstich in der Armbeuge, die Behandlung selbst ist schmerzarm. Wie bei jeder Behandlung am Blutkreislauf kann es zu Nebenwirkungen wie Kreislaufschwäche oder Blutergüssen kommen. Darüber klären wir Sie vorher ausführlich auf."),
        ("Wie viele Behandlungen brauche ich?", "Das hängt von Ihren Werten und Zielen ab. Wir beginnen mit einer Behandlung. Ob und wann weitere sinnvoll sind, entscheiden wir nach Ihren Werten und dem Verlauf."),
        ("Was kostet die INUSpherese®?", f"Voraussichtlich: Aufklärungsgespräch nur vor der ersten Behandlung {price('inus_aufklaerung', '')}, jede Behandlung {price('apherese_sitzung', '')}. Jede Behandlung umfasst Untersuchungen, Überwachung und eine begleitende Infusion. Was Sie nicht benötigen, wird nicht berechnet. Auf Wunsch erhalten Sie vorab einen schriftlichen Kostenvoranschlag."),
        ("Zahlt das meine Krankenkasse?", "In der Regel nicht, die INUSpherese® ist bei uns eine Selbstzahlerleistung. Private Versicherungen und Beihilfe erstatten je nach Tarif und Anlass in Einzelfällen einen Teil. Wir beraten Sie dazu und stellen die Unterlagen für Ihren Antrag zusammen."),
        ("Kann ich auch nur eine Sitzung buchen?", "Ja, einzelne Sitzungen sind möglich. Die Kosten nennen wir Ihnen vorab. Die Pakete sind für alle gedacht, die einen festen Rahmen mit Diagnostik möchten."),
        ("Muss ich in Stuttgart übernachten?", "Nicht unbedingt. Wer weit anreist, bekommt von uns Tipps für Unterkünfte in der Nähe."),
    ])
    proc = {"@context": "https://schema.org", "@type": "MedicalTherapy", "name": "INUSpherese",
            "alternateName": ["Doppelfiltrations-Plasmapherese", "Apherese"],
            "description": "Ambulante Filtration des eigenen Blutplasmas mit Doppelmembranfiltern bei UMI Stuttgart, mit Eluat-Analyse."}

    t1 = "".join(f"""<div class="stoff"><span class="nr">{i}</span><h3>{n}</h3><p class="sub">{s}</p>
<p><b>Woher:</b> {w}</p><p><b>Was man weiß:</b> {k}</p></div>""" for i, (n, s, w, k, m) in enumerate(STOFFE, 1))
    t2 = "".join(f"""<div class="stoff filter"><span class="nr">{i}</span><h3>{n}</h3><p class="sub">{s}</p><p>{m}</p></div>""" for i, (n, s, w, k, m) in enumerate(STOFFE, 1))
    fr = "".join(f'<li>{q}</li>' for q in FRAGEN)
    vt = "".join(f'<tr><td><b>{n}</b></td><td style="white-space:normal;font-weight:400">{k}</td><td style="white-space:normal">{u.replace('{HELP_LINK}', a('medizin/help-apherese/', 'Mehr zur H.E.L.P.-Apherese'))}</td></tr>' for n, k, u in VERFAHREN)
    anmeldung = f"mailto:{C.MAIL}?subject=Anmeldung%20Info-Abend%20INUSpherese%20" + C.INFOABEND["datum_kurz"]
    # Anmeldeformular (CoCo 27.12.2026): deutsche Seite mit Formular, Sprachfassungen behalten Mail/Telefon
    import formulare
    from rahmen import nur_de, nur_fremd
    if formulare.infoabend_formular_aktiv():
        ia_knoepfe = (nur_de(f'<div class="btns"><a class="btn" href="#anmeldung">Zum Info-Abend anmelden</a>{tel("btn ghost", "Anmelden per Telefon")}</div>')
                      + nur_fremd(f'<div class="btns"><a class="btn" href="{anmeldung}">Zum Info-Abend anmelden</a>{tel("btn ghost", "Anmelden per Telefon")}</div>'))
        ia_formular = nur_de(formulare.infoabend_formular())
    else:
        ia_knoepfe = f'<div class="btns"><a class="btn" href="{anmeldung}">Zum Info-Abend anmelden</a>{tel("btn ghost", "Anmelden per Telefon")}</div>'
        ia_formular = ""

    body = f"""{hero('Apherese in Stuttgart · INUSpherese-Zentrum', 'INUSpherese®-Zentrum Stuttgart<span class="h1-sub">Blutplasma filtern, Belastungsstoffe reduzieren</span>',
    'Bei der INUSpherese®, umgangssprachlich oft „Blutwäsche“ genannt, wird Ihr Blutplasma außerhalb des Körpers durch einen feinen Spezialfilter geleitet und wieder zurückgeführt. Der Filter hält große Eiweiße, Fette und daran gebundene Stoffe zurück. Was im Filter bleibt, lässt sich im Labor untersuchen. Im Raum Stuttgart sind wir der einzige Anbieter der INUSpherese®.',
    book('Erstgespräch vereinbaren', url=dtermin('inus_beratung')) + a('#info-abend', 'Info-Abend am 26. Januar', 'btn ghost'), 'dach',
    '<ul class="pills"><li>Filtration des eigenen Plasmas, ohne Ersatzlösung</li><li>Ambulant, etwa 2 bis 3 Stunden</li><li>Wichtige Eiweiße und Elektrolyte bleiben erhalten</li></ul><p class="sprung"><a href="#pakete">Preise und Pakete ansehen ↓</a></p>')}

<section class="tight bg-dark"><div class="wrap"><p class="claim">Seit 2023 zertifizierter INUS-Partner. Einziges INUSpherese-Zentrum im Raum Stuttgart, in enger Zusammenarbeit mit dem INUS Medical Center in Cham, wo das Verfahren entwickelt wurde.</p></div></section>

<section class="bg-white" id="im-blut"><div class="wrap">
<span class="eyebrow">Teil 1</span><h2>Was sich im Blut ansammeln kann</h2>
<p class="lead">Unser Blut transportiert nicht nur Nährstoffe und Sauerstoff. Mit der Zeit können sich darin auch Stoffe anreichern, die wir über Nahrung, Wasser, Luft und Alltagsprodukte aufnehmen oder die der Körper selbst bildet. Ein Überblick:</p>
<div class="stoffe">{t1}</div>
<p class="small muted" style="margin-top:20px">Ob und wie stark solche Stoffe bei Ihnen eine Rolle spielen, lässt sich nur im Einzelfall beurteilen. Ein Teil davon lässt sich im Blut messen.</p>
</div></section>

<section id="filter"><div class="wrap">
<span class="eyebrow">Teil 2</span><h2>Was die INUSpherese® aus dem Plasma filtert</h2>
<div class="split"><div><p>Viele Stoffe im Blut schwimmen nicht frei, sondern sind an große Eiweiße und Fette gebunden. Genau hier setzt der Filter an. Er lässt kleine Bestandteile wie Wasser, Salze und die meisten Nährstoffe durch und hält größere Moleküle zurück, und mit ihnen vieles, was daran gebunden ist.</p>
<p>Anders als beim Plasmaaustausch verlieren Sie dabei keine nennenswerten Mengen an Elektrolyten oder lebenswichtigen Eiweißen.</p>
<p class="small muted">Technisch: Das Blut wird zuerst in Blutzellen und Plasma getrennt. Nur das Plasma läuft durch den Sekundärfilter TKM58 mit seiner selektiven Membran und wird danach wieder mit den Blutzellen zusammengeführt.</p></div>
<div class="svg-schema">{filterprinzip()}</div></div>
<h3 style="margin-top:36px">In Studien gemessen</h3>
<div class="stoffe">{t2}</div>
<div class="box" style="margin-top:20px"><h3>Was der Filter außerdem zurückhalten kann</h3>
<p>Der Filter kann auch weitere Stoffe zurückhalten, wenn sie an große Eiweiße oder Fette gebunden sind:</p>
{liste(['Chemikalien wie Pestizide und organische Lösemittel', 'Schwermetalle und an Metalle gebundene Stoffe', 'Entzündungsbotenstoffe wie Zytokine', 'Immunkomplexe, Autoantikörper und Allergene', 'an Eiweiße oder Fette gebundene Stoffwechselprodukte'])}
<p class="small muted" style="margin:0">Dies bezieht sich auf einzelne Fallberichte und Messungen bzw. Angaben des Herstellers. Größere Langzeitstudien liegen derzeit noch nicht vor.</p></div>
<div class="note" style="margin-top:24px"><b>Zur Studienlage:</b> Studien zeigen, dass diese Werte direkt nach der Behandlung deutlich niedriger sind. Ob und wie sich das auf einzelne Beschwerden auswirkt, ist in großen kontrollierten Studien noch nicht untersucht. {a('studien/', 'Alle Studien mit Quellen und Grenzen')}</div>
</div></section>

<section class="bg-dark" id="eluat"><div class="wrap"><div class="split">
<div><span class="eyebrow" style="color:var(--euca)">Eluat-Analyse</span><h2 style="color:var(--shell)">Ihre Werte vorher. Ihre Werte nachher. Und was dazwischen im Filter geblieben ist.</h2></div>
<div><p>Was der Filter zurückhält, kann ein Labor untersuchen. So sehen Sie schwarz auf weiß, was aus Ihrem Plasma gefiltert wurde. Die Ergebnisse dokumentieren wir, damit wir den Verlauf vergleichen und weitere Behandlungen gezielt planen können.</p><p>Die Eluat-Analyse ist optional und kostet je nach Umfang der untersuchten Werte ca. 81&nbsp;€ bis 925&nbsp;€.</p></div>
</div></div></section>

<section class="bg-white" id="fuer-wen"><div class="wrap"><div class="split wide">
<div><span class="eyebrow">Teil 3</span><h2>Erkennen Sie sich wieder?</h2>
<p>Die INUSpherese® ist keine Behandlung für jeden und ersetzt keine notwendige Therapie. Sie kann aber ergänzend in Frage kommen. Vielleicht trifft einer dieser Punkte auf Sie zu:</p>
<ul class="fragen">{fr}</ul>
<p style="margin-top:18px"><b>Ob die INUSpherese® für Sie infrage kommt, klären wir im Erstgespräch.</b></p></div>
<div class="box" style="align-self:center"><h3>Sie müssen das nicht selbst einschätzen.</h3><p>Im Erstgespräch sehen wir uns Ihre Vorgeschichte und Ihre Laborwerte an und sagen Ihnen offen, ob die INUSpherese® für Sie in Frage kommt oder ob etwas anderes besser passt.</p>
<div class="btns">{book('Erstgespräch vereinbaren', url=dtermin('inus_beratung'))}</div>
<p class="small muted" style="margin:14px 0 0">Andere Beschwerden? Sprechen Sie uns trotzdem an: {tel()}</p></div>
</div></div></section>

<section id="ablauf"><div class="wrap"><div class="split">
<div><h2>So läuft es ab</h2><div class="svg-schema" style="margin-bottom:32px">{schema_svg()}</div>{schritte([
    ('Aufklärungsgespräch', ' Vorgeschichte, Beschwerden, Ziele und mögliche Gegenanzeigen. Die ärztliche Aufklärung findet mindestens 24 Stunden vor der ersten Behandlung statt, bei weiter Anreise auch telefonisch.'),
    ('Labor vorher (optional)', ' Wir messen die Werte, auf die es in Ihrem Fall ankommt.'),
    ('Behandlung', ' Sie liegen bequem, über beide Armbeugen wird je ein Zugang gelegt. Etwa 2 bis 3 Stunden, unser Team ist die ganze Zeit bei Ihnen. Wir beginnen mit einer Behandlung, ob weitere sinnvoll sind, besprechen wir danach.'),
    ('Auswertung', ' Werte vorher und nachher im Vergleich, auf Wunsch mit Eluat-Analyse.'),
])}</div>
<div class="box"><h3>Was dazugehört</h3>{liste([
    'Ausführliche Anamnese vor dem ersten Termin',
    'Körperliche Untersuchung und Arztgespräch vor jeder Behandlung',
    'Überwachung von Kreislauf und Vitalwerten während der Behandlung',
    'Bei jeder Behandlung eine Begleitinfusion mit Vitamin C, Glutathion und Vitamin-B-Komplex, im Preis enthalten',
    'Auf Wunsch Analyse des Eluats in einem externen Labor, ca. 81&nbsp;€ bis 925&nbsp;€ je nach Umfang',
    'Nachgespräch',
])}
<table class="price-table" style="margin:16px 0 0"><tr><td>Aufklärungsgespräch</td><td>{price('inus_aufklaerung', 'ca.')}</td></tr><tr><td>Behandlung, je</td><td>{price('apherese_sitzung', 'ca.')}</td></tr></table>
<p class="small muted" style="margin:8px 0 0">Voraussichtliche Kosten nach GOÄ, Kostenvoranschlag auf Wunsch</p>
<p class="small" style="margin:12px 0 0">Als festes Paket: {a('#pakete', 'INUSpherese-Pakete')}{(' · Für Gesunde: ' + a('longevity/apherese-reset/', 'Apherese Reset')) if C.APHERESE_RESET_AKTIV else ''}</p></div>
</div>
<div class="box" style="margin-top:28px" id="gegenanzeigen"><h3>Wann wir keine INUSpherese® machen</h3>
<p>Vor jeder Behandlung prüft unsere Ärztin, ob etwas dagegen spricht. Zum Beispiel:</p>
{liste(['instabiler Kreislauf oder eine schwere akute Erkrankung', 'eine aktive schwere Infektion', 'ausgeprägte Gerinnungsstörung oder erhöhte Blutungsneigung', 'Unverträglichkeit gegenüber den gerinnungshemmenden Mitteln, die wir einsetzen', 'schwierige Venenverhältnisse oder relevante Herz-Kreislauf-Erkrankungen'])}
<p class="small muted" style="margin:0">Bitte bringen Sie eine Liste Ihrer Medikamente mit. Manche, zum Beispiel ACE-Hemmer gegen Bluthochdruck, müssen wir vorher prüfen.</p></div>
</div></section>

<section class="bg-white" id="verfahren"><div class="wrap">
<h2>INUSpherese, H.E.L.P. und andere Verfahren</h2>
<p style="max-width:760px">Apherese ist der Oberbegriff für Verfahren, bei denen Blut außerhalb des Körpers behandelt und wieder zurückgeführt wird. Sie unterscheiden sich darin, was sie aus dem Blut filtern. Welches für Sie in Frage kommt, klären wir im Gespräch.</p>
<div class="table-wrap"><table class="price-table"><tr><th>Verfahren</th><th>Kurz erklärt</th><th>Bei UMI</th></tr>{vt}</table></div>
</div></section>

<section id="team"><div class="wrap"><div class="split wide">
<div><h2>Unser Team und Ihre Sicherheit</h2>
<p>Ihre INUSpherese® betreut unsere Ärztin <b>Namrata Kafle</b>, Ärztin im Bereich Innere Medizin, gemeinsam mit zwei examinierten Krankenschwestern. <b>Michaela Gusic</b> leitet unser INUSpherese-Zentrum und bringt über 25 Jahre Erfahrung aus der Dialyse mit, zuletzt als Leitung der Dialysestation am Klinikum Stuttgart. <b>Evelyn Gentsch</b> ist examinierte Kinderkrankenschwester mit langjähriger Erfahrung in der Kinderdialyse am Universitätsklinikum Tübingen.</p>
<p>Gemeinsam begleiten sie Sie vom Vorgespräch bis zur Auswertung.</p></div>
<div class="team-row">{''.join(f'<img src="{a_img(f)}" alt="{n}" width="480" height="720">' for f, n in [('team-namrata-kafle.jpg', 'Namrata Kafle'), ('team-michaela-gusic.jpg', 'Michaela Gusic'), ('team-evelyn-gentsch.jpg', 'Evelyn Gentsch')])}</div>
</div></div></section>

<section class="bg-soft" id="info-abend"><div class="wrap"><div class="banner" style="padding:0">
<div><span class="eyebrow">Kostenloser Info-Abend</span><h2>{C.INFOABEND['anzeige']}</h2>
<p>Lernen Sie uns kennen: Wir erklären, wie die INUSpherese® funktioniert, was im Labor gemessen wird und für wen sie in Frage kommen könnte. Etwa 45 Minuten Vortrag, danach 30 Minuten für Ihre Fragen.</p>
<p><b>Teilnahme nur mit vorheriger Anmeldung.</b></p>
{ia_knoepfe}</div>
<div class="box"><h3>Programm</h3>{liste(['Vorstellung Praxis und Team', 'Was ist Umweltmedizin?', 'Was sich im Blut ansammeln kann', 'So funktioniert die INUSpherese®', 'Was ergänzend möglich ist'])}</div>
</div>{ia_formular}</div></section>
{fh}
<section class="tight"><div class="wrap"><div class="hint"><p><b>Ob die INUSpherese® zu Ihnen passt, entscheiden wir gemeinsam,</b> nach einem ärztlichen Gespräch und mit Blick auf Ihre Werte.</p>{book('Erstgespräch vereinbaren', 'btn', url=dtermin('inus_beratung'))}</div></div></section>"""
    # Info-Abend als Veranstaltung (schema.org), Angaben wie im sichtbaren Abschnitt #info-abend (CoCo 27.12.2026)
    adr = {"@type": "PostalAddress", "streetAddress": C.STRASSE, "postalCode": C.PLZ, "addressLocality": "Stuttgart", "addressCountry": "DE"}
    event = {"@context": "https://schema.org", "@type": "Event", "name": "Kostenloser Info-Abend INUSpherese",
             "description": "Wie die INUSpherese® funktioniert, was im Labor gemessen wird und für wen sie in Frage kommen könnte. Etwa 45 Minuten Vortrag, danach 30 Minuten für Ihre Fragen.",
             "startDate": C.INFOABEND["beginn"], "endDate": C.INFOABEND["ende"],
             "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
             "inLanguage": "de", "isAccessibleForFree": True,
             "location": {"@type": "Place", "name": "UMI Stuttgart", "address": adr},
             "organizer": {"@type": "Organization", "name": "UMI Stuttgart", "url": C.DOMAIN + "/"},
             "offers": {"@type": "Offer", "price": 0, "priceCurrency": "EUR", "availability": "https://schema.org/InStock",
                        "url": C.DOMAIN + "/inuspherese-zentrum-stuttgart/#info-abend"},
             "url": C.DOMAIN + "/inuspherese-zentrum-stuttgart/#info-abend",
             "image": C.DOMAIN + "/assets/img/fotos/inuspherese-behandlung.jpg"}
    return body, [fld, proc, event]


def help_apherese():
    import rahmen as _r
    fh, fld = faq([
        ("Was ist der Unterschied zur INUSpherese®?", "Beide Verfahren behandeln das Blutplasma außerhalb des Körpers. Die INUSpherese® filtert nach Molekülgröße. Bei der H.E.L.P.-Apherese werden bestimmte Bestandteile mit Heparin und einem sauren Puffer ausgefällt und dann abgefiltert. Sie filtert vor allem Blutfette und Gerinnungseiweiße wie Fibrinogen aus, die an der Bildung kleinster Blutgerinnsel (Microclots) beteiligt sein können."),
        ("Was bedeutet „außerhalb der Zulassung“?", "Ein Verfahren wird für einen Zweck eingesetzt, für den es nicht ausdrücklich zugelassen ist. Das ist in der Medizin erlaubt, setzt aber eine sorgfältige ärztliche Prüfung im Einzelfall und eine ausführliche Aufklärung voraus. Darüber sprechen wir offen mit Ihnen."),
        ("Wie lange dauert eine Behandlung?", "Etwa zwei bis drei Stunden. Sie liegen bequem, unser Team überwacht Kreislauf und Werte die ganze Zeit."),
        ("Ist die Behandlung gut verträglich?", "Wie bei jeder Behandlung am Blutkreislauf kann es zu Nebenwirkungen kommen, zum Beispiel Kreislaufschwäche oder Blutergüsse. Weil Heparin eingesetzt wird, prüfen wir vorher auch die Blutgerinnung. Über alle Risiken klären wir Sie vorher ausführlich auf."),
        ("Was kostet die H.E.L.P.-Apherese?", f"Kosten nach GOÄ: Aufklärungsgespräch vor der ersten Behandlung {price('help_aufklaerung', 'ca.')}, jede Behandlung {price('help_sitzung', 'ca.')}. Auf Wunsch erhalten Sie vorab einen schriftlichen Kostenvoranschlag. Die Off-Label-Anwendung erstatten Versicherungen in der Regel nicht."),
    ])
    proc = {"@context": "https://schema.org", "@type": "MedicalTherapy", "name": "H.E.L.P.-Apherese", "alternateName": ["HELP-Apherese", "HELP apheresis"],
            "description": "Apherese-Verfahren, bei UMI Stuttgart als Off-Label-Anwendung nach ärztlicher Prüfung."}
    werte = [("CRP", "ein Entzündungswert"), ("Fibrinogen", "ein Gerinnungseiweiß"),
             ("Microclots", "kleinste Gerinnsel im Blut"), ("Inflammatorische Mediatoren", "Botenstoffe, die an Entzündungen beteiligt sind"),
             ("Blutfette", "bestimmte Fette im Blut")]
    wk = "".join(f'<div class="stoff filter"><span class="nr">{i}</span><h3>{n}</h3><p class="sub">{d}</p></div>' for i, (n, d) in enumerate(werte, 1))
    body = f"""{hero('Apherese · UMI Medizin', 'H.E.L.P.-Apherese in Stuttgart<span class="h1-sub">Off-Label-Anwendung, nur nach ärztlicher Prüfung</span>',
    'Die H.E.L.P.-Apherese (auch HELP-Apherese) ist ein seit über 30 Jahren etabliertes Apherese-Verfahren. Ihr Blutplasma wird außerhalb des Körpers behandelt: Blutfette und Gerinnungseiweiße, die an der Bildung kleinster Blutgerinnsel (Microclots) beteiligt sein können, werden ausgefällt und abgefiltert. Danach bekommen Sie Ihr Plasma zurück.',
    book('Aufklärungsgespräch vereinbaren', url=dtermin('help')) + a('inuspherese-zentrum-stuttgart/#verfahren', 'Vergleich der Verfahren', 'btn ghost'), 'med',
    '<ul class="pills"><li>Filtration des eigenen Plasmas, ohne Ersatzlösung</li><li>Ambulant, etwa 2 bis 3 Stunden</li><li>Nur nach ärztlicher Prüfung</li></ul>')}

<section class="bg-white" id="verfahren"><div class="wrap"><div class="split">
<div><span class="eyebrow">So funktioniert es</span><h2>Ausfällen statt nur filtern</h2>
<p>Das Blut wird zunächst in Blutzellen und Plasma getrennt. Dem Plasma werden Heparin und ein saurer Puffer zugesetzt. Dadurch ändert sich der pH-Wert, und bestimmte Bestandteile wie Blutfette und Gerinnungseiweiße (zum Beispiel Fibrinogen) fallen aus. Ein Filter hält sie zurück. Diese Eiweiße können an der Bildung kleinster Blutgerinnsel (Microclots) beteiligt sein.</p>
<p>Anschließend wird das Plasma wieder neutralisiert, mit Ihren Blutzellen zusammengeführt und über die andere Armvene zurückgegeben.</p></div>
<div class="svg-schema">{schema_svg(help=True)}</div></div></div></section>

<section id="werte"><div class="wrap">
<span class="eyebrow">Was ausgefällt wird</span><h2>Welche Bestandteile das Verfahren erfasst</h2>
<div class="stoffe">{wk}</div>
<div class="note" style="font-size:17px;margin-top:28px"><b>Nur als Off-Label-Anwendung:</b> Wir setzen die H.E.L.P.-Apherese ausschließlich im Einzelfall außerhalb der Zulassung ein. Ob das für Sie infrage kommt und welche Risiken es gibt, besprechen wir ausführlich im Arztgespräch.</div>
</div></section>

<section class="bg-white" id="ablauf"><div class="wrap"><div class="split">
<div><h2>So läuft es ab</h2>{schritte([
    ('Aufklärungsgespräch', ' Vorgeschichte, Beschwerden, Ziele und mögliche Gegenanzeigen. Die ärztliche Aufklärung findet mindestens 24 Stunden vor der ersten Behandlung statt, bei weiter Anreise auch telefonisch.'),
    ('Labor vorher', ' Wir messen die Werte, auf die es in Ihrem Fall ankommt, je nach Vorgeschichte und Bedarf zum Beispiel Blutfette, Fibrinogen und Entzündungswerte. Die Gerinnung prüfen wir wegen des Heparins immer. Dazu Dunkelfeldmikroskopie und Blutgasanalyse (BGA) vor der Behandlung<sup>*</sup>.'),
    ('Behandlung', ' Sie liegen bequem, über beide Armbeugen wird je ein Zugang gelegt. Etwa 2 bis 3 Stunden, unser Team ist die ganze Zeit bei Ihnen. Wir beginnen mit einer Behandlung, ob weitere sinnvoll sind, besprechen wir danach.'),
    ('Auswertung', ' Werte vorher und nachher im Vergleich, dazu Dunkelfeldmikroskopie und Blutgasanalyse (BGA) nach der Behandlung<sup>*</sup>.'),
])}
<p class="small muted" style="margin:8px 0 0"><sup>*</sup> verfügbar ab Anfang 2027</p></div>
<div class="box" style="align-self:start"><h3>Was dazugehört</h3>{liste([
    'Ausführliche Anamnese vor dem ersten Termin',
    'Körperliche Untersuchung und Arztgespräch vor jeder Behandlung',
    'Überwachung von Kreislauf und Vitalwerten während der Behandlung',
    'Bei jeder Behandlung eine Begleitinfusion mit Vitamin C und Glutathion',
    'Dunkelfeldmikroskopie und Blutgasanalyse (BGA) vor und nach der Behandlung<sup>*</sup>',
    'Nachgespräch',
])}
<table class="price-table" style="margin:16px 0 0"><tr><td>Aufklärungsgespräch</td><td>{price('help_aufklaerung', 'ca.')}</td></tr><tr><td>Behandlung, je</td><td>{price('help_sitzung', 'ca.')}</td></tr></table>
<p class="small muted" style="margin:8px 0 0">Voraussichtliche Kosten nach GOÄ, zzgl. Labor je nach Werten, Kostenvoranschlag auf Wunsch</p>
<p class="small muted" style="margin:4px 0 0"><sup>*</sup> verfügbar ab Anfang 2027</p>
<p style="margin:16px 0 0">Ob Ihre private Krankenversicherung oder Beihilfe erstattet, hängt von Ihrem Tarif und vom Anlass ab. Die Off-Label-Anwendung erstatten Versicherungen in der Regel nicht.</p>
<p class="small" style="margin:12px 0 0">{a('kosten/', 'Mehr zu Kosten und Erstattung')}</p><p class="small" style="margin:8px 0 0">Als festes Paket: {a('#pakete', 'H.E.L.P.-Paket')}</p></div>
</div></div></section>
{team_mini(['kafle', 'gusic', 'gentsch'])}
{fh}
<section class="tight"><div class="wrap"><div class="hint"><p><b>Ob die H.E.L.P.-Apherese zu Ihnen passt, entscheiden wir gemeinsam,</b> nach einem ärztlichen Gespräch und mit Blick auf Ihre Werte. Telefon {tel()}</p>{book('Aufklärungsgespräch vereinbaren', 'btn', url=dtermin('help'))}</div></div></section>"""
    return body, [fld, proc]


# ------------------------------------------------------------ Pakete

def energie_check():
    return paket(
        termin_url=dtermin("subhealth"),
        eyebrow="Paket · UMI Medizin", line="med",
        h1="Energie-Kompass: wenn Sie immer müde sind",
        lead="Für alle, die sich seit Langem erschöpft fühlen, obwohl die Routinewerte normal sind. Der Energie-Kompass schaut auf Stressregulation, Zellenergie, Mikronährstoffe und Schilddrüse und endet mit einem Therapieplan.",
        preis_html=price_labor("energie_check"),
        enthalten=["Erstgespräch im Schwerpunkt Erschöpfung und Energie", profil_aufklapp("UMI Fokus Energie", "Neurostress, Zellenergie, Mikronährstoffe und Schilddrüse"), "Befundgespräch mit Therapieplan", "Auf Wunsch Nervensystem-Messung (VNS)"],
        ablauf=[("Erstgespräch", " Ausführliche Anamnese, etwa 45 Minuten."), ("Labor und VNS-Messung", " Blutabnahme und Messung, am selben Tag möglich."),
                ("Auswertung", " Die Ergebnisse liegen meist nach zwei bis drei Wochen vor."), ("Befundgespräch", " Ergebnisse verstehen, Plan festlegen.")],
        passt=["Sie sind seit Monaten erschöpft", "Ihre Werte beim Hausarzt sind unauffällig", "Sie wollen wissen, woran es liegt"],
        passt_nicht=["Sie haben akute Beschwerden, die rasch abgeklärt werden müssen", "Sie suchen nur eine einzelne Infusion"],
        team=["kafle", "buergler"],
        faqs=[("Ist der Energie-Kompass auch für gesunde Menschen?", "Er ist für Menschen mit Beschwerden gedacht. Wer ohne Beschwerden vorsorgen möchte, ist beim Longevity Kompass richtig."),
              ("Was passiert nach dem Check?", "Je nach Ergebnis empfehlen wir zum Beispiel gezielte Mikronährstoffe, Infusionen, Stresstraining oder eine Regenerationskur.")],
        next_step=("Gesund, aber neugierig auf Ihre Werte?", "longevity/check/", "Zum Longevity Kompass"))


KUREN = [
    ("Ganzkörperhyperthermie", "einzeln buchbar", "kur_hyperthermie",
     "Kontrollierte Erwärmung des ganzen Körpers auf etwa 38,5 bis 40,5 °C mit wassergefilterter Infrarot-A-Strahlung (Gerät von Ardenne), ärztlich überwacht. Je Sitzung etwa 1,5 bis 3 Stunden mit Ruhephase."),
    ("Oxyvenierung", "nach Regelsberger, 12 Sitzungen", "kur_oxyvenierung",
     "Medizinischer Sauerstoff wird in kleinen Portionen langsam über eine Vene gegeben, mit einem eigens dafür gebauten Gerät. Die Sauerstoffgabe dauert etwa 10 bis 30 Minuten."),
    ("Farblaser", "intravasale Farblasertherapie, 12 Sitzungen", "kur_farblaser",
     "Laserlicht bestimmter Wellenlängen wird über eine sterile Lichtfaser direkt in der Vene abgegeben (Gerät von Weber Medical). Eine Sitzung dauert etwa 20 bis 60 Minuten."),
]


def kuren_html(du=False):
    def zusatz(k):
        if k == "kur_hyperthermie":
            return "zzgl. einmalig ca. 30&nbsp;€ Aufklärung. Wie viele Sitzungen sinnvoll sind, besprechen wir gemeinsam."
        return f'Einzelsitzung {price(k.replace("kur_", "") + "_sitzung", "ca.")}, zzgl. einmalig ca. 30&nbsp;€ Aufklärung (im Kurpreis enthalten)'
    ziel = {"kur_hyperthermie": ("hyperthermie_beratung", "Vorgespräch buchen"), "kur_oxyvenierung": ("oxy", "Oxyvenierung buchen"), "kur_farblaser": ("farblaser", "Farblaser buchen")}
    def knopf(k):
        t = ziel.get(k)
        return f'<p style="margin:auto 0 0;padding-top:12px">{book(t[1], "btn small", url=dtermin(t[0]))}</p>' if t else ""
    return "".join(f'<div class="card" id="{k.replace("kur_", "")}"><span class="tag">{s}</span><h3>{n}</h3><p>{d}</p><span class="price">ca. {price(k, "")}</span><p class="small muted" style="margin:6px 0 0">{zusatz(k)}</p>{knopf(k)}</div>' for n, s, k, d in KUREN)


VERFAHREN_DETAILS = [
    ("oxyvenierung-details", "Oxyvenierung nach Dr. Regelsberger",
     "Bei der Oxyvenierung, auch intravenöse Sauerstofftherapie genannt, gibt ein spezielles Gerät medizinischen Sauerstoff in sehr kleinen Portionen langsam über einen Zugang in die Vene. Dort verteilen sich die feinen Sauerstoffbläschen und werden vom Blut aufgenommen. Nach dem Behandlungskonzept von Dr. Regelsberger geht es dabei um die Regulation der Gefäße und der feinsten Blutgefäße (Mikrozirkulation). Sie liegen dabei bequem und werden die ganze Zeit betreut.",
     "Die Sauerstoffgabe dauert etwa 10 bis 30 Minuten. Üblich sind mehrere Sitzungen pro Woche über einige Wochen.",
     ["akute schwere Erkrankungen wie ein frischer Herzinfarkt oder Schlaganfall", "akute Infektion mit hohem Fieber oder Lungenentzündung",
      "Loch in der Herzscheidewand, auch ein offenes Foramen ovale (PFO)", "Morbus Osler", "Schwangerschaft",
      "nach einer Lungenembolie und bei weiteren Herz- oder Lungenerkrankungen nur nach sorgfältiger ärztlicher Prüfung"]),
    ("farblaser-details", "Intravasale Farblasertherapie",
     "Bei der intravasalen Lasertherapie, auch Laserblutbestrahlung genannt, wird eine sterile, sehr feine Lichtfaser über einen Venenzugang eingeführt. Über die Faser wird Laserlicht einer bestimmten Wellenlänge direkt an das vorbeiströmende Blut abgegeben, je nach Programm blau, grün, gelb, rot oder im nahen Infrarot. Das Verfahren gehört zur Photobiomodulation: Licht bestimmter Wellenlängen soll lichtabhängige Vorgänge in den Zellen anregen. Wir arbeiten mit einem Gerät von Weber Medical.",
     "Eine Sitzung dauert etwa 20 bis 60 Minuten. Üblich ist eine Serie von Sitzungen, im Abstand von einem bis mehreren Tagen.",
     ["Entzündung, Infektion oder Verletzung an der Einstichstelle", "erhöhte Blutungsneigung oder Gerinnungsstörung",
      "instabiler Kreislauf oder eine schwere akute Erkrankung", "Unverträglichkeit gegenüber Materialien des Zugangs",
      "Medikamente, die lichtempfindlich machen, prüfen wir vorher"]),
]


def verfahren_details():
    boxes = "".join(f"""<div class="box" id="{i}"><h3>{n}</h3><p>{t}</p><p><b>Dauer:</b> {d}</p>
<p style="margin-bottom:6px"><b>Wann wir nicht behandeln:</b></p>{liste(k)}</div>""" for i, n, t, d, k in VERFAHREN_DETAILS)
    return f"""<section id="verfahren"><div class="wrap"><span class="eyebrow">Die Verfahren im Detail</span><h2>So funktionieren Oxyvenierung und Farblaser</h2>
<div class="grid g2" style="margin-top:24px">{boxes}</div>
<p class="small muted" style="margin-top:16px">Ob ein Verfahren für Sie passt, wie viele Sitzungen sinnvoll sind und was dagegen spricht, prüft unsere Ärztin immer im Einzelfall vor der ersten Behandlung.</p></div></section>"""


def regeneration_med():
    fh, fld = faq([
        ("Welche Kur passt zu mir?", "Das besprechen wir im Erstgespräch. Wichtig sind Ihre Beschwerden, Vorerkrankungen und wie viel Zeit Sie haben."),
        ("Kann ich Kuren kombinieren?", "Ja, zum Beispiel mit Infusionen. Wir stimmen den Ablauf mit Ihnen ab."),
        ("Wie oft komme ich?", "Die Ganzkörperhyperthermie buchen Sie einzeln, die Anzahl der Sitzungen besprechen wir gemeinsam, meist im Abstand von einigen Tagen bis Wochen. Oxyvenierung und Farblaser haben je 12 Termine, meist mehrmals pro Woche über einige Wochen. Den genauen Plan legen wir gemeinsam fest."),
    ])
    body = f"""{hero('Paket · UMI Medizin', 'Regenerationskuren', 'Drei Verfahren, jeweils als Kur mit festem Ablauf und voraussichtlichem Preis: Ganzkörperhyperthermie, Oxyvenierung und intravasaler Farblaser. Jede Kur beginnt mit einem ärztlichen Gespräch, in dem wir prüfen, ob sie zu Ihnen passt.',
    book('Erstgespräch buchen', url=dtermin('integrativ')) + tel('btn ghost', 'Anrufen'), 'med')}
<section class="bg-white"><div class="wrap"><div class="grid g3">{kuren_html()}</div>
<p style="margin-top:20px">{a('ganzkoerperhyperthermie/', 'Alles zur Ganzkörperhyperthermie')}</p></div></section>
{verfahren_details()}
<section><div class="wrap"><div class="split"><div><h2>So läuft eine Kur ab</h2>{schritte([
    ('Erstgespräch', ' Wir klären, ob und welche Kur passt, und schließen Gegenanzeigen aus.'),
    ('Kosten', ' Wir nennen Ihnen den voraussichtlichen Preis, auf Wunsch schriftlich als Kostenvoranschlag.'),
    ('Termine', ' Feste Termine über einige Wochen, bequem online oder am Empfang vereinbart.'),
    ('Abschluss', ' Gespräch zum Verlauf und zu weiteren Schritten.')])}</div>
{kosten_box()}</div></div></section>
{team_mini(['kafle', 'gusic', 'gentsch'])}{fh}{gutschein_hinweis()}"""
    return body, [fld]


def hyperthermie():
    fh, fld = faq([
        ("Wie fühlt sich eine Ganzkörperhyperthermie an?", "Wie ein künstliches Fieber: Es wird warm, Sie schwitzen. Viele empfinden die Ruhephase danach als angenehm entspannend."),
        ("Wie lange dauert eine Sitzung?", "Insgesamt etwa 1,5 bis 3 Stunden mit Erwärmung, Halte- und Ruhephase, je nach Zieltemperatur und Ablauf."),
        ("Was soll ich vorher beachten?", "Ausreichend trinken, leicht essen, Metallschmuck zu Hause lassen. Bequeme Kleidung zum Wechseln mitbringen."),
        ("Wie wird überwacht?", "Temperatur, Puls und Sauerstoffsättigung werden während der ganzen Behandlung gemessen."),
        ("Wie viele Sitzungen sind sinnvoll?", "Das hängt vom Anlass ab. Sie buchen einzeln, oft sind es mehrere Sitzungen im Abstand von einigen Tagen bis Wochen. Entscheidend ist, wie gut Sie die Wärme vertragen."),
        ("Kann ich danach Auto fahren?", "Wir empfehlen, sich abholen zu lassen oder öffentliche Verkehrsmittel zu nutzen."),
        ("Was kostet eine Ganzkörperhyperthermie?", f"Eine Sitzung kostet ca. {price('hyperthermie_sitzung', '')}, dazu einmalig ca. 30 € für die Aufklärung. Wie viele Sitzungen sinnvoll sind, besprechen wir gemeinsam."),
    ])
    proc = {"@context": "https://schema.org", "@type": "MedicalTherapy", "name": "Ganzkörperhyperthermie",
            "alternateName": ["Fieberbett", "Fiebertherapie"], "description": "Moderate Ganzkörperhyperthermie bis etwa 40,5 °C mit wIRA bei UMI Stuttgart."}
    body = f"""{hero('Hyperthermie · UMI Medizin', 'Ganzkörperhyperthermie in Stuttgart',
    'Bei der Ganzkörperhyperthermie wird der Körper kontrolliert erwärmt, ähnlich wie bei Fieber. Wir arbeiten mit dem IRATHERM 1000M von Ardenne und wassergefilterter Infrarot-A-Strahlung (wIRA), moderat bis etwa 40,5 °C und ärztlich überwacht. Die Temperatur wird die ganze Zeit gemessen, die Wärmezufuhr passen wir laufend an. Viele kennen das Verfahren auch als „Fieberbett“ oder „Fiebertherapie“.',
    book('Erstgespräch buchen', url=dtermin('hyperthermie_beratung')) + a('medizin/regenerationskuren/', 'Zu den Regenerationskuren', 'btn ghost'), 'med',
    f'<p class="price-line"><b>Je Sitzung ca. {price("hyperthermie_sitzung", "")}</b>, zzgl. einmalig ca. 30&nbsp;€ Aufklärung · nach GOÄ</p>')}
<section class="bg-white"><div class="wrap"><div class="split">
<div><h2>Wie läuft eine Sitzung ab?</h2>{schritte([
    ('Vorgespräch und Aufklärung', ' Ärztliche Untersuchung, Gegenanzeigen ausschließen.'),
    ('Vorbereitung', ' In einem eigenen Raum, Metallschmuck ablegen.'),
    ('Erwärmung', ' Langsamer Anstieg der Körpertemperatur unter Überwachung von Temperatur, Puls und Sauerstoff.'),
    ('Plateauphase', ' Die Zieltemperatur wird für eine festgelegte Zeit gehalten.'),
    ('Ruhephase', ' 15 bis 30 Minuten nachruhen, auf Wunsch lauwarm duschen.')])}</div>
<div><h2>Milde und moderate Hyperthermie</h2>
<p>Bei der milden Form steigt die Körpertemperatur auf etwa 38,5 °C, bei der moderaten auf bis zu 40,5 °C. Welche Form für Sie passt, legt die Ärztin fest.</p>
<p>Durch die Wärme weiten sich die Blutgefäße, Kreislauf und Stoffwechsel reagieren ähnlich wie bei Fieber.</p>
<h3 style="margin-top:28px">Wann wir keine Hyperthermie machen</h3>
{liste(['akute Infektion, Fieber oder akute Entzündung', 'höhergradige Herzschwäche oder relevante Herzrhythmusstörungen', 'schwere arterielle Durchblutungsstörungen', 'schwere Organschwäche',
        'nicht eingestellter Bluthochdruck oder instabiler Kreislauf', 'nicht eingestellte Schilddrüsenüberfunktion', 'starker Flüssigkeitsmangel', 'gestörte Temperaturregulation oder wenn Sie Wärme nicht mitteilen können', 'Schwangerschaft', 'Epilepsie und andere Anfallsleiden'])}
<p class="small muted">Nach einer Krebserkrankung nur nach abgeschlossener Erstbehandlung und in Absprache mit den behandelnden Ärzten.</p></div>
</div></div></section>
<section><div class="wrap"><div class="grid g2">{kosten_box()}
{a('longevity/regenerationskuren/', '<span class="tag">Auch bei UMI Longevity</span><h3>Ganzkörperhyperthermie zur Erholung</h3><p>Für Gesunde, die sich bewusst Zeit für Regeneration nehmen.</p><span class="more">Zu Longevity →</span>', 'card')}</div></div></section>
{team_mini(['kafle', 'gusic', 'gentsch'])}{fh}{gutschein_hinweis()}"""
    return body, [fld, proc]


def diagnostik():
    blocks = [
        ("basisdiagnostik", "Basisdiagnostik", [
            ("Immunstatus", "Immunglobuline IgG, IgA, IgM, IL-6, optional Lymphozytenprofil, Th1/Th2-Balance und NK-Zellen"),
            ("Entzündungsstatus", "hsCRP, IL-6, optional TNF-α, Lipidperoxidation und Nitrotyrosin"),
            ("Belastungsscreening", "oxidativer Stress, Glutathion, Q10, optional Schwermetalle und Mitochondrienfunktion"),
            ("Organscreening", "Leber, Niere, Schilddrüse"),
            ("Dunkelfeldmikroskopie<sup>*</sup>", "Betrachtung eines frischen Blutstropfens unter dem Mikroskop. Verfügbar ab Anfang 2027.")]),
        ("erweitertediagnostik", "Erweiterte Diagnostik", [
            ("Mikrobiom-Analyse", "Darmflora, Gleichgewicht der Bakterien, Entzündung und Barrierefunktion"),
            ("Nahrungsmittelunverträglichkeiten", "gezielte Tests, abgestimmt auf Ihre Beschwerden"),
            ("Vitamine", "z. B. Vitamin D, B-Komplex, Folat, B12"),
            ("Mineralstoffe und Spurenelemente", "z. B. Magnesium, Zink, Selen"),
            ("Aminosäurenprofil", ""),
            ("Zellenergie", "oxidativer Stress und Mitochondrien, z. B. Glutathion, Q10, Laktat/Pyruvat"),
            ("Omega-3-Index", "Verhältnis der Fettsäuren im Blut (AA/EPA)"),
            ("Hormonstatus", "Hormonachsen, abgestimmt auf Ihre Fragestellung"),
            ("Neurostress-Profil", "Stresshormone und Botenstoffe"),
            ("Neuro- und Autoimmunprofile", "spezielle Antikörper- und Botenstoffprofile, z. B. bei anhaltender Erschöpfung nach Infektionen"),
            ("VNS-Analyse", "Messung des vegetativen Nervensystems"),
            ("Erweitertes Labor", "Blutgerinnung, Hormonachsen, Histamin und Mastzellen")]),
        ("umwelt", "Umweltmedizin", [
            ("Schwermetalle", "z. B. Aluminium, Blei, Cadmium, Quecksilber, Arsen, in Blut, Urin oder Eluat"),
            ("Umweltbelastungen", "z. B. Pestizide und ausgewählte PFAS, in Blut, Urin oder Eluat"),
            ("Eluat-Analyse", "Analyse der abgefilterten Rückstände nach der INUSpherese®, optional, ca. 81&nbsp;€ bis 925&nbsp;€ je nach Umfang"),
            ("Umweltmedizin", "Anamnese, Messung und Einordnung: " + a("umweltmedizin/", "zum Schwerpunkt"))]),
        ("untersuchungen", "Untersuchungen in der Praxis", [
            ("Körperliche Untersuchung", "mit ausführlicher Anamnese"), ("Ruhe-EKG", ""),
            ("Ultraschall", "Oberbauch (Leber, Gallenblase, Bauchspeicheldrüse, Nieren)"),
            ("Blutdruck und Kreislauf", "Blutdruckanalyse, Puls, Sauerstoffsättigung"),
            ("Herz-Lungen-Funktion", "Lungenfunktion und Pulsoxymetrie"),
            ("Urin und Stuhl", "je nach Fragestellung")]),
    ]
    html = ""
    for i, (anchor, h, items) in enumerate(blocks):
        cards = "".join(f'<div class="card"><h3>{n}</h3><p class="small">{d}</p></div>' for n, d in items)
        html += f'<section class="{"bg-white" if i % 2 == 1 else ""}" id="{anchor}"><div class="wrap"><h2>{h}</h2><div class="grid g3" style="margin-top:20px">{cards}</div></div></section>'
    fh, fld = faq([
        ("Kann ich einzelne Laborwerte bestellen?", "Uns stehen rund 500 Laborwerte zur Verfügung. Unsere UMI Laborprofile sind bewährte Zusammenstellungen, in der Beratung wählen wir aber gern auch andere oder zusätzliche Werte. In der Medizin stellen wir die Diagnostik nach dem Gespräch zusammen, damit nur gemacht wird, was weiterhilft."
         + (" Sind Sie neu bei uns, ist vor der ersten Laboruntersuchung ein kurzes ärztliches Gespräch vor Ort notwendig." if NEUPATIENT else "")
         + (" " + LABORDAUER_TEXT if LABORDAUER_TEXT else "")),
        ("Was kostet das Labor?", "Die Laborkosten hängen von den gewählten Werten ab und werden nach GOÄ berechnet. Wir nennen sie immer getrennt von den ärztlichen Leistungen. Alle Preise sind Circa-Preise, weil sich der genaue Betrag nach dem tatsächlichen Umfang richtet."),
        ("Wer rechnet das Labor ab?", "Das ist auf zwei Wegen möglich: Entweder rechnet das Fachlabor direkt mit Ihnen ab, oder Sie erhalten die Laborkosten über UMI. Welcher Weg in Ihrem Fall gilt, sagen wir Ihnen vorab. Die Laborkosten weisen wir immer getrennt von unseren ärztlichen Leistungen aus."),
        ("Erstattet die private Krankenversicherung das Labor?", "Haben Sie Beschwerden oder gibt es einen medizinischen Anlass, erstatten private Krankenversicherungen viele unserer Diagnostik- und Check-up-Leistungen ganz oder teilweise, je nach Tarif. Mehr dazu finden Sie unter Kosten und Erstattung."),
    ])
    body = f"""{hero('Diagnostik · UMI Medizin', 'Labordiagnostik in Stuttgart: genau hinschauen',
    'Aus Blut, Urin, Speichel und Stuhl, bis hin zur Genetik. Nach dem Erstgespräch wählt unsere Ärztin die Bausteine aus, die in Ihrem Fall weiterhelfen. Zum Kennenlernen gibt es den ' + a('internistische-sprechstunde/#pakete', 'UMI Kompass Start') + ', mit Labor als UMI Kompass Plus und Vital.' + (' Für Neupatientinnen und Neupatienten ist vor der ersten Laboruntersuchung ein kurzes ärztliches Gespräch vor Ort notwendig.' if NEUPATIENT else ''),
    book('Termin buchen', url=dtermin('labor')) + a('energie-check/', 'Energie-Kompass', 'btn ghost'), 'med')}
<section class="tight"><div class="wrap"><div class="note" style="max-width:820px"><h2 style="margin:0 0 8px">Ursachen finden statt nur Symptome sehen.</h2><p style="margin:0">Das gelingt nur mit einer gründlichen Diagnostik, und darauf legen wir bei UMI besonderen Wert. Darum messen wir oft mehr Werte als üblich, immer gezielt und mit Erklärung. Rund 500 Laborwerte stehen uns dafür zur Verfügung.</p></div></div></section>
{laborprofile_html()}
<section class="tight"><div class="wrap"><h2 style="margin:0">Alle Laborbausteine</h2><p class="muted" style="max-width:760px;margin-bottom:0">Neben den Profilen setzen wir einzelne Bausteine gezielt ein. Rund 500 Laborwerte stehen uns zur Verfügung, aus Blut, Urin, Speichel und Stuhl.</p></div></section>
{html}{('<section class="tight"><div class="wrap">' + NEUPATIENT + '</div></section>') if NEUPATIENT else ''}{fh}"""
    return body, [fld]


PAGES = [
    Page("medizin", "Umweltmedizin und ganzheitliche Medizin Stuttgart · UMI Medizin",
         "UMI Medizin in Stuttgart-Vaihingen: Ursachen finden bei anhaltenden Beschwerden. Schwerpunkte, Apherese, Diagnostik, Hyperthermie. Erstgespräch online buchen.",
         medizin, line="med", nav="med", crumbs=[(None, "UMI Medizin")]),
    Page("medizin/kinder", "Naturheilkunde für Kinder in Stuttgart · UMI Medizin",
         "Kinder naturheilkundlich begleiten: Heilpraktikerin Aurelia Bürgler bei UMI Stuttgart-Vaihingen. Gespräch mit Zeit, Homöopathie, Bachblüten, Darmaufbau, Fantasiereisen.",
         kinder, line="med", nav="med", crumbs=MED + [(None, "Kinder")]),
    Page("ganzheitliche-sprechstunde", "Ganzheitliche Medizin Stuttgart · UMI Medizin",
         "Ganzheitliche Medizin in Stuttgart-Vaihingen: ausführliches Erstgespräch, Schulmedizin und Naturheilkunde verbunden. Privatpraxis UMI Stuttgart.",
         ganzheitlich, line="med", nav="med", crumbs=MED + [(None, "Ganzheitliche Medizin")]),
    Page("internistische-sprechstunde", "Innere Medizin Stuttgart-Vaihingen · UMI Medizin",
         "Internistische Abklärung und Vorsorge in Stuttgart-Vaihingen mit Labor, EKG und Ultraschall. UMI Kompass Vital mit Lp(a) und Omega-3-Index. Termin online.",
         internistisch, line="med", nav="med", crumbs=MED + [(None, "Innere Medizin")]),
    Page("umweltmedizin", "Umweltmediziner Stuttgart: Schwermetalle und PFAS testen · UMI",
         "Umweltmedizin in Stuttgart-Vaihingen: Schwermetalle, Pestizide und PFAS in Blut oder Urin messen lassen, ärztlich eingeordnet, mit klarem Plan. Termin online buchen.",
         umwelt, line="med", nav="med", crumbs=MED + [(None, "Umweltmedizin")]),
    Page("darmgesundheit", "Darmgesundheit und Mikrobiom in Stuttgart · UMI Medizin",
         "Darm und Verdauung bei UMI Stuttgart: Mikrobiom-Analyse, Tests auf Nahrungsmittelunverträglichkeiten, Darmaufbau mit Plan. Erstgespräch online buchen.",
         darm, line="med", nav="med", crumbs=MED + [(None, "Darm und Verdauung")]),
    Page("sub-health-syndrom", "Ständig müde? Erschöpfung abklären in Stuttgart · UMI",
         "Erschöpfung und Energie: Ursachen finden, wenn Sie ständig müde sind und die Werte normal. Erstgespräch oder Stress-Neustart bei UMI Stuttgart.",
         subhealth, line="med", nav="med", crumbs=MED + [(None, "Erschöpfung und Energie")]),
    Page("long-covid-sprechstunde", "Long-COVID-Sprechstunde in Stuttgart · UMI Medizin",
         "Long-COVID-Sprechstunde in Stuttgart-Vaihingen: Anlaufstelle für Menschen mit Long COVID oder Post COVID, Begleitung mit Plan, Vorgespräch bei weiter Anreise auch per Video.",
         infektionen, line="med", nav="med", crumbs=MED + [(None, "Beschwerden nach Infektionen")]),
    Page("inuspherese-zentrum-stuttgart", "INUSpherese® Stuttgart: Schadstoffe aus dem Blut filtern",
         "Blutwäsche in Stuttgart: Die INUSpherese® filtert PFAS, Blutfette und Entzündungsstoffe aus dem Plasma. Einziges INUS-Zentrum im Raum Stuttgart. Ca. 2.575 €.",
         apherese, nav="ther", crumbs=[(None, "Apherese")]),
    Page("medizin/help-apherese", "H.E.L.P.-Apherese in Stuttgart · UMI Medizin",
         "H.E.L.P.-Apherese (HELP-Apherese) bei UMI Stuttgart: Off-Label-Anwendung nach ärztlicher Prüfung. Wie das Verfahren funktioniert, Ablauf, Kosten nach GOÄ.",
         help_apherese, line="med", nav="ther", crumbs=MED + [(None, "H.E.L.P.-Apherese")]),
    Page("energie-check", "Energie-Kompass: immer müde? · UMI Stuttgart",
         "Energie-Kompass bei UMI Stuttgart: Erschöpfung abklären mit Neurostress, Zellenergie, Mikronährstoffen, Omega-3-Index, VNS-Analyse und Therapieplan.",
         energie_check, line="med", nav="med", crumbs=MED + [(None, "Energie-Kompass")]),
    Page("medizin/regenerationskuren", "Regenerationskuren: Hyperthermie, Oxyvenierung, Farblaser · UMI",
         "Regenerationskuren in Stuttgart: Ganzkörperhyperthermie, Oxyvenierung und Farblaser als Kur mit festem Ablauf und voraussichtlichem Preis.",
         regeneration_med, line="med", nav="med", crumbs=MED + [(None, "Regenerationskuren")]),
    Page("ganzkoerperhyperthermie", "Hyperthermie Stuttgart: Ganzkörperhyperthermie (Fieberbett) · UMI",
         "Hyperthermie in Stuttgart-Vaihingen: Ganzkörperhyperthermie moderat bis 40,5 °C mit wIRA, ärztlich überwacht. Ablauf, Gegenanzeigen und Kosten je Sitzung.",
         hyperthermie, line="med", nav="med", crumbs=MED + [(None, "Ganzkörperhyperthermie")]),
    Page("labordiagnostik", "Labor für Selbstzahler Stuttgart: rund 500 Werte · UMI",
         "Privates Labor in Stuttgart-Vaihingen: Immunstatus, Entzündung, Zellenergie, Lp(a), Omega-3-Index, Mikronährstoffe, Schwermetalle. Ärztlich ausgewählt und erklärt.",
         diagnostik, line="med", nav="med", crumbs=MED + [(None, "Diagnostik")]),
]
