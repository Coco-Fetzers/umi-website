"""ENTWURF (20.12.2026, Thread „Long COVID und ME/CFS auf der Website zeigen“): ME/CFS-Sprechstunde,
Wissensseite Long COVID und ME/CFS, Wissen-Übersicht, Aktuelles mit Newsletter-Feld.

NUR VORSCHAU: Diese Seiten erscheinen nicht im Live-Bau (seiten.py, NUR_VORSCHAU; rahmen.main löscht die
Ordner im Live-Bau). Auch Menüpunkt „Wissen“, Kacheln und Fußlinks dazu sind nur in der Vorschau aktiv
(Abfrage rahmen.LIVE in rahmen.py, seiten_medizin.py, seiten_dach.py). Live erst nach Freigabe durch CoCo,
ärztlich durch Namrata Kafle, und nach den Anwaltsfragen 85–90.
Texte: Artefakte/03 Zielgruppen und Angebot/Apherese/ME-CFS-Sprechstunde und Wissensseite Long COVID – Entwurf.md
"""
from rahmen import Page, a, book, tel, faq, doctolib_termin as dtermin
from bausteine import hero, liste, schritte, gutschein_hinweis
from seiten_medizin import schwerpunkt

MED = [("medizin/", "UMI Medizin")]
WISSEN = [("wissen/", "Wissen")]


def ext(url, text):
    return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'


def karte(ziel, tag, titel, text, mehr="Mehr erfahren →"):
    return a(ziel, f'<span class="tag">{tag}</span><h3>{titel}</h3><p>{text}</p><span class="more">{mehr}</span>', "card")


ENTWURF_HINWEIS = ('<section class="tight"><div class="wrap"><div class="hint"><p><b>Entwurf in der Vorschau.</b> '
                   'Diese Seite ist noch nicht freigegeben und erscheint nicht auf umi-stuttgart.de.</p></div></div></section>')


# ------------------------------------------------------------ ME/CFS-Sprechstunde

