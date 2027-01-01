"""
Italienische Fassung der Website (ab 12.12.2026). Texte: _quelle/uebersetzung_it.txt.
Gemeinsamer Rahmen: sprache_basis.py. HWG: nur freigegebene deutsche Aussagen übersetzen.
Ansprache: Lei.
"""
import sprache_basis as B

TITEL = {
    "": ("UMI Stuttgart · Medicina ambientale e centro INUSpheresis®",
         "Studio privato a Stoccarda-Vaihingen: diagnostica approfondita, medicina ambientale, INUSpheresis® e aferesi H.E.L.P., longevità con supervisione medica."),
    "inuspherese-zentrum-stuttgart": ("Centro INUSpheresis® Stoccarda: lavaggio del sangue (plasmaferesi a doppia filtrazione) · UMI",
         "INUSpheresis®, chiamata anche lavaggio o pulizia del sangue, a Stoccarda (Germania): il plasma sanguigno viene filtrato fuori dal corpo e restituito. Unico centro INUSpheresis® nell’area di Stoccarda. Svolgimento, team e prezzi."),
    "medizin/help-apherese": ("Aferesi H.E.L.P. a Stoccarda · UMI Medicina",
         "Aferesi H.E.L.P. (HELP aferesi), una forma di plasmaferesi, presso UMI Stuttgart: uso off-label solo dopo valutazione medica. Funzionamento, svolgimento e costi previsti."),
    "longevity": ("Longevità a Stoccarda con supervisione medica · UMI Longevity",
         "UMI Longevity a Stoccarda: misurare, capire, agire. Check-up medici, profili di laboratorio, infusioni e pacchetti, senza promesse."),
    "longevity/check": ("Longevity Compass: check-up longevità a Stoccarda · UMI Longevity",
         "Longevity Compass presso UMI Stuttgart: check-up medico di longevità con profilo di laboratorio, misurazioni e piano personale."),
    "internistische-sprechstunde": ("Medicina interna e check-up a Stoccarda · UMI Medicina",
         "Accertamento internistico approfondito a Stoccarda-Vaihingen con esami di laboratorio, ECG a riposo ed ecografia addominale. Check-up UMI Compass Start, Plus e Vital (Vital con Lp(a) e indice omega-3)."),
    "gutscheine": ("Buoni regalo salute Stoccarda · UMI",
         "Buoni regalo di UMI Stuttgart a partire da 50 €, utilizzabili per tutte le prestazioni, validi tre anni. Inviati in PDF via e-mail."),
    "terminvereinbarung": ("Appuntamenti e contatti · UMI Stuttgart",
         "Prenoti un appuntamento presso UMI Stuttgart online tramite Doctolib, per telefono o via e-mail."),
    "ihr-besuch": ("La Sua visita: come arrivare e cosa aspettarsi · UMI Stuttgart",
         "Come trovare UMI Stuttgart a Stoccarda-Vaihingen e cosa aspettarsi al primo appuntamento."),
    "impressum": ("Note legali · UMI Stuttgart", "Note legali (Impressum) di UMI Stuttgart GmbH."),
    "datenschutzerklaerung-umi-stuttgart-gmbh": ("Informativa sulla privacy · UMI Stuttgart",
         "Informativa sulla privacy di UMI Stuttgart GmbH (traduzione italiana)."),
    "medizin": ("Medicina ambientale e olistica a Stoccarda · UMI Medicina",
        "UMI Medicina a Stoccarda-Vaihingen: trovare le cause di disturbi persistenti. Aree, aferesi, diagnostica, ipertermia. Prima visita prenotabile online."),
    "medizin/regenerationskuren": ("Regeneration Programmes: ipertermia, ossivenazione, laser a colori · UMI",
        "Regeneration Programmes a Stoccarda: ipertermia total body, ossivenazione e laser a colori come ciclo con programma fisso e prezzo indicativo."),
    "medizin/kinder": ("Naturopatia per bambini a Stoccarda · UMI Medicina",
        "Accompagnamento naturopatico dei bambini con la naturopata Aurelia Bürgler presso UMI Stoccarda-Vaihingen: tempo per parlare, omeopatia, fiori di Bach, ricostruzione intestinale, viaggi di fantasia."),
    "umweltmedizin": ("Medicina ambientale Stoccarda: test per metalli pesanti e sostanze nocive · UMI",
        "Test dei metalli pesanti a Stoccarda-Vaihingen: anamnesi ambientale, misurazione di metalli pesanti, pesticidi e PFAS nel sangue o nelle urine, profilo Focus Environment, valutazione e piano."),
    "labordiagnostik": ("Diagnostica di laboratorio privata a Stoccarda · UMI Medicina",
        "Diagnostica di laboratorio presso UMI Stoccarda con circa 500 parametri: stato immunitario, infiammazione, energia cellulare, Lp(a), indice omega-3, micronutrienti, metalli pesanti, analisi del SNA. Scelti dalla dottoressa dopo la prima visita."),
    "kosten": ("Costi di aferesi e plasmaferesi, GOÄ e rimborso · UMI Stoccarda",
        "Quanto costano aferesi, ipertermia e Longevity Compass? Costi indicativi secondo la GOÄ (tariffario ufficiale tedesco per le prestazioni mediche), preventivo su richiesta, aiuto per la domanda di rimborso."),
    "studien": ("Cosa mostrano gli studi sull’aferesi · UMI Stoccarda",
        "Studi sull’INUSpheresis® e su procedure di aferesi affini, ordinati per valori misurati: PFAS, microplastiche, marcatori infiammatori, lipidi nel sangue, Lp(a). Con i limiti di ogni studio."),
    "longevity/preise": ("Prezzi · UMI Longevity Stoccarda",
        "Tutti i prezzi di UMI Longevity in sintesi: Longevity Compass, NAD+, infusioni, cicli e INUSpheresis®. Costi indicativi secondo la GOÄ (tariffario ufficiale tedesco per le prestazioni mediche)."),
    "darmgesundheit": ("Salute intestinale e microbioma a Stoccarda · UMI Medicina",
        "Intestino e digestione presso UMI Stoccarda: analisi del microbioma, test per intolleranze alimentari, ricostruzione intestinale con un piano. Prima visita prenotabile online."),
    "longevity/infusionen": ("Infusioni a Stoccarda: Infusion Menu · UMI",
        "Infusion Menu presso UMI Stoccarda: 17 infusioni da Winter a NAD+, con un breve colloquio medico, senza modulo preliminare. Da circa 55 €."),
    "ganzkoerperhyperthermie": ("Ipertermia total body a Stoccarda · UMI",
        "Ipertermia a Stoccarda-Vaihingen: ipertermia total body moderata fino a 40,5 °C con wIRA, sotto controllo medico. Svolgimento, controindicazioni e costo per seduta."),
    "gutscheinbedingungen": ("Condizioni dei buoni · UMI Stoccarda",
        "Condizioni dei buoni regalo di UMI Stoccarda: validità, utilizzo, valore residuo, trasferibilità (traduzione di cortesia)."),
    "longevity/pflanzenwissen": ("Herbal Medicine: consulenza sulle piante medicinali a Stoccarda · UMI Longevity",
        "Capire le piante medicinali, usarle in sicurezza, prepararle da sé: consulenza con la nostra fitopratica Evelyn Gentsch, anche per la menopausa. UMI Stoccarda."),
    "longevity/nad-infusion": ("Infusione di NAD+ a Stoccarda · UMI Longevity",
        "Infusione di NAD+ (250 mg) e ciclo di NAD+ a Stoccarda, con colloquio medico e sotto sorveglianza. Svolgimento, durata e costo indicativo di circa 349 €."),
    "sub-health-syndrom": ("Sempre stanco? Valutare l’esaurimento a Stoccarda · UMI",
        "Esaurimento ed energia: trovare le cause quando è sempre stanco e i valori sono normali. Prima visita o Stress Reset presso UMI Stoccarda."),
    "energie-check": ("Energy Compass: sempre stanco? · UMI Stoccarda",
        "Energy Compass presso UMI Stoccarda: valutare l’esaurimento con neurostress, energia cellulare, micronutrienti, indice omega-3, analisi del SNA e piano terapeutico. Prenotazione online."),
    "ueber-uns/namrata-kafle": ('Namrata Kafle – medico, direzione medica | UMI Stuttgart',
        'Namrata Kafle dirige l’attività medica di UMI Stuttgart a Vaihingen: medicina interna, check-up, medicina ambientale e supervisione medica dell’aferesi. Percorso professionale e ambiti di attività.'),
    "ueber-uns": ("Team · UMI Stoccarda",
        "Scopri il team di UMI Stoccarda: dottoressa, naturopata e infermiere diplomate con esperienza in dialisi e aferesi."),
    "long-covid-sprechstunde": ("Disturbi dopo infezioni · UMI Medicina Stoccarda",
        "Disturbi persistenti dopo un’infezione o una vaccinazione: valutazione approfondita e accompagnamento a Stoccarda-Vaihingen. Colloquio preliminare anche in video in caso di viaggio lungo."),
    "longevity/supplement-analyse": ("Analisi dei micronutrienti a Stoccarda · UMI Longevity",
        "Nutrient Compass (Supplement Analysis) presso UMI Stoccarda: misurare lo stato dei micronutrienti e l’indice omega-3, verificare i propri integratori e ricevere un piano scritto."),
    "longevity/regenerationskuren": ("Regeneration Programmes · UMI Longevity Stoccarda",
        "Ipertermia total body, ossivenazione o laser a colori come ciclo con appuntamenti fissi presso UMI Longevity a Stoccarda. Dopo un colloquio medico preliminare."),
    "ganzheitliche-sprechstunde": ("Medicina olistica a Stoccarda · UMI Medicina",
        "Medicina olistica a Stoccarda-Vaihingen: prima visita approfondita, medicina convenzionale e naturopatia insieme. Studio privato UMI Stoccarda."),
    "karriere-stellenangebote-jobs": ("Carriera e offerte di lavoro · UMI Stoccarda",
        "Lavorare presso UMI Stoccarda: specialista in aferesi, medico, sostituzioni. Team piccolo, orari regolari, Stoccarda-Vaihingen."),
    "widerruf": ("Recedere da un contratto · UMI Stoccarda",
        "Recedere da un buono acquistato online presso UMI Stoccarda: modulo con conferma di ricezione, entro 14 giorni senza indicarne i motivi."),
    "einloesen": ("Utilizzare un buono · UMI Stoccarda",
        "Come utilizzare il buono di UMI Stoccarda: prenotare un appuntamento, portare il buono, decidere insieme nel colloquio medico cosa fa per Lei."),
    "gutscheine/wunschbetrag": ("Buono con importo a scelta · UMI Stoccarda",
        "Buono regalo di UMI Stoccarda con importo a scelta a partire da 50 €."),
    "praxis": ("I nostri locali · UMI Stoccarda",
        "Impressioni dello studio UMI Stoccarda a Stoccarda-Vaihingen: reception, studi medici, sale di trattamento, sala infusioni, sala INUSpheresis®."),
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
    voucher_terms="Condizioni dei buoni", cancel="Recedere dal contratto", kompass="Longevity Compass",
)

B.einrichten(
    globals(), lang="it", name="Italiano", kurz="IT", locale="it_IT", ui=UI, titel=TITEL, geld=B.geld_punkt,
    # Rechnungen auf Wunsch in anderen Sprachen (CoCo 01.01.2027), live erst mit config.AUSLAND["live"]
    hinweis=(("Questa è una traduzione del nostro sito tedesco. La corrispondenza con il personale dello studio avviene "
            "in tedesco o in inglese. La prenotazione online tramite Doctolib e i moduli sono in tedesco. Su esplicita richiesta possiamo emettere le fatture anche in inglese o in altre lingue. "
            "Ci scriva a {mail}.") if B.ausland_neu() else
             ("Questa è una traduzione del nostro sito tedesco. La corrispondenza con il personale dello studio avviene "
            "in tedesco o in inglese. La prenotazione online tramite Doctolib, i moduli e le fatture sono in tedesco. "
            "Ci scriva a {mail}.")),
)
