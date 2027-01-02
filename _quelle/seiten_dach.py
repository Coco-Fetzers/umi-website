"""Seiten unter dem Dach UMI Stuttgart (Ansprache: Sie)."""
from rahmen import Page, a, book, shop, shop_aktiv, tel, faq, mark, price, price_labor, LIVE, doctolib_termin as dtermin, rel, nur_de, nur_fremd, ausland_neu, mit_seite, einfach
from grafiken import icon, bild, foto, kreislauf
from bausteine import hero, liste, schritte, a_img
import config as C

GUTSCHEINE_G = [
    ("150 €", "Kleine Gesundheitspause", "Eine Pause nur für Sie und Ihre Gesundheit."),
    ("300 €", "Zeit für deine Gesundheit", "Zeit, in Ruhe auf Ihre Gesundheit zu schauen."),
    ("450 €", "Gesundheit im Blick", "Wissen, wo Sie stehen, und was Sie selbst tun können."),
    ("Wunschbetrag", "Gesundheit nach Wunsch", "Ein Wert ganz nach Ihrem Wunsch."),
]
# Konkretes Beispiel je Wert direkt an der Karte (Vorschlag 20.12.2026, Analyse „Warum keine Käufe“).
# Orientierung, kein Anspruch auf eine bestimmte Leistung (steht im Text darunter).
GUTSCHEIN_BEISPIEL = {
    "150": "z. B. eine Infusion oder ein ärztliches Vorgespräch",
    "300": "z. B. mehrere Infusionen oder ein kleiner Gesundheitscheck",
    "450": "z. B. ein Gesundheitscheck oder eine NAD+-Infusion",
    "500": "jeder Betrag ab 50 €, z. B. für eine Infusion",
}
GUTSCHEINE_L = [
    ("150 €", "Insight"), ("300 €", "Atempause"), ("450 €", "Fokus"), ("Wunschbetrag", "Aufbruch"),
]


def voucher_cards(series="g"):
    out = []
    liste = list(enumerate(GUTSCHEINE_G if series == "g" else GUTSCHEINE_L, start=1))
    liste = liste[-1:] + liste[:-1]  # Wunschbetrag ganz links (CoCo 19.12.2026), Farben bleiben je Wert
    for i, item in liste:
        amount, name = item[0], item[1]
        line = item[2] if series == "g" else "Ein Geschenk an Ihr zukünftiges Ich."
        ring = mark("light" if i == 4 else "dach")
        wunsch = amount == "Wunschbetrag"
        wert = "500" if wunsch else amount.replace(" €", "")
        motiv = "gesundheit" if series == "g" else "longevity"
        k = f"{series}-{wert}"
        out.append(f"""<div class="voucher-item"><div class="voucher v{i} zoombar" role="button" tabindex="0" data-gk="{k}" data-titel="{name}{' (Beispiel 200 €)' if wunsch else ''}" aria-label="Gutschein {name} {'Wunschbetrag ab 50 €' if wunsch else amount} groß ansehen"><span class="vzoom"><span class="t">Ansehen </span>⤢</span>
<div><div class="vname">{name}</div><div class="vline">{line}</div></div>
<div class="amount{' wunsch' if wunsch else ''}">{amount}{'<span class="ab">ab 50 €</span>' if wunsch else ''}</div>{ring}</div>
<p class="vbsp">{GUTSCHEIN_BEISPIEL[wert]}</p>
{shop("Betrag wählen" if wunsch else f"{amount} kaufen", "btn small", wert, motiv)}</div>""")
    return '<div class="vouchers">' + "".join(out) + "</div>"


def gk_lightbox():
    """Grosse Ansicht der echten Gutscheinkarte (Vorder- und Rueckseite), CoCo 09.12.2026."""
    return f"""<dialog class="gk-lightbox" id="gk-lightbox" aria-label="Gutschein ansehen">
<div class="gkl-kopf"><h2 id="gkl-titel">Gutschein</h2><button type="button" class="gk-zu" aria-label="Schließen" onclick="this.closest('dialog').close()">×</button></div>
<p class="small muted" style="margin:0 0 8px">Vorderseite</p><img id="gkl-vorne" alt="Vorderseite des Gutscheins" width="1191" height="561">
<p class="small muted" style="margin:16px 0 8px">Rückseite, Name, Gruß und Gutscheinnummer tragen wir für Sie ein</p><img id="gkl-hinten" alt="Rückseite des Gutscheins" width="1191" height="561">
</dialog>
<script>(function(){{var d=document.getElementById('gk-lightbox');var base="{a_img('gutschein-vorschau/')}";
function zeig(v){{document.getElementById('gkl-titel').textContent=v.dataset.titel;document.getElementById('gkl-vorne').src=base+v.dataset.gk+'-vorne.jpg';document.getElementById('gkl-hinten').src=base+v.dataset.gk+'-hinten.jpg';d.showModal();}}
document.querySelectorAll('.voucher.zoombar').forEach(function(v){{v.addEventListener('click',function(){{zeig(v)}});v.addEventListener('keydown',function(e){{if(e.key==='Enter'||e.key===' '){{e.preventDefault();zeig(v)}}}});}});
d.addEventListener('click',function(e){{if(e.target===d)d.close();}});}})();</script>"""


# ------------------------------------------------------------ Gutscheine

def _nl_danke():
    import formulare  # Newsletter-Hinweis nach dem Gutscheinkauf (CoCo 27.12.2026)
    return formulare.newsletter_hinweis(quelle="Gutscheinkauf")


def gutschein_danke():
    """Danke-Seite nach dem Stripe-Kauf (CoCo, 04.12.2026):
    1) 4 Sekunden Zahlungsbestätigung im Stil einer Checkout-Bestätigung (UMI-Name, kein Stripe-Branding),
    2) Danke-Seite, 3) Gutschein im Popup zum Drucken/als PDF, mit freiem Feld für die Gutscheinnummer (kommt per E-Mail)."""
    import gutschein_karte as GK
    css = "<style>\n" + GK.CSS + """
.gkv h3{font-family:inherit;line-height:normal}
/* Website-Stile (.card, .hint, .claim) für den Gutschein neutralisieren */
.gkv .card{border:0;border-radius:0;padding:0;gap:0}
.gkv .card.front{display:block}
.gkv .hint{display:block;background:none;border:0;border-radius:0;padding:0}
.gkv .front .claim{font-family:'Hanken Grotesk',sans-serif;line-height:normal;max-width:none;margin-bottom:0}
.gkv .greet,.gkv .name{font-family:'Cormorant Garamond',serif}
.gkv #o-nr:empty::before{content:"folgt per E-Mail";color:#5F6770;font-weight:400;font-style:italic}
/* Popup mit Eingabe links und Gutschein (A4-Blatt, verkleinert) rechts */
.gk-dialog{border:0;border-radius:20px;padding:22px 24px;max-width:1180px;width:calc(100% - 24px);max-height:calc(100% - 24px);background:var(--shell);box-shadow:0 20px 60px rgba(0,0,0,.25)}
.gk-dialog::backdrop{background:rgba(62,69,77,.55)}
.gk-dialog-kopf{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}
.gk-dialog-kopf h2{margin:0;font-size:22px}
.gk-zu{background:none;border:0;font-size:28px;line-height:1;cursor:pointer;color:var(--slate);padding:4px 8px}
.gk-grid{display:grid;grid-template-columns:320px 1fr;gap:24px;align-items:start}
.gk-form{font-size:15px}
.gk-form label.t{display:block;font-weight:600;font-size:13px;margin:12px 0 4px}
.gk-form label.t small{font-weight:400;color:var(--muted)}
.gk-form input:not([type=radio]),.gk-form textarea{width:100%;font:inherit;font-size:15px;padding:8px 10px;border:1px solid #cfc6ba;border-radius:8px;background:#fff;color:var(--slate-deep);box-sizing:border-box}
.gk-form textarea{height:84px;resize:vertical}
.gk-form input[readonly]{background:#f1ede6;color:var(--slate-deep);cursor:not-allowed}
.gk-seg{display:flex;gap:6px}
.gk-seg label{flex:1;font-size:14px;border:1px solid #cfc6ba;border-radius:8px;padding:7px 8px;text-align:center;cursor:pointer;background:#fff}
.gk-seg input{position:absolute;opacity:0;pointer-events:none}
.gk-seg label:has(input:checked){background:var(--slate-deep);color:var(--shell);border-color:var(--slate-deep)}
.gk-form input.fehlt{background:#fff6d6;border-color:#c98a00}
.gk-pflicht{margin:8px 0 0;padding:9px 12px;border-radius:10px;background:#fff6d6;color:#6b4a00;font-size:14px}
.gk-pflicht[hidden]{display:none}
.gk-form .btns{margin-top:16px;display:flex;flex-direction:column;gap:8px}
.gk-form .btns .btn{width:100%;justify-content:center;text-align:center}
.gk-form .hinweis{margin:10px 0 0;font-size:13px}
.gk-buehne{background:#d9d4cc;border-radius:14px;padding:14px;overflow:hidden}
.gk-buehne .sheet{box-shadow:0 2px 14px rgba(0,0,0,.14);margin:0 auto}
@media (max-width:900px){.gk-grid{grid-template-columns:1fr}.gk-buehne{order:-1}}
/* Bestätigung im Stil einer Checkout-Seite */
.zahlung-ok{position:fixed;inset:0;z-index:999;background:#fff;display:flex;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#1a1f36;transition:opacity .5s}
.zahlung-ok.weg{opacity:0;pointer-events:none}
.zok-links{flex:1;background:#f6f9fc;display:flex;justify-content:flex-end;padding:72px 64px;border-right:1px solid #e3e8ee}
.zok-links>div{width:100%;max-width:380px}
.zok-haendler{display:flex;align-items:center;gap:10px;font-weight:600;font-size:15px}
.zok-haendler img{border-radius:50%;box-shadow:0 0 0 1px #e3e8ee}
.zok-haendler span{width:28px;height:28px;border-radius:50%;background:#e3e8ee;display:inline-flex;align-items:center;justify-content:center;font-size:13px;color:#697386}
.zok-produkt{margin-top:40px;color:#697386;font-size:15px}
.zok-produkt b{display:block;color:#1a1f36;font-size:15px;font-weight:500;margin-bottom:4px}
.zok-rechts{flex:1;display:flex;padding:72px 64px}
.zok-rechts>div{max-width:380px;text-align:center;margin-top:40px}
.zok-haken{width:56px;height:56px;border-radius:50%;background:#30b130;color:#fff;font-size:30px;line-height:56px;margin:0 auto 18px}
.zok-rechts h2{font-family:inherit;font-size:22px;font-weight:600;margin:0 0 8px;color:#1a1f36}
.zok-rechts p{font-size:15px;color:#697386;margin:0;line-height:1.5}
.zok-balken{height:3px;background:#e3e8ee;border-radius:2px;overflow:hidden;width:200px;margin:28px auto 0}
.zok-balken i{display:block;height:100%;background:#30b130;width:0;animation:zok 4s linear forwards}
@keyframes zok{to{width:100%}}
@media (max-width:760px){.zahlung-ok{flex-direction:column}.zok-links{flex:none;padding:24px;border-right:0;border-bottom:1px solid #e3e8ee;justify-content:flex-start}.zok-produkt{margin-top:16px}.zok-rechts{padding:40px 24px;justify-content:center}}
@media print{
 @page{size:A4 portrait;margin:0}
 html,body{background:#fff!important}
 body>*:not(main),main>*:not(.gk-dialog),.zahlung-ok,.gk-dialog-kopf,.gk-form{display:none!important}
 .gk-dialog{display:block!important;position:static;max-height:none;height:auto;overflow:visible;border:0;padding:0;margin:0;max-width:none;width:auto;box-shadow:none;background:none}
 .gk-grid{display:block}
 .gk-buehne{padding:0;background:none;border-radius:0;overflow:visible}
 .gk-buehne .sheet{zoom:1!important;box-shadow:none;margin:0}
 .gkv #o-nr:empty::before{content:""}
}
</style>"""
    bestaetigung = """<div class="zahlung-ok" id="zahlung-ok" role="status" hidden onclick="this.classList.add('weg')">
<div class="zok-links"><div><div class="zok-haendler"><img src="__FAV__" alt="" width="28" height="28">UMI Stuttgart</div>
<div class="zok-produkt"><b>Wertgutschein</b>Umweltmedizinisches Institut Stuttgart</div></div></div>
<div class="zok-rechts"><div><div class="zok-haken">✓</div><h2>Vielen Dank für Ihre Zahlung</h2>
<p>Ihre Zahlung an UMI Stuttgart ist eingegangen. Eine Bestätigung erhalten Sie per E-Mail.</p>
<div class="zok-balken"><i></i></div></div></div></div>
<script>/* Bestaetigung nur nach echtem Kaufweg: Klick auf Kaufen (letzte 24 h) oder Stripe-Weiterleitung mit session_id (Problemliste C10) */
(function(){var ok=!!new URLSearchParams(location.search).get('session_id');try{var i=JSON.parse(localStorage.getItem('umi_gutschein')||'{}');if(i.t&&Date.now()-i.t<864e5)ok=true;}catch(e){}
if(ok)document.getElementById('zahlung-ok').hidden=false;})();</script>"""
    bestaetigung = bestaetigung.replace("__FAV__", rel("assets/img/favicon.svg"))
    import json
    js = """<script>
__TEXTE__
function gk$(id){return document.getElementById(id);}
function gkWahl(n){var e=document.querySelector('#gk-form input[name="'+n+'"]:checked');return e?e.value:'';}
function gkZahl(v){return parseInt(String(v).replace(/[^0-9]/g,''),10)||0;}
function gkStufe(b){return b>=500?500:b>=450?450:b>=300?300:150;}
// Blatt so verkleinern, dass es in die Bühne passt
function gkZoom(){var s=gk$('gkv-sheet'),bu=gk$('gk-buehne');if(!s||!bu||!bu.clientWidth)return;
 var z=Math.min(1,(bu.clientWidth-28)/794);s.style.zoom=z;}
function gkRender(){
 var m=gkWahl('motiv')||'gesundheit',a=gkWahl('anrede')||'du',bIn=gk$('gk-betrag'),b=gkZahl(bIn.value);
 var ab=bIn.dataset.ab==='1',st=ab?500:gkStufe(b),t=TEXTE[m];
 gk$('gkv').className='gkv m-'+m;
 gk$('front').className='card front '+THEME[st];gk$('back').className='card back '+THEME[st];
 gk$('o-claim').textContent=t.claim[a];gk$('o-name').textContent=t[st].name[a];gk$('o-line').textContent=t[st].line[a];
 gk$('o-wert').textContent=b?b.toLocaleString('de-DE'):'';
 var fehlt=!b||(ab&&b<50);bIn.classList.toggle('fehlt',fehlt);
 gk$('o-fuer').textContent=gk$('gk-fuer').value.trim();gk$('o-von').textContent=gk$('gk-von').value.trim();
 var g=gk$('gk-gruss').value.trim();gk$('o-gruss').textContent=g;
 gk$('o-gruss').className='greet'+(g.length>170?' xs':g.length>90?' s':'');
 gk$('o-idee').innerHTML='<b>Eine Idee:</b> '+IDEEN[ab?(b<150?50:gkStufe(b)):st][a];
 gk$('o-nr').textContent=gk$('gk-nr').value.trim().toUpperCase();
 var d=new Date();gk$('o-datum').textContent=('0'+d.getDate()).slice(-2)+'.'+('0'+(d.getMonth()+1)).slice(-2)+'.'+d.getFullYear();
 gk$('o-gueltig').textContent='31.12.'+(d.getFullYear()+3);
 return !fehlt;}
function gkOeffnen(){var d=gk$('gk-dialog');if(d&&d.showModal&&!d.open)d.showModal();gkZoom();if(!gkZahl(gk$('gk-betrag').value))setTimeout(function(){gk$('gk-betrag').focus();},50);}
function gkDrucken(){if(!gkRender()){gk$('gk-pflicht').hidden=false;gk$('gk-betrag').focus();return;}gk$('gk-pflicht').hidden=true;window.print();}
window.addEventListener('beforeprint',gkRender);window.addEventListener('resize',gkZoom);
document.addEventListener('DOMContentLoaded',function(){
 // Gekaufter Gutschein: Wert aus ?wert= (Stripe-Weiterleitung) oder aus dem Klick auf unserer Gutscheinseite bzw. der Seite „Wunschbetrag“
 var info={};try{info=JSON.parse(localStorage.getItem('umi_gutschein')||'{}');if(info.t&&Date.now()-info.t>864e5)info={};}catch(e){}
 var q=new URLSearchParams(location.search);var w=q.get('wert')||info.w;if(w==='wunsch')w='500';var m=q.get('motiv')||info.m;
 var bIn=gk$('gk-betrag');
 if(m==='longevity'){var r=document.querySelector('#gk-form input[name=motiv][value=longevity]');if(r)r.checked=true;}
 if(w==='500'){bIn.dataset.ab='1';bIn.value=(info.w==='500'&&gkZahl(info.b)>=50)?gkZahl(info.b).toLocaleString('de-DE'):'';}
 else if(w){bIn.value=w;}
 // Betrag aus dem Kauf übernehmen und sperren (CoCo 10.12.2026); frei nur, wenn kein Kauf bekannt ist
 if(gkZahl(bIn.value)&&(w||q.get('session_id'))){bIn.readOnly=true;gk$('gk-betrag-fest').hidden=false;}
 gk$('gk-form').addEventListener('input',gkRender);gk$('gk-form').addEventListener('change',gkRender);
 gkRender();
 var z=gk$('zahlung-ok');
 function weiter(){if(z&&!z.classList.contains('weg'))z.classList.add('weg');setTimeout(gkOeffnen,500);}
 if(z&&!z.hidden){z.addEventListener('click',weiter);setTimeout(weiter,4000);}
});
</script>""".replace("__TEXTE__", GK.TEXTE_JS)
    oeffnen = '<button class="btn" type="button" onclick="gkOeffnen()">Gutschein öffnen</button>'
    body = f"""{css}{bestaetigung}{hero('Gutschein · UMI Stuttgart', 'Vielen Dank für Ihren Kauf!',
    'Ihre Zahlung ist bei uns eingegangen. Ihren Gutschein können Sie sofort ausdrucken oder als PDF speichern. Die Gutscheinnummer schicken wir Ihnen ' + C.GUTSCHEIN_LIEFERZEIT + ' per E-Mail.',
    oeffnen + a('gutscheine/', 'Zurück zu den Gutscheinen', 'btn ghost'))}
<section class="bg-white"><div class="wrap"><div class="split">
<div><span class="eyebrow">Ihr Gutschein</span><h2>Ausfüllen, drucken, verschenken</h2>
{schritte([('Gutschein öffnen', ' Betrag und Motiv sind schon eingetragen.'),
           ('Für, Von und Grußtext', ' ergänzen, gern auch später von Hand.'),
           ('Drucken oder als PDF speichern', ' im Druckfenster „Als PDF sichern“ bzw. „Als PDF speichern“ wählen.'),
           ('Gutscheinnummer eintragen', ' sobald unsere E-Mail da ist, am Bildschirm oder von Hand.')])}
<div class="btns" style="margin-top:18px">{oeffnen}</div></div>
<div><h2>So geht es weiter</h2>{schritte([
    ('Zahlungsbestätigung', ' kommt sofort per E-Mail von unserem Zahlungsanbieter Stripe.'),
    ('Gutscheinnummer', f' per E-Mail, {C.GUTSCHEIN_LIEFERZEIT}.'),
    ('Einlösen', ' Die beschenkte Person bucht einen Termin und bringt den Gutschein mit Nummer mit.')])}
<p class="small muted" style="margin-top:14px">Gültig ist der Gutschein nur zusammen mit der Gutscheinnummer aus unserer E-Mail. Fragen zu Ihrer Bestellung? {tel()}</p></div>
</div></div></section>
{_nl_danke()}<dialog class="gk-dialog" id="gk-dialog" aria-label="Ihr Gutschein">
<div class="gk-dialog-kopf"><h2>Ihr Gutschein</h2><form method="dialog"><button class="gk-zu" aria-label="Schließen">×</button></form></div>
<div class="gk-grid">
<form class="gk-form" id="gk-form" onsubmit="return false">
<label class="t">Motiv</label>
<div class="gk-seg"><label><input type="radio" name="motiv" value="gesundheit" checked>Gesundheit</label><label><input type="radio" name="motiv" value="longevity">Longevity</label></div>
<label class="t" for="gk-betrag">Betrag in € <small>(wie bezahlt)</small></label>
<input id="gk-betrag" value="150" inputmode="numeric" autocomplete="off">
<p class="muted" id="gk-betrag-fest" style="margin:4px 0 0;font-size:13px;line-height:1.4" hidden>Übernommen aus Ihrem Kauf. Bei einer Abweichung gilt der bezahlte Betrag aus unserer E-Mail.</p>
<p class="gk-pflicht" id="gk-pflicht" hidden><b>Bitte tragen Sie den bezahlten Betrag ein.</b> Er steht in Ihrer Zahlungsbestätigung.</p>
<label class="t" for="gk-fuer">Für <small>(optional)</small></label><input id="gk-fuer" maxlength="60" autocomplete="off">
<label class="t" for="gk-von">Von <small>(optional)</small></label><input id="gk-von" maxlength="60" autocomplete="off">
<label class="t" for="gk-gruss">Grußtext <small>(optional)</small></label><textarea id="gk-gruss" maxlength="255"></textarea>
<label class="t">Ansprache</label>
<div class="gk-seg"><label><input type="radio" name="anrede" value="du" checked>du</label><label><input type="radio" name="anrede" value="ihr">ihr (Paar, Familie)</label></div>
<label class="t" for="gk-nr">Gutscheinnummer <small>(kommt per E-Mail)</small></label><input id="gk-nr" placeholder="z. B. UMI-2026-0001" autocomplete="off">
<div class="btns"><button class="btn" type="button" onclick="gkDrucken()">Drucken oder als PDF speichern</button><button class="btn ghost" type="button" onclick="gk$('gk-dialog').close()">Schließen</button></div>
<p class="small muted hinweis">A4, Originalgröße (100 %), Hintergrundgrafiken an. Gültig ist der Gutschein mit der Gutscheinnummer aus unserer E-Mail; die Nummer können Sie später auch von Hand eintragen.</p>
</form>
<div class="gk-buehne" id="gk-buehne"><div class="gkv" id="gkv">{GK.SYMBOLE}{GK.BLATT}</div></div>
</div>
</dialog>
{js}"""
    return body