def mecfs():
    kraefte = liste(["Termine am Vormittag, mit Pausen", "Liege im Untersuchungsraum, gedämpftes Licht auf Wunsch",
                     "Begleitperson willkommen", "Erstgespräch und Kontrolle auch per Video",
                     "Kein Warten im vollen Wartezimmer: Wir holen Sie direkt ab"])
    extra = f"""<section class="bg-white" style="padding-top:0"><div class="wrap"><div class="grid g2">
<div class="box"><h3>Rücksicht auf Ihre Kräfte</h3>{kraefte}</div>
<div class="box"><h3>Was Sie von uns erwarten können und was nicht</h3>
<p>ME/CFS ist eine ernsthafte Erkrankung. Eine zugelassene Therapie, die die Ursache behandelt, gibt es bisher nicht. Die Leitlinien empfehlen, mit der eigenen Energie hauszuhalten und einzelne Beschwerden gezielt zu behandeln. Aktivierungs- oder Trainingsprogramme sind bei Belastungsintoleranz nicht geeignet.</p>
<p style="margin:0">Wir versprechen keine Heilung. Wir versprechen eine gründliche Abklärung, eine ehrliche Einschätzung und eine Begleitung, die Ihre Grenzen respektiert.</p></div>
</div></div></section>
<section><div class="wrap"><h2>Was es kostet</h2>
<div class="table-wrap"><table class="price-table" style="margin-top:16px"><tr><th>Leistung</th><th>Preis</th></tr>
<tr><td>Erstgespräch mit Untersuchung (60 bis 90 Minuten, auch per Video)</td><td>ca. … € <span class="small muted">(folgt)</span></td></tr>
<tr><td>Messungen und Basislabor</td><td>ca. … € <span class="small muted">(folgt)</span></td></tr>
<tr><td>Befundgespräch mit schriftlichem Befundbericht</td><td>ca. … € <span class="small muted">(folgt)</span></td></tr>
<tr><td>Kontrolle nach etwa drei Monaten (auch per Video)</td><td>ca. … € <span class="small muted">(folgt)</span></td></tr></table></div>
<p class="small muted" style="margin-top:12px">Circa-Preise nach GOÄ. Weitere Leistungen nur nach Absprache mit Ihnen.</p>
<div class="grid g3" style="margin-top:28px">
{karte('wissen/long-covid-me-cfs/', 'Wissen', 'Long COVID und ME/CFS', 'Was man heute weiß: Begriffe, Belastungsintoleranz, Leitlinien, Anlaufstellen.', 'Zur Wissensseite →')}
{karte('long-covid-sprechstunde/', 'Schwerpunkt', 'Beschwerden nach Infektionen', 'Wenn Beschwerden nach einer Infektion bleiben.')}
{karte('energie-check/', 'Check-up', 'Energie-Kompass', 'Zellenergie, Neurostress und Mikronährstoffe im Detail.')}
</div></div></section>"""
    body, lds = schwerpunkt(
        "Schwerpunkt · UMI Medizin", "Sprechstunde bei ME/CFS und anhaltender Erschöpfung",
        "Wenn schon kleine Anstrengungen Sie für Tage aus der Bahn werfen, wenn Schlaf nicht mehr erholt und der Kopf nicht mehr mitmacht, brauchen Sie vor allem eines: eine Ärztin, die zuhört und gründlich abklärt. Wir nehmen uns Zeit, schließen andere Ursachen aus und ordnen Ihre Beschwerden nach anerkannten Kriterien ein. Sie bekommen einen schriftlichen Befund und einen Plan, der zu Ihrer Belastbarkeit passt.",
        ["Sie sind seit mehr als sechs Monaten deutlich erschöpft, oft seit einem Infekt",
         "Nach Anstrengung geht es Ihnen verzögert schlechter, manchmal für Tage (Belastungsintoleranz, PEM)",
         "Konzentration, Gedächtnis oder Wortfindung sind schlechter geworden",
         "Sie haben schon viele Untersuchungen hinter sich und suchen eine Einordnung",
         "Sie brauchen einen Befund für Hausarzt, Arbeitgeber, Reha oder Versorgungsamt"],
        [("Vorab", " Sie schicken uns Ihre Vorbefunde und füllen in Ruhe zu Hause einige Fragebögen aus. So sparen Sie im Termin Kraft."),
         ("Erstgespräch", " 60 bis 90 Minuten: ausführliche Vorgeschichte und körperliche Untersuchung. In der Praxis können Sie dabei liegen. Bei weiter Anreise oder an schlechten Tagen auch per Video."),
         ("Messungen", " Stehtest für Kreislauf und Puls, Messung der Handkraft, EKG und Blutuntersuchung, um andere behandelbare Ursachen auszuschließen, etwa der Schilddrüse, Eisenmangel oder Entzündungen. Belastungstests machen wir nicht, weil sie Beschwerden verschlimmern können."),
         ("Befundgespräch", " Wir erklären die Ergebnisse und ordnen sie ein. Sie bekommen einen schriftlichen Befundbericht für Ihre Hausarztpraxis und, wo nötig, gezielte Überweisungen."),
         ("Ihr Plan", " Hilfe beim Haushalten mit der eigenen Energie (Pacing), Behandlung einzelner Beschwerden wie Kreislauf, Schlaf oder Schmerzen und, wenn Sie möchten, weitere Möglichkeiten unserer Praxis. Wir besprechen offen, was belegt ist und was nicht. Kontrolle nach etwa drei Monaten, gern per Video.")],
        [("Woran erkenne ich ME/CFS?", "Typisch ist, dass es Ihnen nach körperlicher oder geistiger Anstrengung verzögert deutlich schlechter geht, oft erst am nächsten Tag und für mehrere Tage. Dazu kommen Erschöpfung, die durch Schlaf nicht besser wird, Konzentrationsprobleme und oft Beschwerden beim Stehen. Ob das auf Sie zutrifft, klären wir mit anerkannten Kriterien."),
         ("Kann ME/CFS nach COVID-19 auftreten?", "Ja. ME/CFS kann nach verschiedenen Virusinfektionen beginnen, zum Beispiel nach dem Pfeifferschen Drüsenfieber oder nach COVID-19. Mehr dazu auf unserer Wissensseite."),
         ("Bekomme ich eine Bescheinigung?", "Sie bekommen einen schriftlichen Befundbericht. Auf Wunsch unterstützen wir Sie bei Unterlagen für Arbeitgeber, Reha oder Versorgungsamt. Gutachten erstellen wir nicht."),
         ("Ersetzen Sie eine Spezialambulanz?", "Nein. Wir arbeiten mit Ihrer Hausarztpraxis zusammen und helfen bei Bedarf, den richtigen Facharzt oder eine Ambulanz zu finden."),
         ("Bieten Sie auch Behandlungen an?", "Im Befundgespräch besprechen wir, was in Ihrem Fall sinnvoll sein kann, auch Möglichkeiten unserer Praxis. Wir sagen Ihnen dabei ehrlich, wie gut die einzelnen Verfahren untersucht sind. Entscheiden können Sie in Ruhe zu Hause.")],
        karte('wissen/long-covid-me-cfs/', 'Wissen', 'Long COVID und ME/CFS: was man heute weiß', 'Begriffe, Belastungsintoleranz, Diagnose, Leitlinien, Rechte und Anlaufstellen.', 'Zur Wissensseite →'),
        extra=extra, termin_key="longcovid", team=("kafle", "gusic", "gentsch"))
    return ENTWURF_HINWEIS + body, lds


# ------------------------------------------------------------ Wissensseite Long COVID und ME/CFS

INHALT = [("kurz", "Kurz gesagt"), ("begriffe", "Begriffe"), ("zahlen", "Wie viele betroffen sind"), ("beschwerden", "Typische Beschwerden"),
          ("pem", "Belastungsintoleranz (PEM)"), ("diagnose", "Wie die Diagnose gestellt wird"), ("hilft", "Was nach den Leitlinien hilft"),
          ("forschung", "Was die Forschung untersucht"), ("mythen", "Mythen und Fakten"), ("rechte", "Ihre Rechte"), ("kinder", "Kinder und Jugendliche"),
          ("arbeit", "Arbeit und Wiedereinstieg"), ("anlaufstellen", "Anlaufstellen"), ("angehoerige", "Für Angehörige"), ("glossar", "Glossar"),
          ("fragen", "Häufige Fragen"), ("quellen", "Quellen")]


