"""Kleine Icons und Fotos im Text (Gestaltung nach Erics Redesign, mit unseren Praxisfotos)."""
from rahmen import rel

ICONS = {
    "gespraech": '<path d="M6 8h26v18H18l-7 7v-7H6z"/><path d="M38 18h4v18h-5v6l-6-6H20v-4"/>',
    "diagnostik": '<path d="M17 5h14M20 5v13L9 39a3 3 0 0 0 3 4h24a3 3 0 0 0 3-4L28 18V5"/><path d="M14 31h20"/>',
    "plan": '<path d="M10 5h20l8 8v30H10z"/><path d="M30 5v8h8M17 22h14M17 29h14M17 36h8"/>',
    "begleitung": '<circle cx="17" cy="13" r="6"/><circle cx="34" cy="16" r="5"/><path d="M5 42V33a11 11 0 0 1 24 0v9M33 27a9 9 0 0 1 11 8v7"/>',
}


def icon(name):
    return f'<svg class="icon" viewBox="0 0 48 48" aria-hidden="true" focusable="false">{ICONS[name]}</svg>'


def bild(datei, alt="", cls="slot", lazy=True):
    """Foto aus assets/img/fotos als füllendes Bild (object-fit: cover)."""
    la = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return f'<img class="{cls}" src="{rel("assets/img/fotos/" + datei)}" alt="{alt}" width="1200" height="800"{la}>'


def foto(datei, alt=""):
    """Foto im Text, 4:3."""
    return f'<div class="foto">{bild(datei, alt)}</div>'


# ------------------------------------------------------------ Apherese-Grafiken (Coastal Calm)
INK, SLATE, MIST, MIST_D, EUCA, EUCA_D, FLAX, SHELL = "#3E454D", "#5F6770", "#BCC8CF", "#6F8796", "#A8B5A5", "#6F806E", "#EBE1D3", "#F7F3ED"


def kreislauf(help=False):
    """Kreislauf der Apherese (vereinfacht). help=True: H.E.L.P.-Variante ohne Eluat und Begleitinfusion."""
    def box(x, y, w, h, fill, t, sub="", col=INK):
        s = f'<text x="{x+w/2}" y="{y+h/2+24}" text-anchor="middle" font-size="14" fill="{col}">{sub}</text>' if sub else ""
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}"/>'
                f'<text x="{x+w/2}" y="{y+h/2+(2 if sub else 6)}" text-anchor="middle" font-size="18" font-weight="600" fill="{col}">{t}</text>{s}')

    def nr(x, y, n):
        return f'<text x="{x}" y="{y}" font-size="14" font-weight="600" fill="{MIST_D}">0{n}</text>'
    filt = ("Filter", "H.E.L.P.") if help else ("Filter", "INUSpherese® TKM58")
    name = "H.E.L.P.-Apherese" if help else "INUSpherese®"
    eluat = "" if help else (f'<path d="M570 120 V196" stroke="{SLATE}" stroke-dasharray="4 5" stroke-width="2" fill="none"/>'
                             + box(520, 200, 100, 56, INK, 'Eluat', '', '#fff')
                             + f'<text x="520" y="278" font-size="13" fill="{SLATE}">auf Wunsch</text><text x="520" y="295" font-size="13" fill="{SLATE}">Analyse im Labor</text>')
    begleit = "" if help else f'<text x="122" y="300" font-size="13" fill="{EUCA_D}">mit Begleitinfusion</text>'
    return f"""<svg class="grafik" viewBox="0 0 640 430" role="img" aria-label="Kreislauf der {name}: Blut wird entnommen, Plasma und Blutzellen werden getrennt, das Plasma im Filter gereinigt und zusammen mit den Blutzellen zurückgegeben{'' if help else '. Was im Filter bleibt, kann auf Wunsch als Eluat im Labor untersucht werden'}." style="width:100%;height:auto;font-family:inherit">
<defs><marker id="pf{'h' if help else ''}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9" fill="none" stroke="context-stroke" stroke-width="1.8"/></marker></defs>
<g fill="none" stroke-width="3">
<path d="M110 158 V75 H206" stroke="{SLATE}" marker-end="url(#pf{'h' if help else ''})"/>
<path d="M370 75 H426" stroke="{MIST_D}" marker-end="url(#pf{'h' if help else ''})"/>
<path d="M480 120 V346 H206" stroke="{EUCA_D}" marker-end="url(#pf{'h' if help else ''})"/>
<path d="M290 120 V346" stroke="{SLATE}"/>
<path d="M206 346 H110 V272" stroke="{EUCA_D}" marker-end="url(#pf{'h' if help else ''})"/></g>
<circle cx="290" cy="346" r="6" fill="{EUCA_D}"/>
{box(30, 160, 160, 110, FLAX, 'Sie', 'liegen bequem')}
{box(210, 30, 160, 90, MIST, 'Trennung', 'Plasma und Blutzellen')}
{box(430, 30, 190, 90, EUCA, *filt)}
{eluat}{begleit}
{nr(30, 150, 1)}{nr(210, 20, 2)}{nr(430, 20, 3)}
<g font-size="14" fill="{SLATE}"><text x="122" y="62">Blut</text><text x="375" y="62">Plasma</text>
<text x="300" y="215">Blutzellen</text><text x="330" y="334">gereinigtes Plasma</text><text x="30" y="384">zurück in den Körper</text></g>
<text x="30" y="416" font-size="13" fill="{SLATE}">Vereinfachte Darstellung</text></svg>"""


