"""Wissensseiten (Entwurf 15.12.2026, Thread „Wissensseiten PFAS und Apherese weltweit aufbauen“).

NUR VORSCHAU: Diese Seiten erscheinen nicht im Live-Bau (siehe seiten.py, NUR_VORSCHAU),
bis CoCo Texte und Preise freigibt. „Apherese weltweit“ erst nach Antwort des Anwalts (Fragen 53–61).
Texte: Artefakte/09 Website/Wissensseiten/Wissensseiten PFAS, Apherese weltweit, Brain Fog – Texte zur Freigabe.md
HWG-Linie: kein „ausleiten/entgiften/entfernen“, PFAS-Seite ohne Link zur INUSpherese (nur zur Studienseite),
Apherese-weltweit ohne Buchungsknopf und ohne Preise, keine Krankheitsnamen bei der INUSpherese.
"""
from rahmen import Page, a, book, tel, faq, price, doctolib_termin as dtermin
from bausteine import hero, liste, schritte, gutschein_hinweis
import config as C

MED = [("medizin/", "UMI Medizin")]


def ext(url, text):
    return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'


def quellen(items):
    li = "".join(f"<li>{t} {ext(u, 'Zur Quelle')}</li>" if u else f"<li>{t}</li>" for t, u in items)
    return f"""<section class="bg-white" id="quellen"><div class="wrap narrow"><h2>Quellen</h2><ol class="small">{li}</ol>
<p class="small muted">Stand der Recherche: Dezember 2026. Diese Seite ersetzt keine ärztliche Beratung.</p></div></section>"""


# ------------------------------------------------------------ PFAS im Blut

PFAS_LISTE = [
    ("Perfluorcarbonsäuren", "PFBA, PFPeA, PFHxA, PFHpA, PFOA, PFNA, PFDA, PFUnA, PFDoA, PFTrDA, PFTeDA"),
    ("Perfluorsulfonsäuren", "PFBS, PFPeS, PFHxS, PFOS, PFNS, PFDS, PFDoS"),
    ("Fluortelomer-Säuren", "4:2 FTS, 6:2 FTS, 8:2 FTS, 3:3 FTCA, 5:3 FTCA, 7:3 FTCA"),
    ("Perfluoroctansulfonamide und Abkömmlinge", "PFOSA, NMeFOSA, NEtFOSA, NMeFOSAA, NEtFOSAA, NMeFOSE"),
    ("Ether-PFAS", "HFPO-DA (GenX), ADONA, PFMPA, PFMBA, NFDHA, 9Cl-PF3ONS, 11Cl-PF3OUdS, PFEESA"),
]