def kreise_svg():
    return """<svg viewBox="0 0 520 300" role="img" aria-label="Schaubild: Post COVID ist ein Teil von Long COVID, ME/CFS überschneidet sich mit Post COVID und kann auch nach anderen Infektionen auftreten" style="max-width:520px;width:100%;height:auto">
<circle cx="190" cy="150" r="130" fill="#DCE6EC" stroke="#5B7A8C" stroke-width="2"/>
<circle cx="215" cy="160" r="85" fill="#C4D5DF" stroke="#5B7A8C" stroke-width="2"/>
<circle cx="330" cy="170" r="90" fill="rgba(122,155,135,.35)" stroke="#5E7F6B" stroke-width="2"/>
<text x="95" y="70" font-size="15" fill="#3E454D" font-family="Hanken Grotesk, sans-serif">Long COVID (ab 4 Wochen)</text>
<text x="150" y="150" font-size="14" fill="#3E454D" font-family="Hanken Grotesk, sans-serif">Post COVID</text>
<text x="150" y="168" font-size="12" fill="#3E454D" font-family="Hanken Grotesk, sans-serif">(ab 12 Wochen)</text>
<text x="345" y="175" font-size="15" fill="#3E454D" font-family="Hanken Grotesk, sans-serif">ME/CFS</text>
<text x="335" y="282" font-size="12" fill="#3E454D" font-family="Hanken Grotesk, sans-serif">auch nach anderen Infektionen</text>
</svg>"""