def gutschein_wunschbetrag():
    """Zwischenschritt für den Wunschbetrag (ab 50 €, CoCo 07.12.2026): Betrag wählen, merken (für den Ausdruck auf der Danke-Seite), dann zu Stripe."""
    import json
    url = C.GUTSCHEIN_LINKS.get("500")
    if url and LIVE and "/test_" in url:
        url = None
    g, l = GUTSCHEINE_G[3], GUTSCHEINE_L[3]
    motive = {"gesundheit": [g[1], g[2]], "longevity": [l[1], "Ein Geschenk an Ihr zukünftiges Ich."]}
    css = """<style>
.wb{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}
.wb .voucher{max-width:440px;width:100%;aspect-ratio:1.6/1;height:auto;min-height:0}
.wb-motiv{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 18px}
.wb-motiv label,.wb-schnell button{border:1px solid var(--stone);border-radius:999px;padding:8px 16px;cursor:pointer;background:var(--white);font:inherit;font-size:15px;color:inherit}
.wb-motiv input{position:absolute;opacity:0}
.wb-motiv label:has(input:checked),.wb-schnell button.an{background:var(--slate);color:#fff;border-color:var(--slate)}
.wb-feld{display:flex;align-items:center;gap:10px;font-family:var(--serif);font-size:44px;font-weight:600;margin:6px 0 12px}
.wb-feld input{font:inherit;width:4.2em;padding:4px 14px;border:2px solid var(--stone);border-radius:16px;background:var(--white);text-align:right;color:inherit}
.wb-feld input:focus{outline:none;border-color:var(--slate)}
.wb-schnell{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:18px}
.wb-fehler{color:#a33;margin:0 0 12px}.wb-fehler[hidden]{display:none}
@media (max-width:760px){.wb{grid-template-columns:1fr;gap:24px}.wb .voucher{aspect-ratio:2.2/1}.wb-feld{font-size:36px}}
</style>"""
    if url:
        formular = f"""<form id="wb-form" novalidate>
<p class="wb-motiv" role="radiogroup" aria-label="Motiv"><label><input type="radio" name="motiv" value="gesundheit" checked> Motiv Gesundheit</label><label><input type="radio" name="motiv" value="longevity"> Motiv Longevity</label></p>
<label for="wb-betrag" class="small muted">Ihr Betrag in Euro, mindestens 50 €</label>
<div class="wb-feld"><input id="wb-betrag" name="betrag" type="number" min="50" step="1" value="100" inputmode="numeric" required> €</div>
<div class="wb-schnell"><button type="button" data-w="50">50 €</button><button type="button" data-w="100">100 €</button><button type="button" data-w="250">250 €</button><button type="button" data-w="500">500 €</button><button type="button" data-w="1000">1.000 €</button></div>
<p class="wb-fehler" id="wb-fehler" hidden>Bitte geben Sie einen Betrag ab 50 € ein.</p>
<button class="btn" type="submit">Weiter zur sicheren Zahlung</button>
<p class="small muted" style="margin-top:12px">Sie zahlen über unseren Zahlungsanbieter Stripe. Ihr Betrag ist dort schon eingetragen, bitte ändern Sie ihn dort nicht mehr. Danach steht er automatisch auf dem Gutschein zum Ausdrucken.</p>
</form>"""
    else:
        formular = f'<p>Der Online-Kauf wird gerade eingerichtet. Bitte rufen Sie uns an: {tel()}</p>'
    js = """<script>
(function(){
 var M=__M__,URL=__U__,f=document.getElementById('wb-form');if(!f)return;
 var inp=document.getElementById('wb-betrag'),err=document.getElementById('wb-fehler');
 var q=new URLSearchParams(location.search);var m=q.get('motiv');
 if(m&&M[m]){var r=f.querySelector('input[value="'+m+'"]');if(r)r.checked=true;}__BETRAG__
 function motiv(){return f.querySelector('input[name=motiv]:checked').value;}
 function fmt(v){return String(v).replace(/\\B(?=(\\d{3})+(?!\\d))/g,'.');}
 function zeigen(){var v=parseInt(inp.value,10),k=document.getElementById('wb-karte'),mm=M[motiv()];
  document.getElementById('wb-name').textContent=mm[0];document.getElementById('wb-zeile').textContent=mm[1];
  document.getElementById('wb-wert').textContent=(v>=50?fmt(v):'ab 50')+' €';
  k.setAttribute('aria-label','Wertgutschein '+(v>=50?fmt(v):'ab 50')+' €, '+mm[0]);
  f.querySelectorAll('.wb-schnell button').forEach(function(b){b.classList.toggle('an',b.dataset.w==String(v));});
  if(v>=50)err.hidden=true;}
 f.querySelectorAll('.wb-schnell button').forEach(function(b){b.addEventListener('click',function(){inp.value=b.dataset.w;zeigen();});});
 inp.addEventListener('input',zeigen);f.addEventListener('change',zeigen);
 f.addEventListener('submit',function(e){e.preventDefault();var v=parseInt(inp.value,10);
  if(!(v>=50)){err.hidden=false;inp.focus();return;}
  try{localStorage.setItem('umi_gutschein',JSON.stringify({w:'500',b:String(v),m:motiv(),t:Date.now()}));}catch(x){}
  location.href=URL+'?client_reference_id='+encodeURIComponent(motiv()+'-'+v)+'&__prefilled_amount='+(v*100);});
 zeigen();
})();
</script>""".replace("__M__", json.dumps(motive, ensure_ascii=False)).replace("__U__", json.dumps(url or "")).replace("__BETRAG__", "var bq=parseInt(q.get('betrag'),10);if(bq>=50)inp.value=bq;")
    return f"""{css}{hero('Gutschein · Wunschbetrag', 'Ihr Wunschbetrag', 'Wählen Sie Motiv und Betrag ab 50 €. Ihr Betrag steht nach dem Kauf automatisch auf dem Gutschein zum Ausdrucken.')}
<section class="bg-white"><div class="wrap"><div class="wb">
<div class="voucher v4" id="wb-karte" role="img" aria-label="Wertgutschein ab 50 €"><div><div class="vname" id="wb-name">{g[1]}</div><div class="vline" id="wb-zeile">{g[2]}</div></div>
<div class="amount" id="wb-wert">100 €</div>{mark("light")}</div>
<div>{formular}</div>
</div></div></section>
{js}"""


