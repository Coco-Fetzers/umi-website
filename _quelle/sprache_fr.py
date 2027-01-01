"""
Französische Fassung der Website (ab 12.12.2026). Texte: _quelle/uebersetzung_fr.txt.
Gemeinsamer Rahmen: sprache_basis.py. HWG: nur freigegebene deutsche Aussagen übersetzen.
Ansprache: vous.
"""
import sprache_basis as B

TITEL = {
    "": ("UMI Stuttgart · Médecine environnementale et centre INUSpheresis®",
         "Cabinet privé à Stuttgart-Vaihingen : diagnostic approfondi, médecine environnementale, INUSpheresis® et aphérèse H.E.L.P., longévité avec suivi médical."),
    "inuspherese-zentrum-stuttgart": ("Centre INUSpheresis® Stuttgart : plasmaphérèse par double filtration en Allemagne · UMI",
         "INUSpheresis® (plasmaphérèse par double filtration) à Stuttgart, en Allemagne : votre plasma sanguin est filtré à l’extérieur du corps puis restitué. Seul prestataire INUSpheresis® de la région de Stuttgart. Déroulement, équipe et prix."),
    "medizin/help-apherese": ("Aphérèse H.E.L.P. à Stuttgart · UMI Médecine",
         "Aphérèse H.E.L.P. (HELP aphérèse), une forme de plasmaphérèse, chez UMI Stuttgart : usage hors AMM après avis médical. Fonctionnement, déroulement et coûts prévisionnels."),
    "longevity": ("Longévité à Stuttgart avec suivi médical · UMI Longevity",
         "UMI Longevity à Stuttgart : mesurer, comprendre, agir. Bilans médicaux, profils de laboratoire, perfusions et forfaits, sans promesses."),
    "longevity/check": ("Longevity Compass : bilan longévité à Stuttgart · UMI Longevity",
         "Longevity Compass chez UMI Stuttgart : bilan médical de longévité avec profil de laboratoire, mesures et plan personnel."),
    "internistische-sprechstunde": ("Médecine interne et bilans de santé à Stuttgart · UMI Médecine",
         "Bilan de médecine interne approfondi à Stuttgart-Vaihingen avec analyses, ECG de repos et échographie abdominale. Bilans UMI Compass Start, Plus et Vital (Vital avec Lp(a) et indice oméga-3)."),
    "gutscheine": ("Bons cadeaux santé Stuttgart · UMI",
         "Bons cadeaux d’UMI Stuttgart à partir de 50 €, valables pour toutes les prestations pendant trois ans. Envoyés en PDF par e-mail."),
    "terminvereinbarung": ("Rendez-vous et contact · UMI Stuttgart",
         "Prenez rendez-vous chez UMI Stuttgart en ligne via Doctolib, par téléphone ou par e-mail."),
    "ihr-besuch": ("Votre visite : accès et déroulement · UMI Stuttgart",
         "Comment trouver UMI Stuttgart à Stuttgart-Vaihingen et à quoi vous attendre lors de votre premier rendez-vous."),
    "impressum": ("Mentions légales · UMI Stuttgart", "Mentions légales (Impressum) d’UMI Stuttgart GmbH."),
    "datenschutzerklaerung-umi-stuttgart-gmbh": ("Politique de confidentialité · UMI Stuttgart",
         "Politique de confidentialité d’UMI Stuttgart GmbH (traduction française)."),
    "medizin": ("Médecine environnementale et holistique à Stuttgart · UMI Médecine",
        "UMI Médecine à Stuttgart-Vaihingen : trouver les causes de troubles persistants. Domaines, aphérèse, diagnostic, hyperthermie. Première consultation en ligne."),
    "medizin/regenerationskuren": ("Regeneration Programmes : hyperthermie, oxyvénation, laser couleur · UMI",
        "Regeneration Programmes à Stuttgart : hyperthermie du corps entier, oxyvénation et laser couleur en cure, avec déroulement fixe et prix prévisionnel."),
    "medizin/kinder": ("Naturopathie pour enfants à Stuttgart · UMI Médecine",
        "Accompagnement naturopathique des enfants avec la naturopathe Aurelia Bürgler chez UMI Stuttgart-Vaihingen : du temps pour parler, homéopathie, fleurs de Bach, flore intestinale, voyages imaginaires."),
    "umweltmedizin": ("Médecine environnementale Stuttgart : dépistage des métaux lourds et polluants · UMI",
        "Dépistage des métaux lourds à Stuttgart-Vaihingen : anamnèse environnementale, mesure des métaux lourds, pesticides et PFAS dans le sang ou l’urine, profil Focus Environment, interprétation et plan."),
    "labordiagnostik": ("Diagnostic de laboratoire privé à Stuttgart · UMI Médecine",
        "Diagnostic de laboratoire chez UMI Stuttgart avec environ 500 paramètres : statut immunitaire, inflammation, énergie cellulaire, Lp(a), indice oméga-3, micronutriments, métaux lourds, analyse du SNA. Choisis par la médecin après la première consultation."),
    "kosten": ("Prix de la plasmaphérèse et de l’aphérèse, GOÄ et remboursement · UMI Stuttgart",
        "Combien coûtent l’aphérèse, l’hyperthermie et le Longevity Compass ? Coûts prévisionnels selon la GOÄ (barème des honoraires médicaux en Allemagne), devis sur demande, aide pour la demande de remboursement."),
    "studien": ("Ce que montrent les études sur l’aphérèse · UMI Stuttgart",
        "Études sur l’INUSpheresis® et les procédés d’aphérèse apparentés, classées par valeurs mesurées : PFAS, microplastiques, marqueurs inflammatoires, lipides sanguins, Lp(a). Avec les limites de chaque étude."),
    "longevity/preise": ("Prix · UMI Longevity Stuttgart",
        "Tous les prix d’UMI Longevity en un coup d’œil : Longevity Compass, NAD+, perfusions, cures et INUSpheresis®. Coûts prévisionnels selon la GOÄ."),
    "darmgesundheit": ("Santé intestinale et microbiome à Stuttgart · UMI Médecine",
        "Intestin et digestion chez UMI Stuttgart : analyse du microbiome, tests d’intolérances alimentaires, reconstruction de la flore avec un plan. Première consultation en ligne."),
    "longevity/infusionen": ("Perfusions à Stuttgart : Infusion Menu · UMI",
        "Infusion Menu chez UMI Stuttgart : 17 perfusions de Winter à NAD+, avec un court entretien médical, sans formulaire préalable. À partir d’environ 55 €."),
    "ganzkoerperhyperthermie": ("Hyperthermie du corps entier à Stuttgart · UMI",
        "Hyperthermie à Stuttgart-Vaihingen : hyperthermie modérée du corps entier jusqu’à 40,5 °C avec wIRA, sous surveillance médicale. Déroulement, contre-indications et coût par séance."),
    "gutscheinbedingungen": ("Conditions des bons cadeaux · UMI Stuttgart",
        "Conditions des bons cadeaux d’UMI Stuttgart : validité, utilisation, valeur restante, transmissibilité (traduction de courtoisie)."),
    "longevity/pflanzenwissen": ("Herbal Medicine : conseils sur les plantes médicinales à Stuttgart · UMI Longevity",
        "Comprendre les plantes médicinales, les utiliser en toute sécurité, les préparer soi-même : conseils de notre phytopraticienne Evelyn Gentsch, y compris pour la ménopause. UMI Stuttgart."),
    "longevity/nad-infusion": ("Perfusion de NAD+ à Stuttgart · UMI Longevity",
        "Perfusion de NAD+ (250 mg) et cure de NAD+ à Stuttgart, avec entretien médical et sous surveillance. Déroulement, durée et coût prévisionnel d’environ 349 €."),
    "sub-health-syndrom": ("Toujours fatigué ? Bilan de l’épuisement à Stuttgart · UMI",
        "Épuisement et énergie : trouver les causes quand vous êtes toujours fatigué et que vos résultats sont normaux. Première consultation ou Stress Reset chez UMI Stuttgart."),
    "energie-check": ("Energy Compass : toujours fatigué ? · UMI Stuttgart",
        "Energy Compass chez UMI Stuttgart : bilan de l’épuisement avec neurostress, énergie cellulaire, micronutriments, indice oméga-3, analyse du SNA et plan de traitement. Rendez-vous en ligne."),
    "ueber-uns/namrata-kafle": ('Namrata Kafle – médecin, direction médicale | UMI Stuttgart',
        'Namrata Kafle dirige le travail médical d’UMI Stuttgart à Vaihingen : médecine interne, bilans de santé, médecine environnementale et encadrement médical de l’aphérèse. Parcours et domaines d’intervention.'),
    "ueber-uns": ("Équipe · UMI Stuttgart",
        "Découvrez l’équipe d’UMI Stuttgart : médecin, naturopathe et infirmières diplômées expérimentées en dialyse et aphérèse."),
    "long-covid-sprechstunde": ("Troubles après une infection · UMI Médecine Stuttgart",
        "Troubles persistants après une infection ou une vaccination : bilan approfondi et accompagnement à Stuttgart-Vaihingen. Entretien préalable par vidéo en cas de long trajet."),
    "longevity/supplement-analyse": ("Analyse des micronutriments à Stuttgart · UMI Longevity",
        "Nutrient Compass (Supplement Analysis) chez UMI Stuttgart : mesurer votre statut en micronutriments et l’indice oméga-3, vérifier vos compléments et recevoir un plan écrit."),
    "longevity/regenerationskuren": ("Regeneration Programmes · UMI Longevity Stuttgart",
        "Hyperthermie du corps entier, oxyvénation ou laser couleur en cure avec rendez-vous fixes chez UMI Longevity à Stuttgart. Après un entretien médical préalable."),
    "ganzheitliche-sprechstunde": ("Médecine holistique à Stuttgart · UMI Médecine",
        "Médecine holistique à Stuttgart-Vaihingen : première consultation approfondie, médecine conventionnelle et naturopathie réunies. Cabinet privé UMI Stuttgart."),
    "karriere-stellenangebote-jobs": ("Carrière et offres d’emploi · UMI Stuttgart",
        "Emplois chez UMI Stuttgart : spécialiste en aphérèse, médecin, remplacement. Petite équipe, horaires réguliers, Stuttgart-Vaihingen."),
    "widerruf": ("Se rétracter d’un contrat · UMI Stuttgart",
        "Se rétracter d’un bon cadeau acheté en ligne chez UMI Stuttgart : formulaire avec accusé de réception, dans les 14 jours sans motif."),
    "einloesen": ("Utiliser un bon cadeau · UMI Stuttgart",
        "Comment utiliser votre bon cadeau UMI Stuttgart : prendre rendez-vous, apporter le bon, décider ensemble lors de l’entretien médical ce qui vous convient."),
    "gutscheine/wunschbetrag": ("Bon cadeau d’un montant libre · UMI Stuttgart",
        "Bon cadeau UMI Stuttgart d’un montant libre à partir de 50 €."),
    "praxis": ("Nos locaux · UMI Stuttgart",
        "Aperçu du cabinet UMI Stuttgart à Stuttgart-Vaihingen : accueil, cabinets de consultation, salles de soins, salle de perfusion, salle INUSpheresis®."),
}

