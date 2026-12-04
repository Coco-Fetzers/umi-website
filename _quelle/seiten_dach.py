"""Seiten unter dem Dach UMI Stuttgart (Ansprache: Sie)."""
from rahmen import Page, a, book, shop, shop_aktiv, tel, faq, mark, price, LIVE
from bausteine import hero, liste, schritte, a_img
import config as C

GUTSCHEINE_G = [
    ("150 €", "Kleine Gesundheitspause", "Eine Pause nur für dich und deine Gesundheit."),
    ("300 €", "Zeit für deine Gesundheit", "Zeit, in Ruhe auf deine Gesundheit zu schauen."),
    ("450 €", "Gesundheit im Blick", "Wissen, wo du stehst, und was du selbst tun kannst."),
    ("ab 500 €", "Gesundheit nach Wunsch", "Ein Wert ganz nach deinem Wunsch."),
]
GUTSCHEINE_L = [
    ("150 €", "Insight"), ("300 €", "Atempause"), ("450 €", "Fokus"), ("ab 500 €", "Aufbruch"),
]


def voucher_cards(series="g"):
    out = []
    for i, item in enumerate(GUTSCHEINE_G if series == "g" else GUTSCHEINE_L, start=1):
        amount, name = item[0], item[1]
        line = item[2] if series == "g" else "Ein Geschenk an dein zukünftiges Ich."
        ring = mark("light" if i == 4 else "dach")
        wert = amount.replace("ab ", "").replace(" €", "")
        motiv = "gesundheit" if series == "g" else "longevity"
        out.append(f"""<div class="voucher-item"><div class="voucher v{i}" role="img" aria-label="Wertgutschein {amount}, {name}">
<div><div class="vname">{name}</div><div class="vline">{line}</div></div>
<div class="amount">{amount}</div>{ring}</div>
{shop(f"{amount} kaufen", "btn small", wert, motiv)}</div>""")
    return '<div class="vouchers">' + "".join(out) + "</div>"


# ------------------------------------------------------------ Gutscheine

