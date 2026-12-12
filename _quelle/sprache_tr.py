"""
Türkische Fassung der Website (ab 12.12.2026). Texte: _quelle/uebersetzung_tr.txt.
Gemeinsamer Rahmen: sprache_basis.py. HWG: nur freigegebene deutsche Aussagen übersetzen.
Ansprache: siz.
"""
import sprache_basis as B

TITEL = {
    "": ("UMI Stuttgart · Çevre Hekimliği ve INUSpheresis® Merkezi",
         "Stuttgart-Vaihingen’de özel muayenehane: kapsamlı tanı, çevre hekimliği, INUSpheresis® ve H.E.L.P. aferezi, hekim gözetiminde longevity."),
    "inuspherese-zentrum-stuttgart": ("INUSpheresis® Merkezi Stuttgart: Kan Plazması Filtrasyonu (Aferez) · UMI",
         "Stuttgart’ta INUSpheresis®: kan plazmanız vücut dışında filtrelenir ve geri verilir. Stuttgart bölgesindeki tek INUSpheresis® sağlayıcısı. Süreç, ekip ve fiyatlar."),
    "medizin/help-apherese": ("Stuttgart’ta H.E.L.P. Aferezi · UMI Tıp",
         "UMI Stuttgart’ta H.E.L.P. aferezi: endikasyon dışı kullanım yalnızca hekim değerlendirmesinden sonra. İşleyiş, süreç ve tahmini maliyetler."),
    "longevity": ("Stuttgart’ta Hekim Gözetiminde Longevity · UMI Longevity",
         "Stuttgart’ta UMI Longevity: ölçmek, anlamak, harekete geçmek. Tıbbi check-up’lar, laboratuvar profilleri, infüzyonlar ve paketler, vaat olmadan."),
    "longevity/check": ("Longevity Compass: Stuttgart’ta Longevity Check-up · UMI Longevity",
         "UMI Stuttgart’ta Longevity Compass: laboratuvar profili, ölçümler ve kişisel plan içeren tıbbi longevity check-up’ı."),
    "internistische-sprechstunde": ("Stuttgart’ta İç Hastalıkları ve Check-up · UMI Tıp",
         "Stuttgart-Vaihingen’de laboratuvar, istirahat EKG’si ve üst karın ultrasonu ile kapsamlı dahiliye muayenesi. UMI Compass Start, Plus ve Vital check-up’ları."),
    "gutscheine": ("Sağlık Hediye Çekleri Stuttgart · UMI",
         "UMI Stuttgart hediye çekleri 50 €’dan başlayan fiyatlarla, tüm hizmetlerde geçerli, üç yıl geçerlilik. E-posta ile PDF olarak gönderilir."),
    "terminvereinbarung": ("Randevu ve İletişim · UMI Stuttgart",
         "UMI Stuttgart’tan Doctolib üzerinden çevrimiçi, telefonla veya e-posta ile randevu alın."),
    "ihr-besuch": ("Ziyaretiniz: Ulaşım ve Süreç · UMI Stuttgart",
         "Stuttgart-Vaihingen’deki UMI Stuttgart’a nasıl ulaşırsınız ve ilk randevunuzda sizi neler bekler."),
    "impressum": ("Künye · UMI Stuttgart", "UMI Stuttgart GmbH künyesi (Impressum)."),
    "datenschutzerklaerung-umi-stuttgart-gmbh": ("Gizlilik Politikası · UMI Stuttgart",
         "UMI Stuttgart GmbH gizlilik politikası (Türkçe çeviri)."),
}

UI = dict(
    skip="İçeriğe geç", sprache="Dil", home="Ana sayfa", preview="Yeni web sitesinin önizlemesi · herkese açık değil",
    brand_aria="UMI Stuttgart, ana sayfa", medicine="Tıp", medicine_lang="Tıp", menu="Menü", menu_aria="Ana menü",
    nav_inus="INUSpheresis®", nav_help="H.E.L.P. Aferezi", nav_longevity="Longevity", nav_checkups="Check-up",
    nav_vouchers="Hediye çekleri", your_visit="Ziyaretiniz", contact="Randevu ve iletişim", book="Randevu al",
    call="Ara", phone="Telefon", email="E-posta", institut="UMI Stuttgart – Çevre Hekimliği Enstitüsü",
    land="Almanya", internal="İç hastalıkları ve check-up", overview="Genel bakış", practice="Muayenehane",
    reviews="Google yorumları", hours_label="Çalışma saatleri", hours="Pazartesi–Cuma, 08:30–16:30",
    legal="Künye", privacy="Gizlilik", cookie="Çerez ayarları",
    voucher_terms="Hediye çeki koşulları", cancel="Sözleşmeden cayma", kompass="Longevity Compass",
)

B.einrichten(
    globals(), lang="tr", name="Türkçe", kurz="TR", locale="tr_TR", ui=UI, titel=TITEL, geld=B.geld_punkt,
    hinweis="Bu sayfa Almanca web sitemizin çevirisidir. Muayenehane personeliyle yazışmalar Almanca veya İngilizce "
            "yapılır. Doctolib üzerinden çevrimiçi randevu, formlar ve faturalar Almancadır. Bize {mail} adresinden "
            "yazabilirsiniz.",
)