def widerruf():
    """Widerrufsfunktion nach § 356a BGB (CoCo 10.12.2026): Name, Vertrag, E-Mail, Knopf „Widerruf bestätigen“.
    Mit C.WIDERRUF_ENDPOINT (PHP) automatische Eingangsbestätigung per E-Mail, sonst Notlösung über vorausgefüllte E-Mail."""
    import json
    ep = getattr(C, "WIDERRUF_ENDPOINT", None)
    action = f' action="{rel(ep)}" method="post"' if ep else ""
    css = """<style>
.wf{max-width:620px}
.wf label{display:block;font-weight:600;margin:16px 0 6px}
.wf label small{font-weight:400;color:var(--muted)}
.wf input,.wf textarea{width:100%;font:inherit;padding:10px 12px;border:1px solid #cfc6ba;border-radius:10px;background:#fff;box-sizing:border-box}
.wf textarea{height:90px}
.wf .btn{margin-top:20px}
.wf-ok{border:1px solid var(--flax);background:var(--white);border-radius:var(--radius);padding:20px 22px;margin-top:20px}
.wf-ok[hidden]{display:none}
.wf-ok dl{display:grid;grid-template-columns:auto 1fr;gap:4px 16px;margin:12px 0}
.wf-ok dt{color:var(--muted)}
@media print{body>*:not(main),main>*:not(.wf-druck){display:none!important}}
</style>"""
    js = """<script>
(function(){
 var f=document.getElementById('wf'),ok=document.getElementById('wf-ok'),EP=__EP__,MAIL=__MAIL__;
 if(!f)return;
 f.addEventListener('submit',function(e){
  var d=new FormData(f),n=(d.get('name')||'').trim(),v=(d.get('vertrag')||'').trim(),m=(d.get('email')||'').trim();
  if(!n||!v||!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(m)){e.preventDefault();f.reportValidity();return;}
  var t=new Date(),zeit=t.toLocaleDateString('de-DE')+', '+t.toLocaleTimeString('de-DE',{hour:'2-digit',minute:'2-digit'})+' Uhr';
  f.querySelector('[name=zeit]').value=t.toISOString();
  if(EP)return; // Formular geht an das Skript, das die Eingangsbestätigung schickt
  e.preventDefault();
  var text='Hiermit widerrufe ich den von mir abgeschlossenen Vertrag über den Kauf des folgenden Wertgutscheins.\\n\\nName: '+n+'\\nVertrag (Gutscheinnummer, Kaufdatum oder Betrag): '+v+'\\nE-Mail für die Eingangsbestätigung: '+m+((d.get('nachricht')||'').trim()?'\\nNachricht: '+d.get('nachricht').trim():'')+'\\n\\nAbgesendet über umi-stuttgart.de/widerruf am '+zeit;
  document.getElementById('wf-n').textContent=n;document.getElementById('wf-v').textContent=v;document.getElementById('wf-m').textContent=m;document.getElementById('wf-z').textContent=zeit;
  var href='mailto:'+MAIL+'?subject='+encodeURIComponent('Widerruf Gutscheinkauf – '+n)+'&body='+encodeURIComponent(text);
  document.getElementById('wf-mail').href=href;ok.hidden=false;ok.scrollIntoView({behavior:'smooth'});location.href=href;
 });
})();
</script>""".replace("__EP__", json.dumps(bool(ep))).replace("__MAIL__", json.dumps(C.MAIL_GUTSCHEIN))
    hinweis_ok = ("Ihr Widerruf ist abgeschickt. Die Eingangsbestätigung mit Datum und Uhrzeit kommt per E-Mail." if ep else
                  "Ihr E-Mail-Programm hat sich mit Ihrem Widerruf geöffnet. <b>Bitte senden Sie die E-Mail ab.</b> Wir bestätigen den Eingang unverzüglich per E-Mail. Falls sich kein E-Mail-Programm geöffnet hat: "
                  f'<a id="wf-mail" href="mailto:{C.MAIL_GUTSCHEIN}">hier klicken</a> oder den Widerruf an {C.MAIL_GUTSCHEIN} schicken.')
    return f"""{css}<section><div class="wrap narrow legal-text">{{{{CRUMBS}}}}
<h1>Vertrag widerrufen</h1>
<p>Sie haben online einen Gutschein bei UMI Stuttgart gekauft und möchten den Kauf widerrufen? Das geht innerhalb von 14 Tagen nach dem Kauf ohne Angabe von Gründen. Füllen Sie bitte die drei Felder aus und klicken Sie auf „Widerruf bestätigen“. Den Betrag erstatten wir über dasselbe Zahlungsmittel, spätestens innerhalb von 14 Tagen. Details in der {a('gutscheinbedingungen/#widerruf', 'Widerrufsbelehrung')}.</p>
<form class="wf" id="wf"{action} novalidate>
<label for="wf-name">Ihr Name</label><input id="wf-name" name="name" required autocomplete="name" maxlength="120">
<label for="wf-vertrag">Welcher Kauf? <small>(Gutscheinnummer, Kaufdatum oder Betrag)</small></label><input id="wf-vertrag" name="vertrag" required maxlength="200" placeholder="z. B. UMI-2026-0012 oder 300 € vom 10.12.2026">
<label for="wf-email">E-Mail-Adresse für die Eingangsbestätigung</label><input id="wf-email" name="email" type="email" required autocomplete="email" maxlength="200">
<label for="wf-nachricht">Nachricht <small>(optional)</small></label><textarea id="wf-nachricht" name="nachricht" maxlength="1000"></textarea>
<input type="hidden" name="zeit" value="">
<button class="btn" type="submit">Widerruf bestätigen</button>
</form>
<div class="wf-ok wf-druck" id="wf-ok" role="status" hidden><h2 style="margin-top:0">Ihr Widerruf</h2>
<dl><dt>Name</dt><dd id="wf-n"></dd><dt>Kauf</dt><dd id="wf-v"></dd><dt>E-Mail</dt><dd id="wf-m"></dd><dt>Zeitpunkt</dt><dd id="wf-z"></dd></dl>
<p>{hinweis_ok}</p><p><button class="btn ghost small" type="button" onclick="window.print()">Diese Angaben drucken</button></p></div>
<p class="small muted" style="margin-top:28px">Sie können auch per Post (UMI Stuttgart GmbH, {C.STRASSE}, {C.PLZ} Stuttgart) oder per E-Mail an <a href="mailto:{C.MAIL_GUTSCHEIN}">{C.MAIL_GUTSCHEIN}</a> widerrufen. Ihre Angaben verwenden wir nur zur Bearbeitung des Widerrufs.</p>
</div></section>
{js}"""


def gutscheine():
    fh, fld = faq([
        ("Wofür kann man den Gutschein einlösen?",
         "Für alle Leistungen von UMI Stuttgart, in beiden Bereichen UMI Medizin und UMI Longevity. Welche Leistung passt, besprechen wir mit der beschenkten Person in Ruhe im ärztlichen Gespräch."),
        ("Wie lange gilt der Gutschein?",
         "Bis zum 31. Dezember des dritten Jahres nach dem Kauf. Ein Gutschein aus 2026 gilt also bis zum 31.12.2029."),
        ("Wie bekomme ich den Gutschein?",
         f"Immer als PDF per E-Mail, egal ob Sie online, in der Praxis oder am Telefon kaufen. Nach dem Online-Kauf erstellen wir Ihren Gutschein mit Gutscheinnummer, auf Wunsch mit dem Namen der beschenkten Person und Ihrem Grußtext, und schicken ihn {C.GUTSCHEIN_LIEFERZEIT}. Sie können ihn ausdrucken oder direkt weiterleiten."),
        ("Wie kann ich bezahlen?",
         "Online über unseren Zahlungsanbieter Stripe, zum Beispiel per Kreditkarte, PayPal, Apple Pay oder Google Pay. Die Zahlungsbestätigung kommt sofort per E-Mail, der Gutschein als PDF kurz danach."),
        ("Kann ich einen online gekauften Gutschein widerrufen?",
         f"Ja, innerhalb von 14 Tagen nach dem Kauf ohne Angabe von Gründen. Am einfachsten über {a('widerruf/', 'Vertrag widerrufen')}, Sie bekommen eine Eingangsbestätigung. Den Betrag erstatten wir über dasselbe Zahlungsmittel."),
        ("Was passiert, wenn eine Behandlung mehr oder weniger kostet?",
         "Der Gutschein wird auf die Rechnung angerechnet. Ein Restbetrag bleibt als Guthaben erhalten, ein Mehrbetrag wird ganz normal bezahlt."),
        ("Kann ich den Betrag selbst wählen?",
         "Ja, beim Wunschbetrag, ab 50 €. Sie wählen den Betrag nach dem Klick auf „Betrag wählen“. Er steht dann automatisch auf Ihrem Gutschein."),
        ("Gibt es Rabatte oder Gutscheine für eine bestimmte Behandlung?",
         "Nein. Als ärztliche Praxis bieten wir nur Wertgutscheine zum vollen Preis an. Welche Behandlung sinnvoll ist, lässt sich erst im ärztlichen Gespräch entscheiden."),
        ("Kann ich den Gutschein weiterschenken?",
         "Ja, der Gutschein ist übertragbar. Bei Verlust ersetzen wir ihn gegen Nachweis des Kaufs mit der Gutscheinnummer."),
        ("Erstattet die Krankenversicherung Leistungen, die mit dem Gutschein bezahlt werden?",
         "Das richtet sich nach den Bedingungen der Versicherung oder Beihilfe."),
    ])
    # Weihnachtszeile oben auf der Gutscheinseite (CoCo 13.12.2026), läuft mit GUTSCHEIN_HINWEIS["bis"] aus
    import datetime
    _g = getattr(C, "GUTSCHEIN_HINWEIS", None) or {}
    weihnacht = ""
    if _g.get("bis") and datetime.date.today().isoformat() < _g["bis"]:
        weihnacht = (f'<p class="note gs-weihnacht" data-bis="{_g["bis"]}">'
                     'Auch last minute: Den Gutschein direkt nach dem Kauf ausdrucken und verschenken.</p>'
                     '<script>(function(){var e=document.currentScript.previousElementSibling;'
                     'if(new Date()>=new Date(e.getAttribute("data-bis")+"T00:00:00"))e.remove();})();</script>')
    # Gutschein-Umbau 20.12.2026, LIVE mit CoCos Freigabe 21.12.2026: neue Überschrift, Frist-Zeile,
    # „Beliebt zum Verschenken“, „Was die beschenkte Person erwartet“, Sicherheitssatz.
    h1_gs = '<h1>Zeit für Gesundheit.<br><em>Für alle, die Ihnen wichtig sind.</em></h1>'
    FRIST_BIS = "2027-01-02"  # CoCo 21.12.: „Bis 24.12. oder über die Feiertage“, Zeile verschwindet am 2.1.2027
    weihnacht = ""
    if datetime.date.today().isoformat() < FRIST_BIS:
        weihnacht = (f'<p class="note gs-weihnacht gs-frist" data-bis="{FRIST_BIS}"><b>Noch kein Geschenk?</b> Bis 24.12. oder über die Feiertage bestellen und sofort ausdrucken.</p>'
                     '<script>(function(){var e=document.currentScript.previousElementSibling;'
                     'if(new Date()>=new Date(e.getAttribute("data-bis")+"T00:00:00"))e.remove();})();</script>')
    if True:
        wb = "gutscheine/wunschbetrag/?motiv=gesundheit&betrag="
        bsp = [("Eine NAD+-Infusion", price('nad_infusion')),
               ("Den Longevity Kompass", "ca. " + C.PAKET_PREISE_NEU["Longevity Kompass"][0]),
               ("Eine Infusion aus dem Menü", "ab " + price('infusion_ab'))]
        betr = [int("".join(ch for ch in pr if ch.isdigit())) for _, pr in bsp]
        kacheln = "".join(f'<a class="gs-bsp-k" href="{rel(wb + str(b))}"><b>{t}</b><span>{pr}</span><span class="gs-bsp-l">Als Wunschbetrag schenken →</span></a>'
                          for (t, pr), b in zip(bsp, betr))
        gs_neu = (f"""<div class="gs-beliebt"><h2>Beliebt zum Verschenken</h2>
<div class="gs-bsp">{kacheln}</div>
<p class="small muted">Es bleibt ein Wertgutschein über den Betrag. Die beschenkte Person kann ihn auch für etwas anderes einlösen.</p></div>
<div class="gs-erwartet"><h2>Was die beschenkte Person erwartet</h2>
<ul><li>Am Anfang steht ein Gespräch. Unsere Ärztin nimmt sich Zeit für Fragen und Wünsche.</li>
<li>Sie wählt selbst, was zu ihr passt, aus allem, was wir anbieten.</li>
<li>Nichts ist Pflicht. Was nicht passt, wird nicht gemacht.</li>
<li>Drei Jahre Zeit, in Ruhe einen Termin zu finden.</li></ul>
<p class="gs-sicher"><b>Kann man nicht falsch schenken:</b> Die beschenkte Person wählt selbst, gemeinsam mit unserer Ärztin.</p></div>""")
    # Gutschein-Umbau 20.12.2026 (Kartenbild, Vorteile, In-App-Hinweis, Vertrauensblock): live seit CoCos Freigabe 21.12.2026
    gs_kl = ' gs-neu'
    gs_hero_rest = f"""<div class="gs-inapp" id="gs-inapp" hidden><p><b>Tipp:</b> Sie sind im Browser von Instagram oder Facebook. Dort fehlen Apple Pay und Google Pay, und PayPal klappt nicht immer. Tippen Sie oben rechts auf <b>⋯</b> und dann auf <b>„Im externen Browser öffnen“</b>.</p></div><script>(function(){{var u=navigator.userAgent||"";if(/FBAN|FBAV|FB_IAB|Instagram/i.test(u)||/[?&]inapp=1/.test(location.search)){{var e=document.getElementById("gs-inapp");if(e)e.hidden=false;}}}})();</script>
<ul class="gs-vorteile"><li>Mit Gutscheinnummer meist in wenigen Stunden per E-Mail</li><li>3 Jahre gültig, für alle Leistungen</li><li>Sicher bezahlen mit PayPal, Apple Pay, Karte oder Klarna</li></ul></div>
<figure class="gs-karte"><img src="{a_img('gutschein-vorschau/g-150-vorne.jpg')}" alt="Gutscheinkarte „Kleine Gesundheitspause“ von UMI Stuttgart, Vorderseite" width="1191" height="561"></figure></div></section>"""
    gs_vertrauen = f"""<div class="gs-vertrauen">
<img class="gs-v-foto" src="{a_img('fotos/praxis-empfang-schild.jpg')}" alt="Empfang der Praxis UMI Stuttgart" width="240" height="160" loading="lazy">
<div class="gs-v-text"><p><b>Privatpraxis UMI Stuttgart</b>, {C.STRASSE}, {C.PLZ} Stuttgart. Ärztliche Leitung: Namrata Kafle.</p>
<p class="gs-v-zeile"><span>✓ Sicher bezahlen über Stripe</span><span>✓ PayPal · Apple Pay · Google Pay · Karte · Klarna</span><span>✓ 14 Tage Widerrufsrecht</span><span>✓ Restguthaben bleibt erhalten</span></p></div>
<img class="gs-v-aerztin" src="{a_img('team-namrata-kafle.jpg')}" alt="Namrata Kafle, ärztliche Leitung" width="120" height="120" loading="lazy">
</div>
"""
    body = f"""
<section class="hero gs-hero{gs_kl}"><div class="wrap"><div>
{{{{CRUMBS}}}}<span class="eyebrow">Wertgutscheine von UMI Stuttgart</span>
{h1_gs}
{weihnacht}
{gs_hero_rest}

<section class="bg-white gs-werte" id="werte"><div class="wrap">
<h2 class="sr-only">Drei feste Werte und ein Wunschbetrag</h2>
{voucher_cards('g')}{gs_neu}
<details class="weitere-motive"><summary>Weitere Motive</summary>
<div style="margin-top:20px">{voucher_cards('l')}</div></details>
{gk_lightbox()}
{gs_vertrauen}
<div class="gs-info">
<p class="gs-ab" style="font-size:19px;font-weight:600">Schon ab 50 €, zum Beispiel für eine Infusion aus unserem Infusionsmenü (Infusionen ab ca. {price('infusion_ab', '')}).</p>
<p class="lead">Wertgutscheine zu 150, 300 und 450 € oder als Wunschbetrag ab 50 €, einlösbar für alle Leistungen von UMI Stuttgart und drei Jahre gültig. Online kaufen, sicher bezahlen, als PDF per E-Mail erhalten, zum Ausdrucken oder Weiterleiten.</p>
<p>Der Wert ist fest, die Leistung wählt die beschenkte Person später selbst, gemeinsam mit unserer Ärztin. Suchen Sie sich einfach das Motiv aus, das Ihnen am besten gefällt.</p>
<p class="voucher-meta muted">Beim Wunschbetrag bestimmen Sie den Betrag im nächsten Schritt selbst, ab 50 €. Er steht dann automatisch auf Ihrem Gutschein zum Ausdrucken. Die Beispiele auf der Karte sind eine Orientierung, kein Anspruch auf eine bestimmte Leistung.</p>
<div class="btns">{a('#kaufen', 'So kaufen Sie', 'btn ghost')}</div>
</div>
{'' if shop_aktiv() else '<p class="note" id="online-folgt" style="margin-top:16px"><b>Der Online-Kauf startet in Kürze.</b> Bis dahin bekommen Sie Ihren Gutschein in der Praxis oder am Telefon unter ' + tel() + '.</p>'}
</div></section>

<section><div class="wrap"><div class="split">
<div><h2>Was man damit buchen kann</h2>
<p>Alles, was wir anbieten. Ein paar Beispiele, wofür die Werte reichen können:</p>
<table class="price-table"><tr><th>Wert</th><th>zum Beispiel</th></tr>
<tr><td>150 €</td><td style="white-space:normal;font-weight:400">eine Infusion aus dem {a('longevity/infusionen/', 'Infusionsmenü')} oder ein Vorgespräch</td></tr>
<tr><td>300 €</td><td style="white-space:normal;font-weight:400">mehrere {a('longevity/infusionen/', 'Infusionen')} oder einen kleinen {a('internistische-sprechstunde/#pakete', 'Gesundheitscheck')}</td></tr>
<tr><td>450 €</td><td style="white-space:normal;font-weight:400">einen {a('internistische-sprechstunde/#pakete', 'Gesundheitscheck')}, eine {a('longevity/nad-infusion/', 'NAD+-Infusion')} oder eine Sitzung {a('ganzkoerperhyperthermie/', 'Ganzkörperhyperthermie')}</td></tr>
<tr><td>Wunschbetrag</td><td style="white-space:normal;font-weight:400">jeder Betrag ab 50 €, zum Beispiel als kleiner Gruß, als Zuschuss oder für größere Programme wie die {a('longevity/nad-infusion/', 'NAD+-Kur')} oder die {a('inuspherese-zentrum-stuttgart/', 'Apherese')}</td></tr></table>
<p class="small muted" style="margin-top:12px">Welche Leistung passt, besprechen wir in Ruhe im ärztlichen Gespräch.</p></div>
<div id="kaufen"><h2>So kaufen Sie</h2>
{schritte([
    ('Online', f' Motiv und Wert wählen, auf „kaufen“ klicken und auf der sicheren Zahlungsseite von Stripe bezahlen. Dort können Sie auch den Namen der beschenkten Person und einen Grußtext angeben. Direkt nach der Zahlung können Sie den Gutschein ausdrucken oder als PDF speichern. Den fertigen Gutschein mit Gutscheinnummer bekommen Sie {C.GUTSCHEIN_LIEFERZEIT} per E-Mail.'),
    ('In der Praxis', f' Betrag und Motiv am Empfang wählen und bezahlen, {C.OEFFNUNGSZEITEN}. Das PDF schicken wir Ihnen per E-Mail.'),
    ('Am Telefon', f' Rufen Sie uns an unter {tel()}. Wir schicken Ihnen den Gutschein als PDF per E-Mail.'),
])}
<p class="small muted" style="margin-top:14px">Jeder Gutschein hat eine Nummer, einen Wert und ein Ausstellungsdatum. Es gelten unsere {a('gutscheinbedingungen/', 'Gutscheinbedingungen')}.</p>
</div></div></div></section>

<section class="bg-white"><div class="wrap"><div class="grid g3">
<div class="box"><h3>Drei Jahre gültig</h3><p>Bis zum 31.12. des dritten Jahres nach dem Kauf. Genug Zeit, in Ruhe einen Termin zu finden.</p></div>
<div class="box"><h3>Für alle Leistungen</h3><p>UMI Medizin und UMI Longevity. Restguthaben bleibt erhalten.</p></div>
<div class="box"><h3>Ärztlich begleitet</h3><p>Jede Behandlung beginnt mit einem Gespräch. Was nicht passt, wird nicht gemacht.</p></div>
</div></div></section>

<section class="tight"><div class="wrap"><div class="hint"><p><b>Sie haben einen Gutschein bekommen?</b> So lösen Sie ihn ein.</p>{a('einloesen/', 'Gutschein einlösen', 'btn ghost small')}</div></div></section>
{fh}"""
    return body, [fld]