def gutschein_danke():
    """Danke-Seite nach dem Stripe-Kauf (CoCo, 04.12.2026):
    1) 4 Sekunden Zahlungsbestätigung im Stil einer Checkout-Bestätigung (UMI-Name, kein Stripe-Branding),
    2) Danke-Seite, 3) Gutschein im Popup zum Drucken/als PDF, mit freiem Feld für die Gutscheinnummer (kommt per E-Mail)."""
    karte = f"""<div class="geschenkkarte" id="karte">
<div class="gk-kopf">{mark('dach')}<div><b>UMI Stuttgart</b><br><span class="small">Umweltmedizinisches Institut</span></div>
<div class="gk-wert"><span class="small">Wertgutschein</span><br><input id="gk-betrag" value="150" inputmode="numeric" autocomplete="off" aria-label="Betrag in Euro"><span id="gk-betrag-druck" class="gk-druckwert">150</span> €</div></div>
<h2 class="gk-titel" id="gk-titel">Zeit für Gesundheit.</h2>
<p class="gk-zeile" id="gk-zeile"></p>
<p class="gk-text">Einlösbar für alle Leistungen von UMI Stuttgart. Gültig bis 31.12.<span id="gk-jahr">2029</span>.</p>
<div class="gk-felder">
<p><label>Für:</label> <input aria-label="Für"></p>
<p><label>Von:</label> <input aria-label="Von"></p>
<p><label>Gutscheinnummer:</label> <input aria-label="Gutscheinnummer" placeholder="kommt per E-Mail"></p>
</div>
<p class="gk-fuss small">Gültig nur mit der Gutscheinnummer aus unserer E-Mail. Schulze-Delitzsch-Straße 38 · 70565 Stuttgart · {C.TEL} · umi-stuttgart.de</p>
</div>"""
    css = """<style>
.geschenkkarte{background:var(--white);border:2px solid var(--flax);border-radius:var(--radius);padding:30px 34px;aspect-ratio:1.414/1;display:flex;flex-direction:column;gap:8px}
.gk-kopf{display:flex;align-items:center;gap:12px}.gk-kopf svg{width:44px;height:44px}
.gk-wert{margin-left:auto;text-align:right;font-family:var(--serif);font-size:34px;font-weight:600;line-height:1.1}
.gk-wert .small{font-family:var(--sans);font-size:12px;font-weight:400;letter-spacing:.1em;text-transform:uppercase;color:var(--euca-deep)}
.gk-druckwert{display:none}
.gk-wert input.fehlt{background:#fff6d6;border-bottom:2px solid #c98a00;border-radius:4px}
.gk-wert input.fehlt::placeholder{color:#c98a00;font-size:.55em;font-family:var(--sans)}
.gk-pflicht{margin:0 0 12px;padding:10px 14px;border-radius:10px;background:#fff6d6;color:#6b4a00;font-size:15px}
.gk-pflicht[hidden]{display:none}
.gk-wert input{font:inherit;width:3.6ch;text-align:right;border:0;border-bottom:1px dashed var(--stone);background:none;color:inherit;padding:0}
.gk-titel{font-family:var(--serif);font-size:38px;margin:14px 0 0}
.gk-text{margin:0}
.gk-zeile{margin:0;font-style:italic;color:var(--muted)}.gk-zeile:empty{display:none}
.gk-felder{margin-top:auto}.gk-felder p{margin:6px 0;display:flex;gap:8px;align-items:baseline}
.gk-felder label{white-space:nowrap}
.gk-felder input{flex:1;min-width:0;font:inherit;border:0;border-bottom:1px solid var(--slate);background:none;padding:2px 0}
.gk-felder input::placeholder{color:#a9a39c;font-style:italic}
.gk-fuss{margin:6px 0 0;color:var(--muted);font-size:12px}
/* Popup */
.gk-dialog{border:0;border-radius:20px;padding:24px;max-width:680px;width:calc(100% - 24px);background:var(--shell);box-shadow:0 20px 60px rgba(0,0,0,.25)}
.gk-dialog::backdrop{background:rgba(62,69,77,.55)}
.gk-dialog-kopf{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px}
.gk-dialog-kopf h2{margin:0;font-size:22px}
.gk-zu{background:none;border:0;font-size:28px;line-height:1;cursor:pointer;color:var(--slate);padding:4px 8px}
.gk-dialog .btns{margin-top:16px}
.gk-dialog .hinweis{margin:10px 0 0}
@media (max-width:600px){.geschenkkarte{padding:18px;aspect-ratio:auto}.gk-titel{font-size:28px}.gk-wert{font-size:26px}}
/* Bestätigung im Stil einer Checkout-Seite */
.zahlung-ok{position:fixed;inset:0;z-index:999;background:#fff;display:flex;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#1a1f36;transition:opacity .5s}
.zahlung-ok.weg{opacity:0;pointer-events:none}
.zok-links{flex:1;background:#f6f9fc;display:flex;justify-content:flex-end;padding:72px 64px;border-right:1px solid #e3e8ee}
.zok-links>div{width:100%;max-width:380px}
.zok-haendler{display:flex;align-items:center;gap:10px;font-weight:600;font-size:15px}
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
 @page{size:A5 landscape;margin:10mm}
 body>*:not(main),main>*:not(.gk-dialog),.zahlung-ok,.gk-dialog-kopf,.gk-dialog .btns,.gk-dialog .hinweis{display:none!important}
 .gk-dialog{display:block!important;position:static;max-height:none;height:auto;overflow:visible;border:0;padding:0;margin:0;max-width:none;width:100%;box-shadow:none;background:none}
 .geschenkkarte{width:100%;aspect-ratio:auto;height:118mm;box-sizing:border-box;padding:8mm 11mm;border:1px solid #ccc;break-inside:avoid}
 .geschenkkarte input{outline:none!important;box-shadow:none!important}
 .gk-wert input{display:none!important}
 .gk-druckwert{display:inline}
 .gk-pflicht{display:none!important}
 .gk-felder input::placeholder{color:transparent}
}
</style>"""
    bestaetigung = """<div class="zahlung-ok" id="zahlung-ok" role="status" hidden onclick="this.classList.add('weg')">
<div class="zok-links"><div><div class="zok-haendler"><span>U</span>UMI Stuttgart</div>
<div class="zok-produkt"><b>Wertgutschein</b>Umweltmedizinisches Institut Stuttgart</div></div></div>
<div class="zok-rechts"><div><div class="zok-haken">✓</div><h2>Vielen Dank für Ihre Zahlung</h2>
<p>Ihre Zahlung an UMI Stuttgart ist eingegangen. Eine Bestätigung erhalten Sie per E-Mail.</p>
<div class="zok-balken"><i></i></div></div></div></div>
<script>document.getElementById('zahlung-ok').hidden=false;</script>"""
    import json
    namen = {"gesundheit": {g[0].replace("ab ", "").replace(" €", ""): [g[1], g[2]] for g in GUTSCHEINE_G},
             "longevity": {g[0].replace("ab ", "").replace(" €", ""): [g[1], "Ein Geschenk an dein zukünftiges Ich."] for g in GUTSCHEINE_L}}
    js = """<script>
function gkOeffnen(){var d=document.getElementById('gk-dialog');if(d&&d.showModal&&!d.open)d.showModal();var b=document.getElementById('gk-betrag');if(b&&!b.value)setTimeout(function(){b.focus();},50);}
// Betrag in ein reines Textfeld spiegeln, damit der Druck/das PDF immer den eingetragenen Wert zeigt
function gkBetrag(){var b=document.getElementById('gk-betrag'),d=document.getElementById('gk-betrag-druck'),h=document.getElementById('gk-pflicht');if(!b)return;
 var v=b.value.replace(/[^0-9.,]/g,'');if(v!==b.value)b.value=v;d.textContent=v;
 b.style.width=Math.max(v.length,b.placeholder&&!v?6:3)+0.6+'ch';
 b.classList.toggle('fehlt',!v);if(h)h.hidden=!!v||!b.dataset.ab;return v;}
function gkDrucken(){if(!gkBetrag()){var h=document.getElementById('gk-pflicht');h.hidden=false;document.getElementById('gk-betrag').focus();return;}window.print();}
window.addEventListener('beforeprint',gkBetrag);
document.addEventListener('DOMContentLoaded',function(){
 var j=document.getElementById('gk-jahr');if(j)j.textContent=new Date().getFullYear()+3;
 // Gekaufter Gutschein: Wert aus ?wert= (Stripe-Weiterleitung) oder aus dem Klick auf unserer Gutscheinseite
 var info={};try{info=JSON.parse(localStorage.getItem('umi_gutschein')||'{}');if(info.t&&Date.now()-info.t>864e5)info={};}catch(e){}
 var q=new URLSearchParams(location.search);var w=q.get('wert')||info.w;var m=q.get('motiv')||info.m;
 var NAMEN=__NAMEN__;var ABWERT=__AB__;
 var b=document.getElementById('gk-betrag');
 if(w&&b)b.value=w;
 // „ab 500 €“: Betrag ist bei Stripe frei wählbar und hier nicht bekannt, also leer lassen und zum Eintragen auffordern
 if(b&&w===ABWERT){b.dataset.ab='1';
  // Wunschbetrag, den die Person vor dem Kauf auf unserer Seite „Wunschbetrag“ gewählt hat
  if(info.w===ABWERT&&parseInt(info.b,10)>=500){b.value=String(info.b).replace(/\\B(?=(\\d{3})+(?!\\d))/g,'.');}else{b.value='';b.placeholder='Betrag';}}
 if(b)b.addEventListener('input',gkBetrag);gkBetrag();
 var n=(NAMEN[m]||{})[w];if(n){document.getElementById('gk-titel').textContent=n[0];document.getElementById('gk-zeile').textContent=n[1];}
 var z=document.getElementById('zahlung-ok');
 function weiter(){if(z&&!z.classList.contains('weg'))z.classList.add('weg');setTimeout(gkOeffnen,500);}
 if(z){z.addEventListener('click',weiter);setTimeout(weiter,4000);}
});
</script>""".replace("__NAMEN__", json.dumps(namen, ensure_ascii=False)).replace(
        "__AB__", json.dumps(next(g[0] for g in GUTSCHEINE_G if g[0].startswith("ab ")).replace("ab ", "").replace(" €", "")))
    oeffnen = '<button class="btn" type="button" onclick="gkOeffnen()">Gutschein öffnen</button>'
    body = f"""{css}{bestaetigung}{hero('Gutschein · UMI Stuttgart', 'Vielen Dank für Ihren Kauf!',
    'Ihre Zahlung ist bei uns eingegangen. Ihren Gutschein können Sie sofort ausdrucken oder als PDF speichern. Die Gutscheinnummer schicken wir Ihnen ' + C.GUTSCHEIN_LIEFERZEIT + ' per E-Mail.',
    oeffnen + a('gutscheine/', 'Zurück zu den Gutscheinen', 'btn ghost'))}
<section class="bg-white"><div class="wrap"><div class="split">
<div><span class="eyebrow">Ihr Gutschein</span><h2>Ausfüllen, drucken, verschenken</h2>
{schritte([('Gutschein öffnen', ' und den gekauften Betrag oben rechts eintragen.'),
           ('Für und Von', ' ausfüllen, gern auch später von Hand.'),
           ('Drucken oder als PDF speichern', ' im Druckfenster „Als PDF sichern“ bzw. „Als PDF speichern“ wählen.'),
           ('Gutscheinnummer eintragen', ' sobald unsere E-Mail da ist, am Bildschirm oder von Hand.')])}
<div class="btns" style="margin-top:18px">{oeffnen}</div></div>
<div><h2>So geht es weiter</h2>{schritte([
    ('Zahlungsbestätigung', ' kommt sofort per E-Mail von unserem Zahlungsanbieter Stripe.'),
    ('Gutscheinnummer', f' per E-Mail, {C.GUTSCHEIN_LIEFERZEIT}.'),
    ('Einlösen', ' Die beschenkte Person bucht einen Termin und bringt den Gutschein mit Nummer mit.')])}
<p class="small muted" style="margin-top:14px">Gültig ist der Gutschein nur zusammen mit der Gutscheinnummer aus unserer E-Mail. Fragen zu Ihrer Bestellung? {tel()}</p></div>
</div></div></section>
<dialog class="gk-dialog" id="gk-dialog" aria-label="Ihr Gutschein">
<div class="gk-dialog-kopf"><h2>Ihr Gutschein</h2><form method="dialog"><button class="gk-zu" aria-label="Schließen">×</button></form></div>
<p class="gk-pflicht" id="gk-pflicht" hidden><b>Bitte tragen Sie oben rechts im Gutschein den bezahlten Betrag ein.</b> Er steht in Ihrer Zahlungsbestätigung.</p>
{karte}
<p class="small muted hinweis">Betrag, Für und Von können Sie direkt im Gutschein eintragen. Gültig nur mit der Gutscheinnummer aus unserer E-Mail.</p>
<div class="btns"><button class="btn" type="button" onclick="gkDrucken()">Drucken oder als PDF speichern</button><form method="dialog" style="display:inline"><button class="btn ghost">Schließen</button></form></div>
</dialog>
{js}"""
    return body


