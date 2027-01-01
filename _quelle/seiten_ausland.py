"""Seite für Patientinnen und Patienten aus dem Ausland (Entwurf 01.01.2027, Thread „Englische Seite für
Auslandspatienten aufbauen“). Deutsch ist nur die Quelle und die Vorschau; übersetzt vorerst nur ins Englische
(/en/international-patients/, sprache_en.TITEL und sprache_basis.PFADE).

NUR VORSCHAU, bis CoCo freigibt: config.AUSLAND["live"]. Solange False, baut der Live-Bau weder die Seite noch die
neuen Texte auf /ihr-besuch/, /kosten/ und im Sprachhinweis (ausland_neu() in rahmen.py).

Grundlage: Entwurf „07 Entwurf Seite International Patients.md“ und die Analyse vom 01.01.2027, angepasst an CoCos
Antworten vom 01.01.2027: keine Videotermine, Rechnungen auf ausdrücklichen Wunsch auch in anderen Sprachen,
„rund 400 INUSpheresen seit 2023“ bestätigt. HWG: keine Krankheiten, keine Wirkversprechen, nur Ablauf, Ort, Kosten.
"""
from rahmen import Page, a, tel, faq, price
from bausteine import hero, liste, schritte
import config as C

PFAD = "internationale-patienten"


def anfahrt_boxen():
    """Anfahrt, gemeinsam für /ihr-besuch/ und diese Seite (recherchiert 01.01.2027, Quellen im Thread)."""
    return f"""<div class="box"><h3>Mit Bus und Bahn</h3><p>Die Bushaltestelle „Schulze-Delitzsch-Straße“ (Linie 80) liegt direkt vor der Tür. Der Bus fährt montags bis freitags ab dem Bahnhof Stuttgart-Vaihingen (S-Bahn S1, S2, S3, Ausgang Ostseite) in wenigen Minuten hierher.</p>
<p>Die Stadtbahn U12 hält an der Haltestelle „Lapp Kabel“, von dort sind es etwa 5 Minuten zu Fuß. Vom Hauptbahnhof fahren Sie mit der U12 etwa 25 Minuten.</p>
<p class="small muted">Aktuelle Verbindungen: <a href="https://www.vvs.de" rel="noopener" target="_blank">Fahrplanauskunft des VVS</a></p></div>
<div class="box"><h3>Mit dem Auto</h3><p>Parkplätze finden Sie direkt vor der Praxis. Von der Autobahn A8, Ausfahrt Stuttgart-Möhringen, sind es nur wenige Minuten.</p></div>
<div class="box"><h3>Vom Flughafen</h3><p>Der Flughafen Stuttgart liegt etwa 8 km entfernt. Mit Taxi oder Auto sind Sie in etwa 15 bis 20 Minuten bei uns. Mit der S-Bahn S2 oder S3 fahren Sie in etwa 15 Minuten bis Stuttgart-Vaihingen und von dort mit dem Bus 80 weiter.</p></div>"""


