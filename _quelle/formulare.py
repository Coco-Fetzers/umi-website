"""Formulare mit PHP auf dem Host-Europe-Server (CoCo 27.12.2026): Info-Abend-Anmeldung und Newsletter (Double-Opt-in).
Die PHP-Skripte liegen im Ordner /formular/ (im Repo, nicht in _quelle). Auf der GitHub-Vorschau läuft kein PHP:
dort zeigen die Formulare beim Absenden nur einen Vorschau-Hinweis.
Freischalten im Live-Bau: config.INFOABEND["formular_live"], config.INFOABEND["popup"]["live"], config.NEWSLETTER["live"]."""
import config as C
import rahmen
from rahmen import a, rel, nur_de


def _ia():
    return getattr(C, "INFOABEND", None) or {}


def infoabend_formular_aktiv():
    ia = _ia()
    return bool(ia) and (rahmen.PREVIEW or ia.get("formular_live"))


def newsletter_aktiv():
    nl = getattr(C, "NEWSLETTER", None) or {}
    return rahmen.PREVIEW or bool(nl.get("live"))


def _form_attr(endpoint):
    vorschau = ' data-vorschau="1"' if rahmen.PREVIEW else ""
    return f'action="{rel(endpoint)}" method="post" class="umi-form" novalidate{vorschau}'


_FALLE = ('<div class="uf-falle" aria-hidden="true"><label>Website <input name="website" tabindex="-1" autocomplete="off"></label></div>'
          '<input type="hidden" name="t" value="">')


def newsletter_einwilligung(name="newsletter", pflicht=False):
    req = " required" if pflicht else ""
    return (f'<label class="uf-check"><input type="checkbox" name="{name}" value="ja"{req}> '
            f'<span>{C.NEWSLETTER_EINWILLIGUNG} Sie erhalten dazu eine E-Mail mit Bestätigungslink. '
            f'Mehr in der {a("datenschutzerklaerung-umi-stuttgart-gmbh/#newsletter", "Datenschutzerklärung")}.</span></label>')


def infoabend_formular():
    ia = _ia()
    anz = "".join(f'<option value="{i}">{i} {"Person" if i == 1 else "Personen"}</option>' for i in range(1, ia.get("max_personen", 6) + 1))
    nl = newsletter_einwilligung() if newsletter_aktiv() else ""
    return f"""<div class="uf-karte" id="anmeldung"><h3>Zum Info-Abend anmelden</h3>
<p class="small muted">Alle Felder sind Pflichtfelder. Die Teilnahme ist kostenlos und nur mit Anmeldung möglich, die Plätze sind begrenzt.</p>
<form {_form_attr(ia["endpoint"])} data-ziel="ia" data-bis="{ia["schluss"]}">
<div class="uf-grid">
<div><label for="ia-vorname">Vorname</label><input id="ia-vorname" name="vorname" required autocomplete="given-name" maxlength="80"></div>
<div><label for="ia-nachname">Nachname</label><input id="ia-nachname" name="nachname" required autocomplete="family-name" maxlength="80"></div>
<div><label for="ia-telefon">Telefonnummer</label><input id="ia-telefon" name="telefon" type="tel" required autocomplete="tel" maxlength="40" pattern="[0-9+()/.\\- ]{{6,40}}"></div>
<div><label for="ia-email">E-Mail-Adresse</label><input id="ia-email" name="email" type="email" required autocomplete="email" maxlength="200"></div>
<div><label for="ia-anzahl">Anzahl Teilnehmer</label><select id="ia-anzahl" name="anzahl" required><option value="" selected disabled>Bitte wählen</option>{anz}</select></div>
</div>
{nl}
{_FALLE}
<p class="small muted uf-ds">Wir nutzen Ihre Angaben nur, um Ihre Anmeldung zu bearbeiten und Sie bei Änderungen zu erreichen. Mehr in der {a("datenschutzerklaerung-umi-stuttgart-gmbh/#formulare", "Datenschutzerklärung")}.</p>
<button class="btn" type="submit">Verbindlich anmelden</button>
<p class="small muted">Mehr als {ia.get("max_personen", 6)} Personen? Rufen Sie uns gern an: {rahmen.tel()}.</p>
</form><div class="uf-antwort" hidden role="status" aria-live="polite"></div></div>"""


def infoabend_hinweis(page, lang):
    """Kleines Popup auf der deutschen Startseite: ab "ab", endet zum Beginn des Info-Abends (umi.js prüft beides im Browser)."""
    ia = _ia()
    p = ia.get("popup") or {}
    if not p or lang != "de" or page.path != "" or (rahmen.LIVE and not p.get("live")):
        return ""
    import datetime
    if datetime.datetime.now().strftime("%Y-%m-%dT%H:%M") >= ia["schluss"]:
        return ""
    ab = "" if rahmen.PREVIEW else f' data-ab="{p["ab"]}"'   # Vorschau: sofort sichtbar, damit CoCo es sehen kann
    return (f'<aside class="gs-hinweis ia-hinweis" id="ia-hinweis"{ab} data-bis="{ia["schluss"]}" aria-label="{p["titel"]}" hidden>'
            f'<button type="button" class="gs-zu" aria-label="Hinweis schließen">&times;</button>'
            f'<p class="gs-titel">{p["titel"]}</p><p class="gs-text">{p["text"]}</p>'
            f'<a class="btn small" href="{rel("inuspherese-zentrum-stuttgart/")}#anmeldung">{p["knopf"]}</a></aside>\n')