def gutschein_wunschbetrag():
    """Zwischenschritt für „ab 500 €“: Betrag wählen, merken (für den Ausdruck auf der Danke-Seite), dann zu Stripe."""
    import json
    url = C.GUTSCHEIN_LINKS.get("500")
    if url and LIVE and "/test_" in url:
        url = None
    g, l = GUTSCHEINE_G[3], GUTSCHEINE_L[3]
    motive = {"gesundheit": [g[1], g[2]], "longevity": [l[1], "Ein Geschenk an dein zukünftiges Ich."]}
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
<label for="wb-betrag" class="small muted">Ihr Betrag in Euro, mindestens 500 €</label>
<div class="wb-feld"><input id="wb-betrag" name="betrag" type="number" min="500" step="1" value="500" inputmode="numeric" required> €</div>
<div class="wb-schnell"><button type="button" data-w="500">500 €</button><button type="button" data-w="750">750 €</button><button type="button" data-w="1000">1.000 €</button><button type="button" data-w="1500">1.500 €</button></div>
<p class="wb-fehler" id="wb-fehler" hidden>Bitte geben Sie einen Betrag ab 500 € ein.</p>
<button class="btn" type="submit">Weiter zur sicheren Zahlung</button>
<p class="small muted" style="margin-top:12px">Sie zahlen über unseren Zahlungsanbieter Stripe. Danach steht Ihr Betrag automatisch auf dem Gutschein zum Ausdrucken.</p>
</form>"""
    else:
        formular = f'<p>Der Online-Kauf wird gerade eingerichtet. Bitte rufen Sie uns an: {tel()}</p>'
    js = """<script>
(function(){
 var M=__M__,URL=__U__,f=document.getElementById('wb-form');if(!f)return;
 var inp=document.getElementById('wb-betrag'),err=document.getElementById('wb-fehler');
 var q=new URLSearchParams(location.search);var m=q.get('motiv');
 if(m&&M[m]){var r=f.querySelector('input[value="'+m+'"]');if(r)r.checked=true;}
 function motiv(){return f.querySelector('input[name=motiv]:checked').value;}
 function fmt(v){return String(v).replace(/\\B(?=(\\d{3})+(?!\\d))/g,'.');}
 function zeigen(){var v=parseInt(inp.value,10),k=document.getElementById('wb-karte'),mm=M[motiv()];
  document.getElementById('wb-name').textContent=mm[0];document.getElementById('wb-zeile').textContent=mm[1];
  document.getElementById('wb-wert').textContent=(v>=500?fmt(v):'ab 500')+' €';
  k.setAttribute('aria-label','Wertgutschein '+(v>=500?fmt(v):'ab 500')+' €, '+mm[0]);
  f.querySelectorAll('.wb-schnell button').forEach(function(b){b.classList.toggle('an',b.dataset.w==String(v));});
  if(v>=500)err.hidden=true;}
 f.querySelectorAll('.wb-schnell button').forEach(function(b){b.addEventListener('click',function(){inp.value=b.dataset.w;zeigen();});});
 inp.addEventListener('input',zeigen);f.addEventListener('change',zeigen);
 f.addEventListener('submit',function(e){e.preventDefault();var v=parseInt(inp.value,10);
  if(!(v>=500)){err.hidden=false;inp.focus();return;}
  try{localStorage.setItem('umi_gutschein',JSON.stringify({w:'500',b:String(v),m:motiv(),t:Date.now()}));}catch(x){}
  location.href=URL+'?client_reference_id='+encodeURIComponent(motiv()+'-'+v)+'&__prefilled_amount='+(v*100);});
 zeigen();
})();
</script>""".replace("__M__", json.dumps(motive, ensure_ascii=False)).replace("__U__", json.dumps(url or ""))
    return f"""{css}{hero('Gutschein · Wunschbetrag', 'Ihr Wunschbetrag', 'Wählen Sie Motiv und Betrag ab 500 €. Ihr Betrag steht nach dem Kauf automatisch auf dem Gutschein zum Ausdrucken.')}
