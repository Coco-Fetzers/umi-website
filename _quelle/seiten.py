"""Alle Seiten der Website, gesammelt aus den Teilen."""
import seiten_dach

PAGES = list(seiten_dach.PAGES)

try:
    import seiten_medizin
    PAGES += seiten_medizin.PAGES
except ImportError:
    pass
try:
    import seiten_longevity
    PAGES += seiten_longevity.PAGES
except ImportError:
    pass
import seiten_pakete
PAGES += seiten_pakete.PAGES

# Wissensseiten: NUR VORSCHAU, bis CoCo freigibt (Entwurf 15.12.2026). Im Live-Bau nicht erzeugt
# und vorhandene Ordner gelöscht (rahmen.main), damit ein Deploy aus einem anderen Thread sie nicht mitnimmt.
import seiten_wissen
import config as _C
import rahmen as _r
# CoCo 29.12.2026: PFAS im Blut und Brain Fog live (config.WISSEN_LIVE); Apherese weltweit bleibt NUR VORSCHAU
PAGES += [p for p in seiten_wissen.PAGES if p.path in _C.WISSEN_LIVE]
NUR_VORSCHAU = [p.path for p in seiten_wissen.PAGES if p.path not in _C.WISSEN_LIVE]
if not _r.LIVE:
    PAGES += [p for p in seiten_wissen.PAGES if p.path not in _C.WISSEN_LIVE]

# ENTWURF 20.12.2026 (Thread „Long COVID und ME/CFS auf der Website zeigen“): ME/CFS-Sprechstunde, Wissensseite
# Long COVID und ME/CFS, Wissen-Übersicht, Aktuelles. NUR VORSCHAU wie oben, eigene Liste, damit eine spätere
# Freigabe der PFAS-/Brain-Fog-Seiten diese Entwürfe nicht mitnimmt.
import seiten_entwurf_mecfs
# CoCo 29.12.2026: Wissen-Übersicht, Aktuelles und die Meldung zum Infoabend live (config.WISSEN_LIVE), Rest NUR VORSCHAU
PAGES += [p for p in seiten_entwurf_mecfs.PAGES if p.path in _C.WISSEN_LIVE]
NUR_VORSCHAU += [p.path for p in seiten_entwurf_mecfs.PAGES if p.path not in _C.WISSEN_LIVE]
if not _r.LIVE:
    PAGES += [p for p in seiten_entwurf_mecfs.PAGES if p.path not in _C.WISSEN_LIVE]

# ENTWURF 20.12.2026 (Thread „Teamseiten und Wikidata für KI-Suche vorschlagen“): Profilseiten für Ärztin und Team.
# NUR VORSCHAU, eigene Liste. CoCo: darf auch bei anderen Deploys NIE mit live gehen, nur nach ihrer ausdrücklichen Freigabe.
import seiten_entwurf_team
NUR_VORSCHAU += [p.path for p in seiten_entwurf_team.PAGES]
if not _r.LIVE:
    PAGES += seiten_entwurf_team.PAGES
# CoCo 24.12.2026: Profilseite Namrata Kafle freigegeben (nur Deutsch), die anderen bleiben oben in NUR_VORSCHAU.
PAGES += seiten_entwurf_team.LIVE_PAGES

# Newsletter-Seite (CoCo 27.12.2026, Thread „Anmeldeformular für den Infoabend bauen“): nur Deutsch.
# Im Live-Bau erst, wenn config.NEWSLETTER["live"] steht; sonst NUR VORSCHAU wie oben.
import formulare as _f
from rahmen import Page as _Page
_NL = [_Page("newsletter", "Newsletter · UMI Stuttgart",
             "Neues aus der Praxis UMI Stuttgart per E-Mail: Termine, Info-Abende und Gesundheitswissen, höchstens einmal im Monat. Mit Bestätigungsklick, jederzeit abbestellbar.",
             _f.newsletter_seite, crumbs=[(None, "Newsletter")])]
if _f.newsletter_aktiv():
    PAGES += _NL
else:
    NUR_VORSCHAU += [p.path for p in _NL]

# Farbentwurf Tangerine Dream (CoCo 28.12.2026): ganze deutsche Seite unter /entwurf-farbe/, nur Vorschau.
NUR_VORSCHAU += ["entwurf-farbe/", "entwurf-farbe-2/", "entwurf-farbe-3/"]

# Patienten aus dem Ausland (Entwurf 01.01.2027): deutsch und englisch, NUR VORSCHAU bis config.AUSLAND["live"].
import seiten_ausland
if _r.ausland_neu():
    PAGES += seiten_ausland.PAGES
else:
    NUR_VORSCHAU += [p.path for p in seiten_ausland.PAGES]
