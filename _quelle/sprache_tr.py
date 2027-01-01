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
         "UMI Stuttgart’ta H.E.L.P. aferezi (HELP aferezi): endikasyon dışı kullanım yalnızca hekim değerlendirmesinden sonra. İşleyiş, süreç ve tahmini maliyetler."),
    "longevity": ("Stuttgart’ta Hekim Gözetiminde Longevity · UMI Longevity",
         "Stuttgart’ta UMI Longevity: ölçmek, anlamak, harekete geçmek. Tıbbi check-up’lar, laboratuvar profilleri, infüzyonlar ve paketler, vaat olmadan."),
    "longevity/check": ("Longevity Compass: Stuttgart’ta Longevity Check-up · UMI Longevity",
         "UMI Stuttgart’ta Longevity Compass: laboratuvar profili, ölçümler ve kişisel plan içeren tıbbi longevity check-up’ı."),
    "internistische-sprechstunde": ("Stuttgart’ta İç Hastalıkları ve Check-up · UMI Tıp",
         "Stuttgart-Vaihingen’de laboratuvar, istirahat EKG’si ve üst karın ultrasonu ile kapsamlı dahiliye muayenesi. UMI Compass Start, Plus ve Vital check-up’ları (Vital’de Lp(a) ve Omega-3 indeksi)."),
    "gutscheine": ("Sağlık Hediye Çekleri Stuttgart · UMI",
         "UMI Stuttgart hediye çekleri 50 €’dan başlayan fiyatlarla, tüm hizmetlerde geçerli, üç yıl geçerlilik. E-posta ile PDF olarak gönderilir."),
    "terminvereinbarung": ("Randevu ve İletişim · UMI Stuttgart",
         "UMI Stuttgart’tan Doctolib üzerinden çevrimiçi, telefonla veya e-posta ile randevu alın."),
    "ihr-besuch": ("Ziyaretiniz: Ulaşım ve Süreç · UMI Stuttgart",
         "Stuttgart-Vaihingen’deki UMI Stuttgart’a nasıl ulaşırsınız ve ilk randevunuzda sizi neler bekler."),
    "impressum": ("Künye · UMI Stuttgart", "UMI Stuttgart GmbH künyesi (Impressum)."),
    "datenschutzerklaerung-umi-stuttgart-gmbh": ("Gizlilik Politikası · UMI Stuttgart",
         "UMI Stuttgart GmbH gizlilik politikası (Türkçe çeviri)."),
    "medizin": ("Stuttgart’ta çevre tıbbı ve bütüncül tıp · UMI Tıp",
        "Stuttgart-Vaihingen’de UMI Tıp: kalıcı şikâyetlerin nedenlerini bulmak. Odak alanları, aferez, teşhis, hipertermi. İlk görüşme için online randevu."),
    "medizin/regenerationskuren": ("Regeneration Programmes: hipertermi, oksivenasyon, renkli lazer · UMI",
        "Stuttgart’ta Regeneration Programmes: tüm vücut hipertermisi, oksivenasyon ve renkli lazer, sabit akışlı ve yaklaşık fiyatlı kür olarak."),
    "medizin/kinder": ("Stuttgart’ta çocuklar için doğal tedavi · UMI Tıp",
        "UMI Stuttgart-Vaihingen’de Heilpraktikerin Aurelia Bürgler ile çocuklara doğal tedavi eşliği: görüşmeye zaman, homeopati, Bach çiçekleri, bağırsak florası, hayal yolculukları."),
    "umweltmedizin": ("Stuttgart’ta çevre tıbbı: ağır metal ve zararlı madde testi · UMI",
        "Stuttgart-Vaihingen’de ağır metal testi: çevre tıbbı anamnezi, kanda veya idrarda ağır metal, pestisit ve PFAS ölçümü, UMI Focus Environment profili, değerlendirme ve plan."),
    "labordiagnostik": ("Stuttgart’ta özel laboratuvar teşhisi · UMI Tıp",
        "UMI Stuttgart’ta yaklaşık 500 değerle laboratuvar teşhisi: bağışıklık durumu, inflamasyon, hücre enerjisi, Lp(a), Omega-3 indeksi, mikro besinler, ağır metaller, VNS analizi. İlk görüşmeden sonra hekim tarafından seçilir."),
    "kosten": ("Aferez maliyetleri, GOÄ ve geri ödeme · UMI Stuttgart",
        "Aferez, hipertermi ve Longevity Compass ne kadar tutar? GOÄ’ye (Almanya’da tıbbi hizmetler için resmî ücret tarifesi) göre yaklaşık maliyetler, istek üzerine maliyet tahmini, geri ödeme başvurusunda yardım."),
    "studien": ("Aferez çalışmaları ne gösteriyor · UMI Stuttgart",
        "INUSpheresis® ve benzer aferez yöntemleri üzerine çalışmalar, ölçülen değerlere göre: PFAS, mikroplastik, inflamasyon değerleri, kan yağları, Lp(a). Her çalışmanın sınırlarıyla."),
    "longevity/preise": ("Fiyatlar · UMI Longevity Stuttgart",
        "UMI Longevity’nin tüm fiyatlarına genel bakış: Longevity Compass, NAD+, infüzyonlar, kürler ve INUSpheresis®. GOÄ’ye (Almanya’da tıbbi hizmetler için resmî ücret tarifesi) göre yaklaşık maliyetler."),
    "darmgesundheit": ("Stuttgart’ta bağırsak sağlığı ve mikrobiyom · UMI Tıp",
        "UMI Stuttgart’ta bağırsak ve sindirim: mikrobiyom analizi, gıda intoleransı testleri, planlı bağırsak florası yapılandırması. İlk görüşme için online randevu."),
    "longevity/infusionen": ("Stuttgart’ta infüzyonlar: Infusion Menu · UMI",
        "UMI Stuttgart’ta Infusion Menu: Winter’dan NAD+’ya 17 infüzyon, kısa hekim görüşmesiyle, önceden form olmadan. Yakl. 55 € itibaren."),
    "ganzkoerperhyperthermie": ("Stuttgart’ta tüm vücut hipertermisi · UMI",
        "Stuttgart-Vaihingen’de hipertermi: wIRA ile 40,5 °C’ye kadar orta düzey tüm vücut hipertermisi, hekim gözetiminde. Akış, kontrendikasyonlar ve seans başına maliyet."),
    "gutscheinbedingungen": ("Hediye çeki koşulları · UMI Stuttgart",
        "UMI Stuttgart hediye çeki koşulları: geçerlilik, kullanım, kalan değer, devredilebilirlik (bilgi amaçlı çeviri)."),
    "longevity/pflanzenwissen": ("Herbal Medicine: Stuttgart’ta şifalı bitki danışmanlığı · UMI Longevity",
        "Şifalı bitkileri anlamak, güvenle kullanmak, kendiniz hazırlamak: fitopratisyenimiz Evelyn Gentsch ile danışmanlık, menopoz için de. UMI Stuttgart."),
    "longevity/nad-infusion": ("Stuttgart’ta NAD+ infüzyonu · UMI Longevity",
        "Stuttgart’ta NAD+ infüzyonu (250 mg) ve NAD+ kürü, hekim görüşmesiyle ve gözetim altında. Akış, süre ve yakl. 349 € maliyet."),
    "sub-health-syndrom": ("Hep yorgun musunuz? Stuttgart’ta bitkinliği değerlendirmek · UMI",
        "Bitkinlik ve enerji: hep yorgunsanız ve değerler normalse nedenleri bulmak. UMI Stuttgart’ta ilk görüşme veya Stress Reset."),
    "energie-check": ("Energy Compass: hep yorgun musunuz? · UMI Stuttgart",
        "UMI Stuttgart’ta Energy Compass: nörostres, hücre enerjisi, mikro besinler, Omega-3 indeksi, VNS analizi ve tedavi planı ile bitkinliği değerlendirmek. Online randevu."),
    "ueber-uns/namrata-kafle": ('Namrata Kafle – Hekim, Tıbbi Direktör | UMI Stuttgart',
        'Namrata Kafle, Vaihingen’deki UMI Stuttgart’ta tıbbi çalışmaları yönetiyor: iç hastalıkları, check-up’lar, çevre hekimliği ve aferezin tıbbi gözetimi. Kariyeri ve çalışma alanları.'),
    "ueber-uns": ("Ekip · UMI Stuttgart",
        "UMI Stuttgart ekibini tanıyın: diyaliz ve aferez deneyimli hekim, Heilpraktikerin ve diplomalı hemşireler."),
    "long-covid-sprechstunde": ("Enfeksiyon sonrası şikâyetler · UMI Tıp Stuttgart",
        "Enfeksiyon veya aşı sonrası kalıcı şikâyetler: Stuttgart-Vaihingen’de kapsamlı değerlendirme ve eşlik. Uzak mesafeden gelenler için ön görüşme video ile de."),
    "longevity/supplement-analyse": ("Stuttgart’ta mikro besin analizi · UMI Longevity",
        "UMI Stuttgart’ta Nutrient Compass (Supplement Analysis): mikro besin durumunu ve Omega-3 indeksini ölçmek, kendi takviyelerinizi kontrol etmek ve yazılı bir plan almak."),
    "longevity/regenerationskuren": ("Regeneration Programmes · UMI Longevity Stuttgart",
        "Stuttgart’ta UMI Longevity’de tüm vücut hipertermisi, oksivenasyon veya renkli lazer, sabit randevulu kür olarak. Hekimle ön görüşmeden sonra."),
    "ganzheitliche-sprechstunde": ("Stuttgart’ta bütüncül tıp · UMI Tıp",
        "Stuttgart-Vaihingen’de bütüncül tıp: ayrıntılı ilk görüşme, konvansiyonel tıp ve doğal tedavi bir arada. UMI Stuttgart özel muayenehanesi."),
    "karriere-stellenangebote-jobs": ("Kariyer ve iş ilanları · UMI Stuttgart",
        "UMI Stuttgart’ta çalışmak: aferez uzmanı, hekim, vekillik. Küçük ekip, düzenli çalışma saatleri, Stuttgart-Vaihingen."),
    "widerruf": ("Sözleşmeden cayma · UMI Stuttgart",
        "UMI Stuttgart’tan online satın alınan bir hediye çekinden cayma: alındı onaylı form, 14 gün içinde gerekçe göstermeden."),
    "einloesen": ("Hediye çekini kullanma · UMI Stuttgart",
        "UMI Stuttgart hediye çekinizi nasıl kullanırsınız: randevu alın, hediye çekini getirin, size neyin iyi geleceğine hekim görüşmesinde birlikte karar verin."),
    "gutscheine/wunschbetrag": ("İstediğiniz tutarda hediye çeki · UMI Stuttgart",
        "UMI Stuttgart’tan 50 € itibaren istediğiniz tutarda hediye çeki."),
    "praxis": ("Mekânlarımız · UMI Stuttgart",
        "Stuttgart-Vaihingen’deki UMI Stuttgart muayenehanesinden izlenimler: resepsiyon, muayene odaları, tedavi odaları, infüzyon odası, INUSpheresis® odası."),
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
    # Rechnungen auf Wunsch in anderen Sprachen (CoCo 01.01.2027), live erst mit config.AUSLAND["live"]
    hinweis=(("Bu sayfa Almanca web sitemizin çevirisidir. Muayenehane personeliyle yazışmalar Almanca veya İngilizce "
            "yapılır. Doctolib üzerinden çevrimiçi randevu ve formlar Almancadır. Özel talep üzerine faturaları İngilizce veya başka dillerde de düzenleyebiliriz. Bize {mail} adresinden "
            "yazabilirsiniz.") if B.ausland_neu() else
             ("Bu sayfa Almanca web sitemizin çevirisidir. Muayenehane personeliyle yazışmalar Almanca veya İngilizce "
            "yapılır. Doctolib üzerinden çevrimiçi randevu, formlar ve faturalar Almancadır. Bize {mail} adresinden "
            "yazabilirsiniz.")),
)