def einloesen():
    return f"""{hero('Gutschein einlösen', 'Sie haben einen Gutschein von UMI Stuttgart bekommen?',
    'Schön, dass Sie da sind. Der Gutschein gilt für alle unsere Leistungen. So einfach geht es:',
    book('Termin buchen') + tel('btn ghost', 'Anrufen: ' + C.TEL))}
<section class="bg-white"><div class="wrap narrow">
{schritte([
    ('Termin buchen', ' online über Doctolib oder telefonisch. Sagen Sie uns gern dazu, dass Sie einen Gutschein haben.'),
    ('Gutschein mitbringen', ' ausgedruckt oder auf dem Handy. Wichtig ist die Gutscheinnummer.'),
    ('Im Gespräch klären, was passt', ' Unsere Ärztin bespricht mit Ihnen, welche Leistung sinnvoll ist. Zu den Kosten geben wir Ihnen gern Auskunft, auf Wunsch auch schriftlich als Kostenvoranschlag.'),
    ('Verrechnen', ' Der Gutschein wird auf die Rechnung angerechnet. Ein Rest bleibt als Guthaben für später.'),
])}
<div class="grid g2" style="margin-top:32px">
{a('medizin/', '<span class="tag">UMI Medizin</span><h3>Ich habe Beschwerden</h3><p>Ursachen finden, gründlich und ärztlich.</p><span class="more">Zu UMI Medizin →</span>', 'card')}
{a('longevity/', '<span class="tag">UMI Longevity</span><h3>Ich will gesund bleiben</h3><p>Wissen, wo du stehst. Gezielt etwas tun.</p><span class="more">Zu UMI Longevity →</span>', 'card')}
</div>
<p class="small muted" style="margin-top:24px">Gültigkeit, Restwert und alle Regeln: {a('gutscheinbedingungen/', 'Gutscheinbedingungen')}.</p>
</div></section>"""


def gutscheinbedingungen():
    return f"""<section><div class="wrap narrow legal-text">{{{{CRUMBS}}}}
<h1>Gutscheinbedingungen</h1>
<p class="muted small">Stand: Dezember 2026</p>
<ol>
<li>Der Gutschein ist ein Wertgutschein über den angegebenen Betrag. Er kann für alle Leistungen der Praxis UMI Stuttgart eingelöst werden.</li>
<li>Er ist gültig bis zum 31. Dezember des dritten Jahres nach dem Kauf. Ein 2026 gekaufter Gutschein gilt bis zum 31.12.2029.</li>
<li>Welche Leistung sinnvoll ist, wird im ärztlichen Gespräch entschieden. Kann eine gewünschte Leistung aus medizinischen Gründen nicht erbracht werden, ist der Gutschein für andere Leistungen einlösbar. Ist das nicht möglich, erstatten wir den Restwert.</li>
<li>Ärztliche Leistungen werden nach der Gebührenordnung für Ärzte (GOÄ) berechnet. Der Gutschein wird auf die Rechnung angerechnet. Ein Restwert bleibt als Guthaben erhalten, ein Mehrbetrag wird regulär bezahlt.</li>
<li>Eine Barauszahlung ist ausgeschlossen, soweit in Punkt 3 nichts anderes geregelt ist.</li>
<li>Der Gutschein ist übertragbar. Bei Verlust ersetzen wir ihn gegen Nachweis des Kaufs (Gutscheinnummer).</li>
<li>Gutscheine werden nur zum Nennwert verkauft. Rabatte, Zugaben oder Gutscheine für eine bestimmte Behandlung gibt es nicht.</li>
<li>Online gekaufte Gutscheine bezahlen Sie über den Zahlungsanbieter Stripe. Nach Zahlungseingang erstellen wir den Gutschein mit Gutscheinnummer und senden ihn als PDF an die angegebene E-Mail-Adresse, in der Regel innerhalb von 24 Stunden, am Wochenende am nächsten Werktag.</li>
<li>Die Erstattung durch private Krankenversicherungen oder Beihilfe richtet sich nach deren Bedingungen.</li>
</ol>
<h2 id="widerruf">Widerrufsbelehrung für online gekaufte Gutscheine</h2>
<h3>Widerrufsrecht</h3>
<p>Sie haben das Recht, binnen vierzehn Tagen ohne Angabe von Gründen diesen Vertrag zu widerrufen. Die Widerrufsfrist beträgt vierzehn Tage ab dem Tag des Vertragsabschlusses.</p>
<p>Um Ihr Widerrufsrecht auszuüben, müssen Sie uns (UMI Stuttgart GmbH, {C.STRASSE}, {C.PLZ} Stuttgart, Telefon {tel()}, E-Mail <a href="mailto:{C.MAIL_GUTSCHEIN}">{C.MAIL_GUTSCHEIN}</a>) mittels einer eindeutigen Erklärung (z. B. ein mit der Post versandter Brief oder eine E-Mail) über Ihren Entschluss, diesen Vertrag zu widerrufen, informieren. Sie können dafür das unten stehende Muster-Widerrufsformular verwenden, das jedoch nicht vorgeschrieben ist. Sie können Ihr Widerrufsrecht auch online unter {a('widerruf/', 'umi-stuttgart.de/widerruf')} („Vertrag widerrufen“) ausüben.</p>
<p>Zur Wahrung der Widerrufsfrist reicht es aus, dass Sie die Mitteilung über die Ausübung des Widerrufsrechts vor Ablauf der Widerrufsfrist absenden.</p>
<h3>Folgen des Widerrufs</h3>
<p>Wenn Sie diesen Vertrag widerrufen, haben wir Ihnen alle Zahlungen, die wir von Ihnen erhalten haben, unverzüglich und spätestens binnen vierzehn Tagen ab dem Tag zurückzuzahlen, an dem die Mitteilung über Ihren Widerruf dieses Vertrags bei uns eingegangen ist. Für diese Rückzahlung verwenden wir dasselbe Zahlungsmittel, das Sie bei der ursprünglichen Transaktion eingesetzt haben, es sei denn, mit Ihnen wurde ausdrücklich etwas anderes vereinbart; in keinem Fall werden Ihnen wegen dieser Rückzahlung Entgelte berechnet.</p>
<h3>Muster-Widerrufsformular</h3>
<p class="small">(Wenn Sie den Vertrag widerrufen wollen, dann füllen Sie bitte dieses Formular aus und senden Sie es zurück.)</p>
<p class="small">An UMI Stuttgart GmbH, {C.STRASSE}, {C.PLZ} Stuttgart, E-Mail {C.MAIL_GUTSCHEIN}:<br>
Hiermit widerrufe(n) ich/wir (*) den von mir/uns (*) abgeschlossenen Vertrag über den Kauf des folgenden Wertgutscheins (Gutscheinnummer bzw. Betrag):<br>
Bestellt am (*):<br>Name des/der Verbraucher(s):<br>Anschrift des/der Verbraucher(s):<br>Unterschrift des/der Verbraucher(s) (nur bei Mitteilung auf Papier):<br>Datum:<br>(*) Unzutreffendes streichen.</p>
<p><a class="btn" href="{rel("widerruf/")}">Vertrag widerrufen</a></p>
<h2>Verkäufer</h2>
<p>UMI Stuttgart GmbH, {C.STRASSE}, {C.PLZ} Stuttgart · Telefon {tel()} · <a href="mailto:{C.MAIL_GUTSCHEIN}">{C.MAIL_GUTSCHEIN}</a></p>
</div></section>"""


# ------------------------------------------------------------ Startseite