def seite():
    fh, fld = faq([
        ("Brauche ich eine Überweisung?",
         "Nein. Bringen Sie vorhandene Befunde, Arztbriefe und Laborwerte gern zum Termin mit. Ob und welche Behandlung für Sie in Frage kommt, klärt unsere Ärztin im Aufklärungsgespräch."),
        ("In welcher Sprache findet die Behandlung statt?",
         "Unser Team spricht und schreibt Deutsch und Englisch. Die Gespräche mit unserer Ärztin, auch die Aufklärung, sind auf Deutsch oder Englisch möglich."),
        ("Bekomme ich die Rechnung auch in meiner Sprache?",
         "Wir rechnen nach der GOÄ ab, die Rechnung ist normalerweise auf Deutsch. Auf ausdrücklichen Wunsch stellen wir Rechnungen auch in anderen Sprachen aus, zum Beispiel auf Englisch. Sagen Sie uns das bitte vor der Behandlung."),
        ("Erstattet meine Versicherung im Heimatland die Kosten?",
         "Das entscheidet Ihre Versicherung. Bitte fragen Sie dort vor der Reise nach. Innerhalb der EU kann die Richtlinie über grenzüberschreitende Gesundheitsversorgung eine Erstattung ermöglichen, meist bis zu dem Betrag, den Ihre Kasse im Heimatland zahlen würde. Wir geben Ihnen die nötigen Unterlagen, eine Erstattung können wir aber nicht zusagen."),
        ("Wie viele Behandlungen brauche ich?",
         "Wir beginnen mit einer Behandlung. Ob weitere sinnvoll sind, besprechen wir danach mit Ihnen."),
    ])
    kosten = f"""<div class="table-wrap"><table class="price-table">
<tr><th></th><th>INUSpherese®</th><th>H.E.L.P.-Apherese</th></tr>
<tr><td>Aufklärungsgespräch, einmalig vor der ersten Behandlung</td><td>{price('inus_aufklaerung')}</td><td>{price('help_aufklaerung')}</td></tr>
<tr><td>Behandlung, je</td><td>{price('apherese_sitzung')}</td><td>{price('help_sitzung')}</td></tr>
</table></div>
<p class="small muted" style="margin-top:12px">Voraussichtliche Kosten nach GOÄ, zzgl. Labor je nach Werten. Bei der INUSpherese ist die Begleitinfusion enthalten. Reise und Unterkunft organisieren und zahlen Sie selbst.</p>"""
    body = f"""{hero('Patienten aus dem Ausland', 'Aus dem Ausland zur Apherese nach Stuttgart',
    'INUSpherese® und H.E.L.P.-Apherese an einem Ort, ambulant und mit Preisen vorab. Hier lesen Sie, wie Sie zu einem Termin kommen, was er kostet und wie Sie anreisen.',
    f'<a class="btn" href="mailto:{C.MAIL}">E-Mail schreiben</a>' + tel('btn ghost', 'Anrufen'))}
<section class="bg-white"><div class="wrap"><div class="grid g3">
<div class="box"><h3>Erfahrung</h3><p>Rund 400 INUSpheresen seit 2023, betreut von unserer Ärztin und examinierten Krankenschwestern mit langjähriger Erfahrung in Dialyse und Apherese.</p></div>
<div class="box"><h3>Kosten vorab</h3><p>Alle Preise nach GOÄ stehen auf unserer Website. Auf Wunsch erhalten Sie vor der Reise einen schriftlichen Kostenvoranschlag.</p></div>
<div class="box"><h3>Deutsch und Englisch</h3><p>Unser Team spricht und schreibt Deutsch und Englisch. Rechnungen stellen wir auf ausdrücklichen Wunsch auch in anderen Sprachen aus.</p></div>
</div></div></section>
<section><div class="wrap"><div class="split">
<div><h2>So kommen Sie zu Ihrem Termin</h2>{schritte([
    ('Anfrage', ' per E-Mail oder Telefon. Sagen Sie uns, für welches Verfahren Sie sich interessieren und wann Sie nach Stuttgart kommen möchten. Bitte schicken Sie uns keine Befunde unverschlüsselt per E-Mail. Bringen Sie sie gern zum Termin mit.'),
    ('Kosten und Termine', ' Wir nennen Ihnen die voraussichtlichen Kosten, auf Wunsch schriftlich als Kostenvoranschlag, und schlagen Ihnen Termine vor.'),
    ('Aufklärungsgespräch', ' Vorgeschichte, Beschwerden, Ziele und mögliche Gegenanzeigen. Die ärztliche Aufklärung findet mindestens 24 Stunden vor der ersten Behandlung statt, bei weiter Anreise auch telefonisch.'),
    ('Behandlung', ' Sie liegen bequem, über beide Armbeugen wird je ein Zugang gelegt. Etwa 2 bis 3 Stunden, unser Team ist die ganze Zeit bei Ihnen. Wir beginnen mit einer Behandlung, ob weitere sinnvoll sind, besprechen wir danach.'),
    ('Rechnung', ' nach GOÄ mit allen Einzelleistungen. Auf ausdrücklichen Wunsch auch in anderen Sprachen, zum Beispiel auf Englisch.'),
])}</div>
<div class="box" style="align-self:start"><h3>Wie lange Sie bleiben</h3>{liste([
    'Aufklärung vor Ort und eine Behandlung: mindestens zwei Tage',
    'Aufklärung vorher am Telefon: eine Behandlung an einem Tag',
    'Weitere Behandlungen folgen im Abstand von zwei bis drei Tagen',
    'Nach der Apherese bitte nicht selbst Auto fahren, eine Begleitung ist willkommen',
])}<p style="margin:12px 0 0">Wer von weiter her anreist, bekommt von uns gern Hinweise zur Übernachtung in der Nähe.</p></div>
</div></div></section>
<section class="bg-white"><div class="wrap"><h2>Kosten</h2>{kosten}
<div class="btns" style="margin-top:16px">{a('kosten/', 'Mehr zu Kosten und Erstattung', 'btn ghost small')}{a('inuspherese-zentrum-stuttgart/', 'Zur INUSpherese®', 'btn ghost small')}{a('medizin/help-apherese/', 'Zur H.E.L.P.-Apherese', 'btn ghost small')}</div></div></section>
<section><div class="wrap"><h2>Anreise</h2><p class="lead" style="max-width:760px">Sie finden uns in Stuttgart-Vaihingen, {C.STRASSE}, {C.PLZ} Stuttgart. Der Flughafen Stuttgart ist etwa 15 bis 20 Minuten entfernt, der Hauptbahnhof mit ICE- und TGV-Verbindungen etwa 25 Minuten.</p>
<div class="grid g3" style="margin-top:24px">{anfahrt_boxen()}</div>
<p style="margin-top:16px"><a href="{C.GOOGLE_PROFIL.replace('&', '&amp;')}" rel="noopener" target="_blank">In Google Maps öffnen</a></p></div></section>
{fh}"""
    return body, [fld]


PAGES = [
    Page(PFAD, "Patienten aus dem Ausland: Apherese in Stuttgart · UMI Stuttgart",
         "INUSpherese® und H.E.L.P.-Apherese in Stuttgart für Patientinnen und Patienten aus dem Ausland: Ablauf, Kosten nach GOÄ, Anreise vom Flughafen, Rechnung auf Wunsch in anderen Sprachen.",
         seite, crumbs=[(None, "Patienten aus dem Ausland")]),
]