def wissen_lc():
    inhalt = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in INHALT)
    fh, fld = faq([
        ("Geht Long COVID wieder weg?", "Bei vielen Menschen bessern sich die Beschwerden im ersten Jahr deutlich. Ein Teil bleibt aber lange krank, vor allem wenn die Kriterien für ME/CFS erfüllt sind."),
        ("Bezahlt die Krankenkasse?", "Gesetzlich Versicherte finden Hilfe in der Hausarztpraxis, bei Fachärzten, in Post-COVID-Ambulanzen und über die Reha. Bei privat Versicherten hängt die Erstattung vom Tarif ab."),
        ("Hilft eine Blutwäsche?", "Apherese-Verfahren, umgangssprachlich „Blutwäsche“, werden bei Long COVID und ME/CFS erforscht. Eine Wirkung ist in kontrollierten Studien bisher nicht belegt, zwei Studien mit Scheinbehandlung fanden keinen Vorteil. Mehr dazu im Abschnitt „Was die Forschung untersucht“."),
        ("Ist ME/CFS eine psychische Erkrankung?", "Nein. Die Weltgesundheitsorganisation ordnet ME/CFS seit Langem als neurologische Erkrankung ein. Psychische Belastungen können als Folge hinzukommen, sind aber nicht die Ursache."),
    ], "Häufige Fragen")
    return f"""{hero('Wissen · Ratgeber', 'Long COVID und ME/CFS: was man heute weiß',
    'Manche Menschen erholen sich nach einer Infektion über Monate nicht. Hier erklären wir in einfachen Worten, was hinter Long COVID, Post COVID und ME/CFS steckt, woran man Belastungsintoleranz erkennt, was die Leitlinien empfehlen und wo Betroffene Hilfe finden.',
    '<a class="btn ghost" href="#kurz">Zur Kurzfassung</a><button type="button" class="btn ghost" id="vorlesen">Seite vorlesen lassen</button>', 'med',
    '<p class="small muted" style="margin-top:8px">Lesezeit ca. 10 Minuten · Stand: Dezember 2026 · medizinisch geprüft von Namrata Kafle (Entwurf, Prüfung ausstehend)</p>')}
{ENTWURF_HINWEIS}
<section class="bg-white" id="kurz"><div class="wrap narrow">
<div class="box"><h2 style="margin-top:0">Kurz gesagt</h2>{liste([
    "Manche Menschen erholen sich nach COVID-19 über Wochen oder Monate nicht. Fachleute sprechen dann von Long COVID oder Post COVID.",
    "Ein Teil von ihnen erfüllt die Kriterien für ME/CFS, eine schwere Erkrankung mit Belastungsintoleranz.",
    "Es gibt bisher keine zugelassene Therapie, die die Ursache behandelt. Pacing und die Behandlung einzelner Beschwerden helfen vielen.",
    "Andere Ursachen der Erschöpfung sollten ärztlich ausgeschlossen werden.",
    "Unten finden Sie Ihre Rechte, Anlaufstellen und die wichtigsten Quellen."])}</div>
<details style="margin-top:20px"><summary><b>Inhalt dieser Seite</b></summary><ol class="small">{inhalt}</ol></details>
</div></section>

<section id="begriffe"><div class="wrap"><div class="split">
<div><span class="eyebrow">Begriffe</span><h2>Long COVID, Post COVID, ME/CFS</h2>
<p><b>Long COVID</b> nennt man Beschwerden, die länger als vier Wochen nach einer COVID-19-Erkrankung bestehen oder neu auftreten. Halten sie länger als zwölf Wochen an, spricht man von <b>Post COVID</b> (Post-COVID-Syndrom).</p>
<p><b>ME/CFS</b> (Myalgische Enzephalomyelitis / Chronisches Fatigue-Syndrom) ist eine eigene Erkrankung, die nach verschiedenen Virusinfektionen auftreten kann, schon lange vor Corona, zum Beispiel nach dem Pfeifferschen Drüsenfieber. Long COVID ist ein Oberbegriff für sehr unterschiedliche Beschwerden, ME/CFS ist die schwerste Verlaufsform davon.</p></div>
<div style="display:flex;align-items:center;justify-content:center">{kreise_svg()}</div>
</div></div></section>

<section class="bg-white" id="zahlen"><div class="wrap narrow"><span class="eyebrow">Zahlen</span><h2>Wie viele Menschen betroffen sind</h2>
<p>Schätzungen gehen für Deutschland Ende 2025 von rund 750.000 Menschen mit Long COVID und rund 650.000 Menschen mit ME/CFS aus. Viele sind nicht mehr arbeitsfähig, manche sind ans Haus oder ans Bett gebunden.</p></div></section>

<section id="beschwerden"><div class="wrap"><span class="eyebrow">Beschwerden</span><h2>Typische Beschwerden</h2>
<div class="grid g2" style="margin-top:16px"><div>{liste([
    "Erschöpfung, die durch Ruhe nicht besser wird", "Verschlechterung nach Anstrengung (Belastungsintoleranz, PEM)",
    f"Konzentrations- und Gedächtnisprobleme, oft „Brain Fog“ genannt ({a('brain-fog-erschoepfung/', 'mehr dazu')})", "Schlaf, der nicht erholt"])}</div>
<div>{liste(["Herzrasen und Schwindel beim Stehen", "Kopf-, Muskel- und Gelenkschmerzen", "Atemnot", "Riech- und Geschmacksstörungen"])}</div></div></div></section>

<section class="bg-white" id="pem"><div class="wrap"><div class="split">
<div><span class="eyebrow">Das wichtigste Merkmal</span><h2>Belastungsintoleranz (PEM) verstehen</h2>
<p>Bei der Belastungsintoleranz, Fachbegriff PEM (post-exertionelle Malaise), verschlechtert sich der Zustand nach Anstrengung deutlich, oft verzögert um 12 bis 48 Stunden, und erholt sich nur langsam. Auslöser kann schon Duschen, ein Telefonat oder ein Einkauf sein.</p>
<p>PEM ist das wichtigste Merkmal von ME/CFS. Wer PEM hat, sollte nicht „gegen die Erschöpfung antrainieren“, weil sich der Zustand dadurch dauerhaft verschlechtern kann.</p></div>
<div class="box"><h3>Erkennen Sie sich wieder?</h3>{liste([
    "Geht es Ihnen am Tag nach einer Anstrengung schlechter als am Tag selbst?",
    "Brauchen Sie nach kleinen Aktivitäten Stunden oder Tage, um sich zu erholen?",
    "Werden Konzentration oder Schmerzen nach geistiger Anstrengung schlimmer?",
    "Hilft Schlaf nicht, um wieder zu Kräften zu kommen?"])}
<p class="small muted" style="margin:0">Diese Fragen ersetzen keine Diagnose. Wenn Sie mehrere mit Ja beantworten, sprechen Sie mit Ihrer Ärztin oder Ihrem Arzt.</p></div>
</div></div></section>

<section id="diagnose"><div class="wrap narrow"><span class="eyebrow">Diagnose</span><h2>Wie die Diagnose gestellt wird</h2>
<p>Es gibt keinen einzelnen Bluttest für Long COVID oder ME/CFS. Die Diagnose stützt sich auf die Vorgeschichte, die typischen Beschwerden, anerkannte Kriterien (zum Beispiel die Kanadischen Konsenskriterien) und den Ausschluss anderer Ursachen wie Schilddrüsenerkrankungen, Blutarmut, Schlafapnoe, Herz- oder Lungenerkrankungen oder Depression. Hilfreich sind ein Stehtest, die Messung der Handkraft und Fragebögen.</p>
<div class="hint"><p>Seien Sie skeptisch bei Angeboten, die einen „Long-COVID-Test“ versprechen.</p></div>
<h3 style="margin-top:28px">Arzttermin vorbereiten</h3>{liste([
    "Beschwerdetagebuch über zwei Wochen: Was haben Sie getan, wie ging es Ihnen am Tag danach?",
    "Liste Ihrer Medikamente und Nahrungsergänzungsmittel", "Vorbefunde und Arztbriefe in einer Mappe",
    "Ihre drei wichtigsten Fragen auf einem Zettel", "Wenn möglich eine Begleitperson, die mitschreibt"])}
<p class="small muted">Pacing- und Beschwerdetagebuch zum Ausdrucken: folgt als PDF.</p></div></section>

<section class="bg-white" id="hilft"><div class="wrap"><span class="eyebrow">Behandlung</span><h2>Was nach den Leitlinien hilft</h2>
<div class="grid g2" style="margin-top:16px">
<div class="card"><h3>Pacing</h3><p>Die eigene Energie einteilen, Pausen machen, bevor die Erschöpfung kommt, ein Aktivitätstagebuch führen. Ziel ist, unter der eigenen Belastungsgrenze zu bleiben.</p></div>
<div class="card"><h3>Einzelne Beschwerden behandeln</h3><p>Zum Beispiel Kreislaufbeschwerden beim Stehen mit ausreichend Flüssigkeit, Salz und Kompressionsstrümpfen, dazu Schlaf und Schmerzen gezielt behandeln.</p></div>
<div class="card"><h3>Entlastung im Alltag</h3><p>Hilfsmittel, Unterstützung durch Angehörige und Pflege, eine schrittweise Rückkehr in den Beruf nur bei stabiler Belastbarkeit.</p></div>
<div class="card"><h3>Was nicht hilft</h3><p>Aktivierungs- und Trainingsprogramme sind bei Belastungsintoleranz nicht geeignet und können den Zustand verschlechtern.</p></div>
</div>
<p class="small muted" style="margin-top:16px">Grundlage: S2k-Leitlinie Long-/Post-COVID (AWMF 020-027, 2026), IQWiG-Bericht zu ME/CFS (2023), Praxisleitfaden der Deutschen Gesellschaft für ME/CFS.</p></div></section>

<section id="forschung"><div class="wrap narrow"><span class="eyebrow">Forschung</span><h2>Was die Forschung untersucht</h2>
<p>Weltweit wird nach Ursachen und Therapien gesucht. Untersucht werden unter anderem fehlgeleitete Abwehrstoffe (Autoantikörper), winzige Gerinnsel im Blut (Microclots), im Körper verbliebene Virusbestandteile sowie Störungen der Durchblutung und des Energiestoffwechsels.</p>
<p>Getestet werden Medikamente und Verfahren wie die Apherese, bei der Blutplasma außerhalb des Körpers gefiltert wird. Bisher ist keine dieser Behandlungen in kontrollierten Studien als wirksam belegt. Zwei Studien mit Scheinbehandlung fanden bei Apherese-Verfahren keinen Vorteil gegenüber der Scheinbehandlung. Neue Studien laufen.</p>
<p>{a('studien/', 'Zur Übersicht der Studien')}</p></div></section>

<section class="bg-white" id="mythen"><div class="wrap"><span class="eyebrow">Mythen und Fakten</span><h2>Was oft gesagt wird und was stimmt</h2>
<div class="grid g3" style="margin-top:16px">
<div class="card"><h3>„Das ist psychisch.“</h3><p>ME/CFS ist eine körperliche Erkrankung. Psychische Belastungen können als Folge auftreten, sind aber nicht die Ursache.</p></div>
<div class="card"><h3>„Bewegung hilft immer.“</h3><p>Bei Belastungsintoleranz kann Training schaden. Entscheidend ist, unter der eigenen Grenze zu bleiben.</p></div>
<div class="card"><h3>„Es gibt einen Bluttest.“</h3><p>Nein. Die Diagnose stellt eine Ärztin oder ein Arzt aus Vorgeschichte, Kriterien und dem Ausschluss anderer Ursachen.</p></div>
</div></div></section>

<section id="rechte"><div class="wrap"><span class="eyebrow">Ihre Rechte</span><h2>Krankschreibung, Reha, Schwerbehinderung, Rente</h2>
<div class="grid g2" style="margin-top:16px"><div>{liste([
    "<b>Krankschreibung:</b> über die Hausarztpraxis, auch längerfristig",
    "<b>Reha:</b> Antrag bei Rentenversicherung oder Krankenkasse; auf eine Klinik achten, die Belastungsintoleranz berücksichtigt",
    "<b>Schwerbehinderung:</b> Antrag auf einen Grad der Behinderung (GdB) beim Versorgungsamt"])}</div>
<div>{liste(["<b>Erwerbsminderungsrente:</b> bei dauerhaft eingeschränkter Arbeitsfähigkeit",
    "<b>Pflegegrad:</b> bei schweren Verläufen über die Pflegekasse",
    "Ein ausführlicher ärztlicher Befundbericht hilft bei allen Anträgen."])}</div></div></div></section>

<section class="bg-white" id="kinder"><div class="wrap"><div class="grid g2">
<div><span class="eyebrow">Kinder und Jugendliche</span><h2>Wenn Kinder betroffen sind</h2>
<p>Auch Kinder und Jugendliche können an Long COVID und ME/CFS erkranken. Wichtig sind ein ärztliches Attest für die Schule, Absprachen zu Pausen, Unterricht von zu Hause und Nachteilsausgleich bei Prüfungen.</p></div>
<div id="arbeit"><span class="eyebrow">Arbeit</span><h2>Arbeit und Wiedereinstieg</h2>
<p>Ein Wiedereinstieg gelingt am besten schrittweise, zum Beispiel über die stufenweise Wiedereingliederung („Hamburger Modell“) und das betriebliche Eingliederungsmanagement. Sprechen Sie früh mit Arbeitgeber und Ärztin über Pausen, Homeoffice und reduzierte Stunden.</p></div>
</div></div></section>

<section id="anlaufstellen"><div class="wrap"><span class="eyebrow">Hilfe finden</span><h2>Anlaufstellen in Baden-Württemberg</h2>
<div class="grid g2" style="margin-top:16px"><div>{liste([
    "Ihre Hausarztpraxis als erste Anlaufstelle", "Post-COVID-Ambulanzen der Universitätskliniken in Baden-Württemberg",
    f"MOVE-ME/CFS Baden-Württemberg ({ext('https://www.move-me-cfs.de/', 'Website')})",
    f"Landeshauptstadt Stuttgart: Informationen zu Long und Post COVID ({ext('https://www.stuttgart.de/post-und-long-covid', 'Website')})"])}</div>
<div>{liste([
    f"Deutsche Gesellschaft für ME/CFS ({ext('https://www.mecfs.de/', 'Website')}), Praxisleitfaden ({ext('https://praxisleitfaden.mecfs.de/', 'Website')})",
    "Fatigatio e.V., Bundesverband ME/CFS", "Long COVID Deutschland (Betroffeneninitiative)"])}</div></div>
<p class="small muted">Alle Links werden vor der Veröffentlichung geprüft.</p></div></section>

<section class="bg-white" id="angehoerige"><div class="wrap narrow"><span class="eyebrow">Angehörige</span><h2>Tipps für Angehörige</h2>{liste([
    "Glauben Sie den Beschwerden, auch wenn man sie nicht sieht.", "Nehmen Sie Wege ab: Termine organisieren, Unterlagen sammeln, zum Arzt begleiten.",
    "Planen Sie Besuche kurz und ruhig.", "Helfen Sie beim Pacing, statt zu mehr Aktivität zu ermutigen.", "Achten Sie auch auf Ihre eigenen Kräfte."])}
<h3 style="margin-top:28px">Bei schwerem ME/CFS im Krankenhaus</h3>
<p>Ein kurzes Merkblatt für Klinik und Notaufnahme (Reize vermeiden, liegen lassen, Absprachen) hilft dem Personal. Merkblatt zum Ausdrucken: folgt.</p></div></section>

<section id="glossar"><div class="wrap narrow"><span class="eyebrow">Glossar</span><h2>Begriffe kurz erklärt</h2>
<dl class="small">
<dt><b>PEM</b></dt><dd>Post-exertionelle Malaise: Verschlechterung nach Anstrengung, oft verzögert.</dd>
<dt><b>Pacing</b></dt><dd>Energie so einteilen, dass man unter der eigenen Belastungsgrenze bleibt.</dd>
<dt><b>POTS</b></dt><dd>Posturales Tachykardiesyndrom: starkes Herzrasen beim Aufstehen und Stehen.</dd>
<dt><b>Brain Fog</b></dt><dd>Gefühl von Nebel im Kopf mit Konzentrations- und Gedächtnisproblemen.</dd>
<dt><b>Bell-Score</b></dt><dd>Skala von 0 bis 100, mit der man die Belastbarkeit im Alltag einschätzt.</dd>
</dl></div></section>
{fh}
<section class="tight"><div class="wrap"><div class="hint"><p><b>Hilfe bei UMI:</b> Wir bieten eine Sprechstunde bei ME/CFS und anhaltender Erschöpfung an, auch per Video.</p>
<div class="btns" style="margin:0">{a('me-cfs-sprechstunde/', 'Zur ME/CFS-Sprechstunde', 'btn ghost small')}{a('long-covid-sprechstunde/', 'Beschwerden nach Infektionen', 'btn ghost small')}</div></div></div></section>
<section class="bg-white" id="quellen"><div class="wrap narrow"><h2>Quellen</h2><ol class="small">
<li>S2k-Leitlinie Long-/Post-COVID, AWMF-Register 020-027 (2026). {ext('https://register.awmf.org/de/leitlinien/detail/020-027', 'Zur Quelle')}</li>
<li>Deutsche Gesellschaft für Pneumologie: Neue S2k-Leitlinie Long-/Post-COVID, 12.11.2026. {ext('https://www.pneumologie.de/aktuelles-service/presse/pressemitteilungen/neue-s2k-leitlinie-long-post-covid-34-empfehlungen-fuer-die-klinische-praxis', 'Zur Quelle')}</li>
<li>IQWiG: ME/CFS – aktueller Kenntnisstand (N21-01), 2023. {ext('https://www.iqwig.de/projekte/n21-01.html', 'Zur Quelle')}</li>
<li>Deutsche Gesellschaft für ME/CFS: Praxisleitfaden. {ext('https://praxisleitfaden.mecfs.de/', 'Zur Quelle')}</li>
<li>Medizinischer Dienst, IGeL-Monitor: Behandlung von Long und Post COVID, keine Hinweise auf Nutzen der Immunapherese. {ext('https://www.medsach.de/berichte-informationen/behandlung-von-long-und-post-covid-keine-hinweise-auf-nutzen-der-immun', 'Zur Quelle')}</li>
<li>Zahlen Betroffene: ME/CFS Research Foundation, Schätzung Ende 2025 (vor Veröffentlichung prüfen).</li>
</ol><p class="small muted">Diese Seite ersetzt keine ärztliche Beratung.</p></div></section>
<script>
(function(){{var b=document.getElementById('vorlesen');if(!b)return;if(!('speechSynthesis' in window)){{b.hidden=true;return;}}
var an=false;b.addEventListener('click',function(){{if(an){{speechSynthesis.cancel();an=false;b.textContent='Seite vorlesen lassen';return;}}
var t=document.querySelector('main')||document.body;var u=new SpeechSynthesisUtterance(t.innerText);u.lang='de-DE';u.rate=0.95;
u.onend=function(){{an=false;b.textContent='Seite vorlesen lassen';}};speechSynthesis.speak(u);an=true;b.textContent='Vorlesen stoppen';}});}})();
</script>""", [fld]