def _start_alt():
    return f"""
<section class="hero hero-start">{bild('praxis-empfang-schild-gross.jpg', 'Schild Umweltmedizinisches Institut Stuttgart am Empfang', lazy=False)}<div class="wrap">
<span class="eyebrow nur-desktop">Umweltmedizinisches Institut Stuttgart · Privatpraxis und INUSpherese-Zentrum in Vaihingen</span>
<h1>Medizin, die nach Ursachen sucht. <em>Prävention für langfristige Gesundheit.</em></h1>
<p class="lead">UMI Stuttgart verbindet gründliche Diagnostik mit Verfahren, die es in der Region sonst kaum gibt. Für Menschen mit anhaltenden Beschwerden und für alle, die gesund bleiben wollen. Wir verbinden schulmedizinische Diagnostik mit Umweltmedizin, Apherese und Naturheilkunde.</p>
<div class="btns">{book()}{a('ueber-uns/', 'Team kennenlernen', 'btn ghost')}</div>
</div></section>

<section><div class="wrap"><div class="doors" style="margin-top:0">
<a class="door med" href="{a_rel('medizin/')}">{bild('arztgespraech.jpg', 'Ärztliches Gespräch am Schreibtisch')}<span class="line-name">UMI Medizin</span><h2>Ich habe Beschwerden</h2>
<p>Gründliche Abklärung, wenn die Werte normal sind und es Ihnen trotzdem nicht gut geht. Mit Apherese, Wärmetherapie und Naturheilkunde.</p><span class="go">Ursachen finden →</span></a>
<a class="door lon" href="{a_rel('longevity/')}">{bild('longevity-weite.jpg', 'Frau steht mit ausgebreiteten Armen in der Natur')}<span class="line-name">UMI Longevity</span><h2>Ich will gesund bleiben</h2>
<p>Messen, verstehen, gezielt etwas tun. Ärztlich, ohne Versprechen, mit einem Plan, der zu deinem Alltag passt.</p><span class="go">Wissen, wo du stehst →</span></a>
</div></div></section>

<section class="tight"><div class="wrap"><div class="banner">
<div><span class="eyebrow">Wertgutscheine ab 50 €</span><h2>Schenken Sie Zeit für Gesundheit.</h2>
<p style="margin:0">Einlösbar für alle Leistungen, drei Jahre gültig. Als PDF per E-Mail.</p></div>
<div>{a('gutscheine/', 'Gutschein wählen', 'btn')}</div></div></div></section>

<section class="tight"><div class="wrap"><div class="hint"><p><b>Immer müde, aber die Werte sind normal?</b> Der Energie-Kompass schaut genauer hin.</p>{a('energie-check/', 'Zum Energie-Kompass', 'btn ghost small')}</div></div></section>

<section class="tight bg-dark" id="umweltgifte"><div class="wrap">
<span class="eyebrow" style="color:var(--mist)">Umweltmedizin</span>
<p class="claim">Umweltgifte wie Mikroplastik, PFAS, Pestizide und Schwermetalle gehören nicht in unseren Körper: Sie stehen im Verdacht, viele moderne Zivilisationskrankheiten wie beispielsweise viele neurodegenerative Erkrankungen zu begünstigen.</p>
<div class="btns" style="margin-top:24px">{a('inuspherese-zentrum-stuttgart/#im-blut', 'Was die Studien zeigen', 'btn light')}{a('umweltmedizin/', 'Mehr zur Umweltmedizin', 'btn ghost light')}</div>
</div></section>

<section class="bg-white"><div class="wrap"><div class="split">
<div><span class="eyebrow">Apherese in Stuttgart</span><h2>INUSpherese und H.E.L.P.-Apherese</h2>
<p>Bei der Apherese wird das Blutplasma außerhalb des Körpers gefiltert, umgangssprachlich oft „Blutwäsche“ genannt. UMI Stuttgart bietet beide Verfahren an. Als zertifizierter INUS-Partner sind wir der einzige Anbieter der INUSpherese® im Raum Stuttgart.</p>
<p>Betreut werden Sie von einem Team mit langjähriger Dialyse-Erfahrung. Was sich aus Ihrem Plasma filtern ließ, zeigt auf Wunsch die Eluat-Analyse.</p>
<div class="btns">{a('inuspherese-zentrum-stuttgart/', 'Mehr zur Apherese', 'btn')}{a('kosten/', 'Was kostet das?', 'btn ghost')}</div></div>
<div class="svg-schema">{schema_svg()}</div></div></div></section>

{_start_aktuelles()}<section><div class="wrap"><span class="eyebrow">So arbeiten wir</span><h2>Zuhören, genau hinschauen, gemeinsam planen</h2>
<div class="grid g4" style="margin-top:28px">
<div class="card"><span class="tag">01</span>{icon('gespraech')}<h3>Gespräch</h3><p>Ausführlich, mit Zeit für Ihre Geschichte und Ihre Fragen.</p>{foto('praxis-sprechzimmer-1.jpg', 'Sprechzimmer der Praxis UMI Stuttgart')}</div>
<div class="card"><span class="tag">02</span>{icon('diagnostik')}<h3>Diagnostik</h3><p>Rund 500 Laborwerte, Untersuchung und Messungen, die über den Routine-Check hinausgehen.</p>{foto('labor-mikroskop.jpg', 'Mikroskop im Labor')}</div>
<div class="card"><span class="tag">03</span>{icon('plan')}<h3>Plan</h3><p>Ein schriftlicher Plan, auf Wunsch mit Kostenvoranschlag. Sie entscheiden in Ruhe.</p>{foto('aerztin-notizen.jpg', 'Ärztin notiert Werte auf einem Klemmbrett')}</div>
<div class="card"><span class="tag">04</span>{icon('begleitung')}<h3>Begleitung</h3><p>Therapie, Kontrolle und Folgetermine, mit festen Ansprechpartnerinnen.</p>{foto('infusion.jpg', 'Frau im Bademantel entspannt bei einer Infusion')}</div>
</div></div></section>

<section class="bg-white"><div class="wrap"><span class="eyebrow">Unser Team</span><h2>Ärztin, Heilpraktikerin und examinierte Krankenschwestern mit Apherese-Erfahrung</h2>
<div class="team" style="margin-top:28px">{start_team()}</div>
<p style="margin-top:20px">{a('ueber-uns/', 'Alle im Team kennenlernen')}</p></div></section>

<section class="tight"><div class="wrap"><div class="foto-band">
<img src="{a_img('fotos/praxis-empfang-schild.jpg')}" alt="Schild Umweltmedizinisches Institut Stuttgart am Empfang" loading="lazy" width="1200" height="800">
<img src="{a_img('fotos/praxis-inuspherese-raum.jpg')}" alt="Behandlungsraum für Apherese" loading="lazy" width="1200" height="800">
<img src="{a_img('fotos/praxis-flur.jpg')}" alt="Heller Flur mit Bildern" loading="lazy" width="1200" height="800"></div>
<p style="margin-top:16px">{a('praxis/', 'Unsere Räume ansehen')}</p></div></section>

<section><div class="wrap"><div class="split">
<div><span class="eyebrow">Ihr Besuch bei uns</span><h2>Mitten in Stuttgart-Vaihingen</h2>
<p>{C.STRASSE}<br>{C.PLZ} Stuttgart</p><p>{C.OEFFNUNGSZEITEN}</p>
<p>Telefon {tel()}<br>E-Mail <a href="mailto:{C.MAIL}">{C.MAIL}</a></p>
<div class="btns">{a('ihr-besuch/', 'Anfahrt und Ablauf', 'btn ghost')}{book()}</div></div>
<div>{foto('praxis-sprechzimmer-2.jpg', 'Sprechzimmer der Praxis')}<div class="box"><h3>Wir sind eine Privatpraxis</h3><p>Wir behandeln Privatversicherte, Beihilfeberechtigte und Selbstzahler. Zu den Kosten geben wir Ihnen vorab gern Auskunft, auf Wunsch auch als schriftlichen Kostenvoranschlag. Haben Sie Beschwerden oder gibt es einen medizinischen Anlass, erstatten private Krankenversicherungen viele unserer Diagnostik- und Check-up-Leistungen ganz oder teilweise, je nach Tarif.</p><p style="margin:0">{a('kosten/', 'Kosten und Erstattung')}</p></div></div>
</div></div></section>"""


def start():
    return _start_einfach() if einfach() else _start_alt()


def _start_einfach():
    """Vereinfachte Startseite (Website-Check 02.01.2027): Eingänge direkt unter dem Kopf, Gutschein-Block entfällt,
    Vorgespräch und Info-Abend als kleiner erster Schritt."""
    alt = _start_alt()
    i_doors = alt.index('<section><div class="wrap"><div class="doors"')
    i_banner = alt.index('<section class="tight"><div class="wrap"><div class="banner">')
    i_hint = alt.index('<section class="tight"><div class="wrap"><div class="hint">')
    kopf = alt[:i_doors].replace(
        '<p class="lead">UMI Stuttgart verbindet gründliche Diagnostik mit Verfahren, die es in der Region sonst kaum gibt. Für Menschen mit anhaltenden Beschwerden und für alle, die gesund bleiben wollen. Wir verbinden schulmedizinische Diagnostik mit Umweltmedizin, Apherese und Naturheilkunde.</p>',
        '<p class="lead">Gründliche Diagnostik und Verfahren, die es in der Region sonst kaum gibt: für Menschen mit anhaltenden Beschwerden und für alle, die gesund bleiben wollen.</p>', 1)
    kopf = kopf.replace('<section class="hero hero-start">', '<section class="hero hero-start einfach">', 1)
    rest = alt[alt.index('</section>', i_hint) + len('</section>'):]  # Energie-Hinweis steckt jetzt in der Medizin-Tür

    def tuer(cls, ziel, foto_, alt_, linie, h2, text, links, go):
        li = "".join(f"<li>{a(t, n)}</li>" for t, n in links)
        return (f'<div class="door {cls}">{foto_ and bild(foto_, alt_)}<span class="line-name">{linie}</span>'
                f'<h2>{a(ziel, h2)}</h2><p>{text}</p><ul class="door-links">{li}</ul>'
                f'<span class="go">{a(ziel, go)}</span></div>')
    tueren = f"""<section class="tight einfach-tueren"><div class="wrap"><div class="doors einfach" style="margin-top:0">
{tuer('med', 'medizin/', 'arztgespraech.jpg', 'Ärztliches Gespräch am Schreibtisch', 'UMI Medizin', 'Ich habe Beschwerden',
      'Gründliche Abklärung, wenn die Werte normal sind und es Ihnen trotzdem nicht gut geht.',
      [('long-covid-sprechstunde/', 'Long COVID und Beschwerden nach Infektionen'), ('energie-check/', 'Immer müde: Energie-Kompass'),
       ('inuspherese-zentrum-stuttgart/', 'INUSpherese (Blutwäsche)')], 'Alle Schwerpunkte in UMI Medizin →')}
{tuer('lon', 'longevity/', 'longevity-weite.jpg', 'Frau steht mit ausgebreiteten Armen in der Natur', 'UMI Longevity', 'Ich will gesund bleiben',
      'Messen, verstehen, gezielt etwas tun. Ärztlich, ohne Versprechen.',
      [('longevity/check/', 'Longevity-Check-up: Longevity Kompass'), ('longevity/infusionen/', 'Infusionsmenü'),
       ('longevity/nad-infusion/', 'NAD+-Infusion')], 'Alles zu UMI Longevity →')}
</div>
<div class="hint" style="margin-top:20px"><p><b>Unsicher, was zu Ihnen passt?</b> Im kurzen Vorgespräch klären wir, ob und wie wir Ihnen weiterhelfen können.</p>{book('Vorgespräch buchen', url=dtermin('integrativ'), cls='btn ghost small')}</div>
</div></section>
"""
    # CoCo 02.01.2027: Gutschein-Block nicht entfernen, sondern weiter unten (vor „Ihr Besuch bei uns“)
    banner = alt[i_banner:alt.index('</section>', i_banner) + len('</section>')]
    k = rest.rindex('<section><div class="wrap"><div class="split">')
    rest = rest[:k] + banner + "\n\n" + rest[k:]
    return kopf + tueren + rest


def _start_aktuelles():
    # ENTWURF 20.12.2026, NUR VORSCHAU: neueste Meldungen aus „Aktuelles“
    import rahmen as _r
    if _r.LIVE:
        return ""
    import seiten_entwurf_mecfs
    return _r.nur_de(seiten_entwurf_mecfs.startseite_aktuelles())


def a_rel(t):
    from rahmen import rel
    return rel(t)


def start_team():
    people = [("Namrata Kafle", "Ärztliche Leitung, Innere Medizin", "team-namrata-kafle.jpg"),
              ("Aurelia Bürgler", "Heilpraktikerin", "team-aurelia-buergler.jpg"),
              ("Michaela Gusic", "Leitung INUSpherese-Zentrum", "team-michaela-gusic.jpg"),
              ("Evelyn Gentsch", "Examinierte Kinderkrankenschwester, Phytopraktikerin", "team-evelyn-gentsch.jpg")]
    return "".join(f"""<div class="person"><div class="ph"><img src="{a_img(i)}" alt="{n}, {r}" loading="lazy" width="480" height="720"></div><div class="tx"><h3>{n}</h3><p>{r}</p></div></div>""" for n, r, i in people)


def schema_svg(help=False):
    return kreislauf(help)


# ------------------------------------------------------------ Kosten

def kosten():
    fh, fld = faq([
        ("Was kostet eine Blutwäsche (Apherese)?",
         f"INUSpherese nach GOÄ: Aufklärungsgespräch nur vor der ersten Behandlung {price('inus_aufklaerung')}, jede Behandlung {price('apherese_sitzung')} inklusive Begleitinfusion. Auf Wunsch erhalten Sie vorab einen Kostenvoranschlag."),
        ("Übernimmt meine private Krankenversicherung die Kosten?",
         "Das hängt von Ihrem Tarif und vom Anlass ab. Auch bei Behandlungen wegen einer Erkrankung übernehmen Versicherer und Beihilfe häufig einen Teil. Wir rechnen nach der GOÄ ab, Ihre Rechnung können Sie also direkt einreichen. Gern beraten wir Sie dazu im ersten Gespräch. Für die Anfrage bei Ihrer Versicherung erstellen wir Ihnen auf Wunsch einen Kostenvoranschlag."),
        ("Behandeln Sie gesetzlich Versicherte?",
         "Ja, als Selbstzahler. Wir sind eine Privatpraxis und rechnen nicht mit der gesetzlichen Krankenkasse ab."),
        ("Warum steht „voraussichtlich“ vor den Preisen?",
         "Ärztliche Leistungen müssen nach der GOÄ abgerechnet werden. Der genaue Betrag ergibt sich aus den tatsächlich erbrachten Leistungen. Unsere Preise beschreiben, was ein Paket in der Regel kostet."),
    ] + ([
        ("Bekomme ich die Rechnung auch in einer anderen Sprache?",
         "Die Rechnung ist normalerweise auf Deutsch. Auf ausdrücklichen Wunsch stellen wir Rechnungen auch in anderen Sprachen aus, zum Beispiel auf Englisch. Sagen Sie uns das bitte vor der Behandlung."),
    ] if ausland_neu() else []) + [
        ("Gibt es Rabatte?",
         "Nein. Ärztinnen und Ärzte dürfen keine Rabatte auf Behandlungen geben. Erhalten Sie dieselbe Infusion innerhalb von 4 Wochen erneut, kostet sie etwas weniger, weil das ärztliche Gespräch nach der GOÄ dann nicht noch einmal berechnet wird."),
    ])
    if einfach():
        fh = fh.replace('<section class="faq bg-paper">', '<section class="faq bg-paper" id="fragen">', 1)
    body = f"""{hero('Kosten und Erstattung', 'Was kostet eine Behandlung bei UMI Stuttgart?',
    'Wir sind eine Privatpraxis und rechnen nach der Gebührenordnung für Ärzte (GOÄ) ab. Fragen Sie uns gern vorab nach den Kosten, wir geben Ihnen transparent Auskunft. Auf Wunsch erhalten Sie einen schriftlichen Kostenvoranschlag. Haben Sie Beschwerden oder gibt es einen medizinischen Anlass, erstatten private Krankenversicherungen viele unserer Diagnostik- und Check-up-Leistungen ganz oder teilweise, je nach Tarif.',
    book('Vorgespräch buchen', url=dtermin('inus_beratung')) + tel('btn ghost', 'Anrufen'))}
{_kosten_sprung()}{__import__("seiten_pakete").preisuebersicht()}
<section><div class="wrap"><div class="grid g3">
<div class="box"><h3>Kostenvoranschlag auf Wunsch</h3><p>Fragen Sie uns vor der Behandlung, was sie voraussichtlich kostet. Wir geben Ihnen transparent Auskunft. Wenn Sie es schriftlich möchten, zum Beispiel für Ihre Versicherung, erstellen wir Ihnen einen Kostenvoranschlag.</p></div>
<div class="box"><h3>Hilfe beim Erstattungsantrag</h3><p>Für Ihre private Krankenversicherung oder Beihilfe stellen wir die nötigen Unterlagen zusammen und erklären, was Sie einreichen.</p></div>
<div class="box"><h3>Gesetzlich versichert?</h3><p>Sie sind als Selbstzahler herzlich willkommen. Wir beraten Sie vorher offen zu den Kosten.</p></div>
</div></div></section>{besuch_ausland()}
{fh}"""
    return body, [fld]


def _kosten_sprung():
    """Sprungleiste oben auf der Kosten-Seite (Website-Check 02.01.2027). Reihenfolge der Preise bleibt (CoCo: INUS-Preis bleibt unten)."""
    if not einfach():
        return ""
    ziele = [("#laborprofile", "UMI Laborprofile"), ("#checkups", "UMI Check-ups"), ("#infusionen", "Infusionen"),
             ("#therapien", "Therapien"), ("#behandlungspakete", "Behandlungspakete"), ("#fragen", "Fragen und Antworten")]
    li = "".join(f'<a class="sprung-link" href="{z}">{t}</a>' for z, t in ziele)
    return f'<section class="tight sprung"><div class="wrap narrow"><nav class="sprungleiste" aria-label="Inhalt">{li}</nav></div></section>\n'


# ------------------------------------------------------------ Termin und Kontakt