def filterprinzip():
    gross = [(70, 90), (140, 190), (95, 270), (205, 120), (225, 260), (155, 60)]
    klein = [(60, 150), (120, 130), (180, 225), (110, 220), (235, 190), (200, 60), (250, 80), (60, 230)]
    durch = [(400, 80), (450, 140), (385, 180), (510, 100), (560, 180), (430, 240), (500, 220), (570, 270), (380, 280), (480, 290)]
    b = "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="{SLATE}"/><circle cx="{x+15}" cy="{y-15}" r="6" fill="{EUCA_D}"/>' for x, y in gross)
    k = "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{MIST}" stroke="{MIST_D}"/>' for x, y in klein + durch)
    m = "".join(f'<rect x="308" y="{y}" width="14" height="24" rx="3" fill="{INK}"/>' for y in range(36, 310, 38))
    return f"""<svg class="grafik" viewBox="0 0 640 400" role="img" aria-label="Prinzip des Filters: Kleine Bestandteile wie Wasser, Salze und die meisten Nährstoffe gehen durch den Filter, große Eiweiße und Fette und daran gebundene Stoffe bleiben zurück." style="width:100%;height:auto;font-family:inherit">
<rect x="20" y="30" width="288" height="290" rx="12" fill="{FLAX}"/><rect x="322" y="30" width="298" height="290" rx="12" fill="{SHELL}"/>
{b}{k}{m}
<g fill="none" stroke="{EUCA_D}" stroke-width="2"><path d="M268 174 H358 M350 167 L358 174 L350 181"/></g>
<g font-size="14" fill="{INK}"><text x="20" y="20">Plasma vor dem Filter</text><text x="340" y="20">Gereinigtes Plasma, zurück zu Ihnen</text></g>
<g font-size="13" fill="{SLATE}"><circle cx="30" cy="351" r="9" fill="{SLATE}"/><text x="48" y="356">große Eiweiße und Fette</text>
<circle cx="30" cy="381" r="5" fill="{EUCA_D}"/><text x="48" y="386">daran gebundene Stoffe</text>
<circle cx="336" cy="351" r="5" fill="{MIST}" stroke="{MIST_D}"/><text x="354" y="356">Wasser, Salze, die meisten Nährstoffe</text>
<text x="336" y="386">Vereinfachte Darstellung</text></g></svg>"""