def pfas():
    fh, fld = faq([
        ("Kann man PFAS auch im Urin messen?", "Die langlebigen PFAS findet man vor allem im Blut, weil sie dort an Eiweiße gebunden sind. Die Blutmessung ist deshalb der übliche Weg und die Grundlage der Bewertungswerte des Umweltbundesamts."),
        ("Wie oft sollte man messen?", "PFAS bleiben lange im Körper, die Werte ändern sich deshalb nur langsam. Eine zweite Messung frühestens nach einem Jahr kann zeigen, ob das Meiden von Quellen etwas bewirkt hat."),
        ("Zahlt die Krankenkasse den Test?", "Ohne konkreten Anlass in der Regel nicht. Bei UMI ist der PFAS-Test eine Privatleistung. In Gebieten mit bekannter Belastung bieten Gesundheitsämter manchmal eigene Untersuchungen an."),
        ("Sind meine Werte gefährlich?", "Das hängt vom Stoff, von der Höhe und von Ihrer Lebenssituation ab. Im Befundgespräch ordnen wir Ihre Werte ein und besprechen, welche Quellen bei Ihnen infrage kommen."),
        ("Wer rechnet das Labor ab?", "Das Labor rechnet entweder direkt mit Ihnen oder über UMI ab. Die ärztlichen Leistungen berechnen wir nach der GOÄ."),
    ])
    stoffe = "".join(f"<li><b>{g}:</b> {s}</li>" for g, s in PFAS_LISTE)
    return f"""{hero('Umweltmedizin · Labor', 'PFAS im Blut: was man messen kann',
    'PFAS stecken in Pfannen, Regenjacken und Verpackungen, und sie bleiben lange im Körper. Mit einer Blutprobe lässt sich messen, wie viel davon in Ihrem Blut ist. Hier erfahren Sie, was PFAS sind, woher sie kommen, wie man die Werte einordnet und wie der PFAS-Test bei UMI abläuft.',
    book('Termin vereinbaren', url=dtermin('labor')) + a('umweltmedizin/pfas-im-blut/#test', 'Zum PFAS-Test', 'btn ghost'), 'med')}
<section class="bg-white"><div class="wrap"><div class="split">
<div><h2>Was sind PFAS?</h2>
<p>PFAS steht für per- und polyfluorierte Alkylsubstanzen, eine Gruppe von mehreren tausend Industriechemikalien. Sie weisen Wasser, Fett und Schmutz ab und halten große Hitze aus. Deshalb werden sie seit den 1950er Jahren in vielen Produkten eingesetzt.</p>
<p>In der Umwelt werden PFAS kaum abgebaut, man nennt sie auch „Ewigkeitschemikalien“. Auch im Körper bleiben einige lange: Bei den bekanntesten Stoffen, PFOA und PFOS, dauert es mehrere Jahre, bis die Menge im Blut auf die Hälfte gesunken ist.</p></div>
<div><h2>Woher kommen PFAS?</h2>
<p>Die meisten Menschen nehmen PFAS über Lebensmittel und Trinkwasser auf. Typische Quellen:</p>
{liste(["Fisch, Meeresfrüchte, Eier und Fleisch aus belasteten Gebieten", "Trinkwasser aus belastetem Grundwasser", "beschichtete Verpackungen, zum Beispiel für Fast Food", "imprägnierte Outdoor-Kleidung, Teppiche und Polster", "zerkratzte antihaftbeschichtete Pfannen", "bestimmte Kosmetik, Skiwachs und Feuerlöschschaum", "Arbeitsplätze in Chemie-, Textil- oder Galvanikbetrieben, bei der Feuerwehr oder am Flughafen"])}
<p class="small">In Baden-Württemberg ist die Region Rastatt und Baden-Baden bekannt, wo Böden und Grundwasser großflächig mit PFAS belastet sind.</p></div>
</div></div></section>
<section id="werte"><div class="wrap">
<span class="eyebrow">Einordnung</span><h2>Welche Werte gelten als unbedenklich?</h2>
<p style="max-width:760px">In Deutschland bewertet die Kommission Human-Biomonitoring des Umweltbundesamts, ab welcher Menge im Blut man handeln sollte. Für die beiden bekanntesten PFAS gibt es zwei Schwellen:</p>
<div class="table-wrap"><table class="price-table" style="margin-top:16px"><tr><th>Stoff</th><th>HBM-I-Wert</th><th>HBM-II-Wert, Frauen im gebärfähigen Alter</th><th>HBM-II-Wert, alle anderen</th></tr>
<tr><td>PFOA</td><td>2 ng/ml</td><td>5 ng/ml</td><td>10 ng/ml</td></tr>
<tr><td>PFOS</td><td>5 ng/ml</td><td>10 ng/ml</td><td>20 ng/ml</td></tr></table></div>
<p class="small muted">Nanogramm pro Milliliter Blutplasma.</p>
<div class="grid g3" style="margin-top:24px">
<div class="card"><span class="tag">unter HBM-I</span><h3>Kein Handlungsbedarf</h3><p>Nach heutigem Wissen ist keine gesundheitliche Beeinträchtigung zu erwarten.</p></div>
<div class="card"><span class="tag">zwischen HBM-I und HBM-II</span><h3>Kontrollieren</h3><p>Den Wert überprüfen und nach Quellen suchen, die sich vermeiden lassen.</p></div>
<div class="card"><span class="tag">über HBM-II</span><h3>Handeln</h3><p>Eine gesundheitliche Beeinträchtigung ist möglich. Die Quelle finden und meiden, ärztlich begleitet.</p></div>
</div>
<p style="max-width:760px;margin-top:24px">Wie verbreitet ist das? In der Deutschen Umweltstudie GerES V mit Kindern und Jugendlichen lagen 21&nbsp;% über dem HBM-I-Wert für PFOA und 7&nbsp;% über dem für PFOS. Die Europäische Behörde für Lebensmittelsicherheit (EFSA) betrachtet vier PFAS gemeinsam: PFOA, PFOS, PFNA und PFHxS. Daraus hat das europäische Projekt HBM4EU einen Richtwert von 6,9&nbsp;ng/ml für die Summe dieser vier Stoffe im Blut abgeleitet. Rund 14&nbsp;% der untersuchten Jugendlichen in Europa lagen darüber.</p>
</div></section>
<section class="bg-white"><div class="wrap"><div class="split">
<div><h2>Wann eine Messung sinnvoll sein kann</h2>
{liste(["Sie wohnen oder wohnten in einem Gebiet mit bekannter PFAS-Belastung", "Sie arbeiten oder arbeiteten mit PFAS, zum Beispiel in der Chemie-, Textil- oder Galvanikbranche, bei der Feuerwehr oder an einem Flughafen", "Sie planen eine Schwangerschaft und möchten Ihre Werte kennen", "Sie möchten einfach wissen, wo Sie stehen"])}</div>
<div><h2>Was die Messung zeigt</h2>
<p>Eine Messung ist eine Momentaufnahme: Sie zeigt, wie viel von den gemessenen Stoffen gerade in Ihrem Blut ist. Sie sagt nicht, ob einzelne Beschwerden davon kommen. Das besprechen wir im ärztlichen Gespräch.</p></div>
</div></div></section>
<section id="test"><div class="wrap">
<span class="eyebrow">Labor · UMI Medizin</span><h2>Der PFAS-Test bei UMI</h2>
<p style="max-width:760px">Wir messen PFAS im Blut mit einem spezialisierten Partnerlabor. Der Test umfasst 38 Stoffe, darunter die vier, die die EFSA gemeinsam bewertet, und neuere Ersatzstoffe wie GenX und ADONA.</p>
<div class="split" style="margin-top:24px">
<div><h3>So läuft es ab</h3>{schritte([("Gespräch", " Kurzes ärztliches Gespräch zu Wohnort, Beruf und Alltag."), ("Blutentnahme", " 2 ml Blut (Serum), in unserer Praxis in Stuttgart-Vaihingen."), ("Befund", " In der Regel innerhalb von zwei bis drei Wochen. PFOA und PFOS vergleichen wir mit den HBM-Werten, die Summe der vier EFSA-Stoffe mit dem europäischen Richtwert. Für die übrigen Stoffe gibt es noch keine Bewertungswerte; wir zeigen, welche nachweisbar sind."), ("Befundgespräch", " Wir ordnen Ihre Werte ein und besprechen mögliche Quellen.")])}</div>
<div class="box"><h3>Kosten</h3><table class="price-table">
<tr><td>PFAS-Test mit Gespräch, Blutentnahme und Befundgespräch</td><td>{price('pfas_test')}<br><span class="small muted">(darin enthalten Labor ca. {C.PREISE['pfas_labor']})</span></td></tr>
<tr><td>Umwelt-Kompass mit PFAS-Test</td><td>{price('pfas_umwelt_kompass')}</td></tr></table>
<p class="small muted" style="margin-top:12px">Circa-Preise nach GOÄ. Das Labor rechnet entweder direkt mit Ihnen oder über UMI ab.</p>
<p style="margin-top:16px">{book('Termin vereinbaren', 'btn', url=dtermin('labor'))}</p></div>
</div>
<details style="margin-top:24px"><summary><b>Die 38 gemessenen PFAS</b></summary><ul class="small">{stoffe}</ul></details>
<div class="hint" style="margin-top:24px"><p>Den PFAS-Test können Sie einzeln buchen oder mit dem <b>Umwelt-Kompass</b> verbinden. Dort messen wir je nach Fragestellung auch Schwermetalle, Pestizide und andere Umweltstoffe. Rund 500 Laborwerte sind verfügbar, in der Beratung wählen wir gern auch andere Werte.</p>{a('umweltmedizin/', 'Mehr zur Umweltmedizin', 'btn ghost small')}</div>
</div></section>
<section class="bg-white"><div class="wrap"><div class="split">
<div><h2>Was Sie selbst tun können</h2>
{liste(["Fragen Sie Ihren Wasserversorger nach den PFAS-Werten im Trinkwasser", "Zerkratzte beschichtete Pfannen nicht weiter nutzen; Edelstahl, Gusseisen und Keramik sind Alternativen", "Bei Outdoor-Kleidung, Imprägniersprays und Kosmetik auf „PFAS-frei“ oder „PFC-frei“ achten", "Verpacktes Fast Food und Mikrowellen-Popcorn seltener essen", "Bei Fisch und Wild aus belasteten Gebieten die Verzehrempfehlungen der Behörden beachten"])}</div>
<div><h2>Forschung: Lassen sich PFAS-Werte senken?</h2>
<p>PFAS sind im Blut zum großen Teil an Eiweiße und Blutfette gebunden. Deshalb untersucht die Forschung, ob sich die Werte senken lassen, wenn man das Blutplasma filtert. Zwei erste Studien zur Doppelfiltration des Plasmas:</p>
<ul class="small"><li><b>TU Dresden 2026:</b> Bei 14 Personen waren PFOA, PFOS, PFNA und PFHxS nach zwei Behandlungen um bis zu 25&nbsp;% niedriger. Ein unabhängiges Labor maß bei 4 Personen nach einer Behandlung rund 45 bis 50&nbsp;% weniger PFOS und PFOA. Die Stoffe fanden sich auch im Filter. {ext('https://doi.org/10.61373/bh026a.0024', 'Zur Studie')}</li>
<li><b>Taiwan 2023:</b> Bei 45 Personen sank PFOS um 43&nbsp;%, PFOA blieb unverändert. {ext('https://pmc.ncbi.nlm.nih.gov/articles/PMC9855020/', 'Zur Studie')}</li></ul>
<p class="small"><b>Gut zu wissen:</b> Beide sind kleine Studien ohne Vergleichsgruppe. Die Dresdner Forschenden arbeiten eng mit dem Hersteller des Verfahrens zusammen. Ob die Belastung im Körper dauerhaft sinkt und ob das gesundheitlich etwas bringt, ist noch nicht untersucht.</p>
<p>{a('studien/', 'Alle Studien mit ihren Grenzen')}</p></div>
</div></div></section>
{fh}
{quellen([
    ("Umweltbundesamt: PFAS im Menschen (HBM-Werte, Referenzwerte, GerES V), Stand 13.05.2025.", "https://www.umweltbundesamt.de/pfas-im-menschen"),
    ("Kommission Human-Biomonitoring: HBM-II-Werte für PFOA und PFOS. Bundesgesundheitsblatt 63 (2020).", "https://www.umweltbundesamt.de/sites/default/files/medien/4031/dokumente/hbm_ii-werte_-_bundesgesundheitsbl_63-2020.pdf"),
    ("EFSA: Risk to human health related to the presence of perfluoroalkyl substances in food (2020).", "https://efsa.europa.eu/en/efsajournal/pub/6223"),
    ("HBM4EU: Policy Brief PFAS (2022).", "https://www.hbm4eu.eu/wp-content/uploads/2022/05/Policy-Brief-PFAS.pdf"),
    ("Sozialministerium Baden-Württemberg: Fragen und Antworten zu PFC-Untersuchungen (Region Rastatt/Baden-Baden).", "https://sozialministerium.baden-wuerttemberg.de/fileadmin/redaktion/m-sm/intern/downloads/Downloads_Gesundheitsschutz/FAQ_PFC_Untersuchungen.pdf"),
])}
{gutschein_hinweis(nl=True)}""", [fld]