def termin():
    return f"""{hero('Termin und Kontakt', 'Termin vereinbaren',
    'Am schnellsten online über Doctolib. Sie erreichen uns auch telefonisch oder per E-Mail, wir melden uns schnellstmöglich zurück.',
    book('Online buchen bei Doctolib') + tel('btn ghost', 'Anrufen: ' + C.TEL))}
<section class="bg-white"><div class="wrap"><div class="grid g3">
<div class="box"><h3>Online</h3><p>Termine für Erstgespräch, Longevity-Gespräch, Vorgespräch und Folgetermine buchen Sie rund um die Uhr über Doctolib. Auch für Angehörige.</p>{book('Zu Doctolib', 'btn small')}</div>
<div class="box"><h3>Telefon</h3><p>{tel()}<br>{C.OEFFNUNGSZEITEN}</p><p class="small muted">Fax {C.FAX}</p></div>
<div class="box"><h3>E-Mail</h3><p><a href="mailto:{C.MAIL}">{C.MAIL}</a></p><p class="small muted">Bitte schicken Sie uns keine Befunde unverschlüsselt per E-Mail. Bringen Sie sie gern zum Termin mit.</p></div>
</div></div></section>
<section><div class="wrap"><div class="split">
<div><h2>Noch unsicher, was passt?</h2><p>Im <b>Vorgespräch</b> klären wir, ob und wie wir Ihnen weiterhelfen können. Für Patientinnen und Patienten, die außerhalb Baden-Württembergs wohnen, ist es auch am Telefon oder per Video möglich.</p>
<p>Für Angehörige bieten wir ein eigenes <b>Angehörigengespräch</b> an.</p></div>
<div class="box"><h3>Adresse</h3><p>{C.NAME_LANG}<br>{C.STRASSE}<br>{C.PLZ} Stuttgart</p><p style="margin:0">{a('ihr-besuch/', 'Anfahrt, Parken und Ablauf')}</p></div>
</div></div></section>"""


def besuch_anfahrt():
    """Anfahrt (CoCo 01.01.2027: Parkplätze vor der Praxis, U-Bahn in der Nähe, Bus vor der Tür, Nähe zum Flughafen).
    Live erst mit config.AUSLAND["live"], bis dahin die alten Platzhalter."""
    if ausland_neu():
        import seiten_ausland
        return seiten_ausland.anfahrt_boxen()
    return """<div class="box"><h3>Mit Bus und Bahn</h3><p>Angaben zu Haltestelle und Fußweg folgen.</p></div>
<div class="box"><h3>Mit dem Auto</h3><p>Angaben zum Parken folgen.</p></div>"""


def besuch_ausland():
    """Hinweis auf die Seite für Patienten aus dem Ausland (deutsch und englisch, Entwurf 01.01.2027)."""
    if not ausland_neu():
        return ""
    return mit_seite("internationale-patienten", f"""<section class="tight"><div class="wrap"><div class="hint"><p><b>Sie reisen aus dem Ausland an?</b> Ablauf, Kosten und Anreise für Patientinnen und Patienten aus dem Ausland haben wir auf einer eigenen Seite zusammengefasst.</p>{a('internationale-patienten/', 'Patienten aus dem Ausland', 'btn ghost small')}</div></div></section>""")


def besuch():
    fh, fld = faq([
        ("Kann ich eine Begleitperson mitbringen?", "Ja, gern. Bei längeren Behandlungen wie der Apherese ist eine Begleitung für die Heimfahrt sinnvoll."),
        ("Darf ich nach der Behandlung selbst Auto fahren?", "Nach Apherese und Ganzkörperhyperthermie empfehlen wir, nicht selbst zu fahren. Wir besprechen das vorher mit Ihnen."),
        ("Was soll ich zum ersten Termin mitbringen?", "Vorbefunde, Arztbriefe, Laborwerte, eine Liste Ihrer Medikamente und Nahrungsergänzungen und, falls vorhanden, Ihren Gutschein."),
        ("Ist die Praxis barrierefrei?", "Bitte rufen Sie uns kurz an, dann besprechen wir, wie wir Ihren Besuch am besten vorbereiten."),
    ])
    body = f"""{hero('Ihr Besuch bei uns', 'Anfahrt, Parken und Ablauf',
    f'Sie finden uns in Stuttgart-Vaihingen, {C.STRASSE}. Patientinnen und Patienten kommen aus der ganzen Region Stuttgart und von weiter her zu uns.',
    book() + tel('btn ghost', 'Anrufen'))}
<section class="bg-white"><div class="wrap"><div class="grid {'g4' if ausland_neu() else 'g3'}">
<div class="box"><h3>Adresse</h3><p>{C.NAME_LANG}<br>{C.STRASSE}<br>{C.PLZ} Stuttgart</p><p><a href="{C.GOOGLE_PROFIL.replace('&', '&amp;')}" rel="noopener" target="_blank">In Google Maps öffnen</a></p></div>
{besuch_anfahrt()}
</div></div></section>{besuch_ausland()}
<section><div class="wrap"><div class="split">
<div><h2>So läuft Ihr erster Termin</h2>{schritte([
    ('Ankommen', ' Am Empfang nehmen wir Ihre Daten auf. Bitte kommen Sie etwa 10 Minuten früher.'),
    ('Gespräch', ' Ausführliche Anamnese und Untersuchung mit unserer Ärztin.'),
    ('Diagnostik', ' Blutabnahme und Messungen, je nach Anlass gleich am selben Tag.'),
    ('Plan', ' Sie bekommen einen Vorschlag, auf Wunsch mit Kostenvoranschlag, und entscheiden in Ruhe.'),
])}</div>
<div><h2>Am Behandlungstag</h2><p>Für Apherese, Ganzkörperhyperthermie und Infusionen planen Sie bitte genug Zeit ein. Eine Apherese dauert etwa zwei bis drei Stunden, eine Ganzkörperhyperthermie mit Ruhephase etwa zwei Stunden. Trinken Sie vorher ausreichend und essen Sie leicht.</p>
<p>Wer von weiter her anreist, bekommt von uns gern Hinweise zur Übernachtung in der Nähe.</p></div>
</div></div></section>
{fh}"""
    return body, [fld]


# ------------------------------------------------------------ Team

TEAM = [
    ("Ärztliche Leitung", [
        # 23.12.2026 nach Nams Angaben (CoCo OK): ohne Facharzttitel, Werdegang neueste Station zuerst
        ("Namrata Kafle", "Ärztin, Innere Medizin", "team-namrata-kafle.jpg",
         ["seit Februar 2026 Ärztliche Leitung", "seit Oktober 2024 bei UMI Stuttgart",
          "2023 bis 2024 Assistenzärztin auf der Intensivstation, Filderklinik",
          "2023 Ärztin in der Zentralen Notaufnahme, Klinikum Heidenheim",
          "2022 bis 2023 Assistenzärztin Innere Medizin und Endokrinologie, RKH Bietigheim-Bissingen",
          "2019 Approbation in Deutschland", "2017 bis 2022 Assistenzärztin Innere Medizin, AMEOS Klinikum",
          "2017 Berufserlaubnis Sachsen-Anhalt", "2011 MBBS (Medizinstudium), Shahjalal University, Bangladesch"]),
    ]),
    ("Naturheilkunde", [
        ("Aurelia Bürgler", "Heilpraktikerin, Entspannungstherapeutin", "team-aurelia-buergler.jpg",
         ["2012 Entspannungstherapeutin, Stuttgart", "2015 Zulassung als Heilpraktikerin, Tübingen", "seit 2015 eigene Praxis",
          "2023 bis 2026 Therapeutin im Börner Lebenswerk, Tübingen"]),
    ]),
    ("INUSpherese-Zentrum und Pflege", [
        ("Michaela Gusic", "Leitung INUSpherese-Zentrum, examinierte Krankenschwester, Fachrichtung Nephrologie", "team-michaela-gusic.jpg",
         ["1998 examinierte Krankenschwester", "1998 Dialyse, Klinikum Stuttgart", "2017 Leitung Dialysestation, Klinikum Stuttgart",
          "seit 2021 zertifizierte Qualitätsmanagement-Beauftragte"]),
        ("Evelyn Gentsch", "Examinierte Kinderkrankenschwester, Phytopraktikerin", "team-evelyn-gentsch.jpg",
         ["1999 examinierte Kinderkrankenschwester", "2001 Kinderchirurgie, Schwäbisch Hall", "2004 Kinderdialyse, Universitätsklinikum Tübingen",
          "2019 Hausarztpraxis Herrenberg", "2025 Ausbildung Heilpflanzenkunde und Phytotherapie"]),
    ]),
    ("Verwaltung", [
        ("Bini Göller", "Praxismanagement, Dipl.-Betriebswirtin (FH)", "team-bini-goeller.jpg",
         ["2003 Dipl.-Betriebswirtin (FH), Reutlingen", "Vertrieb und Controlling bei Bosch und der Daimler AG",
          "2018 Sekretariatsleitung, Institut für Psychoanalyse der DPG Stuttgart"]),
    ]),
]


def _profil_link(name):
    # ENTWURF 20.12.2026, NUR VORSCHAU: Link auf die Profilseite (live und in Sprachfassungen leer)
    import seiten_entwurf_team
    return seiten_entwurf_team.profil_link(name)


def team():
    groups = []
    lds = []
    for g, people in TEAM:
        cards = []
        for name, role, img, cv in people:
            ini = "".join(w[0] for w in name.replace("Dr. med. ", "").split()[:2])
            ph = f'<img src="{a_img(img)}" alt="{name}, {role}" loading="lazy" width="480" height="720">' if img else ini
            # ENTWURF 23.12.2026 (CoCo): Werdegang neueste Station zuerst, NUR VORSCHAU bis CoCos OK
            # Werdegang wie gepflegt; Nam steht schon neueste Station zuerst (CoCo 23.12.). Übrige erst umstellen, wenn
            # CoCo die Jahre „seit … bei UMI“ kennt: dann seiten_entwurf_team.umi_eintrag(name) + reversed(cv)
            cv_s = cv
            det = ("<details><summary>Werdegang</summary>" + liste(cv_s, "") + "</details>") if cv else ""
            cards.append(f'<div class="person"><div class="ph">{ph}</div><div class="tx"><h3>{name}</h3><p>{role}</p>{det}{_profil_link(name)}</div></div>')
            if "Ärzt" in role or "Fachärztin" in role:
                lds.append({"@context": "https://schema.org", "@type": "Physician", "name": name,
                            "description": role, "worksFor": {"@type": "MedicalClinic", "name": "UMI Stuttgart"}})
        groups.append(f'<h2 style="margin-top:12px">{g}</h2><div class="team" style="margin:20px 0 48px">{"".join(cards)}</div>')
    body = f"""{hero('Umweltmedizinisches Institut Stuttgart · Privatpraxis und INUSpherese-Zentrum in Vaihingen', 'Über UMI Stuttgart',
    'Das Umweltmedizinische Institut Stuttgart, kurz UMI, ist seit 2023 eine Privatpraxis in Stuttgart-Vaihingen. Unser Ansatz: Wir fragen nicht nur, welche Beschwerden Sie haben, sondern auch, woher sie kommen können, etwa aus Umwelt, Ernährung, Stoffwechsel oder Lebensstil.',
    book() + a('praxis/', 'Unsere Räume', 'btn ghost'),
    extra='<p>Unter dem Dach von UMI Stuttgart arbeiten zwei Bereiche zusammen. <b>UMI Medizin</b> steht für ärztliche Diagnostik und Therapie, mit Schwerpunkten wie Innere Medizin, Umweltmedizin und Regenerationsverfahren. Dazu gehört unser INUSpherese®-Zentrum, eines der wenigen in der Region. <b>UMI Longevity</b> richtet sich an Menschen, die gesund sind und es bleiben möchten, mit Checks, Infusionen und Beratung.</p><p>Unser kleines Team aus Ärztin, examinierten Krankenschwestern und Praxismanagement nimmt sich Zeit für Sie. Wir arbeiten mit ausführlichen Gesprächen, moderner Labordiagnostik und Verfahren, die wir Ihnen offen und verständlich erklären.</p>')}
<section class="bg-white" id="team"><div class="wrap"><h2>Das Team von UMI Stuttgart</h2>
<p class="lead" style="max-width:760px">Ärztin, Heilpraktikerin und examinierte Krankenschwestern mit langjähriger Erfahrung in Dialyse und Apherese. Wir nehmen uns Zeit, hören zu und erklären, was wir tun.</p>{''.join(groups)}</div></section>
<section class="tight"><div class="wrap"><div class="hint"><p><b>Was Patientinnen und Patienten über uns sagen,</b> lesen Sie in unseren Bewertungen auf Google. Die Bewertungen stammen von Google-Nutzern, auf ihren Inhalt haben wir keinen Einfluss.</p><a class="btn ghost small" href="{C.GOOGLE_BEWERTUNGEN.replace('&', '&amp;')}" rel="noopener" target="_blank">Bewertungen auf Google</a></div></div></section>
<section><div class="wrap"><div class="hint"><p><b>Wir suchen Verstärkung</b> für Pflege und Ärzteteam.</p>{a('karriere-stellenangebote-jobs/', 'Zu den Stellen', 'btn ghost small')}</div></div></section>"""
    return body, lds


def praxis():
    rooms = [("praxis-empfang-schild.jpg", "Empfang", "Schild Umweltmedizinisches Institut Stuttgart am Empfang"),
             ("praxis-besprechung.jpg", "Patientenwartezimmer", "Patientenwartezimmer mit Stühlen und Tisch"),
             ("praxis-sprechzimmer-1.jpg", "Sprechzimmer", "Helles Sprechzimmer mit Schreibtisch, Besucherstühlen und Pflanze"),
             ("praxis-sprechzimmer-2.jpg", "Sprechzimmer", "Sprechzimmer mit Schreibtisch, Regal und Untersuchungsliege"),
             ("praxis-flur.jpg", "Flur", "Heller Flur mit Bildern und Sitzgelegenheiten"),
             ("praxis-inuspherese-raum.jpg", "Apherese-Raum", "Behandlungsraum mit Apherese-Geräten und Liegen"),
             ("praxis-hyperthermie-liege.jpg", "Hyperthermie", "Liege für die Ganzkörperhyperthermie")]
    tiles = "".join(f'<figure><img src="{a_img("fotos/" + f)}" alt="{alt}" loading="lazy" width="1200" height="800"><figcaption>{r}</figcaption></figure>' for f, r, alt in rooms)
    return f"""{hero('Unsere Räume', 'Ruhige Räume für Gespräch und Behandlung',
    'Unsere Praxis in Stuttgart-Vaihingen hat eigene Räume für Gespräche, Infusionen, Wärmetherapie und Apherese. Hier ein erster Eindruck.',
    a('ihr-besuch/', 'Ihr Besuch bei uns', 'btn') + book('Termin buchen', 'btn ghost'))}
<section class="bg-white"><div class="wrap"><div class="foto-grid">{tiles}</div></div></section>"""


def karriere():
    jobs = [
        ("Dialyse- oder Apheresefachkraft (m/w/d)", "Voll- oder Teilzeit",
         "Sie betreuen Patientinnen und Patienten bei INUSpherese und H.E.L.P.-Apherese. Sie bringen eine Ausbildung in der Krankenpflege mit, idealerweise Erfahrung in der Dialyse. Wir bieten geregelte Arbeitszeiten ohne klassische Klinikdienste."),
        ("Ärztin oder Arzt (m/w/d) mit Interesse an Umweltmedizin und ganzheitlicher Medizin", "Voll- oder Teilzeit",
         "Sie haben eine Approbation und möchten Patientinnen und Patienten gründlich und mit Zeit betreuen. Wir behandeln Privatversicherte und Selbstzahler."),
        ("Assistenz- oder Fachärztin, -arzt als regelmäßige Vertretung (m/w/d)", "angestellt oder auf Honorarbasis",
         "Vertretung bei Urlaub, Fortbildung und Krankheit in unserer Praxis in Stuttgart-Vaihingen. Eine Einarbeitung in die INUSpherese ist inklusive."),
        ("Ärztin oder Arzt im Ruhestand als regelmäßige Vertretung (m/w/d)", "auf Honorarbasis",
         "Wie oben, für erfahrene Kolleginnen und Kollegen, die weiter in einem kleinen Team arbeiten möchten."),
    ]
    cards = "".join(f'<div class="card"><span class="tag">{t}</span><h3>{n}</h3><p>{d}</p></div>' for n, t, d in jobs)
    return f"""{hero('Karriere', 'Werden Sie Teil unseres Teams',
    'Gestalten Sie mit uns Medizin, die den Menschen in den Mittelpunkt stellt. Ein kleines Team, eine besondere Therapie und Zeit für Patientinnen und Patienten.',
    f'<a class="btn" href="mailto:{C.MAIL_BEWERBUNG}">Jetzt bewerben</a>')}
<section class="bg-white"><div class="wrap"><div class="grid g2">{cards}</div>
<p style="margin-top:24px">Bewerbungen bitte per E-Mail an <a href="mailto:{C.MAIL_BEWERBUNG}">{C.MAIL_BEWERBUNG}</a>.</p></div></section>"""