<section class="bg-white"><div class="wrap"><div class="wb">
<div class="voucher v4" id="wb-karte" role="img" aria-label="Wertgutschein ab 500 €"><div><div class="vname" id="wb-name">{g[1]}</div><div class="vline" id="wb-zeile">{g[2]}</div></div>
<div class="amount" id="wb-wert">500 €</div>{mark("light")}</div>
<div>{formular}</div>
</div></div></section>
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
        ("Was passiert, wenn eine Behandlung mehr oder weniger kostet?",
         "Der Gutschein wird auf die Rechnung angerechnet. Ein Restbetrag bleibt als Guthaben erhalten, ein Mehrbetrag wird ganz normal bezahlt."),
        ("Kann ich den Betrag ab 500 € selbst wählen?",
         "Ja. Beim Gutschein „ab 500 €“ wählen Sie nach dem Klick Ihren Wunschbetrag, mindestens 500 €. Er steht dann automatisch auf Ihrem Gutschein."),
        ("Gibt es Rabatte oder Gutscheine für eine bestimmte Behandlung?",
         "Nein. Als ärztliche Praxis bieten wir nur Wertgutscheine zum vollen Preis an. Welche Behandlung sinnvoll ist, lässt sich erst im ärztlichen Gespräch entscheiden."),
        ("Kann ich den Gutschein weiterschenken?",
         "Ja, der Gutschein ist übertragbar. Bei Verlust ersetzen wir ihn gegen Nachweis des Kaufs mit der Gutscheinnummer."),
        ("Erstattet die Krankenversicherung Leistungen, die mit dem Gutschein bezahlt werden?",
         "Das richtet sich nach den Bedingungen der Versicherung oder Beihilfe. Vorsorgeleistungen werden meist nicht erstattet."),
    ])
    body = f"""
<section class="hero"><div class="wrap"><div>
{{{{CRUMBS}}}}<span class="eyebrow">Wertgutscheine von UMI Stuttgart</span>
<h1>Schenken Sie <em>Zeit für Gesundheit.</em></h1>
<p class="lead">Wertgutscheine ab 150 €, einlösbar für alle Leistungen von UMI Stuttgart und drei Jahre gültig. Online kaufen, sicher bezahlen, als PDF per E-Mail erhalten, zum Ausdrucken oder Weiterleiten.</p>
<div class="btns">{a('#werte', 'Gutschein auswählen', 'btn')}{a('#kaufen', 'So kaufen Sie', 'btn ghost')}</div></div>
<div class="hero-mark">{mark('lon')}</div></div></section>

<section class="bg-white" id="werte"><div class="wrap">
<span class="eyebrow">Wertgutscheine</span>
<h2>Vier Werte, zwei Motive</h2>
<p class="lead" style="margin-bottom:28px">Der Wert ist fest, die Leistung wählt die beschenkte Person später selbst, gemeinsam mit unserer Ärztin. Suchen Sie sich einfach das Motiv aus, das Ihnen am besten gefällt.</p>
{voucher_cards('g')}
<div style="margin-top:24px">{voucher_cards('l')}</div>
<p class="voucher-meta muted">Ab 500 € wählen Sie Ihren Wunschbetrag im nächsten Schritt. Er steht dann automatisch auf Ihrem Gutschein zum Ausdrucken. Die Beispiele auf der Karte sind eine Orientierung, kein Anspruch auf eine bestimmte Leistung.</p>
{'' if shop_aktiv() else '<p class="note" id="online-folgt" style="margin-top:16px"><b>Der Online-Kauf startet in Kürze.</b> Bis dahin bekommen Sie Ihren Gutschein in der Praxis oder am Telefon unter ' + tel() + '.</p>'}
</div></section>

<section><div class="wrap"><div class="split">
<div><h2>Was man damit buchen kann</h2>
<p>Alles, was wir anbieten. Ein paar Beispiele, wofür die Werte reichen können:</p>
<table class="price-table"><tr><th>Wert</th><th>zum Beispiel</th></tr>
<tr><td>150 €</td><td style="white-space:normal;font-weight:400">eine Infusion aus dem {a('longevity/infusionen/', 'Infusionsmenü')} oder ein Vorgespräch</td></tr>
<tr><td>300 €</td><td style="white-space:normal;font-weight:400">die {a('longevity/supplement-analyse/', 'Supplement-Analyse')} oder mehrere Infusionen</td></tr>
<tr><td>450 €</td><td style="white-space:normal;font-weight:400">den {a('longevity/check/', 'Longevity-Check')}</td></tr>
<tr><td>ab 500 €</td><td style="white-space:normal;font-weight:400">{a('longevity/nad-infusion/', 'NAD+-Kur')}, {a('energie-check/', 'Energie-Check')} oder {a('inuspherese-zentrum-stuttgart/', 'Apherese')}</td></tr></table>
<p class="small muted" style="margin-top:12px">Welche Leistung passt, besprechen wir in Ruhe im ärztlichen Gespräch.</p></div>
<div id="kaufen"><h2>So kaufen Sie</h2>
{schritte([
    ('Online', f' Motiv und Wert wählen, auf „kaufen“ klicken und auf der sicheren Zahlungsseite von Stripe bezahlen. Dort können Sie auch den Namen der beschenkten Person und einen Grußtext angeben. Wir erstellen den Gutschein mit Nummer und schicken ihn {C.GUTSCHEIN_LIEFERZEIT} als PDF per E-Mail.'),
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
<p class="muted small">Entwurf, Stand November 2026. Vor dem Verkaufsstart rechtlich prüfen lassen.</p>
<ol>
<li>Der Gutschein ist ein Wertgutschein über den angegebenen Betrag. Er kann für alle Leistungen der Praxis UMI Stuttgart eingelöst werden.</li>
<li>Er ist gültig bis zum 31. Dezember des dritten Jahres nach dem Kauf. Ein 2026 gekaufter Gutschein gilt bis zum 31.12.2029.</li>
<li>Welche Leistung sinnvoll ist, wird im ärztlichen Gespräch entschieden. Kann eine gewünschte Leistung aus medizinischen Gründen nicht erbracht werden, ist der Gutschein für andere Leistungen einlösbar. Ist das nicht möglich, erstatten wir den Restwert.</li>
<li>Ärztliche Leistungen werden nach der Gebührenordnung für Ärzte (GOÄ) berechnet. Der Gutschein wird auf die Rechnung angerechnet. Ein Restwert bleibt als Guthaben erhalten, ein Mehrbetrag wird regulär bezahlt.</li>
<li>Eine Barauszahlung ist ausgeschlossen, soweit in Punkt 3 nichts anderes geregelt ist.</li>
<li>Der Gutschein ist übertragbar. Bei Verlust ersetzen wir ihn gegen Nachweis des Kaufs (Gutscheinnummer).</li>
<li>Gutscheine werden nur zum Nennwert verkauft. Rabatte, Zugaben oder Gutscheine für eine bestimmte Behandlung gibt es nicht.</li>
<li>Online gekaufte Gutscheine bezahlen Sie über den Zahlungsanbieter Stripe. Nach Zahlungseingang erstellen wir den Gutschein mit Gutscheinnummer und senden ihn als PDF an die angegebene E-Mail-Adresse, in der Regel innerhalb von 24 Stunden, am Wochenende am nächsten Werktag.</li>
<li>Die Erstattung durch private Krankenversicherungen oder Beihilfe richtet sich nach deren Bedingungen. Vorsorgeleistungen werden meist nicht erstattet.</li>
</ol>
<h2>Widerrufsrecht beim Online-Kauf</h2>
<p>Beim Online-Kauf steht Ihnen als Verbraucherin oder Verbraucher ein Widerrufsrecht von 14 Tagen ab Vertragsschluss zu. Für den Widerruf genügt eine eindeutige Erklärung per E-Mail an <a href="mailto:{C.MAIL}">{C.MAIL}</a> oder per Post. Nach einem Widerruf erstatten wir den Betrag über dasselbe Zahlungsmittel, spätestens innerhalb von 14 Tagen. Wurde der Gutschein in dieser Zeit bereits eingelöst, ist der Widerruf für den eingelösten Teil ausgeschlossen.</p>
<p class="muted small">Die vollständige Widerrufsbelehrung mit Muster-Widerrufsformular wird vor dem Verkaufsstart rechtlich geprüft und hier ergänzt.</p>
<h2>Verkäufer</h2>
<p>UMI Stuttgart GmbH, {C.STRASSE}, {C.PLZ} Stuttgart · Telefon {tel()} · <a href="mailto:{C.MAIL}">{C.MAIL}</a></p>
</div></section>"""