# ------------------------------------------------------------ Apherese weltweit (ohne Buchung, ohne Preise)

def apherese_weltweit():
    asfa = [
        ("Familiäre Hypercholesterinämie (erblich sehr hohes LDL-Cholesterin)", "Lipoprotein-Apherese", "I (reinerbig), II (mischerbig)"),
        ("Erhöhtes Lipoprotein(a) mit fortschreitender Gefäßerkrankung", "Lipoprotein-Apherese", "II"),
        ("Thrombotisch-thrombozytopenische Purpura (TTP), eine seltene Gerinnungskrankheit", "Plasmaaustausch mit Spenderplasma", "I"),
        ("Guillain-Barré-Syndrom (akute Nervenentzündung)", "Plasmaaustausch, Immunadsorption", "I"),
        ("Myasthenie-Krise (akute Muskelschwäche durch Antikörper)", "Plasmaaustausch, Doppelfiltration, Immunadsorption", "I"),
    ]
    rows = "".join(f"<tr><td>{e}</td><td>{v}</td><td>{k}</td></tr>" for e, v, k in asfa)
    verf = [
        ("Plasmaaustausch", "Das Plasma wird abgetrennt und verworfen.", "eine Ersatzlösung, meist Albumin oder Spenderplasma"),
        ("Doppelfiltration", "Das Plasma läuft durch einen zweiten Filter, der große Moleküle zurückhält.", "das eigene Plasma ohne die großen Moleküle"),
        ("Lipoprotein-Apherese (z. B. H.E.L.P.)", "Bestimmte Blutfett-Teilchen werden gezielt herausgeholt.", "das eigene Plasma"),
        ("Immunadsorption", "Eine Säule bindet gezielt Antikörper.", "das eigene Plasma"),
    ]
    vrows = "".join(f"<tr><td><b>{n}</b></td><td>{w}</td><td>{z}</td></tr>" for n, w, z in verf)
    return f"""{hero('Wissen · Apherese', 'Apherese weltweit: ein etabliertes Verfahren der Medizin',
    'Apherese heißt übersetzt „Wegnahme“. Bei allen Apherese-Verfahren wird Blut außerhalb des Körpers aufbereitet und wieder zurückgegeben. Was nach einem neuen Trend klingt, ist seit Jahrzehnten Teil der Medizin, mit eigener Fachgesellschaft und einer internationalen Leitlinie, die jedes Verfahren einzeln bewertet. Diese Seite gibt einen sachlichen Überblick.', '', 'med')}
<section class="bg-white"><div class="wrap"><div class="split">
<div><h2>Eine kurze Geschichte</h2>
{schritte([("1913 und 1914:", " Erste Versuche in Russland und den USA, Plasma vom Blut zu trennen und die Blutzellen zurückzugeben."), ("1960er und 1970er Jahre:", " Maschinen machen den Plasmaaustausch sicher und planbar."), ("1980er Jahre:", " In Japan und Deutschland entstehen Verfahren, die das Plasma filtern oder einzelne Stoffe gezielt binden, statt es zu verwerfen, darunter die Doppelfiltration und die H.E.L.P.-Apherese."), ("Heute:", " Die American Society for Apheresis (ASFA) bewertet regelmäßig, wofür Apherese belegt ist. Die aktuelle 9. Ausgabe ihrer Leitlinie stammt von 2023.")])}</div>
<div><h2>Plasmaaustausch und Filtration</h2>
<p>Filtration und Adsorption ersetzen nichts: Fehlt dem Körper etwas, hilft nur der Plasmaaustausch mit Spenderplasma. Dafür braucht die Filtration kein fremdes Plasma. Welches Verfahren passt, hängt immer von der Fragestellung ab.</p></div>
</div>
<div class="table-wrap"><table class="price-table" style="margin-top:24px"><tr><th>Verfahren</th><th>Was passiert</th><th>Was zurück in den Körper geht</th></tr>{vrows}</table></div>
</div></section>
<section id="asfa"><div class="wrap">
<span class="eyebrow">Leitlinie ASFA 2023</span><h2>Wofür Apherese anerkannt ist</h2>
<p style="max-width:760px">Die ASFA ordnet jedes Einsatzgebiet in Kategorien ein. <b>Kategorie I</b> heißt: Apherese ist eine Standardbehandlung der ersten Wahl. <b>Kategorie II</b> heißt: Apherese ist eine anerkannte Behandlung, meist wenn andere Behandlungen nicht ausreichen. Beispiele aus der Leitlinie, jeweils mit dem dort bewerteten Verfahren:</p>
<div class="table-wrap"><table class="price-table" style="margin-top:16px"><tr><th>Einsatzgebiet</th><th>Verfahren laut ASFA</th><th>Kategorie</th></tr>{rows}</table></div>
<div class="note" style="margin-top:24px"><p style="margin:0">Diese Einsatzgebiete werden in Kliniken und spezialisierten Zentren behandelt. Die Beispiele zeigen, dass Apherese fester Teil der Schulmedizin ist. <b>Sie beziehen sich auf die genannten Verfahren und nicht auf die INUSpherese®.</b> Für die INUSpherese gibt es bisher keine kontrollierten Studien.</p></div>
<p style="max-width:760px;margin-top:20px">Bei sehr hohem LDL-Cholesterin und Lipoprotein(a) übernehmen die gesetzlichen Krankenkassen in Deutschland die Lipoprotein-Apherese unter Voraussetzungen, die der Gemeinsame Bundesausschuss festgelegt hat.</p>
</div></section>
<section class="bg-white"><div class="wrap"><div class="split">
<div><h2>Was die Forschung noch untersucht</h2>
<p>Apherese-Verfahren werden in Studien auch für andere Fragestellungen geprüft. Die Ergebnisse sind bisher gemischt: Einige kleine Studien ohne Vergleichsgruppe berichten von Veränderungen bei Messwerten, mehrere größere Studien mit Scheinbehandlung fanden keinen Vorteil. Eine Wirkung ist für diese Fragestellungen nicht belegt.</p>
<p>{a('studien/', 'Studien zur INUSpherese® und zu verwandten Verfahren')}</p></div>
<div><h2>Apherese bei UMI</h2>
<p>UMI bietet die INUSpherese® an, ein Verfahren der Doppelfiltration. Ob eine Apherese für Sie infrage kommt, klären wir ausschließlich im ärztlichen Aufklärungsgespräch.</p>
<p>{a('inuspherese-zentrum-stuttgart/', 'Mehr über die INUSpherese®')}</p></div>
</div></div></section>
{quellen([
    ("Connelly-Smith L et al. Guidelines on the Use of Therapeutic Apheresis in Clinical Practice. ASFA, Ninth Special Issue. J Clin Apher 2023;38(2):77–278.", "https://www.pubmed.gov/37017433/"),
    ("Chevret S, Hughes RAC, Annane D. Plasma exchange for Guillain-Barré syndrome. Cochrane Database Syst Rev 2017.", "https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD001798.pub3"),
    ("Rock GA et al. Comparison of plasma exchange with plasma infusion in the treatment of thrombotic thrombocytopenic purpura. N Engl J Med 1991;325:393–397.", None),
    ("Gemeinsamer Bundesausschuss: Richtlinie Methoden vertragsärztliche Versorgung, Anlage I Nr. 1, Apheresen als extrakorporales Hämotherapieverfahren.", None),
])}""", []


