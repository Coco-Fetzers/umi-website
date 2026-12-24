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
NUR_VORSCHAU = [p.path for p in seiten_wissen.PAGES]
import rahmen as _r
if not _r.LIVE:
    PAGES += seiten_wissen.PAGES

# ENTWURF 20.12.2026 (Thread „Long COVID und ME/CFS auf der Website zeigen“): ME/CFS-Sprechstunde, Wissensseite
# Long COVID und ME/CFS, Wissen-Übersicht, Aktuelles. NUR VORSCHAU wie oben, eigene Liste, damit eine spätere
# Freigabe der PFAS-/Brain-Fog-Seiten diese Entwürfe nicht mitnimmt.
import seiten_entwurf_mecfs
NUR_VORSCHAU += [p.path for p in seiten_entwurf_mecfs.PAGES]
if not _r.LIVE:
    PAGES += seiten_entwurf_mecfs.PAGES

# ENTWURF 20.12.2026 (Thread „Teamseiten und Wikidata für KI-Suche vorschlagen“): Profilseiten für Ärztin und Team.
# NUR VORSCHAU, eigene Liste. CoCo: darf auch bei anderen Deploys NIE mit live gehen, nur nach ihrer ausdrücklichen Freigabe.
import seiten_entwurf_team
NUR_VORSCHAU += [p.path for p in seiten_entwurf_team.PAGES]
if not _r.LIVE:
    PAGES += seiten_entwurf_team.PAGES
# CoCo 24.12.2026: Profilseite Namrata Kafle freigegeben (nur Deutsch), die anderen bleiben oben in NUR_VORSCHAU.
PAGES += seiten_entwurf_team.LIVE_PAGES