# ------------------------------------------------------------ Startseite

def start():
    return f"""
<section class="hero" style="padding-bottom:40px"><div class="wrap" style="display:block">
<span class="eyebrow">Umweltmedizinisches Institut Stuttgart · Privatpraxis und INUSpherese-Zentrum in Vaihingen</span>
<h1 style="max-width:900px">Medizin, die nach Ursachen sucht. <em>Und dich gesund begleitet.</em></h1>
<p class="lead">UMI Stuttgart verbindet gründliche Diagnostik mit Verfahren, die es in der Region sonst kaum gibt. Für Menschen mit anhaltenden Beschwerden und für alle, die gesund bleiben wollen. Wir verbinden schulmedizinische Diagnostik mit Umweltmedizin, Apherese und Naturheilkunde.</p>
<div class="doors">
<a class="door med" href="{a_rel('medizin/')}"><span class="line-name">UMI Medizin</span><h2>Ich habe Beschwerden</h2>
<p>Gründliche Abklärung, wenn die Werte normal sind und es Ihnen trotzdem nicht gut geht. Mit Apherese, Wärmetherapie und Naturheilkunde.</p><span class="go">Ursachen finden →</span></a>
<a class="door lon" href="{a_rel('longevity/')}"><span class="line-name">UMI Longevity</span><h2>Ich will gesund bleiben</h2>
<p>Messen, verstehen, gezielt etwas tun. Ärztlich, ohne Versprechen, mit einem Plan, der zu deinem Alltag passt.</p><span class="go">Wissen, wo du stehst →</span></a>
</div></div></section>

<section class="tight"><div class="wrap"><div class="banner">
<div><span class="eyebrow">Wertgutscheine ab 150 €</span><h2>Schenken Sie Zeit für Gesundheit.</h2>
<p style="margin:0">Einlösbar für alle Leistungen, drei Jahre gültig. Als PDF per E-Mail.</p></div>
<div>{a('gutscheine/', 'Gutschein wählen', 'btn')}</div></div></div></section>

<section class="tight"><div class="wrap"><div class="hint"><p><b>Immer müde, aber die Werte sind normal?</b> Der Energie-Check schaut genauer hin.</p>{a('energie-check/', 'Zum Energie-Check', 'btn ghost small')}</div></div></section>

<section class="tight bg-dark" id="umweltgifte"><div class="wrap">
<span class="eyebrow" style="color:var(--mist)">Umweltmedizin</span>
<p class="claim">Umweltgifte wie Mikroplastik, PFAS, Pestizide und Schwermetalle gehören nicht in unser Blut: Sie stehen im Verdacht, viele moderne Zivilisationskrankheiten bis hin zu neurodegenerativen Erkrankungen zu begünstigen.</p>
<div class="btns" style="margin-top:24px">{a('inuspherese-zentrum-stuttgart/#im-blut', 'Was die Studien zeigen', 'btn light')}{a('umweltmedizin/', 'Mehr zur Umweltmedizin', 'btn ghost light')}</div>
</div></section>

<section class="bg-white"><div class="wrap"><div class="split">
<div><span class="eyebrow">Apherese in Stuttgart</span><h2>INUSpherese und H.E.L.P.-Apherese</h2>
<p>Bei der Apherese wird das Blutplasma außerhalb des Körpers gefiltert, umgangssprachlich oft „Blutwäsche“ genannt. UMI Stuttgart bietet beide Verfahren an. Als zertifizierter INUS-Partner sind wir der einzige Anbieter der INUSpherese® im Raum Stuttgart.</p>
<p>Betreut werden Sie von einem Team mit langjähriger Dialyse-Erfahrung. Was sich aus Ihrem Plasma filtern ließ, zeigt auf Wunsch die Eluat-Analyse.</p>
<div class="btns">{a('inuspherese-zentrum-stuttgart/', 'Mehr zur Apherese', 'btn')}{a('kosten/', 'Was kostet das?', 'btn ghost')}</div></div>
<div class="svg-schema">{schema_svg()}</div></div></div></section>

<section><div class="wrap"><span class="eyebrow">So arbeiten wir</span><h2>Zuhören, genau hinschauen, gemeinsam planen</h2>
<div class="grid g4" style="margin-top:28px">
<div class="card"><span class="tag">1</span><h3>Gespräch</h3><p>Ausführlich, mit Zeit für Ihre Geschichte und Ihre Fragen.</p></div>
<div class="card"><span class="tag">2</span><h3>Diagnostik</h3><p>Labor, Untersuchung und Messungen, die über den Routine-Check hinausgehen.</p></div>
<div class="card"><span class="tag">3</span><h3>Plan</h3><p>Ein schriftlicher Plan, auf Wunsch mit Kostenvoranschlag. Sie entscheiden in Ruhe.</p></div>
<div class="card"><span class="tag">4</span><h3>Begleitung</h3><p>Therapie, Kontrolle und Folgetermine, mit festen Ansprechpartnerinnen.</p></div>
</div></div></section>

<section class="bg-white"><div class="wrap"><span class="eyebrow">Unser Team</span><h2>Ärztin, Heilpraktikerin und Fachkräfte mit Apherese-Erfahrung</h2>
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
<div class="box"><h3>Wir sind eine Privatpraxis</h3><p>Wir behandeln Privatversicherte, Beihilfeberechtigte und Selbstzahler. Zu den Kosten geben wir Ihnen vorab gern Auskunft, auf Wunsch auch als schriftlichen Kostenvoranschlag.</p><p style="margin:0">{a('kosten/', 'Kosten und Erstattung')}</p></div>
</div></div></section>"""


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
    svg = """<svg viewBox="0 0 560 300" role="img" aria-label="Schema der Apherese: Blut wird entnommen, das Plasma abgetrennt und gefiltert und gereinigt zurückgegeben" style="width:100%;height:auto;font-family:'Hanken Grotesk',sans-serif">
<rect x="0" y="0" width="560" height="300" fill="#FFFFFF"/>
<g fill="#5F6770"><circle cx="70" cy="110" r="18"/><path d="M40 140 h60 v70 h-14 v60 h-12 v-60 h-8 v60 h-12 v-60 h-14z"/></g>
<path d="M100 150 C150 150 160 80 210 80" fill="none" stroke="#9B8C82" stroke-width="5"/>
<rect x="210" y="50" width="110" height="60" rx="12" fill="#EBE1D3"/><text x="265" y="78" text-anchor="middle" font-size="15" fill="#3E454D" font-weight="600">Plasma-</text><text x="265" y="96" text-anchor="middle" font-size="15" fill="#3E454D" font-weight="600">abtrennung</text>
<path d="M320 80 C360 80 360 80 380 80" fill="none" stroke="#9B8C82" stroke-width="5"/>
<rect x="380" y="50" width="130" height="60" rx="12" fill="#A8B5A5"/><text x="445" y="78" text-anchor="middle" font-size="15" fill="#3E454D" font-weight="600">Filter</text><text x="445" y="96" text-anchor="middle" font-size="13" fill="#3E454D">INUSpherese / H.E.L.P.</text>
<path d="M445 110 L445 150" stroke="#9B8C82" stroke-width="3" stroke-dasharray="5 5"/><rect x="390" y="150" width="110" height="40" rx="10" fill="#F7F3ED" stroke="#9B8C82"/><text x="445" y="175" text-anchor="middle" font-size="13" fill="#3E454D">Eluat-Analyse</text>
<path d="M380 100 C330 200 200 230 100 200" fill="none" stroke="#6F806E" stroke-width="5"/>
<text x="230" y="258" text-anchor="middle" font-size="14" fill="#6F806E" font-weight="600">gefiltertes Plasma zurück</text>
<text x="160" y="58" text-anchor="middle" font-size="14" fill="#5F6770">Blut</text>
</svg>"""
    if help:
        svg = svg.replace("Schema der Apherese:", "Schema der H.E.L.P.-Apherese:").replace(">INUSpherese / H.E.L.P.<", ">H.E.L.P.<")
        svg = svg.split('<path d="M445 110 L445 150"')[0] + '<path d="M380 100' + svg.split('<path d="M380 100', 1)[1]
    else:
        svg = svg.replace(">INUSpherese / H.E.L.P.<", ">INUSpherese®<")
    return svg