# ------------------------------------------------------------ Brain Fog / Erschöpfung (Ziel „Ursachen abklären“)

def brain_fog():
    werte = [
        ("Blutbild und Eisen", "großes Blutbild, Ferritin", "Kernprofil"),
        ("Vitamine", "Vitamin D; Vitamin B12 und Folsäure", "Kernprofil; Vitalprofil"),
        ("Mineralstoffe", "Magnesium; Zink, Selen", "Kernprofil; Vitalprofil"),
        ("Blutzucker", "HbA1c (Langzeitzucker)", "Kernprofil"),
        ("Entzündung", "hs-CRP (stille Entzündung)", "Kernprofil"),
        ("Leber und Niere", "Leberwerte, Kreatinin, Cystatin C", "Kernprofil"),
        ("Schilddrüse", "TSH, bei Bedarf fT3 und fT4", "einzeln dazu"),
        ("Stress und Erholung", "Herzratenvariabilität (vegetatives Nervensystem)", "in allen Stufen"),
    ]
    wrows = "".join(f"<tr><td><b>{b}</b></td><td>{w}</td><td>{p}</td></tr>" for b, w, p in werte)
    k = C.PAKET_PREISE_NEU
    fh, fld = faq([
        ("Muss ich vorher zum Hausarzt?", "Nein. Wenn Sie aber bereits Befunde haben, bringen Sie sie bitte mit. So vermeiden wir doppelte Messungen."),
        ("Welche Stufe passt zu mir?", "Das besprechen wir gern vorab. Viele beginnen mit dem UMI Kompass Plus, weil er die häufigsten Werte enthält. Rund 500 Laborwerte sind verfügbar, in der Beratung wählen wir gern auch andere Werte."),
        ("Zahlt das die Krankenkasse?", "Der UMI Kompass ist eine Privatleistung. Private Versicherungen erstatten je nach Tarif und Anlass einen Teil."),
    ])
    return f"""{hero('UMI Medizin · Diagnostik', 'Ständig müde, Nebel im Kopf: welche Werte man prüfen kann',
    'Der Kopf fühlt sich wie in Watte an, die Konzentration lässt nach, und der Schlaf erholt nicht mehr richtig. Im Englischen heißt das „Brain Fog“. Dahinter können sehr unterschiedliche Ursachen stecken, von Schlafmangel und Stress bis zu Werten, die sich im Blut messen lassen. Hier sehen Sie, welche Messungen häufig als Erstes sinnvoll sind und wie wir bei UMI vorgehen.',
    a('internistische-sprechstunde/#pakete', 'UMI Kompass ansehen', 'btn') + book('Termin vereinbaren', 'btn ghost', url=dtermin('checkups')), 'med')}
<section class="bg-white"><div class="wrap"><div class="split">
<div><h2>Was oft dahintersteckt</h2>
{liste(["Schlaf: zu wenig, zu unruhig oder zu unregelmäßig", "dauerhafter Stress und zu wenig Erholung", "Ernährung, Flüssigkeit und Bewegung", "Nährstoffe, die dem Körper fehlen", "Hormone und Stoffwechsel", "Medikamente und ihre Nebenwirkungen", "Belastungen aus der Umwelt, zum Beispiel am Arbeitsplatz"])}</div>
<div><h2>Wann Sie lieber sofort zum Arzt gehen</h2>
<p>Wenn die Erschöpfung plötzlich und stark auftritt oder Fieber, ungewollter Gewichtsverlust, nächtliches Schwitzen, Atemnot, Brustschmerzen oder Lähmungen dazukommen, lassen Sie sich bitte zeitnah von Ihrer Hausärztin oder Ihrem Hausarzt untersuchen. Im Notfall rufen Sie die 112.</p></div>
</div></div></section>
<section id="werte"><div class="wrap">
<span class="eyebrow">Labor</span><h2>Welche Werte man prüfen kann</h2>
<div class="table-wrap"><table class="price-table" style="margin-top:16px"><tr><th>Bereich</th><th>Messwerte</th><th>Im UMI Kompass</th></tr>{wrows}</table></div>
<p class="small muted" style="margin-top:12px">Kernprofil = UMI Kompass Plus, Vitalprofil = UMI Kompass Vital. Welche Werte in Ihrem Fall sinnvoll sind, legen wir im ärztlichen Gespräch fest. Rund 500 Laborwerte sind verfügbar, in der Beratung wählen wir gern auch andere Werte.</p>
</div></section>
<section class="bg-white"><div class="wrap">
<span class="eyebrow">UMI Kompass</span><h2>Der Gesundheitscheck in drei Stufen</h2>
<p style="max-width:760px">Jede Stufe beginnt mit einem ausführlichen ärztlichen Gespräch und endet mit Befundgespräch und Plan.</p>
<div class="table-wrap"><table class="price-table" style="margin-top:16px"><tr><th>Stufe</th><th>Inhalt</th><th>Preis</th></tr>
<tr><td><b>UMI Kompass Start</b></td><td>Arztgespräch, Messung des vegetativen Nervensystems, Befund, ohne Labor</td><td>ca. {k['UMI Kompass Start'][0]}</td></tr>
<tr><td><b>UMI Kompass Plus</b></td><td>wie Start, dazu UMI Kernprofil mit rund 35 Laborwerten</td><td>ca. {k['UMI Kompass Plus'][0]}<br><span class="small muted">(darin enthalten Labor ca. {k['UMI Kompass Plus'][1]})</span></td></tr>
<tr><td><b>UMI Kompass Vital</b></td><td>wie Start, dazu rund 50 Laborwerte</td><td>ca. {k['UMI Kompass Vital'][0]}<br><span class="small muted">(darin enthalten Labor ca. {k['UMI Kompass Vital'][1]})</span></td></tr></table></div>
<p class="small muted" style="margin-top:12px">Circa-Preise nach GOÄ.</p>
<div class="grid g3" style="margin-top:24px">
<div class="card"><span class="tag">Verdauung</span><h3>Darm-Balance</h3><p>Wenn Bauch und Verdauung mit im Spiel sind.</p><p style="margin:0">{a('darmgesundheit/', 'Zur Darm-Balance')}</p></div>
<div class="card"><span class="tag">Umwelt</span><h3>Umwelt-Kompass</h3><p>Wenn Sie Umweltstoffen ausgesetzt waren.</p><p style="margin:0">{a('umweltmedizin/', 'Zur Umweltmedizin')}</p></div>
<div class="card"><span class="tag">Energie</span><h3>Energie-Kompass</h3><p>Zellenergie, Neurostress und Mikronährstoffe im Detail.</p><p style="margin:0">{a('energie-check/', 'Zum Energie-Kompass')}</p></div>
</div>
<p style="margin-top:24px">{book('Termin vereinbaren', 'btn', url=dtermin('checkups'))}</p>
</div></section>
{fh}
{gutschein_hinweis(nl=True)}""", [fld]


