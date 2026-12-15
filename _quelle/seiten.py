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