# ------------------------------------------------------------ Kosten

def kosten():
    fh, fld = faq([
        ("Was kostet eine Blutwäsche (Apherese)?",
         f"Eine Sitzung INUSpherese kostet voraussichtlich {price('apherese_sitzung', '')} nach GOÄ. Das Paket INUSpherese mit Beratungsgespräch, Messungen vorher und nachher, zwei Sitzungen und Folgekontrolle kostet voraussichtlich {price('apherese_programm')}. Auf Wunsch erhalten Sie vorab einen Kostenvoranschlag."),
        ("Zahlt die private Krankenversicherung?",
         "Das hängt von Ihrem Tarif und der medizinischen Begründung ab. Bei Behandlungen wegen einer Erkrankung erstatten Versicherer und Beihilfe häufig einen Teil. Vorsorge- und Longevity-Leistungen werden in der Regel nicht erstattet. Fragen Sie am besten vorab bei Ihrer Versicherung nach. Für die Anfrage erstellen wir Ihnen auf Wunsch einen Kostenvoranschlag."),
        ("Behandeln Sie gesetzlich Versicherte?",
         "Ja, als Selbstzahler. Wir sind eine Privatpraxis und rechnen nicht mit der gesetzlichen Krankenkasse ab."),
        ("Warum steht „voraussichtlich“ vor den Preisen?",
         "Ärztliche Leistungen müssen nach der GOÄ abgerechnet werden. Der genaue Betrag ergibt sich aus den tatsächlich erbrachten Leistungen. Unsere Preise beschreiben, was ein Paket in der Regel kostet."),
        ("Gibt es Rabatte?",
         "Nein. Ärztinnen und Ärzte dürfen keine Rabatte auf Behandlungen geben. Erhalten Sie dieselbe Infusion innerhalb von 4 Wochen erneut, kostet sie etwas weniger, weil das ärztliche Gespräch nach der GOÄ dann nicht noch einmal berechnet wird."),
    ])
    body = f"""{hero('Kosten und Erstattung', 'Was kostet eine Behandlung bei UMI Stuttgart?',
    'Wir sind eine Privatpraxis und rechnen nach der Gebührenordnung für Ärzte (GOÄ) ab. Fragen Sie uns gern vorab nach den Kosten, wir geben Ihnen transparent Auskunft. Auf Wunsch erhalten Sie einen schriftlichen Kostenvoranschlag.',
    book('Vorgespräch buchen') + tel('btn ghost', 'Anrufen'))}
<section class="bg-white"><div class="wrap">
<h2>Voraussichtliche Kosten der Pakete</h2>
<p class="muted">Alle Preise sind voraussichtliche Kosten nach GOÄ. Platzhalter „ab … €“ werden mit der Freigabe der Preise ersetzt.</p>
<div class="split" style="margin-top:20px">
<table class="price-table"><tr><th colspan="2">UMI Medizin</th></tr>
<tr><td>{a('inuspherese-zentrum-stuttgart/#pakete', 'INUSpherese-Paket')}</td><td>{price('apherese_programm')}</td></tr>
<tr><td>INUSpherese, einzelne Sitzung</td><td>{price('apherese_sitzung', '')}</td></tr>
<tr><td>{a('energie-check/', 'Energie-Check')}</td><td>{price('energie_check')}</td></tr>
<tr><td>{a('medizin/regenerationskuren/', 'Ganzkörperhyperthermie')} (je Sitzung)</td><td>{price('hyperthermie_sitzung', '')}</td></tr>
<tr><td>Oxyvenierung, 12 Sitzungen</td><td>{price('kur_oxyvenierung')}</td></tr>
<tr><td>Farblaser, 12 Sitzungen</td><td>{price('kur_farblaser')}</td></tr></table>
<table class="price-table"><tr><th colspan="2">UMI Longevity</th></tr>
<tr><td>{a('longevity/check/', 'Longevity-Check')}</td><td>{price('longevity_check')}</td></tr>
<tr><td>{a('longevity/nad-infusion/', 'NAD+-Infusion')}, je Infusion</td><td>ca. {price('nad_infusion', '')}</td></tr>
<tr><td>{a('longevity/infusionen/', 'Infusionsmenü')}, je Infusion inkl. ärztlichem Gespräch</td><td>ab ca. {price('infusion_ab', '')}</td></tr>
<tr><td>{a('longevity/supplement-analyse/', 'Supplement-Analyse')}</td><td>{price('supplement_analyse')}</td></tr>
<tr><td>{a('longevity/apherese-reset/', 'Apherese Reset')}</td><td>{price('apherese_reset')}</td></tr></table>
</div></div></section>
<section><div class="wrap"><div class="grid g3">
<div class="box"><h3>Kostenvoranschlag auf Wunsch</h3><p>Fragen Sie uns vor der Behandlung, was sie voraussichtlich kostet. Wir geben Ihnen transparent Auskunft. Wenn Sie es schriftlich möchten, zum Beispiel für Ihre Versicherung, erstellen wir Ihnen einen Kostenvoranschlag.</p></div>
<div class="box"><h3>Hilfe beim Erstattungsantrag</h3><p>Für Ihre private Krankenversicherung oder Beihilfe stellen wir die nötigen Unterlagen zusammen und erklären, was Sie einreichen.</p></div>
<div class="box"><h3>Gesetzlich versichert?</h3><p>Sie sind als Selbstzahler herzlich willkommen. Wir beraten Sie vorher offen zu den Kosten.</p></div>
</div></div></section>
{fh}"""
    return body, [fld]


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
<section class="bg-white"><div class="wrap"><div class="grid g3">
<div class="box"><h3>Adresse</h3><p>{C.NAME_LANG}<br>{C.STRASSE}<br>{C.PLZ} Stuttgart</p><p><a href="https://www.google.com/maps/search/?api=1&amp;query=Schulze-Delitzsch-Str.+38+70565+Stuttgart" rel="noopener" target="_blank">In Google Maps öffnen</a></p></div>
<div class="box"><h3>Mit Bus und Bahn</h3><p>Angaben zu Haltestelle und Fußweg folgen.</p></div>
<div class="box"><h3>Mit dem Auto</h3><p>Angaben zum Parken folgen.</p></div>
</div></div></section>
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
        ("Namrata Kafle", "Ärztin für Innere Medizin", "team-namrata-kafle.jpg",
         ["2011 Bachelor Medizin, Bangladesch", "2013 Assistenzärztin Notfall und Innere Medizin, Kathmandu, Nepal",
          "2017 Assistenzärztin, AMEOS Gruppe Halberstadt", "2019 Approbation in Deutschland",
          "2022 Assistenzärztin Innere Medizin, RKH Bietigheim-Bissingen", "2023 Assistenzärztin, Filderklinik Stuttgart"]),
    ]),
    ("Naturheilkunde", [
        ("Aurelia Bürgler", "Heilpraktikerin, Entspannungstherapeutin", "team-aurelia-buergler.jpg",
         ["2012 Entspannungstherapeutin, Stuttgart", "2015 Zulassung als Heilpraktikerin, Tübingen", "seit 2015 eigene Praxis",
          "2023 bis 2026 Therapeutin im Börner Lebenswerk, Tübingen"]),
    ]),
    ("INUSpherese-Zentrum und Fachkräfte", [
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


def team():
    groups = []
    lds = []
    for g, people in TEAM:
        cards = []
        for name, role, img, cv in people:
            ini = "".join(w[0] for w in name.replace("Dr. med. ", "").split()[:2])
            ph = f'<img src="{a_img(img)}" alt="{name}, {role}" loading="lazy" width="480" height="720">' if img else ini
            det = ("<details><summary>Werdegang</summary>" + liste(cv, "") + "</details>") if cv else ""
            cards.append(f'<div class="person"><div class="ph">{ph}</div><div class="tx"><h3>{name}</h3><p>{role}</p>{det}</div></div>')
            if "Ärzt" in role or "Fachärztin" in role:
                lds.append({"@context": "https://schema.org", "@type": "Physician", "name": name,
                            "description": role, "worksFor": {"@type": "MedicalClinic", "name": "UMI Stuttgart"}})
        groups.append(f'<h2 style="margin-top:12px">{g}</h2><div class="team" style="margin:20px 0 48px">{"".join(cards)}</div>')
    body = f"""{hero('Über uns', 'Das Team von UMI Stuttgart',
    'Ärztinnen, Heilpraktikerin und Fachkräfte mit langjähriger Erfahrung in Dialyse und Apherese. Wir nehmen uns Zeit, hören zu und erklären, was wir tun.',
    book() + a('praxis/', 'Unsere Räume', 'btn ghost'))}
<section class="bg-white"><div class="wrap">{''.join(groups)}</div></section>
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
<p class="muted small">Entwurf auf Grundlage des heutigen Impressums. Vor dem Livegang prüfen lassen.</p>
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


def datenschutz():
    return f"""<section><div class="wrap narrow legal-text">{{{{CRUMBS}}}}
<h1>Datenschutzerklärung</h1>
<p class="muted small">Entwurf für die neue Website, Stand November 2026. Er beschreibt die Seite, wie sie gebaut ist: ohne Cookies, ohne Analyse-Werkzeuge, mit Schriften vom eigenen Server. Vor dem Livegang prüfen lassen und ergänzen, sobald Analytics oder ein Cookie-Banner dazukommen.</p>
<h2>1. Verantwortlich</h2>
<p>UMI Stuttgart GmbH, {C.STRASSE}, {C.PLZ} Stuttgart, Telefon {tel()}, E-Mail <a href="mailto:{C.MAIL}">{C.MAIL}</a>.</p>
<h2>2. Aufruf der Website</h2>
<p>Beim Aufruf speichert unser Hosting-Anbieter (Host Europe GmbH) technisch notwendige Daten in Server-Protokollen: IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, Browser und Betriebssystem. Das dient dem sicheren Betrieb der Website (Art. 6 Abs. 1 lit. f DSGVO). Die Protokolle werden nach kurzer Zeit gelöscht. Mit dem Anbieter besteht ein Vertrag zur Auftragsverarbeitung.</p>
<h2>3. Cookies und Analyse</h2>
<p>Diese Website setzt keine Cookies und verwendet keine Analyse- oder Werbewerkzeuge. Schriften werden von unserem eigenen Server geladen.</p>
<h2>4. Kontakt per Telefon und E-Mail</h2>
<p>Wenn Sie uns anrufen oder schreiben, verarbeiten wir Ihre Angaben, um Ihre Anfrage zu beantworten (Art. 6 Abs. 1 lit. b DSGVO, bei Gesundheitsdaten Art. 9 Abs. 2 lit. h DSGVO). Bitte senden Sie uns keine Befunde unverschlüsselt per E-Mail.</p>
<h2>5. Terminbuchung über Doctolib</h2>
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


PAGES = [
    Page("", "UMI Stuttgart · Umweltmedizinisches Institut und INUSpherese-Zentrum",
         "Umweltmedizinisches Institut Stuttgart, Privatpraxis in Stuttgart-Vaihingen: UMI Medizin für Menschen mit Beschwerden, UMI Longevity für alle, die gesund bleiben wollen. INUSpherese, H.E.L.P., Diagnostik.",
         start),
    Page("gutscheine", "Gesundheitsgutschein Stuttgart: Wertgutscheine · UMI",
         "Schenken Sie Zeit für Gesundheit: Wertgutscheine von UMI Stuttgart ab 150 €, für alle Leistungen, 3 Jahre gültig. Als PDF per E-Mail.",
         gutscheine, nav="gut", crumbs=[(None, "Gutscheine")]),
    Page("gutscheine/danke", "Vielen Dank für Ihren Gutscheinkauf · UMI Stuttgart",
         "Danke für Ihren Kauf eines Wertgutscheins von UMI Stuttgart.",
         gutschein_danke, nav="gut", crumbs=[("gutscheine/", "Gutscheine"), (None, "Danke")]),
    Page("gutscheine/wunschbetrag", "Gutschein mit Wunschbetrag · UMI Stuttgart",
         "Wertgutschein von UMI Stuttgart mit Wunschbetrag ab 500 €.",
         gutschein_wunschbetrag, nav="gut", crumbs=[("gutscheine/", "Gutscheine"), (None, "Wunschbetrag")]),
    Page("einloesen", "Gutschein einlösen · UMI Stuttgart",
         "So lösen Sie Ihren Wertgutschein von UMI Stuttgart ein: Termin buchen, Gutschein mitbringen, im ärztlichen Gespräch klären, was passt.",
         einloesen, nav="gut", crumbs=[("gutscheine/", "Gutscheine"), (None, "Einlösen")]),
    Page("gutscheinbedingungen", "Gutscheinbedingungen · UMI Stuttgart",
         "Bedingungen für Wertgutscheine von UMI Stuttgart: Gültigkeit, Einlösung, Restwert, Übertragbarkeit.",
         gutscheinbedingungen, crumbs=[("gutscheine/", "Gutscheine"), (None, "Bedingungen")]),
    Page("kosten", "Blutwäsche Kosten, GOÄ und Erstattung · UMI Stuttgart",
         "Was kosten Apherese, Hyperthermie und Longevity-Check? Voraussichtliche Kosten nach GOÄ, Kostenvoranschlag auf Wunsch, Hilfe beim Erstattungsantrag.",
         kosten, crumbs=[(None, "Kosten und Erstattung")]),
    Page("terminvereinbarung", "Termin vereinbaren · UMI Stuttgart",
         f"Termin bei UMI Stuttgart online über Doctolib buchen, telefonisch unter {C.TEL} oder per E-Mail. Vorgespräch bei Wohnort außerhalb Baden-Württembergs auch per Telefon oder Video.",
         termin, crumbs=[(None, "Termin und Kontakt")]),
    Page("ihr-besuch", "Ihr Besuch bei uns: Anfahrt und Ablauf · UMI Stuttgart",
         "Anfahrt, Parken und Ablauf Ihres Termins bei UMI Stuttgart in Stuttgart-Vaihingen. Was Sie mitbringen sollten und wie lange Behandlungen dauern.",
         besuch, crumbs=[(None, "Ihr Besuch bei uns")]),
    Page("ueber-uns", "Team · UMI Stuttgart",
         "Lernen Sie das Team von UMI Stuttgart kennen: Ärztinnen, Heilpraktikerin und Fachkräften mit Dialyse- und Apherese-Erfahrung.",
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
    Page("404", "Seite nicht gefunden · UMI Stuttgart", "Diese Seite gibt es nicht.", nicht_gefunden),
]