PAGES = [
    Page("umweltmedizin/pfas-im-blut", "PFAS im Blut messen lassen: PFAS-Test in Stuttgart · UMI",
         "PFAS im Blut messen: was PFAS sind, woher sie kommen und wie die Werte der Kommission Human-Biomonitoring einzuordnen sind. 38 PFAS, ärztlich ausgewertet bei UMI.",
         pfas, line="med", nav="med", crumbs=MED + [("umweltmedizin/", "Umweltmedizin"), (None, "PFAS im Blut")]),
    Page("apherese-weltweit", "Apherese: Verfahren und anerkannte Einsatzgebiete · UMI",
         "Was Apherese ist, wie sich Plasmaaustausch und Filtration unterscheiden und wofür die internationale Leitlinie ASFA 2023 Apherese-Verfahren empfiehlt.",
         apherese_weltweit, line="med", nav="ther", crumbs=[(None, "Apherese weltweit")]),
    Page("brain-fog-erschoepfung", "Brain Fog und Erschöpfung: welche Blutwerte man prüft · UMI",
         "Ständig müde, unkonzentriert, Nebel im Kopf? Welche Blutwerte man prüfen kann und wie der UMI Kompass in Stuttgart-Vaihingen dabei hilft.",
         brain_fog, line="med", nav="med", crumbs=MED + [(None, "Brain Fog und Erschöpfung")]),
]