# ------------------------------------------------------------ Aktuelles und Newsletter

MELDUNGEN = [
    ("aktuelles/2026-12-me-cfs-sprechstunde", "Dezember 2026", "Praxis", "Neu: Sprechstunde bei ME/CFS und anhaltender Erschöpfung",
     "Ab Januar bieten wir eine eigene Sprechstunde für Menschen mit ME/CFS und anhaltender Erschöpfung an, auch per Video.",
     f"""<p>Ab Januar 2027 bieten wir eine eigene Sprechstunde für Menschen mit ME/CFS und anhaltender Erschöpfung an. Im Mittelpunkt stehen eine gründliche Abklärung nach anerkannten Kriterien, der Ausschluss anderer Ursachen und ein schriftlicher Befundbericht für Ihre Hausarztpraxis.</p>
<p>Weil Belastung für viele Betroffene ein Problem ist, sind Erstgespräch und Kontrolle auch per Video möglich, und in der Praxis können Sie während der Untersuchung liegen.</p>
<p>{a('me-cfs-sprechstunde/', 'Mehr zur ME/CFS-Sprechstunde')} · {a('wissen/long-covid-me-cfs/', 'Wissensseite Long COVID und ME/CFS')}</p>"""),
    ("aktuelles/2026-12-leitlinie-long-post-covid", "November 2026", "Wissen", "Neue Leitlinie zu Long und Post COVID",
     "Die Leitlinie zu Long und Post COVID wurde überarbeitet und auf die höhere Stufe S2k gehoben. Was das für Betroffene bedeutet.",
     f"""<p>Im November 2026 wurde die deutsche Leitlinie zu Long und Post COVID überarbeitet und auf die Stufe S2k gehoben. Sie enthält 34 Empfehlungen für Diagnostik und Behandlung, geordnet nach Beschwerden wie Erschöpfung, Konzentrationsstörungen und Schlafproblemen.</p>
<p>Für Betroffene heißt das: Die Behandlung richtet sich nach den einzelnen Beschwerden, eine zugelassene ursächliche Therapie gibt es weiterhin nicht.</p>
<p>Quelle: {ext('https://www.pneumologie.de/aktuelles-service/presse/pressemitteilungen/neue-s2k-leitlinie-long-post-covid-34-empfehlungen-fuer-die-klinische-praxis', 'Deutsche Gesellschaft für Pneumologie, 12.11.2026')} · {a('wissen/long-covid-me-cfs/', 'Unsere Wissensseite')}</p>"""),
    ("aktuelles/2027-01-infoabend-inuspherese", "Dezember 2026", "Veranstaltung", "Infoabend am 13. Januar: So funktioniert die INUSpherese®",
     "Kostenloser Infoabend in unserer Praxis: Ablauf, Labordiagnostik und Kosten der Apherese, danach Zeit für Ihre Fragen.",
     f"""<p>Am Mittwoch, 13. Januar 2027, um 17:00 Uhr erklären wir in unserer Praxis in Stuttgart-Vaihingen, wie die INUSpherese® funktioniert, was im Labor gemessen wird und wie eine Behandlung abläuft. Rund 45 Minuten Vortrag, danach 30 Minuten für Ihre Fragen.</p>
<p>Eintritt frei, Anmeldung erbeten unter {tel()} oder per E-Mail.</p>
<p>{a('inuspherese-zentrum-stuttgart/#info-abend', 'Mehr zum Infoabend')}</p>"""),
]