def newsletter_formular(quelle="Website", kompakt=False):
    nl = C.NEWSLETTER
    namen = "" if kompakt else """<div><label for="nl-vorname">Vorname <small>(freiwillig)</small></label><input id="nl-vorname" name="vorname" autocomplete="given-name" maxlength="80"></div>
<div><label for="nl-nachname">Nachname <small>(freiwillig)</small></label><input id="nl-nachname" name="nachname" autocomplete="family-name" maxlength="80"></div>"""
    return f"""<form {_form_attr(nl["endpoint"])} data-ziel="nl">
<div class="uf-grid">
<div class="uf-breit"><label for="nl-email">E-Mail-Adresse</label><input id="nl-email" name="email" type="email" required autocomplete="email" maxlength="200" placeholder="name@beispiel.de"></div>
{namen}
</div>
{newsletter_einwilligung("einwilligung", pflicht=True)}
<input type="hidden" name="quelle" value="{quelle}">{_FALLE}
<button class="btn" type="submit">Newsletter bestellen</button>
</form><div class="uf-antwort" hidden role="status" aria-live="polite"></div>"""


def newsletter_hinweis(du=False, quelle="Website"):
    """Kasten unter Wissens- und Longevity-Seiten und auf der Danke-Seite: Link zur Newsletter-Seite. Nur deutsche Seiten."""
    if not newsletter_aktiv():
        return ""
    t = ("Neues aus der Praxis, Termine und Gesundheitswissen, höchstens einmal im Monat per E-Mail. Kostenlos und jederzeit abbestellbar."
         if not du else
         "Neues aus der Praxis, Termine und Longevity-Wissen, höchstens einmal im Monat per E-Mail. Kostenlos und jederzeit abbestellbar.")
    titel = "Unser Newsletter"
    return nur_de(f"""<section class="tight"><div class="wrap"><div class="hint nl-hinweis"><p><b>{titel}:</b> {t}</p>{a('newsletter/', 'Zum Newsletter', 'btn ghost small')}</div></div></section>""")


def fuss_newsletter():
    """Zeile im Fußbereich jeder deutschen Seite."""
    if not newsletter_aktiv():
        return ""
    return nur_de(f"""<div class="fuss-nl"><p><b>Newsletter:</b> Neues aus der Praxis und Gesundheitswissen, höchstens einmal im Monat.</p>{a('newsletter/', 'Newsletter bestellen', 'btn ghost small')}</div>""")


def newsletter_seite():
    nl = C.NEWSLETTER
    return f"""<section><div class="wrap narrow">{{{{CRUMBS}}}}
<span class="eyebrow">Newsletter</span>
<h1>Neues von UMI Stuttgart per E-Mail</h1>
<p class="lead">Höchstens einmal im Monat: Neuigkeiten aus unserer Praxis, Termine wie unsere Info-Abende und verständlich erklärtes Wissen rund um Umweltmedizin, Apherese und Longevity. Kostenlos und jederzeit abbestellbar.</p>
<div class="uf-karte">{newsletter_formular()}</div>
<h2>So läuft die Anmeldung</h2>
{_liste(["Sie tragen Ihre E-Mail-Adresse ein und setzen das Häkchen.", "Wir schicken Ihnen eine E-Mail mit einem Bestätigungslink.", "Erst mit dem Klick auf diesen Link sind Sie angemeldet. Ohne Klick speichern wir nichts."])}
<p>Wir verschicken den Newsletter selbst, ohne externen Versanddienst. Ihre Adresse geben wir nicht weiter. Jede Ausgabe enthält einen Link zum Abmelden. Mehr in der {a('datenschutzerklaerung-umi-stuttgart-gmbh/#newsletter', 'Datenschutzerklärung')}.</p>
<h2 id="abmelden">Newsletter abbestellen</h2>
<p>Tragen Sie Ihre E-Mail-Adresse ein, wir nehmen Sie aus dem Verteiler. Oder antworten Sie einfach auf einen Newsletter mit „Abmelden“.</p>
<form {_form_attr(nl["abmelden"])} data-ziel="nl-ab"><div class="uf-grid"><div class="uf-breit"><label for="nl-ab-email">E-Mail-Adresse</label><input id="nl-ab-email" name="email" type="email" required autocomplete="email" maxlength="200"></div></div>{_FALLE}
<button class="btn ghost" type="submit">Abbestellen</button></form><div class="uf-antwort" hidden role="status" aria-live="polite"></div>
</div></section>"""


def _liste(items):
    from bausteine import liste
    return liste(items)