UI = dict(
    skip="Aller au contenu", sprache="Langue", home="Accueil", preview="Aperçu du nouveau site · non public",
    brand_aria="UMI Stuttgart, page d’accueil", medicine="Médecine", medicine_lang="Médecine", menu="Menu",
    menu_aria="Menu principal", nav_inus="INUSpheresis®", nav_help="Aphérèse H.E.L.P.", nav_longevity="Longévité",
    nav_checkups="Bilans de santé", nav_vouchers="Bons cadeaux", your_visit="Votre visite",
    contact="Rendez-vous et contact", book="Prendre rendez-vous", call="Appeler", phone="Téléphone", email="E-mail",
    institut="UMI Stuttgart – Institut de médecine environnementale", land="Allemagne",
    internal="Médecine interne et bilans de santé", overview="Vue d’ensemble", practice="Cabinet",
    reviews="Avis sur Google", hours_label="Horaires d’ouverture", hours="Du lundi au vendredi, de 8 h 30 à 16 h 30",
    legal="Mentions légales", privacy="Confidentialité", cookie="Paramètres des cookies",
    voucher_terms="Conditions des bons cadeaux", cancel="Se rétracter du contrat", kompass="Longevity Compass",
)

B.einrichten(
    globals(), lang="fr", name="Français", kurz="FR", locale="fr_FR", ui=UI, titel=TITEL, geld=B.geld_leer,
    # Rechnungen auf Wunsch in anderen Sprachen (CoCo 01.01.2027), live erst mit config.AUSLAND["live"]
    hinweis=(("Ceci est une traduction de notre site allemand. La correspondance avec le personnel du cabinet se fait "
            "en allemand ou en anglais. La prise de rendez-vous en ligne via Doctolib et les formulaires sont en allemand. "
            "Sur demande expresse, nous pouvons aussi établir les factures en anglais ou dans d’autres langues. Écrivez-nous à {mail}.") if B.ausland_neu() else
             ("Ceci est une traduction de notre site allemand. La correspondance avec le personnel du cabinet se fait "
            "en allemand ou en anglais. La prise de rendez-vous en ligne via Doctolib, les formulaires et les factures "
            "sont en allemand. Écrivez-nous à {mail}.")),
)