def newsletter_box():
    return """<div class="box" id="newsletter"><h3>Newsletter</h3>
<p>Einmal im Monat: Neues aus der Praxis, Termine und verständlich erklärtes Gesundheitswissen. Kostenlos, jederzeit abbestellbar.</p>
<form onsubmit="return false" style="display:flex;gap:8px;flex-wrap:wrap;margin:12px 0">
<label class="small" for="nl-mail" style="flex-basis:100%">E-Mail-Adresse</label>
<input id="nl-mail" type="email" placeholder="name@beispiel.de" disabled style="flex:1;min-width:200px;padding:10px 12px;border-radius:10px;border:1px solid #cfc6bb">
<button class="btn small" type="submit" disabled>Anmelden</button></form>
<p class="small muted" style="margin:0">Vorschau: Die Anmeldung ist noch nicht aktiv. Sie läuft später mit Bestätigungsmail (Double-Opt-in). Hinweise zum Datenschutz folgen.</p></div>"""


def aktuelles():
    karten = "".join(karte(p + "/", f"{tag} · {datum}", titel, teaser, "Weiterlesen →") for p, datum, tag, titel, teaser, _ in MELDUNGEN)
    return f"""{hero('Praxis · Aktuelles', 'Aktuelles aus der Praxis', 'Neuigkeiten aus der Praxis, Termine und Veranstaltungen sowie Wissenswertes aus der Forschung, verständlich erklärt. Die Meldungen erscheinen auch einmal im Monat in unserem Newsletter.', a('aktuelles/#newsletter', 'Newsletter abonnieren', 'btn ghost'), 'dach')}
{ENTWURF_HINWEIS}
<section class="bg-white"><div class="wrap"><div class="grid g3">{karten}</div></div></section>
<section><div class="wrap narrow">{newsletter_box()}</div></section>
{gutschein_hinweis()}""", []