# ------------------------------------------------------------ Rechtliches

def impressum():
    return f"""<section><div class="wrap narrow legal-text">{{{{CRUMBS}}}}
<h1>Impressum</h1>
<h2>Angaben gemäß § 5 DDG</h2>
<p>UMI Stuttgart GmbH<br>Umweltmedizinisches Institut Stuttgart<br>{C.STRASSE}<br>{C.PLZ} Stuttgart</p>
<p>Handelsregister: HRB 788067, Amtsgericht Stuttgart<br>Umsatzsteuer-Identifikationsnummer: DE359171405</p>
<p>Vertreten durch die Geschäftsführung: Andreas Braig, Bettina Fetzer, Dirk Fetzer</p>
<h2>Kontakt</h2>
<p>Telefon: {tel()}<br>Fax: {C.FAX}<br>E-Mail: <a href="mailto:{C.MAIL}">{C.MAIL}</a></p>
<h2>Ärztliche Leitung</h2>
<p>Namrata Kafle, Ärztin</p>
<h2>Berufsrechtliche Angaben</h2>
<p>Gesetzliche Berufsbezeichnung: Ärztin bzw. Arzt, verliehen in der Bundesrepublik Deutschland.<br>
Zuständige Kammer: Landesärztekammer Baden-Württemberg, Jahnstraße 40, 70597 Stuttgart, <a href="https://www.aerztekammer-bw.de" rel="noopener" target="_blank">www.aerztekammer-bw.de</a></p>
<p>Es gelten die Berufsordnung der Landesärztekammer Baden-Württemberg, das Heilberufe-Kammergesetz Baden-Württemberg und die Gebührenordnung für Ärzte (GOÄ). Die Regelungen sind über die Website der Landesärztekammer abrufbar.</p>
<p>Heilpraktikerin: Aurelia Bürgler. Berufsbezeichnung Heilpraktikerin, Erlaubnis nach dem Heilpraktikergesetz. Abrechnung nach dem Gebührenverzeichnis für Heilpraktiker (GebüH).</p>
<h2>Berufshaftpflichtversicherung</h2>
<p>Allianz, Reutlingen. Räumlicher Geltungsbereich: Deutschland.</p>
<h2>Verantwortlich für den Inhalt</h2>
<p>Andreas Braig, UMI Stuttgart GmbH, {C.STRASSE}, {C.PLZ} Stuttgart</p>
<h2>Verbraucherstreitbeilegung</h2>
<p>Wir sind nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
<h2>Haftung für Inhalte und Links</h2>
<p>Wir erstellen die Inhalte dieser Website mit Sorgfalt. Sie ersetzen keine ärztliche Beratung. Für Inhalte externer Websites, auf die wir verlinken, sind deren Betreiber verantwortlich. Werden uns Rechtsverletzungen bekannt, entfernen wir solche Links umgehend.</p>
<h2>Urheberrecht</h2>
<p>Texte, Bilder und Gestaltung dieser Website unterliegen dem Urheberrecht. Eine Verwendung außerhalb der Grenzen des Urheberrechts bedarf unserer Zustimmung.</p>
</div></section>"""


def datenschutz_cookies():
    """Abschnitt 3 der Datenschutzerklärung. Hängt an der Tag-Manager-ID (config.py GTM_ID):
    ohne ID der bisherige Satz, mit ID der Text zu Banner, Tag Manager, GA4 und Google Ads.
    So kann das Tracking nie ohne passenden Datenschutztext live gehen."""
    import rahmen
    if not rahmen.GTM_ID:
        return """<h2>3. Cookies und Analyse</h2>
<p>Diese Website setzt keine Cookies und verwendet keine Analyse- oder Werbewerkzeuge. Schriften werden von unserem eigenen Server geladen.</p>"""
    return f"""<h2 id="cookies">3. Cookies, Statistik und Anzeigenmessung</h2>
<h3>3.1 Ihre Einwilligung</h3>
<p>Statistik- und Marketingdienste nutzen wir nur, wenn Sie über unseren Hinweis „Cookies und Statistik“ eingewilligt haben (§ 25 Abs. 1 TDDDG, Art. 6 Abs. 1 lit. a DSGVO). Ohne Einwilligung lädt die Website keine Inhalte von Google. Schriften werden von unserem eigenen Server geladen.</p>
<p>Ihre Auswahl speichern wir im lokalen Speicher Ihres Browsers (Auswahl, Fassung des Hinweises und Datum). Das ist technisch notwendig, damit wir Ihre Entscheidung beachten können (§ 25 Abs. 2 Nr. 2 TDDDG). Nach 12 Monaten oder wenn sich Zwecke oder eingesetzte Dienste ändern, fragen wir erneut. Sie können Ihre Einwilligung jederzeit mit Wirkung für die Zukunft ändern oder widerrufen: über den Link „Cookie-Einstellungen“ im Seitenfuß. Beim Widerruf löschen wir die Google-Cookies dieser Website (_ga, _gid, _gcl) in Ihrem Browser. Haben Sie in Statistik oder Marketing eingewilligt, speichern wir nach einem Gutscheinkauf außerdem eine gekürzte Prüfsumme der Kaufkennung mit Datum, damit der Kauf nicht doppelt gezählt wird. Sie wird 30 Tage lang berücksichtigt.</p>
<h3>3.2 Google Tag Manager</h3>
<p>Nach Ihrer Einwilligung laden wir den Google Tag Manager der Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland („Google“). Er steuert, welche der unten genannten Dienste geladen werden, und setzt selbst keine Cookies. Dabei wird Ihre IP-Adresse an Google übermittelt.</p>
<h3>3.3 Statistik mit Google Analytics</h3>
<p>Nur mit Ihrer Einwilligung in „Statistik“. Wir möchten verstehen, wie unsere Website genutzt wird, zum Beispiel welche Seiten aufgerufen werden und ob ein Terminlink, eine Telefonnummer oder eine E-Mail-Adresse angeklickt wird. Google Analytics setzt dazu Cookies (_ga und _ga_ mit Kennung, Speicherdauer bis zu 2 Jahre) und verarbeitet Angaben zu Gerät und Browser, den ungefähren Standort und Ihre Nutzung der Website. Die IP-Adresse speichert Google Analytics nach Angaben von Google nicht. Google Signals nutzen wir nicht. Die Daten werden nach {C.GA4_AUFBEWAHRUNG_MONATE} Monaten gelöscht. Außer dem gewählten Gutscheinbetrag übermitteln wir keine Eingaben aus Formularen.</p>
<h3>3.4 Anzeigenmessung mit Google Ads</h3>
<p>Nur mit Ihrer Einwilligung in „Marketing“. Wir schalten Anzeigen bei Google und messen, ob eine Anzeige zu einem Besuch, einem Klick auf einen Terminlink oder eine Telefonnummer oder zu einem Gutscheinkauf geführt hat. Dazu setzt Google Cookies (zum Beispiel _gcl_au, Speicherdauer bis zu 90 Tage). Personalisierte Werbung und Remarketing nutzen wir nicht.</p>
<h3>3.5 Google Consent Mode</h3>
<p>Wir nutzen den Consent Mode von Google. Er teilt den Google-Diensten mit, ob und wofür Sie eingewilligt haben, damit sie sich danach richten.</p>
<h3>3.6 Verantwortung und Übermittlung in die USA</h3>
<p>Für Google Analytics verarbeitet Google die Daten in unserem Auftrag (Art. 28 DSGVO). Für die Anzeigenmessung mit Google Ads ist Google zum Teil selbst verantwortlich; dafür gelten die Datenschutzbedingungen von Google Ads. Google kann Daten an die Google LLC in den USA übermitteln. Die Google LLC ist nach dem EU-US Data Privacy Framework zertifiziert. Für diese Übermittlungen besteht ein Angemessenheitsbeschluss der EU-Kommission (Art. 45 DSGVO). Mehr dazu: <a href="https://policies.google.com/privacy?hl=de" rel="noopener" target="_blank">Datenschutzerklärung von Google</a>.</p>"""


def datenschutz_formulare():
    """Abschnitte zu Info-Abend-Anmeldung und Newsletter (27.12.2026). Erscheinen nur, wenn das jeweilige Formular aktiv ist."""
    import formulare
    t = ""
    if formulare.infoabend_formular_aktiv():
        t += """<h3 id="formulare">4.1 Anmeldung zu Veranstaltungen (Info-Abend)</h3>
<p>Für die Anmeldung zu unserem Info-Abend fragen wir Vorname, Nachname, Telefonnummer, E-Mail-Adresse und die Zahl der Teilnehmenden ab. Wir brauchen diese Angaben, um die Plätze zu planen und Sie bei Änderungen erreichen zu können (Art. 6 Abs. 1 lit. b DSGVO). Das Formular schickt Ihre Angaben per E-Mail an unsere Praxis und Ihnen eine Bestätigung; auf dem Webserver wird nichts gespeichert. Wir löschen die Anmeldung spätestens drei Monate nach der Veranstaltung, sofern keine weitere Beziehung zu Ihnen besteht.</p>
"""
    if formulare.newsletter_aktiv():
        t += f"""<h3 id="newsletter">4.2 Newsletter</h3>
<p>Wenn Sie unseren Newsletter bestellen, verarbeiten wir Ihre E-Mail-Adresse und freiwillig Ihren Namen auf Grundlage Ihrer Einwilligung (Art. 6 Abs. 1 lit. a DSGVO). Wir nutzen das Double-Opt-in-Verfahren: Sie erhalten eine E-Mail mit einem Bestätigungslink, erst nach dem Klick sind Sie angemeldet. Zum Nachweis Ihrer Einwilligung speichern wir den Zeitpunkt der Anmeldung und der Bestätigung, die IP-Adresse beim Bestätigen und die Fassung des Einwilligungstextes. Unbestätigte Anmeldungen speichern wir nicht.</p>
<p>Wir verschicken den Newsletter selbst über unser E-Mail-Postfach bei Host Europe, ohne externen Versanddienst, und werten weder Öffnungen noch Klicks aus. Sie können Ihre Einwilligung jederzeit widerrufen: über den Link in jedem Newsletter, auf der Seite {a('newsletter/#abmelden', 'Newsletter abbestellen')} oder mit einer kurzen Antwort „Abmelden“. Nach der Abmeldung behalten wir nur Ihre E-Mail-Adresse und das Datum der Abmeldung, damit wir Ihnen nicht versehentlich wieder schreiben (Art. 6 Abs. 1 lit. c und f DSGVO).</p>
"""
    return t


def datenschutz():
    return f"""<section><div class="wrap narrow legal-text">{{{{CRUMBS}}}}
<h1>Datenschutzerklärung</h1>
<p class="muted small">Stand: Dezember 2026</p>
<h2>1. Verantwortlich</h2>
<p>UMI Stuttgart GmbH, {C.STRASSE}, {C.PLZ} Stuttgart, Telefon {tel()}, E-Mail <a href="mailto:{C.MAIL}">{C.MAIL}</a>.</p>
<h2>2. Aufruf der Website</h2>
<p>Beim Aufruf speichert unser Hosting-Anbieter (Host Europe GmbH) technisch notwendige Daten in Server-Protokollen: IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, Browser und Betriebssystem. Das dient dem sicheren Betrieb der Website (Art. 6 Abs. 1 lit. f DSGVO). Die Protokolle werden nach kurzer Zeit gelöscht. Mit dem Anbieter besteht ein Vertrag zur Auftragsverarbeitung.</p>
{datenschutz_cookies()}
<h2>4. Kontakt per Telefon und E-Mail</h2>
<p>Wenn Sie uns anrufen oder schreiben, verarbeiten wir Ihre Angaben, um Ihre Anfrage zu beantworten (Art. 6 Abs. 1 lit. b DSGVO, bei Gesundheitsdaten Art. 9 Abs. 2 lit. h DSGVO). Bitte senden Sie uns keine Befunde unverschlüsselt per E-Mail.</p>
{datenschutz_formulare()}<h2>5. Terminbuchung über Doctolib</h2>
<p>Für die Online-Terminbuchung verlinken wir auf Doctolib. Erst wenn Sie den Link anklicken, verlassen Sie unsere Website. Für die Verarbeitung dort gilt die Datenschutzerklärung von Doctolib.</p>
<h2>6. Gutscheinkauf</h2>
<p>Für den Online-Kauf von Gutscheinen leiten wir Sie auf eine Zahlungsseite von Stripe weiter (Stripe Payments Europe Ltd., 1 Grand Canal Street Lower, Dublin, Irland). Dort geben Sie Ihre E-Mail-Adresse, Zahlungsdaten und freiwillig den Namen der beschenkten Person und einen Grußtext an. Stripe verarbeitet die Zahlung, wir erhalten Name, E-Mail-Adresse, Betrag und Ihre Angaben zum Gutschein, um ihn zu erstellen und zu versenden (Art. 6 Abs. 1 lit. b DSGVO). Rechnungsdaten bewahren wir nach den gesetzlichen Fristen auf (Art. 6 Abs. 1 lit. c DSGVO). Für die Verarbeitung bei Stripe gilt auch die Datenschutzerklärung von Stripe. Beim Gutscheinkauf fragen wir nicht nach Gesundheitsdaten.</p>
<h2>7. Links zu sozialen Netzwerken</h2>
<p>Wir verlinken auf unsere Seiten bei Instagram und Facebook. Es handelt sich um einfache Links, es werden keine Daten übertragen, bevor Sie sie anklicken.</p>
<h2>8. Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch sowie das Recht, sich bei einer Aufsichtsbehörde zu beschweren, zum Beispiel beim Landesbeauftragten für den Datenschutz und die Informationsfreiheit Baden-Württemberg.</p>
</div></section>"""


def nicht_gefunden():
    return f"""{hero('Seite nicht gefunden', 'Diese Seite gibt es nicht (mehr).',
    'Vielleicht ist sie umgezogen. Hier geht es weiter:',
    a('', 'Zur Startseite', 'btn') + a('medizin/', 'UMI Medizin', 'btn ghost') + a('longevity/', 'UMI Longevity', 'btn ghost') + a('gutscheine/', 'Gutscheine', 'btn ghost'))}"""


