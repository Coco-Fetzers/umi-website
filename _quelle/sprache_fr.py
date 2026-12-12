"""
Französische Fassung der Website (ab 12.12.2026). Texte: _quelle/uebersetzung_fr.txt.
Gemeinsamer Rahmen: sprache_basis.py. HWG: nur freigegebene deutsche Aussagen übersetzen.
Ansprache: vous.
"""
import sprache_basis as B

TITEL = {
    "": ("UMI Stuttgart · Médecine environnementale et centre INUSpheresis®",
         "Cabinet privé à Stuttgart-Vaihingen : diagnostic approfondi, médecine environnementale, INUSpheresis® et aphérèse H.E.L.P., longévité avec suivi médical."),
    "inuspherese-zentrum-stuttgart": ("Centre INUSpheresis® Stuttgart : filtration du plasma sanguin (aphérèse) · UMI",
         "INUSpheresis® à Stuttgart : votre plasma sanguin est filtré à l’extérieur du corps puis restitué. Seul prestataire INUSpheresis® de la région de Stuttgart. Déroulement, équipe et prix."),
    "medizin/help-apherese": ("Aphérèse H.E.L.P. à Stuttgart · UMI Médecine",
         "Aphérèse H.E.L.P. chez UMI Stuttgart : usage hors AMM uniquement après évaluation médicale. Fonctionnement, déroulement et coûts prévisionnels."),
    "longevity": ("Longévité à Stuttgart avec suivi médical · UMI Longevity",
         "UMI Longevity à Stuttgart : mesurer, comprendre, agir. Bilans médicaux, profils de laboratoire, perfusions et forfaits, sans promesses."),
    "longevity/check": ("Longevity Kompass : bilan longévité à Stuttgart · UMI Longevity",
         "Longevity Kompass chez UMI Stuttgart : bilan médical de longévité avec profil de laboratoire, mesures et plan personnel."),
    "internistische-sprechstunde": ("Médecine interne et bilans de santé à Stuttgart · UMI Médecine",
         "Bilan de médecine interne approfondi à Stuttgart-Vaihingen avec analyses, ECG de repos et échographie abdominale. Bilans UMI Kompass Start, Plus et Vital."),
    "gutscheine": ("Bons cadeaux santé Stuttgart · UMI",
         "Bons cadeaux d’UMI Stuttgart à partir de 50 €, valables pour toutes les prestations pendant trois ans. Envoyés en PDF par e-mail."),
    "terminvereinbarung": ("Rendez-vous et contact · UMI Stuttgart",
         "Prenez rendez-vous chez UMI Stuttgart en ligne via Doctolib, par téléphone ou par e-mail."),
    "ihr-besuch": ("Votre visite : accès et déroulement · UMI Stuttgart",
         "Comment trouver UMI Stuttgart à Stuttgart-Vaihingen et à quoi vous attendre lors de votre premier rendez-vous."),
    "impressum": ("Mentions légales · UMI Stuttgart", "Mentions légales (Impressum) d’UMI Stuttgart GmbH."),
    "datenschutzerklaerung-umi-stuttgart-gmbh": ("Politique de confidentialité · UMI Stuttgart",
         "Politique de confidentialité d’UMI Stuttgart GmbH (traduction française)."),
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
    voucher_terms="Conditions des bons cadeaux (en allemand)", cancel="Résilier un contrat",
)

B.einrichten(
    globals(), lang="fr", name="Français", kurz="FR", locale="fr_FR", ui=UI, titel=TITEL, geld=B.geld_leer,
    hinweis="Ceci est une traduction de notre site allemand. La correspondance avec le personnel du cabinet se fait "
            "en allemand ou en anglais. La prise de rendez-vous en ligne via Doctolib, les formulaires et les factures "
            "sont en allemand. Écrivez-nous à {mail}.",
)