def meldung_fn(datum, tag, titel, text):
    def f():
        return f"""{hero(f'Aktuelles · {tag}', titel, datum, '', 'dach')}
{ENTWURF_HINWEIS}
<section class="bg-white"><div class="wrap narrow">{text}
<p style="margin-top:28px">{a('aktuelles/', '← Alle Meldungen')}</p></div></section>
<section><div class="wrap narrow">{newsletter_box()}</div></section>""", []
    return f


# ------------------------------------------------------------ Wissen (Übersicht)

def wissen():
    return f"""{hero('Wissen', 'Gesundheitswissen verständlich erklärt', 'Ratgeber zu Themen, nach denen uns Patientinnen und Patienten oft fragen. Sachlich, mit Quellen und ohne Heilversprechen.', a('aktuelles/', 'Aktuelles aus der Praxis', 'btn ghost'), 'dach')}
{ENTWURF_HINWEIS}
<section class="bg-white"><div class="wrap"><span class="eyebrow">Ratgeber</span><h2>Themen</h2><div class="grid g3" style="margin-top:16px">
{karte('wissen/long-covid-me-cfs/', 'Ratgeber', 'Long COVID und ME/CFS', 'Begriffe, Belastungsintoleranz, Leitlinien, Rechte und Anlaufstellen.')}
{karte('umweltmedizin/pfas-im-blut/', 'Ratgeber', 'PFAS im Blut', 'Was PFAS sind, woher sie kommen und wie man die Werte einordnet.')}
{karte('brain-fog-erschoepfung/', 'Ratgeber', 'Brain Fog und Erschöpfung', 'Welche Werte man prüfen kann, wenn der Kopf nicht mehr mitmacht.')}
{karte('apherese-weltweit/', 'Ratgeber', 'Apherese weltweit', 'Verfahren und anerkannte Einsatzgebiete nach internationaler Leitlinie.')}
{karte('studien/', 'Forschung', 'Studien', 'Veröffentlichte Studien, nach Messwerten geordnet.')}
{karte('aktuelles/', 'Praxis', 'Aktuelles', 'Neuigkeiten, Termine und Veranstaltungen.')}
</div></div></section>
<section><div class="wrap narrow">{newsletter_box()}</div></section>""", []


