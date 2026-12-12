"""
Italienische Fassung der Website (ab 12.12.2026). Texte: _quelle/uebersetzung_it.txt.
Gemeinsamer Rahmen: sprache_basis.py. HWG: nur freigegebene deutsche Aussagen übersetzen.
Ansprache: Lei.
"""
import sprache_basis as B

TITEL = {
    "": ("UMI Stuttgart · Medicina ambientale e centro INUSpheresis®",
         "Studio privato a Stoccarda-Vaihingen: diagnostica approfondita, medicina ambientale, INUSpheresis® e aferesi H.E.L.P., longevità con supervisione medica."),
    "inuspherese-zentrum-stuttgart": ("Centro INUSpheresis® Stoccarda: filtrazione del plasma (aferesi) · UMI",
         "INUSpheresis® a Stoccarda: il plasma sanguigno viene filtrato fuori dal corpo e restituito. Unico centro INUSpheresis® nell’area di Stoccarda. Svolgimento, team e prezzi."),
    "medizin/help-apherese": ("Aferesi H.E.L.P. a Stoccarda · UMI Medicina",
         "Aferesi H.E.L.P. presso UMI Stuttgart: uso off-label solo dopo valutazione medica. Funzionamento, svolgimento e costi previsti."),
    "longevity": ("Longevità a Stoccarda con supervisione medica · UMI Longevity",
         "UMI Longevity a Stoccarda: misurare, capire, agire. Check-up medici, profili di laboratorio, infusioni e pacchetti, senza promesse."),
    "longevity/check": ("Longevity Compass: check-up longevità a Stoccarda · UMI Longevity",
         "Longevity Compass presso UMI Stuttgart: check-up medico di longevità con profilo di laboratorio, misurazioni e piano personale."),
    "internistische-sprechstunde": ("Medicina interna e check-up a Stoccarda · UMI Medicina",
         "Accertamento internistico approfondito a Stoccarda-Vaihingen con esami di laboratorio, ECG a riposo ed ecografia addominale. Check-up UMI Compass Start, Plus e Vital."),
    "gutscheine": ("Buoni regalo salute Stoccarda · UMI",
         "Buoni regalo di UMI Stuttgart a partire da 50 €, utilizzabili per tutte le prestazioni, validi tre anni. Inviati in PDF via e-mail."),
    "terminvereinbarung": ("Appuntamenti e contatti · UMI Stuttgart",
         "Prenoti un appuntamento presso UMI Stuttgart online tramite Doctolib, per telefono o via e-mail."),
    "ihr-besuch": ("La Sua visita: come arrivare e cosa aspettarsi · UMI Stuttgart",
         "Come trovare UMI Stuttgart a Stoccarda-Vaihingen e cosa aspettarsi al primo appuntamento."),
    "impressum": ("Note legali · UMI Stuttgart", "Note legali (Impressum) di UMI Stuttgart GmbH."),
    "datenschutzerklaerung-umi-stuttgart-gmbh": ("Informativa sulla privacy · UMI Stuttgart",
         "Informativa sulla privacy di UMI Stuttgart GmbH (traduzione italiana)."),
}

UI = dict(
    skip="Vai al contenuto", sprache="Lingua", home="Home", preview="Anteprima del nuovo sito · non pubblica",
    brand_aria="UMI Stuttgart, pagina iniziale", medicine="Medicina", medicine_lang="Medicina", menu="Menu",
    menu_aria="Menu principale", nav_inus="INUSpheresis®", nav_help="Aferesi H.E.L.P.", nav_longevity="Longevità",
    nav_checkups="Check-up", nav_vouchers="Buoni regalo", your_visit="La Sua visita",
    contact="Appuntamenti e contatti", book="Prenota un appuntamento", call="Chiama", phone="Telefono", email="E-mail",
    institut="UMI Stuttgart – Istituto di medicina ambientale", land="Germania",
    internal="Medicina interna e check-up", overview="Panoramica", practice="Studio",
    reviews="Recensioni su Google", hours_label="Orari di apertura", hours="Dal lunedì al venerdì, dalle 8:30 alle 16:30",
    legal="Note legali", privacy="Privacy", cookie="Impostazioni cookie",
    voucher_terms="Condizioni dei buoni", cancel="Recedere da un contratto", kompass="Longevity Compass",
)

B.einrichten(
    globals(), lang="it", name="Italiano", kurz="IT", locale="it_IT", ui=UI, titel=TITEL, geld=B.geld_punkt,
    hinweis="Questa è una traduzione del nostro sito tedesco. La corrispondenza con il personale dello studio avviene "
            "in tedesco o in inglese. La prenotazione online tramite Doctolib, i moduli e le fatture sono in tedesco. "
            "Ci scriva a {mail}.",
)
