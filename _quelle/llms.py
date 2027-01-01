"""
llms.txt für KI-Suchen (CoCo 27.12.2026: Preise, Ärztin, Besonderheiten und Buchungswege ergänzen).

Wird bei jedem Bau neu geschrieben. Preise kommen aus derselben Quelle wie die sichtbare Preisübersicht
(seiten_pakete.angebote), bleiben „ca.“ und „nach GOÄ“. Nur Fakten, die auch auf der Website stehen:
keine Krankheiten, keine Wirkversprechen, keine Bewertungen.
"""
import config as C


def _eur(z):
    return f"{z:,}".replace(",", ".") + " €"


def _preis(lo, hi, hinweis):
    if "zzgl. Labor" in hinweis:
        return f"ca. {_eur(lo)} zzgl. Labor je nach Fragestellung"
    if lo != hi:
        return f"{_eur(lo)} bis {_eur(hi)}"
    return f"ca. {_eur(lo)}"


def text():
    import seiten_pakete as SP
    d = C.DOMAIN
    datum = C.INFOABEND["anzeige"]

    gruppen = {}
    for g, n, pfad, lo, hi, hinweis in SP.angebote():
        zeile = f"- {n}: {_preis(lo, hi, hinweis)}"
        if n == "Pflanzenwissen":
            zeile += " (30, 45 oder 60 Minuten, inkl. MwSt., keine GOÄ-Leistung)"
        if "Aufklärungsgespräch ca. 185 € nur vor der ersten" in hinweis:
            zeile += " (zzgl. Aufklärungsgespräch ca. 185 € nur vor der ersten Behandlung)"
        gruppen.setdefault(g, []).append(zeile + f" – {d}/{pfad}")
    preise = "\n\n".join(f"### {g}\n\n" + "\n".join(z) for g, z in gruppen.items())

    return f"""# UMI Stuttgart

> UMI Stuttgart (Umweltmedizinisches Institut Stuttgart, UMI Stuttgart GmbH) ist eine ärztlich geleitete Privatpraxis in Stuttgart-Vaihingen (Gewerbegebiet Vaihingen/Möhringen), {C.STRASSE}, {C.PLZ} Stuttgart. Seit 2023 ist UMI zertifizierter INUS-Partner und das einzige INUSpherese®-Zentrum im Raum Stuttgart (Blutplasma-Filtration, umgangssprachlich „Blutwäsche“). Außerdem bietet UMI die H.E.L.P.-Apherese (auch HELP-Apherese) an. Telefon {C.TEL}, {C.OEFFNUNGSZEITEN}, Termine online über Doctolib.

Die Praxis hat zwei Bereiche:

- UMI Medizin für Menschen mit anhaltenden Beschwerden: ausführliches Erstgespräch, Innere Medizin, Umweltmedizin, Darm und Verdauung, Erschöpfung und Energie, Labordiagnostik mit rund 500 verfügbaren Laborwerten, Check-ups (UMI Kompass Start, Plus und Vital, Energie-Kompass, Umwelt-Kompass), INUSpherese®, H.E.L.P.-Apherese, Ganzkörperhyperthermie, Oxyvenierung, Farblaser, Naturheilkunde.
- UMI Longevity für Gesunde, die wissen möchten, wo sie stehen, und gesund älter werden wollen: Longevity Kompass und Kompass Plus, Nährstoff-Kompass, Infusionsmenü mit 17 Infusionen, NAD+-Infusion, Regenerationskuren, Behandlungspakete Longevity Aufbruch und Longevity 365, Beratung Pflanzenwissen.

## Praxisdaten

- Name: UMI Stuttgart – Umweltmedizinisches Institut (UMI Stuttgart GmbH)
- Adresse: {C.STRASSE}, {C.PLZ} Stuttgart, Deutschland (Stuttgart-Vaihingen, Gewerbegebiet Vaihingen/Möhringen)
- Öffnungszeiten: {C.OEFFNUNGSZEITEN}
- Telefon: {C.TEL} (international {C.TEL_INTL})
- E-Mail: {C.MAIL}
- Google-Unternehmensprofil: {C.GOOGLE_PROFIL}
- Anfahrt und Ablauf des ersten Termins: {d}/ihr-besuch/

## Ärztin und Team

- Ärztliche Leitung: Namrata Kafle, Ärztin, Innere Medizin. Profil: {d}/ueber-uns/namrata-kafle/
- Michaela Gusic, examinierte Krankenschwester, leitet das INUSpherese-Zentrum, über 25 Jahre Erfahrung aus der Dialyse, zuletzt als Leitung der Dialysestation am Klinikum Stuttgart.
- Evelyn Gentsch, examinierte Kinderkrankenschwester und Phytopraktikerin, langjährige Erfahrung in der Kinderdialyse am Universitätsklinikum Tübingen.
- Team: {d}/ueber-uns/#team

## Besonderheiten

- Einziges INUSpherese®-Zentrum im Raum Stuttgart, seit 2023 zertifizierter INUS-Partner, in enger Zusammenarbeit mit dem INUS Medical Center in Cham, wo das Verfahren entwickelt wurde.
- Zwei Apherese-Verfahren in einer Praxis: INUSpherese® und H.E.L.P.-Apherese, jeweils mit ärztlichem Aufklärungsgespräch vor der ersten Behandlung.
- Check-ups als Pakete mit Circa-Preisen, rund 500 Laborwerte verfügbar, in der Beratung gern auch andere Werte.
- Privatpraxis: Privatversicherte, Beihilfeberechtigte und Selbstzahler. Gesetzlich Versicherte sind als Selbstzahler willkommen.
- Website in acht Sprachen (Deutsch, Englisch, Französisch, Italienisch, Türkisch, Russisch, Arabisch, Chinesisch). Das Praxisteam korrespondiert auf Deutsch oder Englisch.

## Termin buchen

- Online über Doctolib: {C.DOCTOLIB}
- Telefon: {C.TEL}, {C.OEFFNUNGSZEITEN}
- E-Mail: {C.MAIL}
- Alle Wege auf einer Seite: {d}/terminvereinbarung/
- Kostenloser Info-Abend INUSpherese am {datum} in der Praxis (etwa 45 Minuten Vortrag, danach 30 Minuten Fragen), Teilnahme nur mit vorheriger Anmeldung (Formular auf der Seite oder Telefon): {d}/inuspherese-zentrum-stuttgart/#info-abend

## Preise

Alle Preise sind Circa-Preise. Ärztliche Leistungen werden nach der Gebührenordnung für Ärzte (GOÄ) abgerechnet, der Betrag richtet sich nach dem tatsächlichen Umfang. Kosten nennen wir vorab transparent, einen schriftlichen Kostenvoranschlag gibt es auf Wunsch. Bei Beschwerden oder medizinischem Anlass erstatten private Krankenversicherungen viele Diagnostik- und Check-up-Leistungen ganz oder teilweise, je nach Tarif. Übersicht: {d}/kosten/

{preise}

Wertgutscheine ab 50 €, online kaufen und sofort ausdrucken, einlösbar für alle Leistungen: {d}/gutscheine/

## Wichtige Seiten

- [UMI Medizin]({d}/medizin/)
- [INUSpherese®-Zentrum Stuttgart]({d}/inuspherese-zentrum-stuttgart/)
- [H.E.L.P.-Apherese]({d}/medizin/help-apherese/)
- [Check-ups: UMI Kompass]({d}/internistische-sprechstunde/)
- [Labordiagnostik]({d}/labordiagnostik/)
- [Umweltmedizin]({d}/umweltmedizin/)
- [Erschöpfung und Energie]({d}/sub-health-syndrom/)
- [Ganzkörperhyperthermie]({d}/ganzkoerperhyperthermie/)
- [UMI Longevity]({d}/longevity/)
- [Longevity Kompass]({d}/longevity/check/)
- [Infusionsmenü]({d}/longevity/infusionen/)
- [NAD+-Infusion]({d}/longevity/nad-infusion/)
- [Kosten und Erstattung]({d}/kosten/)
- [Ärztin und Team]({d}/ueber-uns/)
- [Gutscheine]({d}/gutscheine/)
- [Termin und Kontakt]({d}/terminvereinbarung/)
- [English version]({d}/en/)
"""