PAGES = [
    Page("me-cfs-sprechstunde", "ME/CFS und Belastungsintoleranz – Sprechstunde in Stuttgart | UMI Medizin",
         "Abklärung bei Verdacht auf ME/CFS und anhaltender Erschöpfung in Stuttgart-Vaihingen. Ausführliches Erstgespräch, auch per Video, Befundbericht für Ihre Hausarztpraxis.",
         mecfs, line="med", nav="med", crumbs=MED + [(None, "ME/CFS-Sprechstunde")]),
    Page("wissen", "Wissen: Ratgeber und Aktuelles · UMI Stuttgart",
         "Gesundheitswissen verständlich erklärt: Ratgeber zu Long COVID und ME/CFS, PFAS, Brain Fog und Apherese, Studien und Aktuelles aus der Praxis.",
         wissen, nav="wis", crumbs=[(None, "Wissen")]),
    Page("wissen/long-covid-me-cfs", "Long COVID, Post COVID und ME/CFS: was man heute weiß | UMI Stuttgart",
         "Was Long COVID, Post COVID und ME/CFS sind, woran man Belastungsintoleranz erkennt, was die Leitlinien empfehlen und wo Betroffene Hilfe finden. Mit Quellen.",
         wissen_lc, line="med", nav="wis", crumbs=WISSEN + [(None, "Long COVID und ME/CFS")]),
    Page("aktuelles", "Aktuelles aus der Praxis · UMI Stuttgart",
         "Neuigkeiten aus der Praxis UMI Stuttgart, Termine, Veranstaltungen und Wissenswertes aus der Forschung. Mit monatlichem Newsletter.",
         aktuelles, nav="wis", crumbs=WISSEN + [(None, "Aktuelles")]),
] + [Page(p, f"{titel} · UMI Stuttgart", teaser, meldung_fn(datum, tag, titel, text), nav="wis",
          crumbs=WISSEN + [("aktuelles/", "Aktuelles"), (None, titel)]) for p, datum, tag, titel, teaser, text in MELDUNGEN]

# Für die Startseite (nur Vorschau): die neuesten drei Meldungen
def startseite_aktuelles():
    karten = "".join(karte(p + "/", f"{tag} · {datum}", titel, teaser, "Weiterlesen →") for p, datum, tag, titel, teaser, _ in MELDUNGEN[:3])
    return f"""<section class="bg-white"><div class="wrap"><span class="eyebrow">Aktuelles</span><h2>Neues aus der Praxis</h2>
<div class="grid g3" style="margin-top:20px">{karten}</div><p style="margin-top:20px">{a('aktuelles/', 'Alle Meldungen')} · {a('aktuelles/#newsletter', 'Newsletter abonnieren')}</p></div></section>"""