# Studienseite (Entwurf 09.12.2026, CoCo): nach Messwert gruppiert, ohne Krankheitsbezug (§ 12 HWG),
# Links nur auf PubMed, DOI, Zeitschrift oder Studienregister, nie auf Herstellerseiten.
STUDIEN = [
    ("Umweltstoffe: PFAS und Mikroplastik", "Ob sich Umweltstoffe, die an Eiweiße und Fette im Blut gebunden sind, mit Apherese-Verfahren verringern lassen, wird seit einigen Jahren untersucht.", [
        ("Bornstein SR u. a. · Brain Health 2026 · TU Dresden", "Experimentelle Studie mit 34 Personen, je zwei Doppelfiltrationen (INUSpherese®)",
         "PFAS im Blut nach zwei Sitzungen um bis zu 25 % niedriger (Teilgruppe mit 14 Personen). Polyethylen-Partikel bei 4 Personen niedriger gemessen.",
         "Kleine Teilgruppen, ohne Kontrollgruppe. Die Autoren arbeiten eng mit dem Verfahren.", "https://doi.org/10.61373/bh026a.0024"),
        ("Liu WS u. a. · Bioengineering 2023 · Taiwan", "Vorher-nachher-Studie zur Doppelfiltration (DFPP)",
         "Nach der Doppelfiltration waren PFOS, ein häufiger PFAS-Stoff, und Entzündungswerte im Blut niedriger.",
         "Ohne Kontrollgruppe. Unabhängig vom Hersteller der INUSpherese®.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9855020/"),
        ("Gasiorowski R u. a. · JAMA Network Open 2022 · Melbourne", "Randomisierte Studie mit 285 Feuerwehrleuten über 12 Monate",
         "Regelmäßige Plasmaspende alle sechs Wochen senkte die PFAS-Spiegel im Blut um rund 30 %, deutlich mehr als in der Kontrollgruppe.",
         "Anderes Verfahren (Plasmaspende), zeigt aber, dass sich PFAS über das Plasma verringern lassen.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8994130/"),
        ("Journal of Clinical Apheresis 2025", "Fallserie zur Doppelfiltration",
         "Im Filter (Eluat) fanden sich Schwermetalle, flüchtige organische Stoffe und weitere Umweltstoffe. Die Mengen schwankten stark.",
         "Kleine Fallzahl.", "https://doi.org/10.1002/jca.70060"),
        ("Scholkmann F, Gatti AM · Compounds 2022", "Fallbericht, eine Person",
         "Im Eluat einer Doppelfiltration wurden mit dem Elektronenmikroskop Mikro- und Nanopartikel nachgewiesen.",
         "Einzelfall, keine Aussage über die Menge im Körper.", "https://doi.org/10.3390/compounds2040030"),
        ("ClinicalTrials.gov NCT07658443 · laufend", "Registrierte Studie zur Doppelfiltration (DFPP)",
         "Untersucht, ob die Doppelfiltration Mikroplastik und PFAS im Blut verringert.",
         "Ergebnisse liegen noch nicht vor.", "https://clinicaltrials.gov/study/NCT07658443"),
    ]),
    ("Entzündungswerte und Gerinnungseiweiße", "Entzündungswerte wie CRP und Gerinnungseiweiße wie Fibrinogen sind große Moleküle und werden deshalb im Filter zurückgehalten.", [
        ("Bornstein SR u. a. · Brain Health 2026 · TU Dresden", "Experimentelle Studie mit 34 Personen, je zwei Doppelfiltrationen (INUSpherese®)",
         "CRP und Fibrinogen waren nach den Behandlungen niedriger.",
         "Ohne Kontrollgruppe, Messung kurz nach der Behandlung.", "https://doi.org/10.61373/bh026a.0024"),
        ("Studie 2025 · retrospektive Auswertung", "Doppelfiltration (DFPP), Auswertung vorhandener Behandlungsdaten",
         "Aus dem Blutbild berechnete Entzündungsindizes waren nach der Doppelfiltration niedriger.",
         "Rückblickende Auswertung, ohne Kontrollgruppe.", "https://pubmed.ncbi.nlm.nih.gov/41237811/"),
    ]),
    ("Blutfette und Lipoprotein(a)", "Die Lipoprotein-Apherese bei stark erhöhtem Lp(a) ist das am besten untersuchte Einsatzgebiet der Apherese.", [
        ("Bornstein SR u. a. · Brain Health 2026 · TU Dresden", "Experimentelle Studie mit 34 Personen, je zwei Doppelfiltrationen (INUSpherese®)",
         "LDL-Cholesterin und Lp(a) waren nach jeder Sitzung niedriger.",
         "Ohne Kontrollgruppe.", "https://doi.org/10.61373/bh026a.0024"),
        ("Klingel R u. a. (Pro(a)LiFe) · Clinical Research in Cardiology 2017", "Langzeitbeobachtung mit 170 Personen über fünf Jahre",
         "Lipoprotein-Apherese senkte Lp(a) je Sitzung um rund zwei Drittel. Schwere Herz-Kreislauf-Ereignisse gingen von 0,41 auf 0,06 pro Jahr zurück.",
         "Vorher-nachher-Vergleich ohne Kontrollgruppe, Lipoprotein-Apherese statt INUSpherese®.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5352778/"),
        ("Yin X u. a. · Thieme 2022", "Fachartikel zur Präzisionsmedizin in der Apherese",
         "Beschreibt, welche Blutfett- und Stoffwechselwerte bei der therapeutischen Apherese gemessen und gezielt gesenkt werden können.",
         "Übersicht, keine eigene Behandlungsstudie.", "https://doi.org/10.1055/a-1776-7943"),
        ("Connelly-Smith L u. a. · Journal of Clinical Apheresis 2023", "Leitlinie der American Society for Apheresis (ASFA)",
         "Bewertet für jedes Apherese-Verfahren und Einsatzgebiet, wie gut die Belege sind.",
         "Leitlinie, bewertet vor allem andere Apherese-Verfahren als die INUSpherese®.", "https://pubmed.ncbi.nlm.nih.gov/37017433/"),
    ]),
    ("Biologisches Altern: aktuelle Forschung", "Ob Apherese-Verfahren Werte beeinflussen, die mit dem Älterwerden zusammenhängen, ist ein junges Forschungsfeld. Ein Versprechen lässt sich daraus nicht ableiten.", [
        ("Buck Institute u. a. · Aging Cell 2025 · USA", "Randomisierte, verblindete Studie mit Vergleichsgruppe, 42 Teilnehmende",
         "Nach Plasmaaustausch zeigten mehrere epigenetische Messungen des biologischen Alters im Mittel niedrigere Werte als vorher.",
         "Anderes Verfahren (Plasmaaustausch gegen Albumin). Ob das die Gesundheit verbessert, ist offen.", "https://pubmed.ncbi.nlm.nih.gov/40424097/"),
        ("Studie 2025 · TU Dresden", "Vorher-nachher-Studie mit 12 Personen nach INUSpherese®",
         "Bestimmte Eiweiße, die mit dem Älterwerden in Verbindung gebracht werden, waren nach der Behandlung verändert.",
         "Sehr kleine Gruppe, ohne Kontrollgruppe.", "https://pubmed.ncbi.nlm.nih.gov/40233791/"),
    ]),
]
STUDIEN_HINTERGRUND = [
    ("Qian N u. a. · PNAS 2024", "In Flaschenwasser fanden sich mehr als 100.000 Plastikteilchen pro Liter, die meisten davon Nanoplastik.", "https://doi.org/10.1073/pnas.2300582121"),
    ("Yuan Z, Nag R, Cummins E · Science of the Total Environment 2022", "Übersicht, wie Mikroplastik aus Gewässern über Lebensmittel zum Menschen gelangt und welche gesundheitlichen Fragen das aufwirft.", "https://www.sciencedirect.com/science/article/pii/S0048969722008221"),
]


def studien():
    def ext(url, text):
        return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'
    gruppen = ""
    for titel, intro, items in STUDIEN:
        karten = "".join(f"""<div class="studie"><p class="studie-quelle">{q}</p><p class="studie-art">{art}</p>
<p><b>Ergebnis:</b> {erg}</p><p class="studie-grenze"><b>Grenzen:</b> {gr}</p><p class="studie-link">{ext(url, 'Zur Studie')}</p></div>""" for q, art, erg, gr, url in items)
        gruppen += f'<h2 style="margin-top:{48 if gruppen else 0}px">{titel}</h2><p style="max-width:760px">{intro}</p><div class="studien">{karten}</div>'
    hg = "".join(f'<li><b>{q}:</b> {t} {ext(u, "Zur Studie")}</li>' for q, t, u in STUDIEN_HINTERGRUND)
    return f"""{hero('Forschung · Apherese', 'Was Studien zeigen',
    'Die meisten Studien zur INUSpherese® und zu verwandten Apherese-Verfahren vergleichen Werte vor und nach der Behandlung. Wir haben sie nach Messwerten geordnet und bei jeder Studie dazugeschrieben, wo ihre Grenzen liegen. Ob ein Verfahren für Sie infrage kommt, klärt unsere Ärztin im persönlichen Gespräch.', '', 'med')}
<section class="bg-white"><div class="wrap">
{gruppen}
<h2 style="margin-top:48px">Hintergrund: Wie Mikroplastik in den Körper gelangt</h2>
<ul class="studien-hg">{hg}</ul>
<p class="small muted" style="margin-top:32px">Stand der Recherche: Dezember 2026. Die Links führen zu den Originalveröffentlichungen in Fachzeitschriften, bei PubMed oder im Studienregister. Diese Seite ersetzt keine ärztliche Beratung.</p>
</div></section>
<section class="tight"><div class="wrap"><div class="hint"><p><b>Fragen zur Studienlage?</b> Wir besprechen sie gern im Aufklärungsgespräch zur INUSpherese®.</p>{a('inuspherese-zentrum-stuttgart/', 'Zur INUSpherese®', 'btn ghost small')}</div></div></section>"""


PAGES = [
    Page("", "UMI Stuttgart – Privatpraxis für Umweltmedizin in Vaihingen",
         "UMI Stuttgart, Privatpraxis in Stuttgart-Vaihingen: Umweltmedizin, INUSpherese® (Blutwäsche), H.E.L.P., Labordiagnostik und Longevity. Preise vorab, Termin online.",
         start),
    Page("gutscheine", "Gesundheitsgutschein Stuttgart: Wertgutscheine · UMI",
         "Schenken Sie Zeit für Gesundheit: Wertgutscheine von UMI Stuttgart ab 50 €, für alle Leistungen, 3 Jahre gültig. Als PDF per E-Mail.",
         gutscheine, nav="gut", crumbs=[(None, "Gutscheine")]),
    Page("gutscheine/danke", "Vielen Dank für Ihren Gutscheinkauf · UMI Stuttgart",
         "Danke für Ihren Kauf eines Wertgutscheins von UMI Stuttgart.",
         gutschein_danke, nav="gut", crumbs=[("gutscheine/", "Gutscheine"), (None, "Danke")]),
    Page("gutscheine/wunschbetrag", "Gutschein mit Wunschbetrag · UMI Stuttgart",
         "Wertgutschein von UMI Stuttgart mit Wunschbetrag ab 50 €.",
         gutschein_wunschbetrag, nav="gut", crumbs=[("gutscheine/", "Gutscheine"), (None, "Wunschbetrag")]),
    Page("einloesen", "Gutschein einlösen · UMI Stuttgart",
         "So lösen Sie Ihren Wertgutschein von UMI Stuttgart ein: Termin buchen, Gutschein mitbringen, im ärztlichen Gespräch klären, was passt.",
         einloesen, nav="gut", crumbs=[("gutscheine/", "Gutscheine"), (None, "Einlösen")]),
    Page("widerruf", "Vertrag widerrufen · UMI Stuttgart",
         "Online gekauften Gutschein von UMI Stuttgart widerrufen: Formular mit Eingangsbestätigung, innerhalb von 14 Tagen ohne Angabe von Gründen.",
         widerruf, crumbs=[("gutscheine/", "Gutscheine"), (None, "Vertrag widerrufen")]),
    Page("gutscheinbedingungen", "Gutscheinbedingungen · UMI Stuttgart",
         "Bedingungen für Wertgutscheine von UMI Stuttgart: Gültigkeit, Einlösung, Restwert, Übertragbarkeit.",
         gutscheinbedingungen, crumbs=[("gutscheine/", "Gutscheine"), (None, "Bedingungen")]),
    Page("kosten", "Blutwäsche Kosten: ca. 2.575 € je Behandlung · UMI Stuttgart",
         "Was kostet eine Blutwäsche? INUSpherese® ca. 2.575 € je Behandlung, Aufklärung einmalig ca. 185 €. Alle Preise nach GOÄ vorab, Kostenvoranschlag auf Wunsch.",
         kosten, crumbs=[(None, "Kosten und Erstattung")]),
    Page("terminvereinbarung", "Termin vereinbaren · UMI Stuttgart",
         f"Termin bei UMI Stuttgart online über Doctolib buchen, telefonisch unter {C.TEL} oder per E-Mail. Vorgespräch bei Wohnort außerhalb Baden-Württembergs auch per Telefon oder Video.",
         termin, crumbs=[(None, "Termin und Kontakt")]),
    Page("ihr-besuch", "Ihr Besuch bei uns: Anfahrt und Ablauf · UMI Stuttgart",
         "Anfahrt, Parken und Ablauf Ihres Termins bei UMI Stuttgart in Stuttgart-Vaihingen. Was Sie mitbringen sollten und wie lange Behandlungen dauern.",
         besuch, crumbs=[(None, "Ihr Besuch bei uns")]),
    Page("ueber-uns", "Ärztin und Team · UMI Stuttgart-Vaihingen",
         "Das Team von UMI Stuttgart: Ärztin Namrata Kafle, Heilpraktikerin Aurelia Bürgler und examinierte Krankenschwestern mit Dialyse- und Apherese-Erfahrung.",
         team, nav="ueber", crumbs=[(None, "Über uns")]),
    Page("praxis", "Unsere Räume · UMI Stuttgart",
         "Eindrücke aus der Praxis von UMI Stuttgart in Stuttgart-Vaihingen: Empfang, Sprechzimmer, Behandlungszimmer, Infusionsraum, INUSpherese-Raum.",
         praxis, nav="ueber", crumbs=[("ueber-uns/", "Über uns"), (None, "Unsere Räume")]),
    Page("karriere-stellenangebote-jobs", "Karriere und Stellenangebote · UMI Stuttgart",
         "Jobs bei UMI Stuttgart: Apheresefachkraft, Ärztin oder Arzt, Vertretung. Kleines Team, geregelte Arbeitszeiten, Stuttgart-Vaihingen.",
         karriere, nav="ueber", crumbs=[("ueber-uns/", "Über uns"), (None, "Karriere")]),
    Page("impressum", "Impressum · UMI Stuttgart", "Impressum der UMI Stuttgart GmbH.", impressum,
         crumbs=[(None, "Impressum")]),
    Page("datenschutzerklaerung-umi-stuttgart-gmbh", "Datenschutz · UMI Stuttgart",
         "Datenschutzerklärung der UMI Stuttgart GmbH.", datenschutz, crumbs=[(None, "Datenschutz")]),
    Page("studien", "Was Studien zur Apherese zeigen · UMI Stuttgart",
         "Studien zur INUSpherese und zu verwandten Apherese-Verfahren, geordnet nach Messwerten: PFAS, Mikroplastik, Entzündungswerte, Blutfette, Lp(a). Mit Grenzen jeder Studie.",
         studien, line="med", crumbs=[("inuspherese-zentrum-stuttgart/", "INUSpherese"), (None, "Studien")]),
    Page("404", "Seite nicht gefunden · UMI Stuttgart", "Diese Seite gibt es nicht.", nicht_gefunden),
]
